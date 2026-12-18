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
    # The editor and provisional charts must work before numeric signoff.
    load()
    def field(name):
        return loc(f'#dialog [name="{name}"]')
    def edit(id):
        loc('#edit-'+id).click()
    def save():
        loc('#confirm').click()
        assert not loc('#dialog').is_visible(),loc('#dialog-error').text_content()
    def meter(goal):
        return loc(f'[data-goal="{goal}"] .goal-values').inner_text()
    def snapshot_json():
        return json.loads(download('#export'))
    def reopen(snapshot):
        load()
        upload(snapshot)
        assert ev('state') == snapshot
        locked()

    assert 'Provisional — Pending Mentor Approval' in loc('#results-title').locator('..').inner_text()
    assert 'A 1.2*' in meter('g0') and 'A —' in meter('g1')
    assert '122 h' in loc('#effort-chart').inner_text()
    loc('#hours').fill('100')
    assert 'exceeds budget by 22 h' in loc('#issues').inner_text()
    loc('#weight-g0').press('Home')
    assert 'A 0.0*' in meter('g0')
    loc('#weight-g0').press('End')
    assert 'A 2.0*' in meter('g0')
    edit('E1')
    assert 'Pending approval' in loc('#dialog').inner_text()
    assert '54, 90' in loc('#dialog').inner_text()
    inputs={'hours':'50.5','g0':'5','g1':'-6','g2':'','g3':'0','g4':''}
    for key,value in inputs.items():
        field(key).fill(value)
    save()
    assert '106.5 h' in loc('#effort-chart').inner_text()
    assert 'A —' in meter('g2') and 'A -1.0*' in meter('g1')
    assert loc('[data-goal=g1] .goal-meter').evaluate("el=>el.classList.contains('diverging')")
    edit('E1')
    assert all(field(k).input_value()==v for k,v in inputs.items())
    loc('#cancel').click()
    loc('#add-goal').click()
    field('name').fill('Service time')
    field('floor').fill('2')
    save()
    custom=ev('state.goals.at(-1).id')
    assert 'Service time minimum needs complete estimates' in loc('#issues').inner_text()
    for phase in ['0','1']:
        choose('concept',phase)
        for f in ev('candidates()'):
            edit(f['id'])
            assert field(custom).is_editable() and field(custom).input_value()==''
            loc('#cancel').click()
    choose('concept','0')
    for origin in ('Student','Mentor'):
        loc('#add-feature').click()
        field('name').fill(origin+' idea')
        field('origin').select_option(origin)
        field('reason').fill('Practice')
        for key,value in inputs.items():
            assert field(key).input_value()==''
            field(key).fill(value)
        field(custom).fill('-3')
        save()
        edit(ev('state.features.at(-1).id'))
        assert field(custom).input_value()=='-3'
        assert field('origin').input_value()==origin
        loc('#cancel').click()
    assert ev('state.features[0].impacts.g3===0 && state.features[0].impacts.g2===null')
    set_limit('budget',3)
    va.click()
    snap=snapshot_json()
    reopen(snap)
    edit('E1')
    assert all(field(k).input_value()==v for k,v in inputs.items())
    loc('#cancel').click()
    assert ev('totalVotes()===1')
    assert 'A -' in meter('g1')
    loc('#search').fill('roller')
    assert loc('.feature').count()==1
    loc('#search').fill('')
    loc('#include-E6').click()
    assert 'E6 on hold' in loc('#issues').inner_text()
    before=loc('#goal-chart').inner_text(),loc('#effort-chart').inner_text()
    edit('E6')
    assert 'Q-AUTO' in loc('#dialog').inner_text()
    field('g0').fill('100')
    field('hours').fill('9999')
    save()
    assert before==(loc('#goal-chart').inner_text(),loc('#effort-chart').inner_text())
    assert ev("feature('E6').valuation_status==='held'")
    loc('#vote-E6').click()
    reopen(snapshot_json())
    assert ev("feature('E6').impacts.g0===100 && state.votes.E6===1")
    locked()
    print('PASS signed, zero and blank inputs, custom goals, all origins, effort, live weights, holds and manual ballots')

    # Simulate the schema of the previous, estimate-free ballot.
    old=json.loads(json.dumps(snap))
    old['version']=3
    old.pop('hours')
    for g in old['goals']:
        g.pop('floor')
    for f in old['features']:
        for key in ['hours','impacts','approved_snapshot','approval_ref','valuation_status','revised','cite']:
            f.pop(key,None)
    load()
    upload(old)
    assert ev("state.version===4 && totalVotes()===1 && feature('E1').hours===66")
    assert ev("state.features.at(-1).origin==='Mentor' && state.features.at(-1).hours===null")
    assert ev("feature('E1').impacts[state.goals.at(-1).id]===null")
    locked()

    # Approval is supplied only by the bundled catalog. This disposable page
    # carries a synthetic signed row and never modifies the rehearsal files.
    html=(folder/'dashboard/index.html').read_text()
    offset=html.index('const catalog = ')+len('const catalog = ')
    fixture,length=json.JSONDecoder().raw_decode(html[offset:])
    fixture['features'][0].update(valuation_status='approved',approval_ref='fixture-only')
    signed=html[:offset]+json.dumps(fixture)+html[offset+length:]
    page.goto('about:blank')
    page.set_content(signed)
    edit('E1')
    assert 'Approved · fixture-only' in loc('#dialog').inner_text()
    field('tally').fill('4')
    save()
    assert ev("feature('E1').valuation_status==='approved'")
    edit('E1')
    field('g2').fill('-4')
    field('hours').fill('12')
    save()
    revised=snapshot_json()
    row=revised['features'][0]
    assert row['approval_ref'] is None and row['valuation_status']=='pending'
    assert row['hours']==12 and row['impacts']['g2']==-4
    assert row['approved_snapshot']['hours']==66 and row['approved_snapshot']['impacts']['g2']==10
    assert row['approved_snapshot']['approval_ref']=='fixture-only'
    page.goto('about:blank')
    page.set_content(signed)
    upload(revised)
    assert ev('state')==revised
    row.update(valuation_status='approved',approval_ref='fixture-only',revised=False)
    upload(revised)
    loc('#dialog[open]').wait_for()
    assert ev("feature('E1').valuation_status==='pending'")
    locked()
    print('PASS legacy ballot migration, signed baseline retention, edit invalidation and rejected approval override')
    assert not errors and not external,(errors,external)
    locked()
    print('PASS offline file, no external requests, no script errors, suggestions locked')
    browser.close()
