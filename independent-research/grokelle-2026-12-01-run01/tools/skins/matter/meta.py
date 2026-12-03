# Matter skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Mattercapades", skin="mattercapades", file_prefix="matter", id_prefix="mat", date="2026", title="Mattercapades",
 key_results=True,
 domain="applied physics — quantum and correlated materials, materials discovery and supply, semiconductors and photonics, energy technologies, medical and radiation physics, and the industry, translation and facilities that carry physics into use",
 meter="conviction",
 about="A map of the live disagreements in applied physics: whether room-temperature superconductors and Majorana qubits are within reach, which quantum hardware will win, whether AI has really discovered millions of materials, whether Moore's law is over, which energy technologies will scale, how to protect people from radiation, and how physics should move from lab to industry. Rate your conviction and meet people who build with physics differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time. Each pole carries a *Key results* line naming the papers, reports or devices it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed indaba among the stances recorded on this map of applied physics: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the conviction with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the date, chart revision or report each figure reflects, and name the key papers, devices or reports it rests on; say plainly when no reliable statistic exists.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what demonstration, trial, replication or decision would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review for working applied physicists: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what result would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real applied-physics occasion — a facility advisory committee, a chips-fund review, a hospital technology board, a materials-claim replication workshop or a startup board meeting — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete device, material, trial or funding decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Applied physics: physics put to use — quantum and correlated materials, materials discovery and the supply of critical materials, semiconductors and photonics, energy technologies, medical and radiation physics, and the industry, translation and user facilities that move physics into the world.

**Meter.** *Conviction*: how firmly a holder stands for or against each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that applied physicists, engineers, facility leaders, regulators, founders or policy advisers actually hold and argue for. Measured device figures are not positions; how to read them, which technologies to back, and how to govern them are.

**Stance of the skin.** Physics seen from the device, the clinic, the fab and the user facility: disputes over materials, hardware, energy, health and translation are mapped evenly, without assuming that any technology will or will not succeed.

**Boundaries with neighbouring skins.** Matter owns applied physics and materials as *things to build and use*. How to trust simulations and density functional theory as a *method* in general stays in Simul (Matter's DFT topic asks only whether DFT is good enough to guide materials design); measurement standards and extraordinary-claims policing stay in Experi (Matter frames Majorana and superconductor claims as technology questions); fusion timelines and private fusion are in Experi (Matter covers only HTS magnets as a technology); battery chemistry, stratospheric aerosols and self-driving chemistry labs stay in Chem; applied mathematics goes to Praxi, which comes next.

**Carried over from Simul.** Simul's only unheld pole, *Unfit* (Climate Models for Policy), has no applied-physics counterpart and is not carried over. Experi's unheld *Linear*, *Secondary* and *Reinforce concepts* were again considered and not carried over.

**Central-holder spread.** At the owner's request, central (80+) holders are spread evenly: no archetype is the central holder of more than 3 topics (Simul's maximum was 8).

**Institutional archetypes.** Five: The Neutron and Light-Source Facility Director, The Industrial Research Lab Head, The Radiation-Protection Regulator, The Technology-Security Adviser and The University Technology-Transfer Director.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the papers, reports or devices that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
SHAPES = {
 "mat-theorist":'<path d="M10 54L32 10l22 44z" fill="none"/><circle cx="32" cy="38" r="6" fill="none"/><path d="M26 38h12" fill="none"/>',
 "mat-experimentalist":'<rect x="14" y="20" width="36" height="28" rx="3" fill="none"/><path d="M20 48v8M44 48v8M22 34h20M32 10v10" fill="none"/>',
 "mat-quantum-engineer":'<rect x="12" y="12" width="40" height="40" rx="4" fill="none"/><circle cx="24" cy="24" r="3"/><circle cx="40" cy="24" r="3"/><circle cx="24" cy="40" r="3"/><circle cx="40" cy="40" r="3"/><path d="M27 24h10M24 27v10M40 27v10M27 40h10" fill="none"/>',
 "mat-informatics":'<path d="M8 50l12-12 10 6 12-18 14 8" fill="none"/><path d="M8 12h20v14H8z" fill="none"/><path d="M12 17h12M12 21h8" fill="none"/>',
 "mat-solid-state":'<path d="M32 6l22 12v28L32 58 10 46V18z M32 6v52M10 18l44 28M54 18L10 46" fill="none"/>',
 "mat-device":'<rect x="18" y="18" width="28" height="28" fill="none"/><path d="M24 10v8M32 10v8M40 10v8M24 46v8M32 46v8M40 46v8M10 24h8M10 32h8M10 40h8M46 24h8M46 32h8M46 40h8" fill="none"/>',
 "mat-security":'<path d="M32 6l22 10v16c0 14-10 22-22 26C20 54 10 46 10 32V16z" fill="none"/><path d="M22 32l8 8 14-16" fill="none"/>',
 "mat-photovoltaics":'<path d="M8 52l8-24h32l8 24z M14 40h36M24 28l-4 24M40 28l4 24" fill="none"/><circle cx="48" cy="12" r="6" fill="none"/>',
 "mat-nuclear":'<circle cx="32" cy="32" r="5"/><ellipse cx="32" cy="32" rx="24" ry="9" fill="none"/><ellipse cx="32" cy="32" rx="24" ry="9" fill="none" transform="rotate(60 32 32)"/><ellipse cx="32" cy="32" rx="24" ry="9" fill="none" transform="rotate(120 32 32)"/>',
 "mat-medical":'<path d="M26 8h12v18h18v12H38v18H26V38H8V26h18z" fill="none"/>',
 "mat-regulator":'<path d="M32 8v48M12 18h40M12 18l-6 16h12zM52 18l-6 16h12zM22 56h20" fill="none"/>',
 "mat-facility":'<circle cx="32" cy="32" r="22" fill="none"/><circle cx="32" cy="32" r="14" fill="none"/><path d="M50 18l10-8M54 32h8M50 46l10 8" fill="none"/>',
 "mat-industry-rd":'<path d="M6 54h52M10 54V30l12 8V30l12 8V30l12 8V18h8v36" fill="none"/>',
 "mat-founder":'<path d="M32 6c10 8 14 20 10 34H22C18 26 22 14 32 6z M22 40l-8 10h10M42 40l8 10H40M28 46h8v10h-8z" fill="none"/>',
 "mat-tech-transfer":'<path d="M8 28h20l-6-6M56 36H36l6 6" fill="none"/><circle cx="14" cy="44" r="6" fill="none"/><circle cx="50" cy="20" r="6" fill="none"/>',
}
GLYPH_EXTRA = {
 "wave":"M2 12c3-6 5-6 8 0s5 6 8 0 4-6 4-6",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "code":"M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
}
