import json, csv, collections, os
B = os.path.dirname(os.path.abspath(__file__))
skin = json.load(open(f"{B}/laborcapades.json"))
ev = list(csv.DictReader(open(f"{B}/evidence.tsv"), delimiter="\t"))
topics = [t for c in skin["categories"] for s in c["subcategories"] for t in s["topics"]]
evby = collections.defaultdict(list)
for r in ev: evby[(r["topic_id"], r["pole_key"])].append(r)
thin = [(t["id"], t["name"], p["label"]) for t in topics for p in t["poles"]
        if evby[(t["id"], p["key"])][0]["evidence_type"] == "design-hypothesis"]
npoles = sum(len(t["poles"]) for t in topics)
neg = sum(1 for s in skin["samples"].values() if s["kind"] == "archetype"
          for r in s["payload"]["ratings"].values() for k, v in r["advocacy"].items() if k != "intensity" and v < 0)
tot = sum(1 for s in skin["samples"].values() if s["kind"] == "archetype"
          for r in s["payload"]["ratings"].values() for k in r["advocacy"] if k != "intensity")

QUARANTINE = [
 ("xla0002 unconditional-floor (Stockton SEED)", "Proxy/context only; ratio of changes is not a transition rate or universal-income support. Withheld from slot."),
 ("xla0002 earn-your-keep (AEI pilots)", "Selective subset, different outcome from Stockton; context only. Withheld."),
 ("xla0004 abolish-pointless (YouGov 37%)", "British workers, not Britons; perceived contribution ≠ abolition. Topic reframed to make-work; figure withheld."),
 ("xla0004 order-and-employment (EWCS 7.8→4.8)", "Frequency of useful work ≠ endorsement of retaining jobs. Withheld."),
 ("xla0009 shorter-week (four-day trial retention)", "Six-month retention for that cohort unverified. Withheld pending matching follow-up."),
 ("xla0010 worker-controlled (Pew 49%)", "Reason for gig work, not share choosing schedule rights. Topic reframed to schedule change; withheld."),
 ("xla0012 hybrid-pattern (Gallup 60/34/6)", "Distribution belongs together, not on hybrid alone. Topic consolidated into Voca; figure removed with it."),
 ("xla0016 early-exit (65/27 retirement age)", "Opposition to raising age ≠ early retirement. Topic consolidated into Voca; figure removed with it."),
 ("xla0017 living-wage-floor (CBO 17m/1.4m)", "Scenario projection; direct exposure ≠ guaranteed raise. Withheld from slot."),
 ("xla0022 paid-leave-right (AP-NORC 67%)", "Parental-leave wording cannot cover sick/family leave mandate. Withheld."),
 ("xla0025 collective-bargaining (48% union vote)", "Conditional ballot preference; remainder is not individual negotiation. Topic reframed to organizing/retaliation; withheld."),
 ("xla0026 strike-as-leverage (Ipsos 54%)", "General effectiveness ≠ moral approval. Context only; withheld."),
 ("xla0026 strike-as-harm (Ipsos 40/38)", "Opposition does not establish a harm rationale. Withheld."),
 ("xla0029 trust-no-monitoring (Pew 61/51)", "Distinct questions; no same-respondent inference. Withheld."),
 ("xla0029 monitoring-for-safety (Pew 54/21/24)", "Distinct year/scenario from AI monitoring. Withheld."),
 ("xla0033 care-is-work (ILO 76.2%, 265/83 min)", "Aggregate needs population weights; distribution is not a vote. Withheld even as context."),
 ("xla0035 full-labor-rights (ILO ~90% no protection)", "Coverage gap ≠ support for labor rights. Withheld."),
 ("xla0036 independent-platform (Pew 78% positive)", "Positive experience ≠ preference for independent legal status. Withheld."),
 ("xla0036 employee-protection (Pew 58% essential)", "Different denominator/outcome; does not measure support for employee status. Withheld."),
 ("xla0037 formalize-and-protect (ILO 61.2%)", "Prevalence ≠ preference for formalization. Withheld."),
 ("xla0038 access-by-design (BLS 38.2/76.7)", "Contradicted as cited: table gives 40.71%/77.94%. Rejected; withheld."),
 ("xla0042 worker-consent-limits (OECD 16/40 vs 16/39)", "Edition/sector/table unspecified; worry ≠ consent policy. Withheld."),
 ("xla0046 abolish-compelled (ACLU 76%, 13–52¢)", "Threat vs experienced punishment; pay span ≠ coercion measure; neither is a vote for abolition. Withheld."),
]

