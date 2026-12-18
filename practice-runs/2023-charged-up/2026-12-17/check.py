"""Check frozen source links, alternatives, valuation isolation and delivered views."""
import hashlib
import json
from graphlib import TopologicalSorter
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

root = Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding='utf-8')
def load(name):
    return json.loads(read(name+'.json'))
def digest(name):
    return hashlib.sha256((root/name).read_bytes()).hexdigest()

e = load('evidence')
m = load('manifest')['manual']
s = load('status')
t = load('review-target')['files']
assert load('review')['reviewed_files']==t
assert t=={'manual.pdf':m['sha256'],'analysis.md':digest('analysis.md'),'evidence.json':digest('evidence.json')}
assert s['stage'] in ('reviewed_with_holds','reviewed') and not s['corrections']
pages = set(range(1,m['pdf_pages']+1))
assert pages=={p for i in e['sections'] for p in range(i['first_pdf_page'],i['last_pdf_page']+1)}
claims = {c['id']:c for c in e['claims']}
assert len(claims)==len(e['claims'])
order = list(TopologicalSorter({k:v['depends_on'] for k,v in claims.items()}).static_order())
assert set(order)==set(claims)
held = set(s['held_claim_ids'])
assert held<=set(claims)
for k in order:
    c=claims[k]
    assert k in read('analysis.md'), k
    assert all(a['pdf_page'] in pages and a['locator'] for a in c['citations'])
    if set(c['depends_on']) & held or c['kind']=='open_question':
        assert k in held, k
print(len(pages),'pages,',len(claims),'claims,',len(held),'held IDs. Review matches.')
data=load('features')
draft=read('robot-design-draft.md')
packet=read('numeric-review.md')
dashboard=read('dashboard/index.html')
embedded,_=json.JSONDecoder().raw_decode(dashboard.split('const catalog = ',1)[1])
assert embedded=={**data,'features':[{k:v for k,v in f.items() if k not in
                    ('goal_impacts','effort_person_hours','scenario')} for f in data['features']]}
assert 'function recommend(' not in dashboard and 'id="apply" disabled' in dashboard
assert data['revision']==m['revision'] and data['release']==t['analysis.md']
assert data['approval_ref'] is None and data['valuation_status']=='pending'
features={f['id']:f for f in data['features']}
assert len(features)==len(data['features'])
deps={k:f['requires'] for k,f in features.items()}
closure={}
for k in TopologicalSorter(deps).static_order():
    f=features[k]
    closure[k]={k}.union(*(closure[d] for d in deps[k]))
    assert k not in f['conflicts']
    for i in f['requires']+f['conflicts']:
        g=features[i]
        assert (f['team_id'],f['concept'])==(g['team_id'],g['concept'])
        assert (i in f['conflicts'])==(k in g['conflicts'])
    assert not any(set(features[i]['conflicts']) & closure[k] for i in closure[k]), k
    assert f['claim_ids'] and set(f['claim_ids'])<=claims.keys()
    refs=[a for i in f['claim_ids'] for a in claims[i]['citations']]
    assert f['citations'] and all(a in refs for a in f['citations']) and sorted({a['pdf_page'] for a in f['citations']})==f['pdf_pages']
    assert f['cite'].endswith(', '.join(map(str,f['pdf_pages'])))
    holds={c for i in closure[k] for c in features[i]['claim_ids'] if c in held}
    assert set(f['held_by'])==holds
    assert f['valuation_status']==('held' if holds else 'pending') and f['approval_ref'] is None
    assert f['priority'] in ['Must','Should','Could','Won’t'] and f['origin']=='Codex'
    section=draft.split('### '+k+' · ',1)[1].split('\n#',1)[0]
    for text in [f['name'],f['priority'],f['rationale'],f['priority_rationale'],f['roi'],f['alternative'],f['cite'],
                 *f['verification_checks'],*f['tradeoffs'],*f['claim_ids']]:
        assert text and text in section,(k,text)
    for field,label in [('requires','Requires'),('conflicts','Conflicts'),('held_by','Holds')]:
        assert label+' '+(', '.join(f[field]) or 'None')+'\n' in section,k
    labor=f['effort_person_hours']
    assert 0<labor['low']<=sum(labor['plan'])<=labor['high']
    assert k in packet and k in dashboard
    x=f['scenario']
    def point(n):
        raw=Decimal(str(n))-Decimal(str(x['without']))
        raw=raw*10*x['direction']/Decimal(str(x['benchmark']))
        return int(max(-20,min(20,raw.quantize(1,rounding=ROUND_HALF_UP))))
    a,b=sorted([point(x['low']),point(x['high'])])
    assert x['low']<=x['with']<=x['high']
    assert f['goal_impacts']=={g:([a,point(x['with']),b] if g==x['goal'] else None) for g in data['goals']}
for c in data['concepts']:
    ids=set(c['selected'])
    scope={k for k,v in features.items() if (v['team_id'],v['concept'])==(c['team_id'],c['concept'])}
    assert ids and ids<=scope
    assert {k for k in scope if features[k]['priority']=='Must'}<=ids
    for k in ids:
        assert closure[k]<=ids and not ids.intersection(features[k]['conflicts'])
        assert features[k]['priority']!='Won’t' and not features[k]['held_by']
    assert ', '.join(c['selected']) in draft
print(len(features),'features and',len(data['concepts']),'concepts. Links, citations, conflicts, holds, impact arithmetic and publication parity pass.')
for old in (root/'history').iterdir():
    target=json.loads((old/'review-target.json').read_text())['files']
    assert target==json.loads((old/'review.json').read_text())['reviewed_files']
    assert target['manual.pdf']==m['sha256']
    for name in ('analysis.md','evidence.json'):
        assert hashlib.sha256((old/name).read_bytes()).hexdigest()==target[name]
for k,f in features.items():
    for claim in f['claim_ids']:
        line=next(i for i,x in enumerate(read('evidence.json').splitlines(),1) if '"id": "'+claim+'"' in x)
        assert f'[{claim}](evidence.json#L{line})' in draft
    assert f['goal_metric']==f['scenario']['goal']
    a=f['effort_person_hours']
    assert f"{a['low']}–{a['high']} person-hours pending" in draft.split('### '+k+' · ',1)[1].split('\n#',1)[0]
    assert f"| {k} | {a['low']}–{a['high']} |" in packet
print('Prior review snapshot and cited evidence lines verified.')
