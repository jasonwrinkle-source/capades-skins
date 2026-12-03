# Simul skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Simulcapades", skin="simulcapades", file_prefix="simul", id_prefix="sim", date="2026", title="Simulcapades",
 key_results=True,
 domain="computational physics — trusting simulations, first-principles computing at scale, machine learning in simulation, climate/plasma/cosmology codes, research software and hardware, and the institutions and policies around them",
 meter="conviction",
 about="A map of the live disagreements in computational physics: when to trust a simulation, whether lattice QCD has settled muon g-2, where quantum simulation will first win, whether learned models should replace physics codes, how far to trust climate, fusion and cosmology simulations, who should write and credit research code, and how supercomputers should be funded, ranked and controlled. Rate your conviction and meet people who compute the world differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time. Each pole carries a *Key results* line naming the papers, codes or texts it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed indaba among the stances recorded on this map of computational physics: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the conviction with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the list edition, data release or date each figure reflects, and name the key papers or codes it rests on; say plainly when no reliable statistic exists.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what calculation, validation test, benchmark or decision would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review for working computational physicists: state each position precisely, cite the numbers and their uncertainties, give its strongest objection, and show what result would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real computational occasion — an allocation-review panel, a code-release decision, a model-intercomparison workshop, a supercomputer procurement or an emergency briefing built on a model run — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete calculation, code, machine or decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Computational physics: simulation and computation as *methods* — how physicists build, verify, validate and trust numerical models; first-principles computing at scale (lattice QCD, ab initio nuclear theory, turbulence, quantum simulation); machine learning inside simulation; the big simulation programmes in climate, fusion and cosmology; the software, hardware and energy beneath them; and the institutions and policies that fund, allocate, rank and control computing.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that computational physicists, software engineers, facility leaders, philosophers of simulation or policy users actually hold and argue for. Computed values are not positions; how far to trust them, how to make them, and how to run the enterprise are.

**Stance of the skin.** Physics seen from the terminal and the machine room: disputes over trust, scale, learning, big codes, software and institutions are mapped evenly, without assuming that simulation is superior or inferior to measurement or theory.

**Boundaries with neighbouring skins.** Simul owns simulation and computation as methods. Measurement and instruments stay in Experi; the content of physical theories (quantum foundations, quantum gravity, cosmological theory) stays in Quanta; applied mathematics as such (numerical analysis theorems, optimisation theory) belongs to Praxi; materials and condensed-matter claims (density functional theory of specific materials, superconductors) are left to Matter, which comes next. Where a topic touches a neighbour (g-2, turbulence, climate), Simul covers the *computational* question only.

**Carried over from Experi.** Experi's unheld *Still a hint* (Muon g-2) is taken up here as the computational dispute it really is — lattice QCD versus data-driven dispersive estimates (§3.9) — and is held by The Data-Driven Hadronic Phenomenologist. Experi's unheld *Linear* (collider after the LHC), *Secondary* (null results) and *Reinforce concepts* (teaching labs) were considered and not carried over: none has a natural computational counterpart, and the curriculum topic here (§3.40) is about computation in the degree, not lab pedagogy.

