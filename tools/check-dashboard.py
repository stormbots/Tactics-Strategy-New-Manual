#!/usr/bin/env python3
"""Run the season checks and exercise the standalone estimate editor offline."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys

from playwright.sync_api import sync_playwright


def planning_value(value):
    if isinstance(value, dict):
        value = value['plan']
        return sum(value) if isinstance(value, list) else value
    return value[1] if isinstance(value, list) else value


def check_editors(page, catalog):
    """Compare rendered controls with the independent catalog for every seed."""
    loc = page.locator
    for f in catalog['features']:
        loc('#team').select_option(str(f['team_id']))
        loc('#concept').select_option(str(['early', 'late'].index(f['concept'])))
        loc('#edit-' + f['id']).click()
        assert 'Estimated impact on design goals' in loc('#dialog').inner_text(), (
            f"{f['id']} is missing the goal impact editor"
        )
        fields = [('hours', 'person-hours', f['effort_person_hours'])]
        fields.extend((f'g{i}', goal, f['goal_impacts'][goal])
                      for i, goal in enumerate(catalog['goals']))
        for name, label, value in fields:
            item = loc(f'#dialog input[name="{name}"]')
            message = f"{f['id']} missing or incorrect {label}"
            assert item.count() == 1 and item.is_visible() and item.is_editable(), message
            assert label in item.locator('..').inner_text(), message
            actual = item.input_value()
            assert (None if actual == '' else float(actual)) == planning_value(value), message
        loc('#cancel').click()
    print('PASS all seeded effort and goal editors match the catalog')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('run', type=Path)
    args = parser.parse_args()
    if not __debug__:
        sys.exit('Run without Python optimization so all assertions execute.')
    root = args.run.resolve()
    html = (root / 'dashboard/index.html').read_text(encoding='utf-8')
    data = json.loads((root / 'features.json').read_text(encoding='utf-8'))
    assert data['features'] and data['goals']
    assert (root / 'dashboard-checks.md').read_text(encoding='utf-8').strip(), 'Missing baseline inventory'
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
        page = browser.new_page(offline=True)
        page.set_default_timeout(4000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.set_content(html)
        assert not errors, errors
        check_editors(page, data)
        assert not errors, errors
        browser.close()
    for script in ('check.py', 'ballot_test.py'):
        subprocess.run([sys.executable, str(root / script)], cwd=root, check=True)
    print('Dashboard release checks passed for', root.name)


if __name__ == '__main__':
    main()