out = []
out.append("# Laborcapades — research (revised 2026-12-20 after independent review)\n")
out.append("## §1 Domain framing\n\nLaborcapades, narrowed per Chatterine-Research's review, maps **material labor relations only**: enforceable terms, who controls time and pace, unpaid care, the power to refuse, and the consequences of each arrangement. It is **not** a job-preference or vocation map. Calling, meaning, ambition, identity, workplace-location preference, retirement timing and pay-transparency preference were consolidated into Voca (see REVISION-NOTES.md) and are not scored here. The meter is **stake**: how much of a person's livelihood, time and body they would put behind an arrangement. A rating is a stake, never consent to an employer's terms; receptivity is openness to hearing a position, not agreement; a current stated instruction overrides any recorded rating. Scope, exclusions and these definitions are encoded in the artifact `about` and both templates.\n\n**Seeded provenance:** declared, not clean-room — the author was shown the guides, registry names and owner rulings before building; the revision additionally worked from the independent review's named Voca overlaps. No existing skin file was copied.\n\n**Evidence labelling:** every reason carries its evidence type in the artifact itself (`reasonList[].source`: `holder-voice-source` or `design-hypothesis`), agreeing with evidence.tsv. Design hypotheses are editorial inference, not researched holder voice, and must be labelled as hypotheses wherever reasons are listed. **All statistic slots are quarantined** to the no-statistic line in this revision (see §7); no figure is presented as pole support.\n")
out.append("## §2 Topic rationale\n")
for c in skin["categories"]:
    out.append(f"### {c['name']}\n")
    for s in c["subcategories"]:
        for t in s["topics"]:
            poles = "; ".join(f"{p['label']}: {h['text']}" for p, h in zip(t["poles"], t["hovertip"]["poles"]))
            out.append(f"**{t['name']}** ({t['id']}, {t['source']}). {t['question']} Material decision mapped — poles: {poles}\n")
out.append("## §3 Reasons backing each position\n\nHolder-voice reasons are tied to sources in evidence.tsv (author/title/URL/passage locator per reason). Poles marked DESIGN HYPOTHESIS have no holder-voice source in this pass; the debt is named in §5, not padded. Statistics: none in pole slots (quarantine, §7).\n")
for i, t in enumerate(topics, 1):
    out.append(f"### §3.{i} {t['name']} ({t['id']})\n\n{t['question']}\n")
    for p in t["poles"]:
        r = t["research"][p["key"]]; rows = evby[(t["id"], p["key"])]; src = rows[0]
        tag = " **DESIGN HYPOTHESIS — not researched holder voice; thin pole.**" if src["evidence_type"] == "design-hypothesis" else ""
        out.append(f"**{p['label']}**{tag}")
        for item in r["reasonList"]: out.append(f"- {item['text']} [{item['source']}]")
        if src["url"]: out.append(f"- Source: {src['author']}, *{src['title']}*, {src['url']} — locator: {src['passage_locator']}")
        else: out.append("- Source: none — design hypothesis (see §5).")
        out.append(f"- Statistic: {r['statistic']}")
        out.append(f"- What would move a holder: {r['move']}\n")
