import json,os
from topics_data import T
from build import SRC,STATS,ARCH,POLE_SRC,grounding_for,move_line,GUARD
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
 ("patients keeping serious illness diagnosis private from family reasons control privacy study interviews","revision: affirmative privacy, patient speaker"),
 ("genetic risk disclosure relatives hereditary illness patient control telling family study","revision: hereditary warning setting, separate from privacy"),
 ("birth mothers closed adoption privacy no contact preference reasons study adoptees","revision: closed-adoption affected voices"),
 ("surrogates own voices experience intended parents kinship commodification concerns study interviews","revision: surrogacy both poles, affected voices"),
 ("pets as family members study owners grief family member not kin distinction","revision: animal-kin"),
 ("critique pets are family anthropomorphism animals not children kinship argument","revision: animal-is-pet counter-pole"),
 ("disabled adults defining own care independent living family care preferences voices study","revision: dependent adult defining care"),
 ("kinship carers grandparents respite support needs study carer break","revision: kinship carer respite without reconciliation"),
 ("Pew 2024 adults without children concerns old age care who will care childfree loss comparable","revision: childfree other-side coverage, bases"),
 ("adult siblings shared childhood witness longest relationship family obligation blood loyalty study","revision: blood-claims mechanism, not proverb"),
 ("advance directive patient wishes family disagreement end of life decision surrogate study preferences","revision: end-of-life person-decides"),
 ("sharing family photos children consent privacy sharenting study parents relatives","revision: family story consent"),
 ("donor conception parents not telling child reasons privacy fear study disclosure decision","revision: parents-decide holder reasons"),
 ("family privacy secrets keeping secret protect family member reasons study disclosure","revision: privacy held vs enforced secrecy"),
]
json.dump({"note":"Queries actually run 2026-12-20 via web search (original commission plus revision queries marked revision:), phrased to discover holders' own vocabulary and objection angles, not embedding finished reason text. No-statistic markers: thematic search plus its paired counter-pole search returned no pole-specific verified number in the correct direction and base; context/prevalence numbers are recorded in kin-research.md section 5 and evidence locator notes, kept out of pole slots. No pole statistic retained; the Pew 2024 childfree figure is context in kin-research.md section 5. Unsuccessful/counter searches are the counter-pole queries above; poles still labelled source-informed-inference or design-hypothesis in evidence.tsv are the named debt, not padded.",
"searches":[{"query":q,"angle":a,"engine":"browser.search"} for q,a in searches]},open(os.path.join(OUT,"searches.json"),"w"),indent=1)

# research md
L=[]
L.append("# Kincapades — research\n")
L.append("## §1 Domain framing\n\nKin is family, kinship and care ties: who counts as kin (blood, chosen, fictive, step, solo), what kin owe each other across a life, and where those claims end (estrangement, boundaries, privacy, obligations after a death). Meter **claim**: how strongly a rater affirms a position on what a kin tie may claim and where that claim ends - advocacy, not liking, contact frequency, or permission. Affirming privacy, a childfree life or no contact is affirming a limit on the claim, not refusing to rate; Parenthood as Expectation (defending a choice for others) is separated from Childfree Life for Oneself (wanting it for yourself), and One/Many Children rate family size for oneself. A position counts when real holders defend it (including no-contact, childfree, solo and privacy positions); bare negation does not. Overlap boundaries: Philiacapades rates the friend tie, Kin the kin claim made on it; Oikos rates household management and who provides care as logistics, Kin rates the obligation and whether it continues across homes; Discourse keeps public repair, Kin xki0034 rates whether kin status survives separation; Nomo rates conditions of forgiveness in general, Kin xki0035 forgiveness within kin; Thana rates the experience of continuing bonds, Kin xki0044 rates obligations after a death. "+GUARD+" Seeded provenance declared: guides, registry context and commissioning rulings were seen before building; no existing skin was copied; this is not a clean-room claim. Reasons are labelled per pole in evidence.tsv as holder-voice-source, source-informed-inference or design-hypothesis; inference is never presented as researched holder voice.\n")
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
        L.append(f"- What would move a holder: {move_line(i,t[1],pole[0],pole[1])}\n")
        g,src,url,note=grounding_for(t,pole); L.append(f"- Grounding ({g}): {src} - {note} {url}\n")
