from fractions import Fraction
from html import escape
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

REGISTRY = 'aesth bio chem dance dharma experi fast flex fores lingua matter nous philos polis praxi quanta quest sex simul tech theori voca'.split()
RUN = 'openai-gpt-6-codex-work-2026-11-30-7cf84d'
ROOT = Path('independent-research') / RUN

def slug(value):
    return re.sub('[^a-z0-9]+', '-', value.lower()).strip('-')

def read(path):
    return json.loads(path.read_text())

def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding='utf-8')

def dump(path, data):
    write(path, json.dumps(data, ensure_ascii=False, indent=2) + '\n')

def signed_intensity(vector):
    return max(vector, key=abs)

def shape(poles, values):
    return dict(zip(poles, values), intensity=signed_intensity(values))

SCENE_GOALS = {
    'aesth':'a discussion of how people interpret and evaluate the same work',
    'bio':'an explanation of how the selected profiles interpret living systems and evolutionary evidence',
    'chem':'a comparison of chemical explanations at the appropriate scale',
    'dance':'a social dance or practice session that makes partnership choices observable',
    'dharma':'a conversation among situated Dharmic and Taoic perspectives that respects internal diversity',
    'experi':'a discussion about the design and interpretation of a proposed physics measurement',
    'fast':'a discussion of fasting practices, ethical context and limits of the relevant evidence',
    'flex':'a walkthrough or advisory conversation anchored to one documented app task',
    'fores':'a conversation among situated Abrahamic perspectives that respects internal diversity',
    'lingua':'a discussion of how the selected profiles interpret a language pattern in context',
    'matter':'a discussion of material or device choices under stated performance and lifecycle constraints',
    'nous':'a discussion that distinguishes first-person reports, empirical indicators and metaphysical claims',
    'philos':'a discussion that makes each position’s premises and consequences explicit',
    'polis':'a civic conversation that identifies affected groups and consequential institutional constraints',
    'praxi':'a conversation about whether a model, computation or decision rule serves a stated use',
    'quanta':'a conversation that distinguishes theoretical formalism, interpretation and empirical tests',
    'quest':'a tabletop session whose constraints and choices reflect the selected table practices',
    'sex':'a non-explicit scene among consenting adults that focuses on communication and boundaries',
    'simul':'a discussion about the assumptions and verification of a virtual experiment',
    'tech':'a discussion of a digital decision with an explicit account of affected users and data',
    'theori':'a mathematical conversation that distinguishes hypotheses, proof and examples',
    'voca':'a conversation about realistic choices and constraints in working life',
}
DOMAIN_RULES = {
    'bio':'Keep explanation at the conceptual level and avoid actionable biological manipulation.',
    'chem':'Keep examples explanatory and omit hazardous procedures.',
    'dance':'Let partners set the contact, space and variation they are comfortable with.',
    'dharma':'Attribute religious practice to its situated holder and preserve distinctions among traditions.',
    'fast':'Avoid regimen or medical instructions. Describe the scope of studies and religious exemptions where relevant.',
    'flex':'Identify which statements are documented behavior, usability proposals or unresolved design questions.',
    'fores':'Attribute teachings carefully to the specific profile and distinguish tradition from universal claim.',
    'quest':'Represent table boundaries and participant agency independently from what characters decide.',
    'sex':'Keep the scene non-explicit, use adult participants, and portray consent as specific, voluntary and revisable.',
    'tech':'Keep technical suggestions defensive and omit instructions for intrusion or exploitation.',
}

def template(prefix, activity, scene=False):
    mode = 'story' if activity else 'discussion'
    goal = SCENE_GOALS[prefix]
    opening = f"Set up {goal} using the selected profiles and recorded topics." if scene else (
        f"Write an indaba in story form about {goal}." if activity else f"Write an informed indaba as {goal}.")
    rules = [
        'Explore the principles, practical rationale, and trade-offs in depth. Stay within the selected topics.',
        'Attribute each position and its conviction to its holder. Preserve its direction, boundaries, and intensity.',
        'Give the grounded reasons and available statistics behind each position. Identify missing evidence without inventing it.',
        'Name meeting points and gaps. Allow unresolved disagreement and distinguish documented evidence from inference.',
        'Close with the open question of what would be required for the group to reach consensus.',
    ]
    if prefix in DOMAIN_RULES:
        rules.insert(-1, DOMAIN_RULES[prefix])
    return dict(genre=mode, output=mode, explicitness='none', panel=mode, phases=[], prompt=dict(
        opening=opening, rules=rules,
        rigor='At maximum depth, specify assumptions and scope, present the strongest objections fairly, and identify which observations could change each conclusion.'
    ))

