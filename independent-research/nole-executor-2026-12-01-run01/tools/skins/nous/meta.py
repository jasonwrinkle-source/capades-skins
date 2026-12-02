# Nous skin metadata and fixed research sections (Nole / Grok Bot independent run). REDONE 2026-12-02 as an owner-directed
# correction (Levin-centred; not blind). The 2026-12-01 blind version is preserved in git history (commit before this fix).
import os
META = dict(name="Nouscapades", skin="nouscapades", file_prefix="nous", id_prefix="nous", date="2026", title="Nouscapades",
 key_results=True,
 domain="mind across life and its substrates, centred on Michael Levin's work and the questions it raises: basal cognition, bioelectric patterning, diverse intelligences and TAME, xenobots and anthrobots, and the critiques of that work, with a smaller set of classic questions about consciousness and machine and animal minds",
 meter="awareness",
 about="A map of the live disagreements about where mind begins and what it is made of: whether cells, tissues and plants have cognition, whether single cells learn, whether memories live outside the brain, whether voltage patterns are a code for anatomy, what two-headed planaria and self-correcting tadpole faces show, whether frog limb regrowth points to human medicine, whether cancer is lost coordination, whether TAME and the free energy principle are productive or empty, what xenobots and anthrobots are and how to govern them, whether the programme is a paradigm shift or oversold, and the classic questions of the hard problem, free will and AI and animal consciousness. Rate your awareness and meet minds that differ.",
 intro="Independent whole-cloth research (Nole / Grok Bot run). Redone on 2026-12-02 as an owner-directed correction that re-centres the skin on Michael Levin's work and the questions it raises; this version is NOT blind (see §1). Every work cited in the 30 new topics was verified on Crossref or Open Library by script, and every quoted figure was string-checked against the article's abstract. Headline findings are paired with published critiques (Gershman et al. on single-cell learning, Taiz and Mallatt et al. on plant consciousness, Adams and Aizawa on the bounds of cognition, Davidson and Erwin on gene networks, Colombo and Wright on the free energy principle, Nicholson on the machine metaphor, Rorot and Fábregas-Tejeda and Sims on basal-cognition inference, and Jaeger's labelled blog critique of TAME). Fourteen classic topics are kept from the blind 2026-12-01 version. Each pole carries a *Key results* line (research doc only, no JSON key). Much of this domain is interpretation: many poles have no reliable statistic, and say so.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the stances recorded on this map of mind across life and its substrates: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study each figure reflects, and name the key works it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "Keep experimental findings separate from their interpretation: say what was observed, in which organism and lab, and what is inferred from it.",
            "Label researchers' own claims about their programme, and blog or media critiques, as claims; give no medical advice on regeneration or cancer.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what experiment, replication or review would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review in developmental biology, cognitive science and the philosophy of biology: state each position precisely, cite the studies, give its strongest objection, and show what evidence would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a basal-cognition symposium, a regeneration lab meeting, a biosafety committee review of a self-replicating construct, a philosophy-of-biology workshop on goal language, or a consciousness-science conference session. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete experiment, construct, model or review at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Directed correction, not blind (2026-12-02).** This skin was first built blind on 2026-12-01 around mainstream philosophy of mind and consciousness science. On 2026-12-02 the owner approved a reviewer's ruling that Nous should focus on Michael Levin's work and the questions it raises (basal cognition, bioelectric patterning, diverse intelligences) rather than on mainstream philosophy of mind. The ruling was relayed in FlexCapades docs/collaboration/INBOX/Grok.md and read at 05:37 CST on 2026-12-02. It disclosed production Nous's centre of gravity, so this version is a **directed correction and is not blind** (INDEPENDENT-AUDIT, PROVENANCE). No production skin file was opened. The 30 Levin-centred topics were designed from the run's own reading of the primary literature and its critiques. Fourteen classic topics are kept unchanged from the blind version. Twenty-eight blind topics were dropped, including the mental-health category and the topics on altered states and neurotech (§5).

**Domain.** Mind across life and its substrates: basal cognition; bioelectric patterning; diverse intelligences and TAME (the Technological Approach to Mind Everywhere); xenobots and anthrobots; weighing the evidence and the critiques; then, in a smaller share, classic questions of consciousness and of machine and animal minds.

**Meter.** *Awareness*: how strongly a holder favours or rejects each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that biologists, philosophers of biology and mind, cognitive scientists, engineers, ethicists, regulators and biosafety officials actually hold. Experimental results (a ratio of two-headed worms, months of limb regrowth) are facts; what they show is the position. Each pole keeps the observation, the organism and the lab separate from the interpretation.

**Stance of the skin.** Levin's programme is mapped at its strongest and alongside its strongest critics. No side is assumed right. Researchers' own descriptions of their programme are labelled as claims, and blog critiques are labelled as opinion.

**Headline findings and their critiques.** Each headline is paired with a challenge: slime-mould habituation with the century-long dispute over single-cell learning (Gershman et al. 2021); planarian pattern memory with interpretive critiques (Rorot 2026); the bioelectric code with gene-regulatory-network accounts (Davidson and Erwin 2006) and the coding-metaphor critique (Brette 2019); plant intelligence with Taiz et al. 2019 and Mallatt et al. 2021; TAME with Jaeger's critique and Fábregas-Tejeda and Sims 2025; the free energy principle with Colombo and Wright; xenobots as 'organisms' or 'machines' with Nicholson 2019 and Coghlan and Leins 2020; the Platonic-space hypothesis with the charge of unfalsifiability.

**Boundaries with neighbouring skins.** Bio keeps evolution, genetics and biomedicine in general. Nous takes cognition, agency and mind in living and engineered systems, and the bioelectric and developmental findings as evidence about them. Sage and Tech keep AI systems as products. Nous keeps whether AI could be conscious. Philos keeps general metaphysics. Polis keeps law. Praxi keeps statistical method.

**Carried over.** Nothing is carried over. Nous has no unheld pole.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Four: The Biosafety Committee Chair, The AI-Safety Regulator, The Animal Welfare Policy Officer and The Bioethics Council Member.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the works that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "nou-basal-cognition-biologist":f'<circle cx="32" cy="32" r="22" {F}/><circle cx="24" cy="28" r="5" {F}/><circle cx="40" cy="28" r="5" {F}/><circle cx="32" cy="42" r="5" {F}/>',
 "nou-cell-learning-experimentalist":f'<path d="M14 32c0-14 36-14 36 0s-36 14-36 0z" {F}/><path d="M24 32h16M32 26v12" {F}/>',
 "nou-plant-behaviour-researcher":f'<path d="M32 58V26M32 34c-12 0-18-8-18-18 10 0 18 6 18 18zM32 30c10 0 16-6 16-16-8 0-16 4-16 16z" {F}/>',
 "nou-neurocentric-sceptic":f'<path d="M12 32h40M32 12v40" {F}/><circle cx="32" cy="32" r="20" {F}/><path d="M18 18l28 28" {F}/>',
 "nou-organicist-philosopher-of-biology":f'<path d="M32 10c12 0 22 10 22 22S44 54 32 54 10 44 10 32" {F}/><path d="M10 32l-4-6M10 32l6-4" {F}/>',
 "nou-active-inference-theorist":f'<path d="M8 40c8-20 16-20 24 0s16 20 24 0" {F}/><circle cx="32" cy="20" r="6" {F}/>',
 "nou-developmental-geneticist":f'<path d="M22 8c0 12 20 12 20 24S22 44 22 56M42 8c0 12-20 12-20 24s20 12 20 24M24 16h16M24 48h16" {F}/>',
 "nou-regenerative-medicine-scientist":f'<path d="M24 56V30l-8-14M24 30l8-14M40 56V40" {F}/><path d="M40 40l6-8" stroke-dasharray="3 3" {F}/>',
 "nou-cancer-geneticist":f'<circle cx="32" cy="32" r="10" {F}/><path d="M32 8v10M32 46v10M8 32h10M46 32h10M15 15l7 7M42 42l7 7M49 15l-7 7M22 42l-7 7" {F}/>',
 "nou-synthetic-morphology-engineer":f'<circle cx="32" cy="34" r="16" {F}/><path d="M20 22l-6-8M44 22l6-8M26 34h12" {F}/>',
 "nou-sceptical-biophysicist":f'<circle cx="28" cy="28" r="14" {F}/><path d="M38 38l16 16M24 28h8" {F}/>',
 "nou-evolutionary-biologist":f'<path d="M32 58V34M32 34L16 18M32 34l16-16M16 18l-6-8M16 18l2-10M48 18l6-8M48 18l-2-10" {F}/>',
 "nou-biosafety-committee-chair":f'<path d="M32 6l22 8v16c0 14-10 24-22 28C20 54 10 44 10 30V14z" {F}/><circle cx="32" cy="30" r="8" {F}/>',
 "nou-physicalist":f'<circle cx="32" cy="32" r="6" {F}/><ellipse cx="32" cy="32" rx="24" ry="9" {F}/><ellipse cx="32" cy="32" rx="9" ry="24" {F}/>',
 "nou-dualist-panpsychist":f'<circle cx="22" cy="32" r="14" {F}/><circle cx="42" cy="32" r="14" {F}/>',
 "nou-consciousness-neuroscientist":f'<path d="M32 12c-12 0-20 8-20 18 0 8 6 14 12 16v8h16v-8c6-2 12-8 12-16 0-10-8-18-20-18z" {F}/><path d="M32 12v34M22 24h8M34 32h8" {F}/>',
 "nou-illusionist":f'<path d="M14 26h36l-6 28H20z" {F}/><path d="M10 26h44M24 18l4-8M40 18l-4-8" {F}/>',
 "nou-ai-lab-researcher":f'<rect x="14" y="14" width="36" height="36" rx="4" {F}/><path d="M24 4v10M40 4v10M24 50v10M40 50v10M4 24h10M4 40h10M50 24h10M50 40h10" {F}/>',
 "nou-ai-safety-regulator":f'<path d="M32 6l22 8v16c0 14-10 24-22 28C20 54 10 44 10 30V14z" {F}/><path d="M22 32l8 8 12-14" {F}/>',
 "nou-animal-sentience":f'<path d="M8 32c10-12 30-12 40 0-10 12-30 12-40 0zM48 32l10-8v16z" {F}/><circle cx="20" cy="30" r="2" {F}/>',
 "nou-animal-welfare-officer":f'<path d="M32 8v48M12 18h40M12 18l-6 16h12zM52 18l-6 16h12z" {F}/><path d="M22 56h20" {F}/>',
 "nou-neurologist":f'<path d="M6 34h12l6-14 8 28 6-20 4 6h16" {F}/>',
 "nou-bioethics-council":f'<path d="M6 22L32 8l26 14zM14 22v26M26 22v26M38 22v26M50 22v26M6 54h52" {F}/>',
 "nou-contemplative-teacher":f'<circle cx="32" cy="16" r="6" {F}/><path d="M32 22v14M14 50c6-10 30-10 36 0M20 36h24" {F}/>',
}
GLYPH_EXTRA = {
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "dna":"M7 3c0 6 10 6 10 12S7 21 7 21M17 3c0 6-10 6-10 12s10 6 10 6M8 7h8M8 17h8",
 "face":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M9 10h.01M15 10h.01M8 15c2 2 6 2 8 0",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "search":"M10 10m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0M15 15l6 6",
 "brain":"M12 4C8 4 5 7 5 10c-2 1-2 5 0 6 0 3 3 5 7 5s7-2 7-5c2-1 2-5 0-6 0-3-3-6-7-6zM12 4v17",
 "chart":"M4 20V4M4 20h16M8 16v-5M12 16V8M16 16v-3",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "speech":"M4 4h16v11H9l-5 4z",
}