out.append("## §4 Archetype research\n")
arch_notes = {
 "lab-union-steward": "Protected organizing, security and voice; receptive to carers and disabled workers on protection; closed to individual-deal and at-will claims that dissolve collective power.",
 "lab-diligent-provider": "Diligence as duty and provision; receptive to apprenticeship and mastery; closed to idleness and refusal read as shirking.",
 "lab-antiwork-idler": "Russell's idleness and anti-work refusal of exploitation; receptive to shorter weeks, unconditional floors and ending make-work; closed to availability demands, surveillance and duty-to-work moralizing.",
 "lab-unpaid-carer": "Care is work and must be counted; receptive to paid leave, public care and equal sharing; closed to care-is-love pricing refusal when it leaves carers unsupported, and to same-expectations rules.",
 "lab-gig-freelancer": "Schedule control and being one's own boss; receptive to portability and autonomy; closed to employee-status protection when it removes flexibility.",
 "lab-cooperative-owner": "Worker ownership and democratic workplace; receptive to organizing on security, skeptical of managerial prerogative and investor ownership.",
 "lab-managerial-meritocrat": "Merit, flexibility and managerial decision; receptive to automation/AI adoption and performance pay; closed to strikes and security rules read as rigidity.",
 "lab-disabled-worker": "Access by design and income without work-test traps; receptive to care accommodations and protected voice; closed to same-standard claims that ignore unequal starting lines.",
}
for pid, s in skin["samples"].items():
    if s["kind"] != "archetype": continue
    out.append(f"### {s['name']}\n\n{s['about']} {arch_notes[pid]} Emblem: `{s['emblem']}`.\n")
out.append("Samples (concrete profiles, not archetypes): " + ", ".join(
    f"{s['name']} — {s['about']}" for s in skin["samples"].values() if s["kind"] == "sample") + "\n")
out.append("## §5 Gap analysis — holder-voice debt, named not padded\n")
out.append(f"Design-hypothesis poles: {len(thin)} of {npoles} poles ({len(thin)*3} of {npoles*3} reasons): " +
           "; ".join(f"{a} {b} / {c}" for a, b, c in thin) + ".\n")
out.append("Each such pole needs direct holder statements (actual agreements, worker/employer testimony) before acceptance, or must be accepted explicitly as a flagged hypothesis. The revision re-sourced four previously inverted/thin poles (work-as-restitution to an incarcerated author's own case; availability, noncompete-protection and human-appeal poles to named holder-side sources) and sourced the new material topics where a holder source was found; the rest of the debt stands. Positions with no archetype: a public-sector/state-as-employer archetype and a migrant-worker archetype remain absent. The street-vendor sample is one vendor, not a stand-in for all informal workers. Nine poles have no negative advocacy in any of the twelve profiles (validator lists them); opposition there is carried by reasons, not by a profile. Deliberately left out: Voca's calling/meaning/ambition/identity/location/retirement-timing/pay-transparency choices; household life as such (Oikos — only funding replacement care and lost earnings is mapped); party labor programs (Polis); sexual labor (Sex skin territory).\n")
out.append("## §6 Sources\n")
seen = {}
for r in ev:
    if r["url"]: seen[r["url"]] = (r["author"], r["title"], r["passage_locator"])
for url, (a, t, loc) in sorted(seen.items(), key=lambda x: x[1][1]):
    out.append(f"- {a}. *{t}*. {url} — locator: {loc}")
out.append("\nDesign-hypothesis poles cite no source and are listed in §5; they must not be presented as researched.\n")
out.append("## §7 Statistic quarantine\n\nEvery figure flagged in the independent review §3 is withheld from the artifact's statistic slots (all slots read the no-statistic line). Dispositions, keyed to the submitted (pre-revision) topic IDs:\n")
for k, v in QUARANTINE:
    out.append(f"- **{k}** — {v}")
out.append("\nA figure may return only as a disclosed proxy with population, denominator and caveat, or as a verified pole-specific statistic; context numbers stay out of pole slots.\n")
open(f"{B}/labor-research.md", "w").write("\n".join(out))

