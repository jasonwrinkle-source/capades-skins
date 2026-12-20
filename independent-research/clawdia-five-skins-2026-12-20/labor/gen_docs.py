import json,csv,collections,os
B=os.path.dirname(os.path.abspath(__file__))
skin=json.load(open(f"{B}/laborcapades.json"))
ev=list(csv.DictReader(open(f"{B}/evidence.tsv"),delimiter="\t"))
topics=[t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
evby=collections.defaultdict(list)
for r in ev: evby[(r["topic_id"],r["pole_key"])].append(r)
thin=[(t["name"],p["label"]) for t in topics for p in t["poles"] if evby[(t["id"],p["key"])][0]["evidence_type"]=="design-hypothesis"]
# research
out=[]
out.append("# Laborcapades — research\n")
out.append("## §1 Domain framing\n\nLaborcapades covers work and livelihood as material relations: wages, time, bodily risk, power over schedules and dismissal, unpaid care, informal and gig work, disability, retirement and refusal. The meter is **stake**: how much of a person's livelihood, time and body they would put behind an arrangement — not generic preference. A position counts when a real holder defends it (union member, employer, carer, idler, gig worker, disabled worker); bare negation does not get a pole. The skin's stance: work is not assumed virtuous, necessary in its current form, or the center of a life; the counter-wing (anti-work, idleness, contentment, refusal) is mapped with its own reasons. Scope/exclusions encoded in the artifact `about` and templates: not career/vocation advice (Voca), not household life as such (Oikos), not party labor politics (Polis); a rating is a stake, never consent to an employer's terms.\n\n**Seeded provenance:** the author was shown the whole-cloth guide, research guide, review spec, registry/skin names and owner rulings before building. This is declared seeded work, not clean-room. No existing skin file was opened or copied.\n")
out.append("## §2 Topic rationale\n")
for c in skin["categories"]:
 out.append(f"### {c['name']}\n")
 for s in c["subcategories"]:
  for t in s["topics"]:
   poles="; ".join(f"{p['label']}: {h['text']}" for p,h in zip(t["poles"],t["hovertip"]["poles"]))
   out.append(f"**{t['name']}** ({t['source']}). {t['question']} This topic earns its place because no other topic asks exactly this allocation of time, money, risk or power. Poles — {poles}\n")
out.append("## §3 Reasons and statistics backing each position\n\nReasons are holder-voice claims tied to sources in evidence.tsv (author/title/URL/passage locator per reason), except poles explicitly marked DESIGN HYPOTHESIS, which are editorial inference, not researched, and flagged thin in §5. Statistics are pole-specific or disclosed proxies with population and caveat; otherwise the honest no-statistic line, backed by the logged searches in searches.json.\n")
for i,t in enumerate(topics,1):
 out.append(f"### §3.{i} {t['name']}\n\n{t['question']}\n")
 for p in t["poles"]:
  r=t["research"][p["key"]]; rows=evby[(t["id"],p["key"])]
  src=rows[0]
  tag=" **DESIGN HYPOTHESIS — not researched holder voice; thin pole.**" if src["evidence_type"]=="design-hypothesis" else ""
  out.append(f"**{p['label']}**{tag}\n")
  for item in r["reasonList"]: out.append(f"- {item['text']}")
  if src["url"]: out.append(f"- Source: {src['author']}, *{src['title']}*, {src['url']} — locator: {src['passage_locator']}")
  else: out.append("- Source: none — design hypothesis (see §5).")
  out.append(f"- Statistic: {r['statistic']}")
  out.append(f"- What would move a holder: {r['move']}\n")
out.append("## §4 Archetype research\n")
arch_notes={
"lab-union-steward":("Collective bargaining, security and voice (§3.25, §3.20); receptive to carers and disabled workers on protection; closed to individual-negotiation and at-will claims that dissolve collective power."),
"lab-diligent-provider":("Diligence as calling and provision (§3.1, §3.5); receptive to apprenticeship and mastery; closed to idleness and refusal read as shirking."),
"lab-antiwork-idler":("Russell's idleness and anti-work refusal of exploitation (§3.1, §3.8); receptive to shorter weeks, unconditional floors and abolishing pointless work; closed to hustle, surveillance and virtue-of-work moralizing."),
"lab-unpaid-carer":("Care is work and must be counted (§3.33); receptive to paid leave, public care and equal sharing; closed to care-is-love pricing refusal when it leaves carers unsupported, and to same-expectations rules."),
"lab-gig-freelancer":("Schedule control and being one's own boss (§3.36, §3.10); receptive to portability and autonomy; closed to employee-status protection when it removes flexibility, and to unions as dues without benefit."),
"lab-cooperative-owner":("Worker ownership and democratic workplace (§3.27, §3.28); receptive to unions on security, skeptical of managerial prerogative and investor ownership; closed to pure market-wage claims."),
"lab-managerial-meritocrat":("Merit, flexibility and managerial decision (§3.18, §3.28); receptive to automation/AI adoption and performance pay; closed to collective bargaining, strikes and security rules read as rigidity."),
"lab-disabled-worker":("Access by design and income without work-test traps (§3.38); receptive to remote work, care accommodations and protected voice; closed to same-standard claims that ignore unequal starting lines."),
}
for pid,s in skin["samples"].items():
 if s["kind"]!="archetype": continue
 out.append(f"### {s['name']}\n\n{s['about']} {arch_notes[pid]} Emblem: `{s['emblem']}`.\n")
out.append("Samples (concrete profiles, not archetypes): "+", ".join(s["name"] for s in skin["samples"].values() if s["kind"]=="sample")+".\n")
out.append("## §5 Gap analysis\n")
out.append(f"Thin poles (design hypothesis, no holder-voice source found in this pass — deepen before acceptance): {len(thin)} of {sum(len(t['poles']) for t in topics)} poles: "+", ".join(f"{a} / {b}" for a,b in thin)+".\n")
out.append("Positions with no archetype: the contented early retiree and the informal vendor are samples only; a public-sector/state-as-employer archetype and a migrant-worker archetype are absent and would strengthen the state and migration wings. Deliberately left out: career choice/calling fit (Voca), household division as domestic life rather than labor (Oikos boundary — only its labor allocation is mapped), party-political labor programs (Polis), striving as a life-purpose question (Teleo), obligation as moral duty in general (Nomo), and sexual labor (vanilla commission; also Sex skin territory). No-statistic markers: searches.json logs discovery and objection-angle queries plus statistic searches; most poles have no pole-specific opinion statistic, and context numbers were kept out of pole slots except disclosed proxies labelled as such.\n")
out.append("## §6 Sources\n")
seen={}
for r in ev:
 if r["url"]: seen[r["url"]]=(r["author"],r["title"],r["passage_locator"])
for url,(a,t,loc) in sorted(seen.items(),key=lambda x:x[1][1]):
 out.append(f"- {a}. *{t}*. {url} — locator: {loc}")
out.append("\nDesign-hypothesis poles cite no source and are listed in §5; they must not be presented as researched.\n")
open(f"{B}/labor-research.md","w").write("\n".join(out))

searches=[
 ("anti-work movement why people oppose work idleness Bertrand Russell In Praise of Idleness","counter-wing discovery; found Russell primary text and anti-work framing"),
 ("unpaid care work value statistics ILO women unpaid domestic work hours","care wing + statistic search; ILO 2018 distribution figures"),
 ("gig workers dislike flexibility insecurity survey Pew gig economy","objection angle on gig flexibility; Pew holder reasons and dependence"),
 ("disability employment gap statistics workers accommodations survey","disability wing + statistic search; BLS/JAN figures"),
 ("union members why join unions wages voice survey AFL-CIO","holder voice for collective pole"),
 ("workers oppose unions dues seniority reasons right to work arguments","counter-position vocabulary; Heritage right-to-work holder case"),
 ("four day week trial results productivity wellbeing workers preference","shorter-week evidence and its limits"),
 ("remote work workers preference survey hybrid office dislike commute","place/commute preferences both directions"),
 ("universal basic income arguments for against work incentive pilots","both-sides discovery; pilot statistics with caveats"),
 ("bullshit jobs Graeber workers meaningless job survey","pointless-work pole and survey rebuttal"),
 ("work ethic Protestant Weber calling diligence arguments hard work virtue","pro-work counter-wing holder voice"),
 ("minimum wage arguments for against employment effects evidence review","wage floor both sides; CBO statistic"),
 ("worker cooperatives benefits drawbacks Mondragon employee ownership","ownership poles incl. cooperative critique"),
 ("retirement age raise arguments workers want retire early survey","retirement both directions; opinion statistic"),
 ("automation AI jobs displacement workers fear survey augmentation","automation/AI poles; OECD worry statistic"),
 ("informal economy workers share ILO lack social protection statistics","informal wing; ILO share statistic"),
 ("domestic workers rights low pay no protections ILO convention 189","domestic-work pole; protection statistic"),
 ("workplace surveillance employee monitoring oppose survey trust","surveillance objection angle; Pew opposition statistic"),
 ("pay transparency workers support salary disclosure survey arguments against","both sides incl. demotivation evidence"),
 ("paid sick leave parental leave workers support arguments employers cost","leave right vs employer-cost counter-case"),
 ("prison labor arguments rehabilitation exploitation wages ACLU","compelled-labor pole; coercion/pay statistic"),
 ("teen jobs benefits harms working adolescents research hours school","youth work both directions"),
 ("do what you love passion work exploitation unpaid creative labor critique","passion-labor counter-voice"),
 ("strikes workers arguments effectiveness harm public opinion survey","strike leverage vs harm; Ipsos statistics"),
 ("pole-specific opinion poll statistic for each labor position","statistic search 1: most poles have no direct holder-opinion poll; markers used"),
 ("survey percentage workers support oppose specific workplace policy","statistic search 2: confirmed scarcity; context numbers kept out of pole slots"),
]
json.dump({"note":"Discovery searches, incl. objection/dislike and counter-position vocabulary. No finished reason text appears in queries. How found: each entry states what the search surfaced and which wing/pole it fed; sources actually used are in evidence.tsv/labor-research.md §6.",
 "searches":[{"query":q,"angle_and_how_found":a} for q,a in searches]},open(f"{B}/searches.json","w"),indent=1)

# counts for proposal
neg=sum(1 for s in skin["samples"].values() if s["kind"]=="archetype" for r in s["payload"]["ratings"].values() for k,v in r["advocacy"].items() if k!="intensity" and v<0)
tot=sum(1 for s in skin["samples"].values() if s["kind"]=="archetype" for r in s["payload"]["ratings"].values() for k in r["advocacy"] if k!="intensity")
prop=f"""# Laborcapades — whole-cloth skin proposal

**One-liner:** a map of the stake people have in how work is organized — time, wages, risk, care, power and refusal — including the wing that wants less work, or none.

**Name/prefix:** Laborcapades, topic prefix `xla` (xla0001–xla0048). Collision check: no skin in the commission's registry list uses Labor/xla; **flag** — the guide registry (§8) lists **Voca: work and vocation**, so Labor's justification is boundary, below. If Voca already covers material labor relations, this proposal should merge into it rather than ship beside it; that check needs the independent reviewer, who may look at existing skins.

**Meter:** `stake` — how much of a person's livelihood, time and body they put behind an arrangement. Not preference/importance.

**Seeded provenance (declared, not clean-room):** author was shown the whole-cloth guide (incl. §7.2), research guide, academic-review spec, registry/skin names and Jason's 2026-12-20 rulings. No existing skin/research file was opened or copied. Seeded work is admissible when declared and independently reviewed.

**Counts:** 48 topics, 110 poles (34 two-pole, 14 three-pole, 0 monopoles), 330 reasons (3 per pole), 8 archetypes + 4 samples, every profile rated on every topic. Archetype placements: {neg} of {tot} pole placements negative ({neg/tot:.0%}) — counter-wing is sign-deep, carried by the Anti-Work Idler, Managerial Meritocrat and Diligent Provider against each other, not by one profile alone.

**Categories:** What Work Is For; Time, Place and Body; Pay and Security; Power at Work; Care, Household and Informal Work; Futures and Boundaries (8 topics each).

**Archetypes:** Union Steward; Diligent Provider; Anti-Work Idler; Unpaid Carer; Gig Freelancer; Cooperative Owner-Worker; Managerial Meritocrat; Disabled Worker. Samples: Early Retiree; Paid Domestic Worker; Trades Apprentice; Informal Street Vendor.

**Missing wings included:** anti-work/idleness/contentment (Virtue of Work, Ambition and Enough, Refusal at Work), unpaid care/domestic labor (Unpaid Care Counts, Who Does the Housework, Paid Domestic Work), informal/gig (Gig and Platform Work, Informal Work), disability (Disability and Work, three poles incl. income without a work test), retirement/refusal (Retirement Timing, Early Exit), compelled labor, youth work, passion labor.

**Overlap boundary (flagged collisions):**
- **Voca (work/vocation) — highest collision risk.** Labor excludes career choice, calling-fit and meaning-of-my-career; it maps material relations (pay, time, power, care, refusal) that hold whatever one's calling. Meaning in the Job / Passion Labor sit nearest the border and are framed as pay/power questions, not vocation-finding.
- **Oikos (household):** only the labor allocation of housework/care is mapped, not household life, kinship or home as such.
- **Polis (labor politics):** unions/strikes/wage floors are mapped as workplace stakes, not party programs or state design.
- **Teleo (striving):** Ambition and Enough is about work's claim on a life, not purpose/striving in general.
- **Nomo (obligation):** duty appears only as work-ethic/restitution claims, not obligation as such.
- Responsacapades and Ludo/Teleo/Philo/Nomo/Chrono/Techno proposals: no topic copied; nearest is Teleo (above).

**Promise encoded in artifact:** scope, exclusions and the no-consent rule (a rating is a stake, never consent to an employer's terms/schedule/surveillance) are in `about` and both scribe/sceneSetter templates, not only here. Design-hypothesis reasons are labelled in research/evidence, never presented as researched.

**Thin poles:** {len(thin)} poles rest on design hypothesis only (listed in labor-research.md §5) — chiefly employer-flexibility, pace, night-work and gift-labor counter-poles. Deepen with holder sources or accept as flagged hypotheses at review; do not pad.

**Files:** laborcapades.json; labor-proposal.md; labor-research.md; searches.json; evidence.tsv; validate.py; images/emblems/*.svg (12). Not pushed; coordinator funnels filing serially (D011).
"""
open(f"{B}/labor-proposal.md","w").write(prop)
print("thin",len(thin),"neg",neg,tot)
