import glob,json,collections,csv,re
def topics(a):
 if isinstance(a,list):
  for v in a:yield from topics(v)
 if isinstance(a,dict):
  if 'poles' in a and 'id' in a:yield a
  else:
   for v in a.values():yield from topics(v)
def read(p):return json.load(open(p))

from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET
import itertools
for p in 'labor kin soma topo thana'.split():
 d=Path(p);x=read(d/(p+'capades.json'));tt=list(topics(x['categories']));ev=list(csv.DictReader(open(d/'evidence.tsv'),delimiter='\t'));ss=x['samples'];err=[];obs=[];stats=[];prof=[];un=[];thin=[];n=neg=amb=0;typ=collections.Counter();reasons=[];hist=collections.Counter();mismatch=0
 def check(c,msg):
  if not c:err.append(msg)
 ids={t['id'] for t in tt};check(len(ids)==len(tt),'duplicate IDs')
 for sid,s in ss.items():
  r=s['payload']['ratings'];check(ids==set(r) and s['count']==len(r),sid+' completeness');check((d/s['emblem']).is_file(),sid+' missing SVG')
  vs=[v for a in r.values() for k,v in a['advocacy'].items() if k!='intensity'];prof.append((s['name'],min(vs),sum(v<0 for v in vs),max(vs)))
 for t in tt:
  id=t['id'];keys=[a['key'] for a in t['poles']];check(set(keys)==set(t['research']),id+' research');hist[t['widget']]+=1
  for sid,s in ss.items():
   r=s['payload']['ratings'][id];a,b=r['advocacy'],r['receptivity'];n+=len(keys)
   for name,y in r.items():
    check(set(y)==set(keys+['intensity']) and all(-100<=v<=100 for v in y.values()),sid+' '+id+' shape')
    z=max((y[k] for k in keys),key=abs);check(y['intensity']==z,f"{sid} {id} {name} {y['intensity']} expected {z}")
   poss=[i for i in range(101) if all(round(Fraction(a[k]*i,100))==b[k] for k in keys)]
   check(poss,sid+' '+id+' incompatible');amb+=len(poss)>1
   obs.append([sid,id,','.join(map(str,poss)),a['intensity'],b['intensity']])
  for k in keys:
   rr=t['research'][k];rl=rr['reasonList'];reasons.extend(z['id'] for z in rl);check(len(rl)==3 and rr['reasons'].rstrip('.')=='; '.join(z['text'] for z in rl).rstrip('.'),id+' '+k+' reason alignment')
   if rr['statistic']!='No reliable statistic found.':stats.append((id,k,rr['statistic']))
   rows=[e for e in ev if e['topic_id']==id and e['pole_key']==k];check(len(rows)==len(rl),id+k+' evidence count')
   kinds=[];src=set()
   for e,z in zip(rows,rl):
    check(e.get('reason_id',z['id'])==z['id'] and e.get('reason_text',e.get('reason',z['text']))==z['text'],z['id']+' ledger')
    typ[e.get('status') or e.get('kind') or e.get('evidence_type') or e.get('grounding')]+=1
    kinds.append(e.get('status') or e.get('kind') or e.get('evidence_type') or e.get('grounding'))
    src.add(e.get('url') or e.get('locator_url') or e.get('source_id') or e.get('source_tags') or e.get('source_locator'))
   vs=[s['payload']['ratings'][id]['advocacy'][k] for s in ss.values()]
   if max(vs)<=0:un.append(k)
   thin.append([id,k,min(vs),max(vs),len(src),' / '.join(sorted(set(kinds))),','.join(sorted(set(z['source'] for z in rl)))])
 print(p,n,len(reasons),len(set(reasons)),len(stats),amb,len(err),err[:2],hist,typ,'none positive',len(un),un[:4])
 print(prof)

 for a in err: print(a)
 for path in d.rglob('*.svg'):ET.parse(path)

import ast,hashlib
from pathlib import Path
from fractions import Fraction
import xml.etree.ElementTree as ET
for p in 'labor kin soma topo thana'.split():
 x=read(p+'/'+p+'capades.json');tt=list(topics(x['categories']));ss=x['samples'];d=Path(p);n=0;fits=0;fixed=0;anyfit=[];viol=[];alts=[];syms=list(d.rglob('*.svg'))
 for path in syms:ET.parse(path)
 if p!='thana':
  node=next(n for n in ast.parse((d/'build.py').read_text()).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ['ARCH','PROFILES'])
  bases={ast.literal_eval(t.elts[0]):ast.literal_eval(t.elts[3 if p=='kin' else -2 if p=='topo' else -1]) for t in node.value.elts}
 for sid,s in ss.items():
  shared=set(range(101))
  for i,t in enumerate(tt):
   id=t['id'];r=s['payload']['ratings'][id];a,b=r['advocacy'],r['receptivity'];keys=[z['key'] for z in t['poles']]
   def matches(o,k):return round(Fraction(o*a[k],100))==b[k]
   poss=[z for z in range(101) if all(matches(z,k) for k in keys)]
   shared.intersection_update(poss)
   os=[]
   for k in keys:
    if p=='thana':continue
    o=bases[sid]
    if p=='kin':o=max(5,min(95,o+(i*7)%21-10))
    if p=='labor':
     jitter=int(hashlib.md5((sid+k+'|'+id).encode()).hexdigest()[:6],16)%21-10
     o=max(5,min(95,o-abs(a[k])//6+jitter//2))
    n+=1;fits+=matches(o,k);os.append(o)
   if len(set(os))>1:fixed+=1
   if not poss:
    def interval(k):
     if not a[k]:return (Fraction(0),Fraction(1))
     return sorted([Fraction(2*b[k]+delta,2*a[k]) for delta in (-1,1)])
    lo=max([Fraction(0)]+[interval(k)[0] for k in keys]);hi=min([Fraction(1)]+[interval(k)[1] for k in keys])
    real=lo<=hi and all(round((lo+hi)*a[k]/2)==b[k] for k in keys)
    anyfit.append(real)
   viol.append([sid,id,'/'.join(keys),'/'.join(str(a[k]) for k in keys),'/'.join(str(b[k]) for k in keys),'/'.join(map(str,os)),','.join(map(str,poss)),('compatible' if poss else 'fractional only' if real else 'impossible'),a['intensity'],b['intensity']])
  if p=='thana':alts.append((sid,sorted(shared)))
 print(p,n,fits,'different',fixed,'frac only',sum(anyfit),'svg unique',len({f.read_text() for f in syms}),len(syms),'shared',alts)

 with open(d/(p+'-ratings.tsv')) as file:
  submitted=list(csv.reader(file,delimiter='\t'))[1:]
  assert submitted==[[str(v) for v in row] for row in viol]
 print('Recomputation agrees with review register',p)
