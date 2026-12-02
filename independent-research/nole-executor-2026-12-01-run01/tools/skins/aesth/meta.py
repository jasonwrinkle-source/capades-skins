# Aesth skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Aesthcapades", skin="aesthcapades", file_prefix="aesth", id_prefix="aesth", date="2026", title="Aesthcapades",
 key_results=True,
 domain="aesthetics and the philosophy of art: beauty and judgement, what art is, taste, class and culture, making, machines and authenticity, museums, money and heritage, and criticism, experience and education",
 meter="taste",
 about="A map of the live disagreements about beauty and art: whether beauty is objective, whether there is a standard of taste, what makes something art, whether a work's moral flaws are artistic flaws, whether popular and high art differ, whether AI can make art and may train on artists' work, whether forgeries are worth less, whether colonial-era collections should go home, whether museums should be free or take oil money, whether censorship is ever right, what critics are for and whether art makes us better. Rate your taste and meet people who see art differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time, preferring official and organiser reports (Art Basel & UBS, DCMS, the NEA, Arts Council England, the US Copyright Office, the UK government) over auction-house or company claims. Each pole carries a *Key results* line naming the works, reports or rulings it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6). Aesthetics is a humanities field: many poles have no reliable statistic, and say so.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed salon conversation among the stances recorded on this map of aesthetics and the arts: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the taste with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the date or report each figure reflects, and name the key works, rulings or reports it rests on; say plainly when no reliable statistic exists, as is common in aesthetics.",
            "Where an institution has an official position (a museum, a copyright office, an arts council, a government), quote or paraphrase it faithfully rather than inventing one.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what work, exhibition, ruling, return, survey or study would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in aesthetics: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what case or finding would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real arts occasion — a museum acquisitions committee, a restitution panel, an arts-council funding round, a copyright consultation, a gallery opening or a critics' prize jury — chosen to fit the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete work, object, collection, ruling or funding decision at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Aesthetics and the philosophy of art: beauty and judgement, what art is, taste, class and culture, making, machines and authenticity, museums, money and heritage, and criticism, experience and education.

**Meter.** *Taste*: how strongly a holder favours or rejects each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that philosophers of art, artists, critics, curators, conservators, dealers, funders, copyright officials, educators or audiences actually hold and argue for. Facts (a sale price, a visitor count, a ruling) are not positions; what they mean for art and what should be done are.

**Stance of the skin.** Aesthetics seen from the studio, the gallery, the concert hall, the critic's desk, the classroom and everyday life: disputes are mapped evenly, without assuming that any school, movement, technology or policy is right.

**Boundaries with neighbouring skins.** Aesth owns beauty and art as such. Beauty as a guide to scientific theory stays in Theori, Quanta and Chem and is not repeated here; evolution as biology stays in Bio, so evolutionary aesthetics appears only as an art-theory question (§3.4); mind and consciousness in general go to Nous; meaning and language in general to Lingua; general philosophy (value theory, realism) to Philos; the politics of public monuments is left to Polis; AI and technology in daily life go to Tech, with only AI art, AI training on artworks and AI authorship kept here.

**Carried over from Bio.** Bio had no unheld pole, so nothing is carried over. Aesth has no unheld pole either.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Four: The National Museum Director, The Arts Council Funder, The Heritage Conservator and The Copyright Office Adviser.

**Official and organiser statements first.** On the sensitive topics (cultural appropriation, AI training, restitution, censorship) the official position of the relevant body is quoted (UK government, US Copyright Office and courts, the EU AI Act, the British Museum, the French and German governments, the UN Special Rapporteur). Market figures come from the Art Basel & UBS report, not auction houses.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the works, papers, reports or rulings that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "aes-philosopher":f'<circle cx="32" cy="24" r="14" {F}/><path d="M26 44h12M28 52h8M32 38v6" {F}/>',
 "aes-formalist-critic":f'<rect x="10" y="10" width="44" height="44" {F}/><path d="M10 32h44M32 10v22M22 32v22" {F}/>',
 "aes-conceptual-artist":f'<path d="M14 18h36l-6 30H20z" {F}/><circle cx="32" cy="30" r="4" {F}/><path d="M24 56h16" {F}/>',
 "aes-master-painter":f'<path d="M8 56L40 24M40 24l10-14 4 4-14 10z" {F}/><circle cx="18" cy="18" r="8" {F}/>',
 "aes-sociologist":f'<path d="M8 56h48M14 56V40M26 56V28M38 56V18M50 56V8" {F}/>',
 "aes-evolutionary":f'<path d="M12 54c8-30 32-30 40 0" {F}/><path d="M20 22l6 8 6-14 6 14 6-8" {F}/>',
 "aes-decolonial-curator":f'<path d="M32 6c14 0 22 12 22 26S44 58 32 58 10 46 10 32 18 6 32 6z" {F}/><path d="M22 28h20M22 38h20M32 18v28" {F}/>',
 "aes-museum-director":f'<path d="M6 22L32 8l26 14zM10 22v26M22 22v26M42 22v26M54 22v26M6 54h52" {F}/>',
 "aes-arts-council":f'<circle cx="32" cy="32" r="22" {F}/><path d="M20 38l12-18 12 18M24 32h16" {F}/>',
 "aes-conservator":f'<rect x="12" y="12" width="40" height="40" {F}/><path d="M20 44c6-10 10-4 14-12s8-6 10-12" {F} stroke-dasharray="3 3"/>',
 "aes-copyright-office":f'<circle cx="32" cy="32" r="22" {F}/><path d="M40 24a10 10 0 1 0 0 16" {F}/>',
 "aes-free-expression":f'<path d="M10 16h44v26H30l-12 12V42h-8z" {F}/><path d="M24 26l16 8M40 26L24 34" {F}/>',
 "aes-illustrator":f'<path d="M12 52l6-18 26-26 12 12-26 26zM18 34l12 12" {F}/>',
 "aes-ai-artist":f'<rect x="16" y="16" width="32" height="32" rx="4" {F}/><path d="M24 8v8M40 8v8M24 48v8M40 48v8M8 24h8M8 40h8M48 24h8M48 40h8M26 38l6-12 6 12" {F}/>',
 "aes-pop-critic":f'<circle cx="32" cy="32" r="22" {F}/><circle cx="32" cy="32" r="6" {F}/><path d="M32 10a22 22 0 0 1 22 22" {F}/>',
 "aes-dealer":f'<path d="M8 46l24-30 24 30zM20 46v10M44 46v10" {F}/><circle cx="32" cy="34" r="5" {F}/>',
 "aes-environmental":f'<path d="M6 50l16-22 10 12 8-10 18 20z" {F}/><circle cx="46" cy="16" r="6" {F}/>',
 "aes-educator":f'<path d="M4 24l28-12 28 12-28 12z M14 28v14c0 6 36 6 36 0V28M60 24v16" {F}/>',
 "aes-ethical-critic":f'<path d="M32 8v48M12 18h40M12 18l-7 16h14zM52 18l-7 16h14zM22 56h20" {F}/>',
}
GLYPH_EXTRA = {
 "frame":"M3 3h18v18H3zM7 7h10v10H7z",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "column":"M4 6l8-3 8 3zM6 6v13M10 6v13M14 6v13M18 6v13M3 21h18",
 "chart":"M3 20h18M6 16v-5M11 16V7M16 16v-9",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
}