searches = [
 ("anti-work movement why people oppose work idleness Bertrand Russell In Praise of Idleness", "counter-wing discovery; Russell primary text and anti-work framing"),
 ("unpaid care work value statistics ILO women unpaid domestic work hours", "care wing + statistic search; ILO distribution figures (now quarantined, §7)"),
 ("gig workers dislike flexibility insecurity survey Pew gig economy", "objection angle on gig flexibility; Pew holder reasons"),
 ("disability employment gap statistics workers accommodations survey", "disability wing + statistic search (BLS figure rejected as cited, §7)"),
 ("union members why join unions wages voice survey AFL-CIO", "holder voice for organizing pole"),
 ("workers oppose unions dues seniority reasons right to work arguments", "counter-position vocabulary; Heritage right-to-work holder case"),
 ("four day week trial results productivity wellbeing workers preference", "shorter-week evidence and limits (retention figure quarantined)"),
 ("universal basic income arguments for against work incentive pilots", "both-sides discovery; pilot figures quarantined as proxy/context"),
 ("bullshit jobs Graeber workers meaningless job survey", "make-work pole and survey rebuttal (figures quarantined)"),
 ("work ethic Protestant Weber calling diligence arguments hard work virtue", "duty-to-work holder voice"),
 ("minimum wage arguments for against employment effects evidence review", "wage floor both sides (CBO projection quarantined)"),
 ("worker cooperatives benefits drawbacks Mondragon employee ownership", "ownership poles incl. cooperative critique"),
 ("automation AI jobs displacement workers fear survey augmentation", "automation/AI poles (OECD worry figure quarantined)"),
 ("informal economy workers share ILO lack social protection statistics", "informal wing (prevalence figure quarantined)"),
 ("domestic workers rights low pay no protections ILO convention 189", "domestic-work pole (coverage figure quarantined)"),
 ("workplace surveillance employee monitoring oppose survey trust", "surveillance objection angle (Pew figures quarantined)"),
 ("paid sick leave parental leave workers support arguments employers cost", "leave right vs employer-cost counter-case"),
 ("prison labor arguments rehabilitation exploitation wages ACLU", "compelled-labor pole (coercion/pay figures quarantined)"),
 ("teen jobs benefits harms working adolescents research hours school", "youth work both directions"),
 ("do what you love passion work exploitation unpaid creative labor critique", "passion-discount counter-voice"),
 ("strikes workers arguments effectiveness harm public opinion survey", "strike leverage vs harm (Ipsos figures quarantined)"),
 ("pole-specific opinion poll statistic for each labor position", "statistic search: most poles have no direct holder-opinion poll"),
 ("survey percentage workers support oppose specific workplace policy", "statistic search 2: confirmed scarcity"),
 ("workers strike over unpaid wages wage theft withholding labor", "REVISION: unpaid-wages topic; NY DOL wage-theft enforcement holder/institutional source"),
 ("dependent subcontractors cannot set prices franchise worker misclassification", "REVISION: dependent-subcontractor topic; Jan-Pro amicus (no own clients/prices)"),
 ("care recipients bargaining paid carers home care worker rights recipient autonomy", "REVISION: care-recipient topic; Australian care-recipients' charter (consumer-directed care)"),
 ("prisoners support work restitution prison labor rehabilitation views incarcerated workers", "REVISION: re-sourced work-as-restitution to an incarcerated author's own case"),
 ("employers oppose right to disconnect law after hours contact arguments", "REVISION: availability pole holder-side opposition arguments"),
 ("business groups defend noncompete agreements trade secrets arguments employers", "REVISION: exit-restriction protection pole, US Chamber coalition comments"),
 ("gig workers demand human appeal deactivation algorithmic management rights", "REVISION: algorithmic-discipline human-appeal pole, Cornell ILR"),
]
json.dump({"note": "Discovery searches incl. objection/counter-position vocabulary; REVISION entries are the 2026-12-20 revision searches. No finished reason text appears in queries. Two-angle-per-pole logging for every no-statistic marker remains debt (review §2): searches are clustered by wing, not mapped per pole.",
 "searches": [{"query": q, "angle_and_how_found": a} for q, a in searches]},
 open(f"{B}/searches.json", "w"), indent=1)

