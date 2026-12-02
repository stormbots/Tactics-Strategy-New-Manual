#!/usr/bin/env python3
"""Prepare, archive, and check the saved records of a Codex kickoff run."""

import argparse
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / '.kickoff-runs'
REVIEW_CHECKS = ('coverage', 'citations', 'arithmetic', 'strategic_claims', 'relationships')
KINDS = ('rule', 'calculation', 'inference', 'assumption', 'open_question')
SECTION_STATES = ('analyzed', 'excluded', 'held')
REVIEW_STATES = ('clear', 'hold', 'correction_required')
REVIEWED_FILES = ('manual.pdf', 'analysis.md', 'evidence.json')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def utc_stamp():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + '\n', encoding='utf-8')


def read_json(path):
    value = json.loads(path.read_text(encoding='utf-8'))
    require(isinstance(value, dict), f'{path.name} must contain a JSON object.')
    return value


def run_path(season, run_id):
    require(re.fullmatch(r'20\d{2}', season) is not None, 'Use a four-digit FRC season year.')
    require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,79}', run_id) is not None,
            'Use a run ID of 1 to 80 letters, digits, dashes or underscores.')
    return RUNS / season / run_id


def pdf_details(path):
    require(path.is_file(), f'PDF not found: {path}')
    with path.open('rb') as stream:
        require(stream.read(5) == b'%PDF-', 'The input must be a PDF file.')
    result = subprocess.run(['pdfinfo', str(path)], capture_output=True, text=True, check=False)
    require(result.returncode == 0, 'The PDF cannot be read by pdfinfo. Open and unlock it first.')
    page_match = re.search(r'^Pages:\s+(\d+)\s*$', result.stdout, re.MULTILINE)
    require(page_match is not None and int(page_match[1]) > 0, 'PDF page count is unavailable.')
    require(re.search(r'^Encrypted:\s+no\s*$', result.stdout, re.MULTILINE) is not None,
            'Use an unlocked, unencrypted copy of the official manual.')
    return int(page_match[1])


def prepare(args):
    folder = run_path(args.season, args.run)
    require(not folder.exists(), f'Run already exists: {folder.relative_to(ROOT)}. Use status to resume.')
    require(nonempty(args.revision), 'Record the manual revision, or a labeled release identifier if no revision is printed.')
    source = args.manual.resolve()
    pages = pdf_details(source)
    folder.mkdir(parents=True)
    manual = folder / 'manual.pdf'
    shutil.copyfile(source, manual)
    data = {
        'schema_version': 1,
        'season': args.season,
        'run_id': args.run,
        'mode': args.mode,
        'created_utc': utc_stamp(),
        'workflow_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'manual': {
            'file': 'manual.pdf',
            'original_filename': source.name,
            'revision': args.revision.strip(),
            'sha256': digest(manual),
            'pdf_pages': pages,
        },
    }
    write_json(folder / 'manifest.json', data)
    print(folder.relative_to(ROOT))


def opened_run(args):
    folder = run_path(args.season, args.run)
    manifest = read_json(folder / 'manifest.json')
    require(manifest.get('schema_version') == 1 and manifest.get('season') == args.season
            and manifest.get('run_id') == args.run, 'Run manifest does not match this invocation.')
    require(manifest['manual']['sha256'] == digest(folder / 'manual.pdf'),
            'The pinned PDF changed. Start a new run for a different manual.')
    return folder, manifest


def archive(args):
    folder, manifest = opened_run(args)
    require(manifest.get('mode') == 'live', 'Archive is available only for a live run.')
    name = args.filename or f"{args.season}-FRC-game-manual.pdf"
    require(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*\.pdf', name, re.IGNORECASE) is not None,
            'Use a simple PDF filename with no directories.')
    dest = ROOT / 'resources' / 'frc' / args.season / name
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        require(digest(dest) == manifest['manual']['sha256'],
                'Archive destination differs. Choose a new, revision-specific filename.')
    else:
        with dest.open('xb') as output, (folder / 'manual.pdf').open('rb') as source:
            shutil.copyfileobj(source, output)
    manifest['manual']['archive_path'] = dest.relative_to(ROOT).as_posix()
    write_json(folder / 'manifest.json', manifest)
    print(manifest['manual']['archive_path'])


