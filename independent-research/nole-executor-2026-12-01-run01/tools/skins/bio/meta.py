# Bio skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Biocapades", skin="biocapades", file_prefix="bio", id_prefix="bio", date="2026", title="Biocapades",
 key_results=True,
 domain="the life sciences — evolutionary theory, genes and genomes, biomedicine and the nature of life, ecology, conservation and agriculture, the governance of risky biology, and the profession, publishing and public of biology",
 meter="conviction",
 about="A map of the live disagreements in biology: whether evolutionary theory needs extending, how much of the genome is junk, whether polygenic scores belong in the clinic, whether amyloid is the right Alzheimer's target, whether ageing is a disease, whether a sixth mass extinction is under way, whether gene drives, de-extinction and edited crops should go ahead, how to govern gain-of-function research, mirror life and embryo research, and how biology should publish, share data and train its people. Rate your conviction and meet people who see life differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time, preferring organiser and official statements over company claims. Each pole carries a *Key results* line naming the papers, reports or rulings it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed indaba among the stances recorded on this map of the life sciences: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the conviction with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the date or report each figure reflects, and name the key papers, rulings or reports it rests on; say plainly when no reliable statistic exists.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what experiment, trial, field study or decision would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review for working biologists: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what result would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real life-science occasion — a biosafety review board, a funder's strategy retreat, a conservation summit side-event, an embryo-research consultation or a journal's editorial meeting — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete experiment, trial, release, regulation or funding decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** The life sciences: evolutionary theory, genes and genomes, biomedicine and the nature of life, ecology, conservation and agriculture, the governance of risky biology, and the profession, publishing and public of biology.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that biologists, clinicians, conservationists, regulators, funders, biosecurity officials, educators or Indigenous scientists actually hold and argue for. Observations (a fossil, a sequence, a trial result) are not positions; how to explain them, what to do about them and how to govern the research are.

**Stance of the skin.** Biology seen from the field site, the bench, the clinic and the review board: disputes are mapped evenly, without assuming that any school, technology or policy is right.

**Boundaries with neighbouring skins.** Bio owns the substance of living systems. Statistical method (p-values, causal inference, preregistration, modelling practice, precaution as a statistical question) stays in Praxi; chemistry, toxicology hazard/risk, PFAS and animal testing for chemical safety stay in Chem; physics simulation and ML for physics stay in Simul; reproducibility of physics experiments stays in Experi. Mind, consciousness and cognition go to Nous; the philosophy of biology in general (function, teleology) goes to Philos; Aesth comes next.

**Carried over from Praxi.** Praxi's only unheld pole, *Ministerial accountability*, is carried over as a science-governance question: *Who Oversees Risky Research* (§3.35), where The Government Biosecurity Adviser holds it at 75. Bio has no unheld pole.

**Central-holder spread.** No archetype is the central (80+) holder of more than 3 topics.

**Institutional archetypes.** Three: The Government Biosecurity Adviser, The Agricultural Biotechnology Regulator and The Research Funder Programme Director.

**Organiser and official statements first.** Where a company claim exists (de-extinction), the organiser or official assessment (IUCN SSC Canid Specialist Group) is given alongside it and the company claim is labelled.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the papers, reports or rulings that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
SHAPES = {
 "bio-population-geneticist":'<path d="M8 54C20 54 22 14 32 14s12 40 24 40" fill="none"/><path d="M8 54h48M32 14v40" fill="none" stroke-dasharray="3 3"/>',
 "bio-evo-devo":'<circle cx="32" cy="32" r="6" fill="none"/><circle cx="32" cy="32" r="14" fill="none"/><path d="M32 4v8M32 52v8M4 32h8M52 32h8" fill="none"/>',
 "bio-field-ecologist":'<path d="M32 58V30M32 30c-14 0-20-10-20-20 12 0 20 8 20 20zM32 36c12 0 18-8 18-18-10 0-18 6-18 18z" fill="none"/><path d="M8 58h48" fill="none"/>',
 "bio-conservation":'<path d="M32 6l22 10v16c0 14-10 22-22 26C20 54 10 46 10 32V16z" fill="none"/><path d="M32 22c-8 0-10 8-10 14 6 0 10-4 10-14zM32 22c8 0 10 8 10 14-6 0-10-4-10-14z" fill="none"/>',
 "bio-human-geneticist":'<path d="M20 6c0 14 24 18 24 32S20 52 20 58M44 6c0 14-24 18-24 32s24 14 24 20M22 16h20M22 48h20M26 32h12" fill="none"/>',
 "bio-structural":'<path d="M10 40c6-14 12-14 18 0s12 14 18 0 8-14 8-14" fill="none"/><path d="M10 24c6-10 12-10 18 0s12 10 18 0" fill="none"/>',
 "bio-microbiologist":'<ellipse cx="32" cy="32" rx="20" ry="11" fill="none"/><path d="M12 32H4M60 32h-8M20 24l-6-8M44 24l6-8M20 40l-6 8M44 40l6 8" fill="none"/>',
 "bio-clinician":'<path d="M26 8h12v18h18v12H38v18H26V38H8V26h18z" fill="none"/>',
 "bio-synthetic":'<rect x="10" y="10" width="18" height="18" fill="none"/><rect x="36" y="36" width="18" height="18" fill="none"/><path d="M28 19h17v17M19 28v17h17" fill="none"/>',
 "bio-bioethicist":'<path d="M32 8v48M12 18h40M12 18l-7 16h14zM52 18l-7 16h14zM22 56h20" fill="none"/>',
 "bio-biosecurity":'<rect x="14" y="28" width="36" height="26" rx="3" fill="none"/><path d="M22 28v-8a10 10 0 0 1 20 0v8" fill="none"/><circle cx="32" cy="41" r="5" fill="none"/>',
 "bio-regulator":'<path d="M32 58V20M32 20l-8-10M32 20l8-10M32 30l-10-6M32 30l10-6M32 40l-10-6M32 40l10-6" fill="none"/><path d="M12 58h40" fill="none"/>',
 "bio-funder":'<circle cx="32" cy="32" r="22" fill="none"/><path d="M38 22h-9a5 5 0 0 0 0 10h6a5 5 0 0 1 0 10h-9M32 16v6M32 42v6" fill="none"/>',
 "bio-educator":'<path d="M4 24l28-12 28 12-28 12z M14 28v14c0 6 36 6 36 0V28M60 24v16" fill="none"/>',
 "bio-indigenous":'<circle cx="32" cy="32" r="22" fill="none"/><path d="M32 10v44M10 32h44M17 17l30 30M47 17L17 47" fill="none"/>',
}
GLYPH_EXTRA = {
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
 "dna":"M7 3c0 6 10 6 10 12S7 21 7 21M17 3c0 6-10 6-10 12s10 6 10 6M8 7h8M8 17h8",
 "bug":"M8 9h8v8a4 4 0 0 1-8 0zM9 9a3 3 0 0 1 6 0M4 12h4M16 12h4M4 18l4-2M20 18l-4-2",
 "chart":"M3 20h18M6 16v-5M11 16V7M16 16v-9",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
}
