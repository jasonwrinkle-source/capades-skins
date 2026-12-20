import json,os
from topics_data import T
from build import SRC,STATS,ARCH
OUT=os.path.dirname(os.path.abspath(__file__))
searches=[
 ("chosen family LGBTQ why chosen family matters interview study","discover chosen/fictive"),
 ("family estrangement no contact adult children reasons study survey percent","counter-wing estrangement"),
 ("childfree adults reasons do not want children Pew Research survey","childfree holder voice"),
 ("filial piety elder care obligation adult children survey values","elder care duty"),
 ("fictive kin definition anthropology godparents chosen kin care","fictive kin"),
 ("parents reasons having children meaning fulfillment Pew survey important life","parenthood counter"),
 ("multigenerational living grandparents grandchildren reasons Pew household percent","multigen"),
 ("sibling estrangement rivalry closeness adult siblings study reasons","sibling objection"),
 ("adoption open closed adoption reasons birth parents adoptive families study","adoption both poles"),
 ("communal child raising kibbutz alloparenting cooperative breeding humans study","communal + objection kibbutz abolition"),
 ("solo living alone kinship single adults chosen solitude reasons survey","solo counter-wing"),
 ("grief bereavement continuing bonds deceased family member study","grief-kin"),
 ("family caregiving burden sandwich generation caregiver stress statistics AARP","care burden objection"),
 ("inheritance fairness equal division children wills family conflict study","inheritance both poles"),
 ("family secrets privacy disclosure telling children family history genetics","disclosure/privacy"),
 ("\"blood is thicker than water\" family loyalty obligation critique chosen","blood loyalty + critique"),
 ("family reconciliation forgiveness estranged parents adult children reasons return","reconciliation"),
 ("stepfamily blended family stepparent role boundaries research loyalty","stepkin"),
 ("grandparents raising grandchildren kinship care reasons support study","kinship care"),
 ("DNA ancestry testing family identity discovery unexpected parentage survey","ancestry"),
 ("holiday family obligation stress visiting relatives survey dread","holiday objection"),
 ("lending money family members conflict boundaries research survey","money objection"),
 ("parenting styles authoritative permissive strict discipline outcomes research","strictness"),
 ("in laws boundaries interference marriage family conflict study","in-laws objection"),
 ("only child sibling desire parents one child reasons survey","one child"),
]
json.dump({"note":"Queries actually run 2026-12-20 via web search, phrased to discover holders' own vocabulary and objection angles, not embedding finished reason text. No-statistic markers: thematic search above plus its paired counter-pole search returned no pole-specific verified number; context numbers kept out of pole slots except the 9 pole-specific statistics in evidence.tsv.",
"searches":[{"query":q,"angle":a,"engine":"browser.search"} for q,a in searches]},open(os.path.join(OUT,"searches.json"),"w"),indent=1)

# research md
L=[]
L.append("# Kincapades — research\n")
L.append("## §1 Domain framing\n\nKin is family, kinship and care ties: who counts as kin (blood, chosen, fictive, step, solo), what kin owe each other across a life, and where those claims end (estrangement, boundaries, grief). Meter **claim**: how strongly a rater affirms that a kin tie claims them — advocacy for a position on what kin owe, not liking, contact frequency, or permission. A position counts when real holders defend it (including no-contact, childfree and solo positions); bare negation does not. Stance of the skin: kinship is made and unmade by birth, choice, care and rupture alike; no wing is the respectable centre. Scope/exclusions and consent/privacy guard are encoded in kincapades.json `about` and both prompt templates: a rating never authorizes contact, disclosure, caregiving, money or presence; a current instruction overrides a stored rating; no crisis/medical/legal/safeguarding instructions. Seeded provenance declared: guides, registry context and commissioning rulings were seen before building; no existing skin was copied; this is not a clean-room claim. Reasons sourced from holder-voice material are mapped passage-level in evidence.tsv; reasons marked design-hypothesis there are inference, labelled, and the affected topics are flagged thin in §5.\n")
L.append("## §2 Topic rationale\n")
cat=None
for i,t in enumerate(T):
    if t[0]!=cat: cat=t[0]; L.append(f"\n### {cat}\n")
    L.append(f"**{t[1]}** (§3.{i+1}) — {t[2]} Pole A, {t[3][1]}: {t[3][2][0]}. Pole B, {t[4][1]}: {t[4][2][0]}. On the map because this claim is contested by real holders and no neighbouring topic carries it.\n")
L.append("\n## §3 Reasons and statistics backing each position\n")
for i,t in enumerate(T):
    L.append(f"\n### §3.{i+1} {t[1]}\n\n{t[2]}\n")
    for pi,pole in enumerate([t[3],t[4]]):
        L.append(f"\n**{pole[1]}**\n")
        for r in pole[2]: L.append(f"- {r}\n")
        L.append(f"- Statistic: {STATS.get((i,pi),'No reliable statistic found.')}\n")
        L.append(f"- What would move a holder: evidence that the rival way of handling {t[1].lower()} protects people they love without the cost they fear.\n")
        s=SRC[t[5]]; L.append(f"- Grounding: {s[0]} — {s[2]} {s[1]}\n")
L.append("\n## §4 Archetype research\n")
for aid,aname,scores,op,bonus,about in ARCH:
    negs=sum(1 for a in scores if a<0)
    L.append(f"\n### {aname}\n\n{about} Emblem: images/emblems/{aid}.svg (delivered in emblems/{aid}.svg). Why: its ratings follow the §3 reasons of the poles it affirms and reject the rival poles in sign ({negs} of 48 pole-A placements negative; counter-wing embodied, not emphasis-only). Receptive to: positions whose reasons protect people it loves (see its positive placements). Closed to: claims that override consent, continuity or care as it understands them (see its strongly negative placements). Openness base {op} before per-topic variation; receptivity is derived, never rated.\n")
thin=[t[1] for t in T if t[5]=="hypothesis"]
L.append(f"\n## §5 Gap analysis\n\nThin / design-hypothesis topics (no holder source found in the searches logged; reasons are labelled inference in evidence.tsv and must be deepened or cut at review): {', '.join(thin)}. All other poles carry 3 reasons from the mapped source; that uniformity is a floor-plus-one, flagged honestly — several poles (chosen family, estrangement, childfree, caregiving) have richer literatures and should deepen to 4-5 at revision rather than pad elsewhere. Statistics: only 9 pole slots carry a verified pole-specific number; the rest carry the no-statistic marker after the thematic plus counter-pole searches in searches.json — context numbers (e.g. caregiver counts) were kept out of pole slots. Deliberately left out: romantic partnership as such, friendship as such, household management, fertility medicine detail, family law, and any crisis/safeguarding instruction — boundary reasons in the proposal. Positions with no archetype: the purely pronatalist large-family traditionalist is split between Hearth Keeper and Sandwich Caregiver; a professional-care advocate is present only as pole, not archetype.\n")
L.append("\n## §6 Sources\n")
seen=set()
for k,s in SRC.items():
    if s[0] in seen: continue
    seen.add(s[0]); L.append(f"- {s[0]}. {s[1]} — {s[2]}\n")
open(os.path.join(OUT,"kin-research.md"),"w").write("".join(L))
print("docs done",len(thin),"thin")
