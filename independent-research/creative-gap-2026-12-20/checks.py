"""Offline design checks only. No observations of users or product runtime."""
from itertools import product
def partitions(records, columns):
    return len({tuple(r[k] for k in columns) for r in records})
for medium in ['song','chapter','painting']:
    cases=[dict(medium=medium, likes_team=True, shares_ideas=True,
                final='delegate', byline='equal', pay='equal', edits=e)
           for e in ['replace draft','suggest separately','ask contributor']]
    assert partitions(cases, ['medium','likes_team','shares_ideas','final','byline','pay'])==1
    assert partitions(cases,['edits'])==3
    print(medium,'revision permissions distinguished 1 -> 3')
# Keep ordinary decision procedure and public credit fixed in meaning.
for name,options in [('decision',['delegate','consensus','majority']),
                     ('credit',['equal','roles','lead'])]:
    cases=[dict(existing=o,candidate=o) for o in options]
    assert partitions(cases,['existing'])==partitions(cases,['existing','candidate'])
    print(name,'no extra distinction under identical meanings')
for practice in ['rewrite','lead a phrase','bluff','confide','lend','offer feedback']:
    choices=list(product([False,True],repeat=2))
    assert len(set(choices))==4 and len({sum(x) for x in choices})==3
    assert sum((True,False))==sum((False,True))
    print(practice,'opposite roles collide if summed')
# Group availability is a constraint, never inferred from enjoyment.
def fit(request,offer):
    if request is None or offer is None: return 'unknown'
    return 'covered' if request<=offer else 'unmet'
assert fit(None,1)=='unknown' and fit(1,None)=='unknown'
assert fit(1,0)=='unmet' and fit(1,1)=='covered'
assert fit(2,1)=='unmet'
# A single offer cannot cover two simultaneous exclusive requests.
assert sum([1,1])>1
# Teaching claims cannot be recovered from performance claims.
skills=list(product([False,True], repeat=2))
assert len({do for do,teach in skills})==2 and len(set(skills))==4
# Fast no-drop vs fast self-sufficient vs slow no-drop.
rides=[('fast','regroup'),('fast','independent'),('slow','regroup')]
assert len(set(rides))==3 and len(set(x for x,y in rides))==2
print('need, mastery and group pace checks passed')

from pathlib import Path
from collections import Counter
import csv,json
root=Path(__file__).resolve().parent
topics=json.loads((root/'followup-searches.json').read_text())['topics']
index={t['id']:t for t in topics}
assert len(index)==len(topics)==94
with (root/'games.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
assert [int(row['number']) for row in rows]==list(range(1,55))
assert Counter(r['fit'] for r in rows)==dict(D=3,P=26,G=13,F=12)
for row in rows:
    ids=row['neighbors'].split()
    if row['fit'] in ('D','P'): assert ids
    assert all(k.startswith('xlu') and k in index for k in ids)
assert index['xlu0046']['risk'] is False # recorded defect in pinned draft
assert all(k in index for k in 'xpi0011 xpi0012 xpi0030 xpi0042 xpi0028 xpi0041 xpi0033'.split())
print('snapshot references and all 54 routing rows passed')