L.append("\n## §4 Archetype research\n")
for aid,aname,pairs,op,about in ARCH:
    negs=sum(1 for a,b in pairs for v in (a,b) if v<0); both=sum(1 for a,b in pairs if a>0 and b>0)
    L.append(f"\n### {aname}\n\n{about} Emblem: emblems/{aid}.svg (distinct glyph per archetype). Why: paired ratings are rated pole by pole, not derived from the first pole; {both} topics are both-positive where motives coexist, and {negs} of 96 placements are negative (counter-wing embodied, not emphasis-only). Receptive to: positions whose reasons protect people it loves (see its positive placements). Closed to: claims that override consent, continuity or care as it understands them (see its strongly negative placements). Openness base {op} before per-topic variation; receptivity is derived, never rated.\n")
thin=[t[1] for t in T if t[5]=="hypothesis"]
from collections import Counter
ground=Counter(grounding_for(t,pole)[0] for t in T for pole in (t[3],t[4]) for _ in pole[2])
inference_poles=[pole[0] for t in T for pole in (t[3],t[4]) if grounding_for(t,pole)[0]=="source-informed-inference"]
L.append(f"\n## §5 Gap analysis and named debt\n\nGrounding after revision, by reason: {dict(ground)} of 288. Design-hypothesis topics remaining (no holder source located; reasons are labelled inference and must be deepened or cut, not padded): {', '.join(thin)}. Source-informed-inference poles ({len(inference_poles)} poles, pole-specific passage not located): {', '.join(inference_poles)}. These are debt, named per pole in evidence.tsv; the uniform three reasons per pole is a floor-plus-one and richer poles should deepen to 4-5 only with direct holder evidence. Statistics: no pole slot retains a statistic. Context only, recorded here: childfree-positive Pew 2024 -- 57% of U.S. adults ages 18-49 without children who said they were not too or not at all likely to have children (n=770 in that group; survey 29 Apr-19 May 2024) cited just not wanting children as a major reason (weighted percentage, no exact respondent count implied); lack of desire does not measure childlessness positively valued, so it stays out of the xki0010 pole slot, and the older Pew group is a different base, never pooled. Also removed from pole slots as context/prevalence in the wrong direction or base, recorded here only: solo-living reasons (AIFS 2008, nonexclusive 83/82/82, sum 247 - cannot establish absence of kin claims); children-important 26% (Pew 2023, remainder do not affirm optional); multigenerational prevalence 18%/59.7m (CPS prevalence, not preference); currently-estranged 38% (YouGov, can be imposed, not endorsement of a right); gathering-feels-obligatory 75% (LifeStance, need not be kin or an opt-out); equal-inheritance intent 71% (instrument/base not established) and unequal bequests over a third of parents with wills (NBER, different base, unequal is not necessarily equity-motivated); lending conflict 46.6% (subgroup with a family/friend transaction, conflict is not a never-lend preference). Prevalence cues were also removed from reason text. Deliberately left out: romantic partnership as such, friendship as such, household management, fertility medicine detail, family law, and any crisis/safeguarding instruction. Missing-person coverage is embodied inside the eight archetypes rather than added as a ninth: Solo Kin keeps an illness private while arranging care, Sandwich Caregiver is a kinship carer wanting respite without reconciliation, Chosen-Family Builder is a dependent adult defining care on their own terms.\n")
L.append("\n## §6 Sources\n")
seen=set()
for k,(g,src,url,note) in POLE_SRC.items():
    if src in seen: continue
    seen.add(src); L.append(f"- {src}. {url} - {note} [{g}]\n")
for k,s in SRC.items():
    if s[0] in seen: continue
    seen.add(s[0]); L.append(f"- {s[0]}. {s[1]} — {s[2]}\n")
open(os.path.join(OUT,"kin-research.md"),"w").write("".join(L))
print("docs done",len(thin),"thin")
