from pathlib import Path as P
import json,csv,re,xml.etree.ElementTree as E,collections
from fractions import Fraction as F
d=P(__file__).resolve().parent
allids=set();tot=collections.Counter()
def read(p):return json.loads(p.read_text())
for f in sorted(d.glob('*capades.json')):
 r=f.parent;x=read(f);p='responsa';md=(r/(p+'-research.md')).read_text()
 assert set(x)==set('skin name domain meter about categories samples scribe sceneSetter'.split())
 assert x['skin']==p+'capades' and f.stem==x['skin']
 inp=read(r/'rating-inputs.json');ev=list(csv.DictReader(open(r/'evidence.tsv'),delimiter='\t'));src={e['reason_id']:e for e in ev};seen=set()
 assert len(src)==len(ev)
 tt=[t for c in x['categories'] for t in c['topics']];ids={t['id'] for t in tt}
 assert len(ids)==len(tt)==len(set(t['question'] for t in tt))
 assert not allids&ids;allids|=ids
 qs=read(r/'searches.json')['positions'];q={(v['topic'],v['pole']):v for v in qs}
 stats=0;marks=0;n=0
 for i,t in enumerate(tt,1):
  assert t['source']==p+'-research.md §3.'+str(i) and '### 3.'+str(i)+' · '+t['name'] in md
  keys=[a['key'] for a in t['poles']];assert len(keys)==len(set(keys)) and set(keys)==set(t['research'])
  assert t['widget']==['','monopole-slider','linear-sliders','triangle','diamond'][len(keys)]
  assert len(t['hovertip']['poles'])==len(keys)
  for key in keys:
   n+=1;rr=t['research'][key];rl=rr['reasonList'];v=q[t['id'],key]
   assert len({a['query'] for a in v['angles']})>=2
   assert len(rl)>=2 and rr['reasons']=='; '.join(z['text'] for z in rl)
   assert v['statistic']==rr['statistic'] and rr['statistic'] in md
   stats+=rr['statistic']!='No reliable statistic found.'
   for j,z in enumerate(rl,1):
    a=z['id'];assert a==f"R:{t['id']}:{key}#{j}" and a not in seen;seen.add(a)
    l=src[a];assert l['text']==z['text'] and z['text']+'. 〔'+l['source']+' · '+l['locator']+'〕' in md
    assert '**'+l['source']+'** · ' in md
  for sid,s in x['samples'].items():
   if t["id"] not in inp[sid]:continue
   z=inp[sid][t['id']];adv=z['advocacy'];assert list(adv)==keys
   assert all(abs(v)<=100 for v in adv.values()) and 0<=z['openness']<=100
   rec={k:round(F(val*z['openness'],100)) for k,val in adv.items()}
   def full(m):return dict(m,intensity=max(m.values(),key=abs))
   assert s['payload']['ratings'][t['id']]=={'advocacy':full(adv),'receptivity':full(rec)};marks+=len(keys)
 assert seen==set(src) and n==len(qs)==len(q)
 for sid,s in x['samples'].items():
  assert set(s['payload']['ratings'])==set(inp[sid]) < ids and s['count']==len(inp[sid])
  assert E.parse(r/s['emblem']).getroot().tag.endswith('svg')
 assert len(x['samples'])==len({(r/s['emblem']).read_text() for s in x['samples'].values()})==8
 c=dict(topics=len(tt),poles=n,reasons=len(ev),profiles=len(x['samples']),placements=marks,stat_lines=stats)
 print(p,*c.values());tot.update(c)
assert len(allids)==65;print('TOTAL',dict(tot))

routes=read(d/'contexts.json')
assert set(routes)=={'research','instruction','creative','everyday','counseling'}
assert set.union(*(set(v) for v in routes.values()))==ids
assert all(len(set(v))==len(v) for v in routes.values())
assert all(s['kind']=='sample' and 'archetype' not in s['payload'] and set(s['payload']['ratings'])<=set(routes[s['about'].split()[0]]) for s in x['samples'].values())
assert all(len(t['poles'])==2 and all(rr['basis']=='design hypothesis' for rr in t['research'].values()) for t in tt)
assert n==130 and len(ev)==295 and len(set(z['text'] for z in ev))==295
assert len(read(d/'migration.json')['topics'])==44
