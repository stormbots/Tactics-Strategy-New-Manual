"""Recover this reviewed run in a fresh, full repository checkout."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

here = Path(__file__).resolve().parent
root = here.parents[2]
manifest = json.loads((here / 'manifest.json').read_text())
source = manifest['manual']
season, run = manifest['season'], manifest['run_id']
dest = root / '.kickoff-runs' / season / run
if dest.exists():
    sys.exit(f'{dest} already exists. Use a fresh checkout to preserve your work.')
pdf = subprocess.check_output(
    ['git', 'show', source['archive_commit'] + ':' + source['archive_path']], cwd=root)
if hashlib.sha256(pdf).hexdigest() != source['sha256']:
    sys.exit('Archived manual digest mismatch')
dest.mkdir(parents=True)
(dest / 'manual.pdf').write_bytes(pdf)
for name in ['status.json', 'manifest.json', 'review-target.json', 'review.md', 'review.json',
             'analysis.md', 'evidence.json', 'robot-design-draft.md', 'features.json',
             'numeric-review.md', 'run-report.md', 'dashboard', 'history',
             'dashboard-checks.md', 'check.py', 'ballot_test.py']:
    item = here / name
    if item.is_dir():
        shutil.copytree(item, dest / name)
    elif item.is_file():
        shutil.copy2(item, dest / name)
result = subprocess.check_output(
    [sys.executable, 'tools/kickoff.py', 'status', '--season', season, '--run', run],
    cwd=root, text=True)
if json.loads(result) != json.loads((here / 'status.json').read_text()):
    sys.exit('Restored status differs from the published checkpoint')
print(result)
