# Praxi skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Praxicapades", skin="praxicapades", file_prefix="praxi", id_prefix="pra", date="2026", title="Praxicapades",
 key_results=True,
 domain="applied mathematics — statistics and evidence, modelling practice, numerics and optimisation, mathematics and AI, mathematics in public life, and the profession, industry and education that carry mathematics into use",
 meter="conviction",
 about="A map of the live disagreements in applied mathematics: what to do about p < 0.05, Bayesian or frequentist, when weak evidence should trigger precaution, whether ensembles and DSGE models deserve trust, whether numerical methods need proofs, whether quantum optimisation is real, what AI olympiad golds mean, how to make algorithms fair, how to protect census data, measure gerrymanders and migrate cryptography, and how mathematics should reach schools, industry and government. Rate your conviction and meet people who use mathematics differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time. Each pole carries a *Key results* line naming the papers, reports or rulings it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed indaba among the stances recorded on this map of applied mathematics: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the conviction with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the date, list or report each figure reflects, and name the key papers, rulings or reports it rests on; say plainly when no reliable statistic exists.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what proof, benchmark, trial, replication or decision would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review for working applied mathematicians and statisticians: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what result would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real applied-mathematics occasion — a statistics-office methods board, a central-bank forecast round, a study group with industry, a census privacy hearing or a journal's statistical-reform meeting — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete data release, forecast, model, standard or curriculum decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Applied mathematics in the broad sense: statistics and the standards of evidence, mathematical modelling for policy, numerical analysis and optimisation, the mathematics of AI and of AI for mathematics, mathematics in public institutions (census, elections, cryptography, finance, central banking, official statistics), and the profession, industry links and school curricula that carry mathematics into use.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that statisticians, modellers, numerical analysts, operations researchers, cryptographers, central-bank and statistics-office staff, industrial mathematicians or educators actually hold and argue for. Theorems are not positions; how much to trust a method, which standard to adopt, and how institutions should use mathematics are.

**Stance of the skin.** Mathematics seen from the trial protocol, the forecast round, the solver, the census and the classroom: disputes are mapped evenly, without assuming that any school, method or institution is right.

**Boundaries with neighbouring skins.** Praxi owns applied mathematics and statistics as *methods and institutions*. Pure mathematics, proof, foundations and the human competition culture stay in Theori (Praxi's olympiad topic asks only what AI results mean for applied capability); simulation practice in physics — verification, HPC, ML surrogates for physical codes — stays in Simul (Praxi's numerics topics ask about proofs, precision and optimisation theory as such); measurement standards and reproducibility of physics experiments stay in Experi; materials and devices stay in Matter. Living systems (epidemiology beyond modelling practice) go to Bio, which comes next.

**Carried over from Matter.** Matter's only unheld pole, *Precaution* (Radiofrequency Exposure), is carried over as a general statistics question: *Weak Effects and Precaution* (§3.3), where The Environmental Risk Statistician holds *Precaution* at 85. Simul's *Unfit* (Climate Models for Policy) was again considered and not carried over; its nearest Praxi neighbours are *Communicating Model Uncertainty* and *Climate Stress Tests*.

**Central-holder spread.** As in Matter, no archetype is the central (80+) holder of more than 3 topics.

**Institutional archetypes.** Three, as requested: The National Statistics Office Methodologist, The Central-Bank Modelling Unit Head and The Industrial Mathematics Lead.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the papers, reports or rulings that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
SHAPES = {
 "pra-frequentist":'<path d="M8 54h48M14 54V34M24 54V22M34 54V14M44 54V26M54 54V40" fill="none"/><path d="M8 10h48" fill="none" stroke-dasharray="4 3"/>',
 "pra-bayesian":'<path d="M6 52C18 52 22 14 32 14s14 38 26 38" fill="none"/><path d="M6 52C20 52 26 30 34 30s16 22 24 22" fill="none" stroke-dasharray="3 3"/>',
 "pra-risk":'<path d="M32 8l26 46H6z" fill="none"/><path d="M32 24v14M32 44v3" fill="none"/>',
 "pra-causal":'<circle cx="14" cy="32" r="6" fill="none"/><circle cx="50" cy="32" r="6" fill="none"/><circle cx="32" cy="12" r="6" fill="none"/><path d="M20 32h24M18 27l10-10M36 17l10 10" fill="none"/>',
 "pra-modeller":'<path d="M6 50C16 50 22 14 32 14s16 36 26 36" fill="none"/><path d="M6 54h52" fill="none"/><circle cx="32" cy="14" r="3"/>',
 "pra-numerical":'<path d="M10 52L32 12l22 40z" fill="none"/><path d="M21 32h22M15 42h34" fill="none"/>',
 "pra-optimiser":'<path d="M8 50l14-30 20 6 14 24z" fill="none"/><circle cx="42" cy="26" r="4"/>',
 "pra-ml-theorist":'<circle cx="12" cy="20" r="4" fill="none"/><circle cx="12" cy="44" r="4" fill="none"/><circle cx="32" cy="14" r="4" fill="none"/><circle cx="32" cy="32" r="4" fill="none"/><circle cx="32" cy="50" r="4" fill="none"/><circle cx="52" cy="32" r="4" fill="none"/><path d="M16 20l12-6M16 20l12 12M16 44l12-12M16 44l12 6M36 14l12 18M36 32h12M36 50l12-18" fill="none"/>',
 "pra-fairness":'<path d="M32 8v48M12 18h40M12 18l-7 16h14zM52 18l-7 16h14zM22 56h20" fill="none"/>',
 "pra-cryptographer":'<rect x="14" y="28" width="36" height="26" rx="3" fill="none"/><path d="M22 28v-8a10 10 0 0 1 20 0v8M32 38v8" fill="none"/>',
 "pra-quant":'<path d="M8 50l10-14 10 6 12-20 16 10" fill="none"/><path d="M8 56h48" fill="none"/>',
 "pra-stats-office":'<path d="M8 56h48M12 56V26h40v30M8 26l24-16 24 16M20 34v16M32 34v16M44 34v16" fill="none"/>',
 "pra-central-bank":'<circle cx="32" cy="32" r="22" fill="none"/><circle cx="32" cy="32" r="15" fill="none"/><path d="M26 26h9a4 4 0 0 1 0 8h-9h10a4 4 0 0 1 0 8h-10z" fill="none"/>',
 "pra-industrial":'<path d="M6 54h52M10 54V30l12 8V30l12 8V30l12 8V18h8v36" fill="none"/><circle cx="50" cy="12" r="3"/>',
 "pra-educator":'<path d="M4 24l28-12 28 12-28 12z M14 28v14c0 6 36 6 36 0V28M60 24v16" fill="none"/>',
}
GLYPH_EXTRA = {
 "vote":"M4 12l5 5L20 6M3 21h18",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "code":"M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
}