def validate_evidence(folder, manifest):
    require(nonempty((folder / 'analysis.md').read_text(encoding='utf-8')), 'analysis.md is empty.')
    evidence = read_json(folder / 'evidence.json')
    limit = manifest['manual']['pdf_pages']

    def valid_page(value):
        return type(value) is int and 1 <= value <= limit

    sections = evidence.get('sections')
    require(isinstance(sections, list) and sections, 'Evidence needs a nonempty section inventory.')
    covered = set()
    for section in sections:
        title = section.get('title')
        start, end = section.get('first_pdf_page'), section.get('last_pdf_page')
        require(nonempty(title) and valid_page(start) and valid_page(end) and start <= end,
                f'Section has an invalid title or page range: {title!r}.')
        require(section.get('status') in SECTION_STATES and nonempty(section.get('reason')),
                f'Section needs a disposition and reason: {title}.')
        covered.update(range(start, end + 1))
    require(len(covered) == limit, f'Section inventory omits {limit - len(covered)} PDF pages.')

    records = evidence.get('claims')
    require(isinstance(records, list) and records, 'Evidence needs a nonempty claims list.')
    by_id = {}
    for record in records:
        key = record.get('id')
        require(nonempty(key) and re.fullmatch(r'[A-Z][A-Z0-9_-]*', key) and key not in by_id,
                f'Claim ID is invalid or repeated: {key!r}.')
        kind = record.get('kind')
        require(kind in KINDS and nonempty(record.get('statement')), f'{key} needs a claim kind and statement.')
        citations = record.get('citations')
        links = record.get('depends_on')
        require(isinstance(citations, list) and isinstance(links, list) and all(nonempty(link) for link in links),
                f'{key} needs citations and depends_on arrays.')
        require(kind not in ('rule', 'calculation', 'inference') or citations,
                f'{key} needs at least one manual citation.')
        for cite in citations:
            require(valid_page(cite.get('pdf_page')) and nonempty(cite.get('locator')),
                    f'{key} has a citation outside the PDF or without a locator.')
        by_id[key] = record
    for key, record in by_id.items():
        require(all(link in by_id and link != key for link in record['depends_on']),
                f'{key} has an unresolved or self-referencing dependency.')
    for section in sections:
        if section['status'] == 'held':
            ids = section.get('hold_claim_ids')
            require(isinstance(ids, list) and ids and all(
                isinstance(key, str) and key in by_id and by_id[key]['kind'] == 'open_question'
                for key in ids
            ), f"Held section needs open-question claim IDs: {section['title']}.")
    try:
        tuple(TopologicalSorter({key: record['depends_on'] for key, record in by_id.items()}).static_order())
    except CycleError as exc:
        raise ValueError('Evidence dependencies contain a cycle.') from exc
    return by_id


def fingerprints(folder):
    return {name: digest(folder / name) for name in REVIEWED_FILES}


def review_target(args):
    folder, manifest = opened_run(args)
    validate_evidence(folder, manifest)
    target = {'schema_version': 1, 'files': fingerprints(folder)}
    target_path = folder / 'review-target.json'
    if target_path.exists() and read_json(target_path) != target:
        history = folder / 'history'
        history.mkdir(exist_ok=True)
        prior = Path(tempfile.mkdtemp(prefix='review-', dir=history))
        for name in ('review-target.json', 'review.json', 'review.md'):
            file = folder / name
            if file.is_file():
                file.rename(prior / name)
    write_json(target_path, target)
    print(target_path.relative_to(ROOT))


def validate_review(folder, claims):
    target = read_json(folder / 'review-target.json')
    review = read_json(folder / 'review.json')
    require(nonempty((folder / 'review.md').read_text(encoding='utf-8')), 'review.md is empty.')
    require(target.get('files') == fingerprints(folder),
            'The review target is stale. Pin the revised analysis and request a fresh review.')
    require(review.get('reviewed_files') == target['files'],
            'The review references a different input snapshot.')
    require(review.get('schema_version') == 1 and nonempty(review.get('review_context'))
            and nonempty(review.get('summary')), 'Review needs a schema version, review context, and summary.')
    checks = review.get('checks')
    require(isinstance(checks, dict) and all(nonempty(checks.get(key)) for key in REVIEW_CHECKS),
            'Review must report each named check.')
    findings = review.get('findings')
    require(isinstance(findings, list), 'Review findings must be an array.')
    held = {key for key, record in claims.items() if record['kind'] == 'open_question'}
    corrections = []
    for finding in findings:
        state = finding.get('status')
        affected = finding.get('affected_claim_ids')
        require(state in REVIEW_STATES and nonempty(finding.get('detail')) and isinstance(affected, list),
                'Every finding needs a status, detail, and affected_claim_ids array.')
        require(all(isinstance(key, str) and key in claims for key in affected),
                'A review finding refers to an unknown claim ID.')
        if state == 'hold':
            require(affected, 'A hold must name the affected claims. Add an open-question claim and re-pin if needed.')
            held.update(affected)
        if state == 'correction_required':
            corrections.append(finding['detail'])
    while True:
        downstream = {key for key, record in claims.items() if held.intersection(record['depends_on'])}
        if downstream <= held:
            break
        held.update(downstream)
    return sorted(held), corrections


def status(args):
    folder, manifest = opened_run(args)
    report = {'run': folder.relative_to(ROOT).as_posix(), 'manual': manifest['manual'], 'stage': 'intake'}
    if any((folder / name).is_file() for name in ('analysis.md', 'evidence.json')):
        report['stage'] = 'analysis_in_progress'
    if (folder / 'analysis.md').is_file() and (folder / 'evidence.json').is_file():
        claims = validate_evidence(folder, manifest)
        report.update(stage='analysis_saved', claims=len(claims))
        if (folder / 'review-target.json').is_file():
            target = read_json(folder / 'review-target.json')
            require(target.get('files') == fingerprints(folder),
                    'The review target is stale. Re-pin the analysis before requesting review.')
            report['stage'] = 'review_target_ready'
            if (folder / 'review.json').is_file():
                held, corrections = validate_review(folder, claims)
                report.update(stage='correction_required' if corrections else
                              'reviewed_with_holds' if held else 'reviewed',
                              held_claim_ids=held, corrections=corrections)
    print(json.dumps(report, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    for name, action in [('prepare', prepare), ('archive', archive),
                         ('review-target', review_target), ('status', status)]:
        sub = commands.add_parser(name)
        sub.add_argument('--season', required=True)
        sub.add_argument('--run', required=True)
        sub.set_defaults(action=action)
        if name == 'prepare':
            sub.add_argument('--manual', required=True, type=Path)
            sub.add_argument('--revision', required=True)
            sub.add_argument('--mode', choices=('live', 'rehearsal'), default='rehearsal')
        if name == 'archive':
            sub.add_argument('--filename')
    args = parser.parse_args()
    try:
        args.action(args)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.CalledProcessError) as exc:
        print(f'Kickoff: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
