from collections import Counter
from fractions import Fraction
from pathlib import Path
import argparse
import json
import re
import xml.etree.ElementTree as ET

REGISTRY = 'aesth bio chem dance dharma experi fast flex fores lingua matter nous philos polis praxi quanta quest sex simul tech theori voca'.split()
TOP_KEYS = set('name skin domain meter about categories samples scribe sceneSetter'.split())
HEADINGS = [
    '1 Domain framing', '2 Topic rationale',
    '3 Reasons and statistics backing each position', '4 Archetype research',
    '5 Gap analysis', '6 Sources',
]
WIDGETS = {2:'slider',3:'triangle',4:'switchbox'}

def load(path):
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError(f'Duplicate JSON key in {path}')
        return result
    return json.loads(path.read_text(), object_pairs_hook=unique)

def half_even_percent(value, percent):
    quotient, remainder = divmod(abs(value)*percent,100)
    if remainder > 50 or remainder == 50 and quotient % 2:
        quotient += 1
    return -quotient if value < 0 else quotient

def intensity(values):
    bound = max(map(abs,values))
    return next(v for v in values if abs(v)==bound)

def validate(root, preflight):
    assertions = Counter()
    missing = []
    for prefix in REGISTRY:
        skin = prefix+'capades'
        p = root/'skins'/f'{skin}.json'
        if not p.exists():
            missing.append(prefix)
            continue
        data = load(p)
        assert set(data)==TOP_KEYS and data['skin']==skin and len(data['meter'].split())==1, prefix
        corpus = (root/'research'/f'{prefix}-research.md').read_text()
        headings = re.findall(r'^## (.*)$',corpus,re.M)
        assert headings==HEADINGS, (prefix,headings)
        rationale, reasons, archetypes, gaps, sources = re.split(r'^## \d .*\n', corpus, flags=re.M)[2:]
        assert gaps.strip()
        citations = set(re.findall(r'^- \[([^]]+)\] ',sources,re.M))
        assert citations
        expected = {}
        for c in data['categories']:
            nodes = c.get('topics') or [t for sub in c['subcategories'] for t in sub['topics']]
            assert c['id'] and c['name'] and nodes
            for t in nodes:
                ident=t['id']
                keys=[pole['key'] for pole in t['poles']]
                assert t['question'].endswith('?') and type(t['risk']) is bool, (prefix, t['name'])
                assert ident not in expected and len(set(keys))==len(keys) and t['widget']==WIDGETS[len(keys)]
                assert all(re.fullmatch('[a-z0-9-]+',key) for key in keys)
                assert t['archetype'] is None or data['samples'][t['archetype']]['kind']=='archetype'
                assert len(t['hovertip']['poles'])==len(keys) and re.search(r'^### '+re.escape(t['name'])+'$',rationale,re.M)
                rel, anchor = t['source'].split('#')
                assert (p.parent/rel).resolve()==(root/'research'/f'{prefix}-research.md').resolve() and anchor==ident
                pieces=re.split(f'<a id="{ident}"></a>\\n\\n',reasons)
                assert len(pieces)==2, (prefix, ident)
                block=pieces[1].split('<a id=',1)[0]
                pole_rows=re.findall(r'^\*\*([^*]+)\*\* \[([^]]+)\]\n\n((?:- [^\n]+\n){2,4})\nStatistic\. ([^\n]+)\nWhat could move a holder\. ([^\n]+)\.',block,re.M)
                assert len(pole_rows)==len(keys), (prefix,ident)
                for label, refs, reason_lines, statistic, counter in pole_rows:
                    assert set(refs.split(', ')) <= citations and statistic.strip() and counter.strip()
                    assertions['pole evidence blocks'] += 1
                    assertions['reason bullets'] += len(reason_lines.splitlines())
                    if statistic.strip()!='No reliable statistic found.':
                        assert re.search(r'\d', statistic), (prefix,ident,statistic)
                        assertions['numerical evidence entries'] += 1
                expected[ident]=keys
        ledger_path=root/'validation'/f'{prefix}-openness.json'
        stance=ledger_path.exists()
        ledger=load(ledger_path) if stance else {}
        assert not stance or ledger.keys()==data['samples'].keys()
        counts=Counter(item['kind'] for item in data['samples'].values())
        assert counts['archetype']>=6 and counts['sample']>=1
        for pid, profile in data['samples'].items():
            payload=profile['payload']
            assert profile['skin']==payload['skin']==skin and profile['stackKey']==pid
            assert profile['count']==len(expected)==len(payload['ratings']) and payload['ratings'].keys()==expected.keys()
            assert re.search(r'^### '+re.escape(profile['name'])+'$',archetypes,re.M)
            emblem=root/profile['emblem']
            assert emblem.name==pid+'.svg' and emblem.parent==root/'images'/'emblems'
            element=ET.parse(emblem).getroot()
            assert element.tag=='{http://www.w3.org/2000/svg}svg' and all(x.tag.rsplit('}',1)[-1] in ('title','path') for x in element)
            if stance:
                assert ledger[pid].keys()==expected.keys()
            for tid, keys in expected.items():
                item=payload['ratings'][tid]
                if stance:
                    assert set(item)=={'advocacy','receptivity'}
                    advocacy, receptivity=item['advocacy'],item['receptivity']
                else:
                    advocacy=item
                assert set(advocacy)==set(keys)|{'intensity'}
                vector=[advocacy[key] for key in keys]
                assert all(type(v) is int and -100<=v<=100 for v in vector)
                assert advocacy['intensity']==intensity(vector)
                assertions['signed intensity checks'] += 1
                if len(set(vector))>1 and len([v for v in vector if abs(v)==abs(intensity(vector))])>1:
                    assertions['opposite-sign intensity ties']+=1
                if stance:
                    op=ledger[pid][tid]
                    assert type(op) is int and 0<=op<=100
                    scaled=[half_even_percent(v,op) for v in vector]
                    assert receptivity==dict(zip(keys,scaled),intensity=intensity(scaled)), (prefix,pid,tid)
                    assertions['receptivity pole checks'] += len(keys)
                    assertions['signed intensity checks'] += 1
                assertions['profile topic ratings'] += 1
            assertions['profiles']+=1
            assertions['SVG emblems']+=1
        genre='discussion' if stance else 'story'
        for name in ('scribe','sceneSetter'):
            template=data[name]
            assert template['genre']==template['output']==genre and 3<=len(template['prompt']['rules'])<=6
            assert all(value in ' '.join(template['prompt']['rules']).lower() for value in ('statistics','attribute','gaps','open question'))
        assert (root/'proposals'/f'{skin}-proposal.md').is_file()
        assertions['skins']+=1
        assertions['topics']+=len(expected)
        assertions['openness profiles']+=len(ledger)
    if missing and not preflight:
        raise ValueError(f'Missing registry skins: {missing}')
    return {'coverage_mode':'partial' if missing else 'full', 'missing_registry':missing,'counts':dict(assertions)}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('--allow-partial',action='store_true')
    args=parser.parse_args()
    cases=[(90,35,32),(-90,35,-32),(50,5,2),(-50,5,-2),(50,3,2),(100,0,0),(100,100,100)]
    assert all(half_even_percent(v,p)==known for v,p,known in cases)
    assert intensity([-70,70])==-70 and intensity([30,-60,10])==-60
    grid_cases=0
    for value in range(-100, 101):
        for percent in range(101):
            assert half_even_percent(value, percent)==round(Fraction(value*percent,100))
            assert half_even_percent(-value, percent)==-half_even_percent(value, percent)
            grid_cases+=1
    result=validate(args.root,args.allow_partial)
    result['rounding_grid_cases']=grid_cases
    result['half_even_fixture_checks']=len(cases)
    print(json.dumps(result,indent=2))
