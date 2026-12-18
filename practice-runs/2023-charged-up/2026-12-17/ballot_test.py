"""Run with Python Playwright and Chromium, e.g. python3 ballot_test.py."""
import json
import shutil
from pathlib import Path
from playwright.sync_api import sync_playwright

folder = Path(__file__).resolve().parent
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    print('Chromium', browser.version)
    page = browser.new_page(offline=True, viewport={'width': 1440, 'height': 960})
    page.set_default_timeout(3500)
    errors, external = [], []
    page.on('pageerror', lambda e: errors.append(e.stack))
    page.on('request', lambda r: external.append(r.url) if r.url.startswith('http') else None)
    def load():
        page.goto('about:blank')
        page.set_content((folder/'dashboard/index.html').read_text())
    load()
    loc = page.locator
    ev = page.evaluate
    def set_limit(name, value):
        loc('#'+name).fill(str(value))
        loc('#'+name).press('Tab')
    def choose(name, value):
        loc('#'+name).select_option(value)
    def upload(data):
        loc('#file').set_input_files({'name': 'test.json', 'mimeType': 'application/json',
                                     'buffer': json.dumps(data).encode()})
        page.wait_for_function("document.querySelector('#dialog').open || document.querySelector('#status').textContent.startsWith('Imported')")
    def download(selector):
        with page.expect_download() as request:
            loc(selector).click()
        return request.value.path().read_text()
    def locked():
        assert loc('#apply').is_disabled() and ev("typeof recommend === 'undefined'")
        assert 'disabled' in loc('#allocation').inner_text()
    assert not errors, errors
    locked()
    ids = ev('candidates().map(f=>f.id)')
    a,b = ids[:2]
    va,vb = loc('#vote-'+a),loc('#vote-'+b)
    assert va.is_disabled()
    set_limit('budget',3)
    set_limit('cap',2)
    va.click()
    va.click()
    assert va.is_disabled() and vb.is_enabled()
    vb.click()
    assert ev('totalVotes()')==3 and vb.is_disabled()
    locked()
    loc('#edit-'+a).click()
    loc('[name=tally]').fill('19')
    loc('#confirm').click()
    assert ev('state.features[0].tally')==19
    set_limit('cap',1)
    assert ev('totalVotes()')==2
    set_limit('budget',1)
    assert ev('totalVotes()')==1
    loc('#clear').click()
    assert ev('totalVotes()===0 && state.features[0].tally===19')
    va.click()
    choose('concept','1')
    assert ev('state.active===1 && totalVotes()===1') and va.count()==0
    assert loc('button[id^=vote-]').first.is_disabled()
    choose('team','9567')
    assert ev('state.team==="9567" && totalVotes()===0')
    for phase in ['0','1']:
        choose('concept',phase)
        assert loc('.feature').count()>0
    set_limit('budget',2)
    loc('button[id^=vote-]').first.click()
    choose('team','2811')
    assert ev('state.active===1 && totalVotes()===1')
    choose('concept','0')
    loc('#next-round').click()
    loc('#confirm').click()
    assert ev('roundNumber()===2 && totalVotes()===0 && state.budget===null && state.features.every(f=>f.tally===0)')
    loc('#round-history summary').click()
    assert '1 personal · 19 team' in loc('#round-results').inner_text()
    set_limit('budget',5)
    vb.click()
    loc('#add-feature').click()
    loc('[name=name]').fill('Bench trial')
    loc('[name=origin]').select_option('Mentor')
    loc('[name=reason]').fill('Local idea')
    loc('#confirm').click()
    snapshot = json.loads(download('#export'))
    assert snapshot==ev('state')
    load()
    upload(snapshot)
    assert ev('state')==snapshot
    locked()
    bad = json.loads(json.dumps(snapshot))
    bad['votes'][a]=90
    upload(bad)
    loc('#dialog[open]').wait_for()
    assert ev('state')==snapshot
    loc('#confirm').click()
    bad = json.loads(json.dumps(snapshot))
    bad['features'][0]['requires']=[a]
    upload(bad)
    loc('#dialog[open]').wait_for()
    assert ev('state')==snapshot
    loc('#confirm').click()
    print('PASS limits, manual votes, team totals, clear, history, reset, team/phase isolation, JSON round-trip and invalid imports')
    loc('#strategy').click()
    md=download('#strategy-save')
    assert all(f['id'] in md and f['cite'] in md for f in ev('catalog.features'))
    assert ev("$('strategy-content').textContent===$('strategy-print').textContent")
    page.emulate_media(media='print')
    assert loc('#strategy-print').is_visible()
    page.emulate_media(media='screen')
    page.keyboard.press('Escape')
    page.wait_for_function("document.activeElement.id==='strategy'")
    assert ev("document.documentElement.dataset.theme==='light'")
    loc('#theme').click()
    assert ev("document.documentElement.dataset.theme==='dark'")
    for w in [320,680,900,1100,1440]:
        page.set_viewport_size({'width':w,'height':820})
        assert ev('document.documentElement.scrollWidth<=innerWidth'),w
    loc('#theme').click()
    print('PASS strategy guide, print parity, Markdown, keyboard focus, themes and width checks')
    load()
    assert all(not ev('issuesFor(state.concepts['+str(i)+'])') for i in (0,1))
    loc('#defer-'+a).click()
    loc('#confirm').click()
    assert 'Missing Must' in loc('#issues').inner_text()
    choose('scope','deferred')
    assert va.is_disabled()
    loc('#defer-'+a).click()
    choose('scope','active')
    loc('#include-'+a).click()
    assert a in ev('current().ids')
    conflicts=0
    holds=0
    for i in ['0','1']:
        choose('concept',i)
        for f in ev('candidates()'):
            if f['conflicts'] and f['id'] not in ev('current().ids') and f['conflicts'][0] in ev('current().ids'):
                loc('#include-'+f['id']).click()
                conflicts+=1
                assert 'conflicts with' in loc('#issues').inner_text()
                loc('#include-'+f['id']).click()
                loc('#confirm').click()
                break
        for f in ev('candidates()'):
            if ev('seed.get("'+f['id']+'").held_by.length'):
                loc('#include-'+f['id']).click()
                assert 'on hold' in loc('#issues').inner_text()
                holds+=1
                break
    assert conflicts>0
    print('PASS defer, restore, prerequisite flags and', conflicts,'conflicts and',holds,'hold warnings')
    assert not errors and not external,(errors,external)
    locked()
    print('PASS offline file, no external requests, no script errors, suggestions locked')
    browser.close()