**Institutional archetypes.** Three: The Supercomputing Centre Director, The Weapons-Lab Simulation Scientist and The Government Science Adviser.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the papers, codes or texts that back it, or saying plainly that no single key text was identified.
"""
_here=os.path.dirname(os.path.abspath(__file__))
S5 = open(os.path.join(_here,"s5.md")).read() if os.path.exists(os.path.join(_here,"s5.md")) else "## §5 Gap analysis\n\nPLACEHOLDER\n"
S6 = open(os.path.join(_here,"s6.md")).read()
SHAPES = {
 "sim-lattice":'<path d="M12 12h40v40H12zM12 25h40M12 38h40M25 12v40M38 12v40" fill="none"/>',
 "sim-dispersive":'<path d="M6 54h52M10 50c8-2 12-36 22-36s14 34 22 36" fill="none"/><circle cx="20" cy="36" r="2"/><circle cx="32" cy="16" r="2"/><circle cx="44" cy="34" r="2"/>',
 "sim-climate":'<circle cx="32" cy="32" r="24" fill="none"/><path d="M8 32h48M32 8c-10 8-10 40 0 48M32 8c10 8 10 40 0 48" fill="none"/>',
 "sim-ml":'<circle cx="12" cy="20" r="4"/><circle cx="12" cy="44" r="4"/><circle cx="32" cy="14" r="4"/><circle cx="32" cy="32" r="4"/><circle cx="32" cy="50" r="4"/><circle cx="52" cy="32" r="4"/><path d="M12 20L32 14M12 20L32 32M12 44L32 32M12 44L32 50M32 14L52 32M32 32L52 32M32 50L52 32" fill="none"/>',
 "sim-quantum":'<circle cx="32" cy="32" r="22" fill="none"/><path d="M32 10v44M32 32l14-12" fill="none"/><circle cx="46" cy="20" r="3"/>',
 "sim-tensor":'<circle cx="14" cy="32" r="5" fill="none"/><circle cx="32" cy="32" r="5" fill="none"/><circle cx="50" cy="32" r="5" fill="none"/><path d="M19 32h8M37 32h8M14 27v-12M32 27v-12M50 27v-12" fill="none"/>',
 "sim-cosmo":'<path d="M10 50l12-14 10 6 10-18 12 6" fill="none"/><circle cx="22" cy="36" r="3"/><circle cx="42" cy="24" r="3"/><circle cx="14" cy="16" r="2"/><circle cx="50" cy="48" r="2"/>',
 "sim-plasma":'<ellipse cx="32" cy="32" rx="26" ry="16" fill="none"/><path d="M10 32c8-10 36-10 44 0M10 32c8 10 36 10 44 0" fill="none"/>',
 "sim-rse":'<path d="M22 18L8 32l14 14M42 18l14 14-14 14M36 12L28 52" fill="none"/>',
 "sim-philosopher":'<circle cx="32" cy="24" r="14" fill="none"/><path d="M26 22a6 6 0 1 1 9 5c-2 1-3 3-3 5M32 40v2M22 56h20" fill="none"/>',
 "sim-centre":'<rect x="10" y="10" width="14" height="44" fill="none"/><rect x="25" y="10" width="14" height="44" fill="none"/><rect x="40" y="10" width="14" height="44" fill="none"/><path d="M13 18h8M28 18h8M43 18h8M13 26h8M28 26h8M43 26h8" fill="none"/>',
 "sim-stockpile":'<path d="M32 6l22 10v16c0 14-10 22-22 26C20 54 10 46 10 32V16z" fill="none"/><circle cx="32" cy="30" r="5" fill="none"/>',
 "sim-sceptic":'<circle cx="28" cy="28" r="14" fill="none"/><path d="M38 38l16 16M22 28h12" fill="none"/>',
 "sim-adviser":'<path d="M14 8h28l8 8v40H14zM42 8v8h8M20 26h24M20 34h24M20 42l6 6 12-12" fill="none"/>',
}
GLYPH_EXTRA = {
 "wave":"M2 12c3-6 5-6 8 0s5 6 8 0 4-6 4-6",
 "dice":"M4 4h16v16H4zM8 8h.1M16 8h.1M12 12h.1M8 16h.1M16 16h.1",
 "galaxy":"M12 12m-2 0a2 2 0 1 0 4 0a2 2 0 1 0-4 0M12 4c6 0 9 4 7 8M12 20c-6 0-9-4-7-8",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "check":"M4 12l5 5L20 6",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "cloud":"M7 18h10a4 4 0 0 0 0-8 6 6 0 0 0-11.5 1.5A3.5 3.5 0 0 0 7 18z",
 "code":"M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
}

# ---- Post-hoc rules retrofit, owner-approved 2026-12-02 08:51 CST (see RETROFIT-2026-12-02.md) ----
S1 += """
**Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** This skin was built before the standing rule that no archetype is a central (80+) holder on more than 3 topics. The retrofit applied it. It supersedes any spread statement above.
- The old maximum was 10 central topics for one archetype (The Weapons-Lab Simulation Scientist); 3 topics had no central holder. The new maximum is 3, and every topic now has at least one central holder. Spread: 12 archetypes on 3 topics, 3 on 2, 3 on 1.
- Four archetypes were added (18 in all): The GPU Performance Engineer, The Reproducibility Editor, The AI-for-Science Founder and The Computational Physics Educator. The skin already had 3 institutional archetypes (supercomputing centre, weapons laboratory, government adviser), so no new institutional voice was needed.
- Original archetypes keep 80+ only on the holdings their own profiles name as defining; other 80+ values were lowered by new = min(78, old − 8), so each stays held (56+). Two understated holdings were raised. Each profile's derived "Holds at 80+" list is recomputed from the new values. Every change and its reason is listed in tools/skins/simul/RETROFIT-2026-12-02.md.
- Topics and poles are unchanged. This is not blind-compromising: only this run's own files and the guides already read were used; no production skin content and no earlier reconstruction was consulted.
"""
S5 += """
- **Post-hoc rules retrofit (2026-12-02, owner-approved at 8:51 AM CST).** Cap now met (old maximum 10, new maximum 3; spread 12×3, 3×2, 3×1); 3 institutional archetypes, unchanged. Subgrid Physics, Physicists Modelling Society and Supercomputer Rankings, the three topics without a central holder, now have one (Cosmological Simulator, Government Science Adviser, GPU Performance Engineer). *Unfit* (Climate Models for Policy) is still unheld. Weak spots: the four new voices are drawn from the field's open arguments and add no new statistics or Key results; the AI-for-Science Founder is a commercial voice whose claims would be company claims if quoted; two holdings were raised from 70–75 to 80. Not blind-compromising; no production content consulted.
"""
S6 += """
Post-hoc rules retrofit (2026-12-02): no new sources, statistics or citations were added; the four new archetypes cite no works.
"""
SHAPES.update({
 "sim-perf":'<path d="M8 50a24 24 0 0 1 48 0" fill="none"/><path d="M32 50l14-18" fill="none"/><circle cx="32" cy="50" r="3"/>',
 "sim-repro":'<rect x="10" y="12" width="20" height="26" rx="2" fill="none"/><rect x="34" y="26" width="20" height="26" rx="2" fill="none"/><path d="M20 44v8h10M44 20v-8H34" fill="none"/>',
 "sim-aistartup":'<path d="M32 6c10 8 12 22 8 34H24c-4-12-2-26 8-34z" fill="none"/><circle cx="32" cy="22" r="4" fill="none"/><path d="M24 40l-6 10 8-4M40 40l6 10-8-4M28 46h8l-4 10z" fill="none"/>',
 "sim-educator":'<rect x="8" y="10" width="48" height="32" rx="2" fill="none"/><path d="M18 22l6 6-6 6M30 34h12M24 42l-6 12M40 42l6 12" fill="none"/>',
})