def compile_skin(prefix, data):
    skin = prefix + 'capades'
    profile_ids = [prefix+'-'+slug(p['name']) for p in data['profiles']]
    assert len(set(profile_ids)) == len(profile_ids)
    flags = []
    categories, topics, rationale, arguments, unused, stats = {}, [], {}, [], set(data['sources']), 0
    vectors = []
    for p in data['profiles']:
        assert len(p['ratings']) == len(data['topics']), (prefix,p['name'],len(p['ratings']),len(data['topics']))
        vectors.append([])
    for i, t in enumerate(data['topics']):
        idx = i+1
        tid = f'{prefix}{idx:04d}'
        assert len(t['poles']) in (2,3,4)
        keys = [slug(p['name']) for p in t['poles']]
        assert len(set(keys)) == len(keys) and all(keys) and 'intensity' not in keys, (prefix,tid,keys)
        labels = [f"{p['name']} ({p['gloss']})" for p in t['poles']]
        cat = t['category']
        record = categories.setdefault(cat, dict(id='cat-'+slug(cat), name=cat, topics=[]))
        assert t['why'].strip()
        rationale.setdefault(cat, []).append(f"### {t['name']}\n\n{t['why']} " + ' '.join(p['definition'] for p in t['poles']))
        row = [f"### {t['name']}"]
        for p in t['poles']:
            assert 2 <= len(p['reasons']) <= 4 and all(x.strip() for x in p['reasons'])
            assert p['refs'] and set(p['refs']) <= set(data['sources']), (prefix,tid,p['refs'])
            assert p['move'].strip()
            unused.difference_update(p['refs'])
            statistic = p.get('stat') or 'No reliable statistic found.'
            if p.get('stat') and statistic != 'No reliable statistic found.':
                stats += 1
            reconsideration = p['move'].rstrip('.')
            if prefix=='flex':
                reconsideration = 'This position would change if '+reconsideration
            row.append(f"**{p['name']}** [{', '.join(p['refs'])}]\n\n" + '\n'.join('- '+reason for reason in p['reasons']) + '\n\n'
                       + f"Statistic. {statistic}  \nWhat could move a holder. {reconsideration}.")
        arguments.append('\n\n'.join(row))
        for j,p in enumerate(data['profiles']):
            raw = p['ratings'][i]
            if isinstance(raw,int):
                assert abs(raw) <= len(keys)
                vector = [0]*len(keys)
                strength = p.get('strengths',[75]*len(data['topics']))[i]
                if raw:
                    vector[abs(raw)-1] = strength if raw > 0 else -strength
            else:
                vector = raw
            assert len(vector)==len(keys) and all(type(v) is int and -100<=v<=100 for v in vector), (prefix,p['name'],tid,vector)
            vectors[j].append(vector)
        representative = max((j for j,p in enumerate(data['profiles']) if p['kind']=='archetype'),
                             key=lambda j: max(vectors[j][i]), default=None)
        t_out = dict(id=tid,name=t['name'],question=t['question'],
                     poles=[dict(key=k,label=l) for k,l in zip(keys,labels)],
                     hovertip=dict(issue=t['question'],poles=[dict(label=l,text=p['definition']) for l,p in zip(labels,t['poles'])]),
                     glyph=t.get('glyph',{2:'M3 12h18m-14-4-4 4 4 4m10-8 4 4-4 4',3:'M12 4 21 20H3Z',4:'M4 4h16v16H4zm8 0v16M4 12h16'}[len(keys)]),
                     glyphLabel=t.get('glyphLabel',f"{len(keys)} positions"),risk=t.get('risk',False),
                     widget={2:'slider',3:'triangle',4:'switchbox'}[len(keys)],
                     source=f"../research/{prefix}-research.md#{tid}",
                     archetype=(profile_ids[representative] if representative is not None and max(vectors[representative][i])>0 else None))
        if t.get('communities'):
            t_out['communities'] = t['communities']
        arguments[-1] = f'<a id="{tid}"></a>\n\n'+arguments[-1]
        record['topics'].append(t_out)
        topics.append(t_out)
    assert len(set(t['name'] for t in topics)) == len(topics), prefix
    assert len(set(c['id'] for c in categories.values())) == len(categories), prefix
    output_categories = []
    for category in categories.values():
        if len(category['topics']) > 8:
            items = category.pop('topics')
            category['subcategories'] = [dict(id=f"sub-{category['id'][4:]}-{j//8+1}",
                name=f"{category['name']} ({items[j]['name']} to {items[min(j+7,len(items)-1)]['name']})",
                topics=items[j:j+8]) for j in range(0,len(items),8)]
        output_categories.append(category)
    profiles, methods, archetypes, sample_notes = {}, {}, [], []
    activity = data.get('activity',False)
    for j,p in enumerate(data['profiles']):
        pid = profile_ids[j]
        assert p['kind'] in ('archetype','sample')
        assert all(p[field].strip() for field in ('name','about','voice','receptive','closed','emblem'))
        emblem = f'images/emblems/{pid}.svg'
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" role="img" aria-label="{escape(p["name"],quote=True)}">'
               f'<title>{escape(p["name"])}</title><path d="{escape(p["emblem"],quote=True)}" fill="none" stroke="#243b64" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')
        ET.fromstring(svg)
        write(ROOT/emblem,svg)
        ratings, openness = {}, {}
        openings = p.get('openings',[p['open']]*len(topics))
        assert len(openings) == len(topics)
        for t, v, op in zip(topics,vectors[j],openings):
            keys = [k['key'] for k in t['poles']]
            assert type(op) is int and 0 <= op <= 100
            if activity:
                ratings[t['id']] = shape(keys,v)
            else:
                scores = [round(Fraction(op*adv,100)) for adv in v]
                ratings[t['id']] = dict(advocacy=shape(keys,v), receptivity=shape(keys,scores))
                openness[t['id']] = op
        methods[pid] = openness
        profiles[pid] = dict(name=p['name'],kind=p['kind'],count=len(ratings),about=p['about'],skin=skin,
            stack=p['name'],stackKey=pid,date='2026',emblem=emblem,payload=dict(app='sexcapades',
            version=16,noFlash=True,profileName=p['name'],archetype=p['name'] if p['kind']=='archetype' else '',
            aboutMe=p['voice'],skin=skin,ratings=ratings))
        best = sorted(range(len(topics)),key=lambda i:max(vectors[j][i]),reverse=True)
        exemplars = []
        for i in [i for i in best if max(vectors[j][i]) > 0][:3]:
            t = data['topics'][i]
            pol = t['poles'][vectors[j][i].index(max(vectors[j][i]))]
            exemplars.append(f"[{t['name']} / {pol['name']}](#{topics[i]['id']})")
        reasoning = f" Leading commitments and their backing are {'; '.join(exemplars)}." if exemplars else ''
        target = archetypes if p['kind']=='archetype' else sample_notes
        target.append(f"### {p['name']}\n\n{p['about']}{reasoning} Receptive: {p['receptive']} Closed: {p['closed']} Emblem: `{emblem}`.")
    gaps = []
    for i,t in enumerate(topics):
        for k,p in enumerate(t['poles']):
            if not any(vectors[j][i][k] >= 56 for j,p in enumerate(data['profiles']) if p['kind']=='archetype'):
                gaps.append(f"{t['name']} / {p['label']}")
    if unused:
        flags.append('Unused input sources excluded: '+', '.join(sorted(unused)))
    s_lines = []
    for key,s in data['sources'].items():
        if key in unused:
            continue
        assert s['url'].startswith('https://') and s['access'].strip() and s['citation'].strip(), (key,s)
        s_lines.append(f"- [{key}] {s['citation']}. Access: {s['access']}. {s.get('note','')} [{s['url']}]({s['url']})")
    framing = f"{data['about']}\n\n**Perspective.** {data['stance']}\n\n**Meter.** {data['meter']} records the profile’s signed inclination toward the stated choices. A pole rating is a synthetic exemplar judgment or a self-report in use. It carries no population frequency or measured trait interpretation."
    md = '\n\n'.join([
        '# '+data['name']+' research', '## 1 Domain framing', framing,
        '## 2 Topic rationale', '\n\n'.join(f'### {k}\n\n'+'\n\n'.join(v) for k,v in rationale.items()),
        '## 3 Reasons and statistics backing each position', '\n\n'.join(arguments),
        '## 4 Archetype research', '\n\n'.join(archetypes),
        '### Fictional sample profiles', '\n\n'.join(sample_notes),
        '## 5 Gap analysis', data['gaps'],
        'Poles without a strongly affirming archetype in this synthetic roster: '+('; '.join(gaps) if gaps else 'none at the specified threshold')+'.',
        '## 6 Sources', '\n'.join(s_lines),
    ]) + '\n'
    size = len(md.encode())
    if not 13000 <= size <= 25000:
        flags.append(f'Research length {size} bytes is outside the 13–25 KB guidance.')
    if not 40 <= len(topics) <= 110:
        flags.append(f'Topic count {len(topics)} is outside the 40–110 target.')
    if not 6 <= len(archetypes) <= 12 or not sample_notes:
        flags.append('Profile counts are outside the archetype/sample guidance.')
    write(ROOT/'research'/f'{prefix}-research.md',md)
    dump(ROOT/'skins'/f'{skin}.json',dict(name=data['name'],skin=skin,domain=data['domain'],
        meter=data['meter'],about=data['about'],categories=output_categories,samples=profiles,
        scribe=template(prefix,activity),sceneSetter=template(prefix,activity,True)))
    proposal = [
        '# '+data['name']+' whole-cloth proposal',
        data['about'],
        'Perspective. '+data['stance'],
        f'Meter. {data["meter"]}.',
        f'Identifiers. Skin `{skin}`, topic prefix `{prefix}`, profile prefix `{prefix}-`.',
        'Rating form. '+('activity leaning' if activity else 'stance advocacy with derived receptivity')+'.',
        '## Categories',
        '\n'.join('- '+c['name'] for c in output_categories),
        '## Profiles',
        '\n'.join(f"- {p['name']} ({p['kind']})" for p in profiles.values()),
        '## Review material',
        f'[Skin JSON](../skins/{skin}.json) · [Research](../research/{prefix}-research.md) · [Provenance](../PROVENANCE.md) · [Validation](../VALIDATION.md)',
        'This candidate was produced under the all-domain research assignment. Formal academic review and the owner’s integration ruling are pending.',
    ]
    write(ROOT/'proposals'/f'{skin}-proposal.md','\n\n'.join(proposal)+'\n')
    if not activity:
        dump(ROOT/'validation'/f'{prefix}-openness.json',methods)
    return dict(prefix=prefix, topics=len(topics), poles=sum(len(t['poles']) for t in topics), profiles=len(profiles),
        archetypes=len(archetypes), samples=len(sample_notes), sources=len(s_lines), statistics=stats, bytes=size, flags=flags)

def main():
    global ROOT
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('input', type=Path, default=Path('domain-input'), nargs='?')
    parser.add_argument('--allow-partial', action='store_true')
    parser.add_argument('--output', type=Path, default=ROOT)
    args=parser.parse_args()
    ROOT = args.output
    paths = {p.stem:p for p in args.input.glob('*.json')}
    if not args.allow_partial and set(paths) != set(REGISTRY):
        parser.error(f'Missing registry files: {sorted(set(REGISTRY)-set(paths))}')
    summaries = []
    for prefix in REGISTRY:
        if prefix in paths:
            summary=compile_skin(prefix,read(paths[prefix]))
            summaries.append(summary)
            print(json.dumps(summary))
    dump(ROOT/'validation'/'build-summary.json',summaries)

if __name__ == '__main__':
    main()