cats = "; ".join(f"{c['name']} ({sum(len(s['topics']) for s in c['subcategories'])} topics)" for c in skin["categories"])
prop = f"""# Laborcapades — whole-cloth skin proposal (revised 2026-12-20)

**One-liner:** a narrower map of material labor relations — enforceable terms, control of time and pace, unpaid care, the power to refuse, and consequences — including the wing that wants less work, or none. Not job preference.

**Name/prefix:** Laborcapades, topic prefix `xla` (xla0001–xla{len(topics):04d}, renumbered in revision; pre-revision IDs are mapped in REVISION-NOTES.md). Boundary with Voca (work/vocation) is the justification: Voca elicits calling, meaning, ambition, identity, location, retirement timing, pay transparency and bargaining preference; Labor maps what Voca lacks — wage floors and payment, refusal and retaliation, strikes and withholding labor over unpaid wages, grievance, domestic-worker and care-recipient terms, dependent subcontracting, tips, algorithmic discipline, compelled labor and exit restrictions. A worker can favor fixed hours personally and still oppose unilateral rescheduling; that distinction is the map.

**Meter:** `stake` — how much of a person's livelihood, time and body they put behind an arrangement. Not preference/importance. Receptivity is openness to hearing a position, not agreement or consent; a current stated instruction overrides any recorded rating.

**Seeded provenance (declared, not clean-room):** author was shown the whole-cloth guide, research guide, academic-review spec, registry/skin names and Jason's 2026-12-20 rulings; the revision worked from Chatterine-Research's independent review, including its named Voca overlaps. No existing skin/research file was copied. Seeded work is admissible when declared and independently reviewed.

**Counts:** {len(topics)} topics, {npoles} poles ({sum(1 for t in topics if len(t['poles'])==2)} two-pole, {sum(1 for t in topics if len(t['poles'])==3)} three-pole, 0 monopoles), {npoles*3} reasons (3 per pole), 8 archetypes + 4 samples, every profile rated on every topic. Archetype placements: {neg} of {tot} pole placements negative ({neg/tot:.0%}). One openness per profile-topic ({len(topics)*12} signed inputs in openness.tsv) regenerates both advocacy and receptivity channels exactly (validator recomputes the full matrix).

**Categories:** {cats}.

**Archetypes:** Union Steward; Diligent Provider; Anti-Work Idler; Unpaid Carer; Gig Freelancer; Cooperative Owner-Worker; Managerial Meritocrat; Disabled Worker. Samples: Care Recipient; Paid Domestic Worker; Trades Apprentice; Informal Street Vendor (one vendor, not a stand-in for all informal workers).

**Overlap boundary:**
- **Voca:** calling/meaning (old xla0003), ambition (xla0005), identity (xla0007), location (xla0012), retirement timing (xla0016) and pay transparency (xla0019) consolidated out. Effort (xla0006) and bargaining (xla0025) retained only where the actor/decision changes: employer-required off-duty availability, and organizing/recognition without retaliation. Schedule (xla0010) retained as who may change shifts, with notice/compensation. Ownership (xla0027) keeps control and public ownership; automation (xla0041) keeps distribution of gains; AI (xla0042) keeps worker veto.
- **Oikos:** household-labor division is Oikos xoi0018 and is not rated here; xla0032 rates only who funds replacement care and lost earnings when care takes a worker out of paid work.
- **Polis / Teleo / Nomo:** workplace stakes, not party programs, striving, or obligation as such.

**Promise encoded in artifact:** narrowed scope, exclusions, no-consent rule, receptivity definition and current-instruction override are in `about` and both scribe/sceneSetter templates. Design-hypothesis reasons are labelled in the artifact itself (`reasonList[].source`), so the Scribe instruction is implementable from reasonList alone. All statistic slots are quarantined to the no-statistic line (labor-research.md §7).

**Thin poles / debt:** {len(thin)} of {npoles} poles rest on design hypothesis only (listed in labor-research.md §5) — named, not padded; holder-voice sourcing or explicit acceptance as flagged hypotheses is still owed. Two-angle search logging per no-statistic pole also remains debt.

**Files:** laborcapades.json; labor-proposal.md; labor-research.md; REVISION-NOTES.md; searches.json; evidence.tsv; openness.tsv; validate.py; build.py; gen_docs.py; images/emblems/*.svg (12, distinct by content). Not pushed; coordinator funnels filing serially (D011).
"""
open(f"{B}/labor-proposal.md", "w").write(prop)
print("thin", len(thin), "neg", neg, tot, "topics", len(topics), "poles", npoles)
