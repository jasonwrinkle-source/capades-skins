# Philos skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01/02)
import os
META = dict(name="Philoscapades", skin="philoscapades", file_prefix="philos", id_prefix="phi", date="2026", title="Philoscapades",
 key_results=True,
 domain="philosophy: metaphysical worldviews and normative frameworks — reality and being, God and ultimate questions, knowledge and inquiry, right and wrong, the foundations of morality, justice and the state, and the good life and death",
 meter="conviction",
 about="A map of the big disagreements in philosophy: whether questions about what exists have deep answers, what properties, time, causes and laws are, whether God exists and what to make of evil, whether we can know the external world or trust testimony, which moral theory is right, whether there are moral facts, how much we owe the poor and the future, what justice, liberty and democracy require, and what makes a life go well, whether death is bad and whether life has meaning. Rate your conviction and meet minds that differ.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01/02). Every statistic below was checked online; the 2020 PhilPapers Survey figures were read from the survey's own results page (only questions not already used in Theori or Nous). Fast-moving figures (World Bank poverty, Giving What We Can pledgers, the EEF Philosophy for Children trials) carry a *[Revision: …]* tag and were re-verified at build time. Official and organiser sources are quoted in their own words: the Catholic Church (*Dei Filius*, *Fides et Ratio*, the Catechism), the UN Declaration on Future Generations, the Wales Future Generations Act, the French philosophy programme, UNESCO, the EEF, the OECD, Pew, Gallup and the World Bank. Each pole ends with a *Key results* line; every citation in those lines was verified online (Crossref records for articles, Open Library or Crossref for books, publisher or official pages for the rest) — none is from memory. Headline claims are paired with a published critique. Much of this domain is argument, not measurement: many poles have no reliable statistic, and say so.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the stances recorded on this map of philosophy: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the survey or report each figure reflects, and name the key works it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "On religion, quote or paraphrase the official teaching of the body concerned faithfully rather than inventing one, and treat theism, atheism and agnosticism with equal seriousness.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what argument, evidence or shared practice would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in philosophy: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a university philosophy seminar, a national ethics council hearing on future generations, an interfaith and secular panel on God and evil, an examinations board review of the philosophy syllabus, a citizens' assembly on justice, or a late-night conversation about meaning and death. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete text, thought experiment, case, policy or teaching at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Philosophy as worldviews and frameworks: reality and being; God and ultimate questions; knowledge and inquiry; right and wrong; the foundations of morality; justice and the state; and the good life and death.

**Meter.** *Conviction*: how strongly a holder favours or rejects each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that metaphysicians, philosophers of religion, theologians, epistemologists, sceptics, moral and political philosophers, existentialists, comparative philosophers, ethics councils or curriculum bodies actually hold and argue for. Survey results and facts (a poll, a trial, a poverty count) are not positions; what they mean is.

**Stance of the skin.** Philosophy seen from the seminar room, the pulpit, the ethics council and the classroom. Disputes are mapped evenly, without assuming that any tradition, theory or religion is right; theism, atheism and agnosticism get equal weight.

**Boundaries with neighbouring skins.**
- Nous keeps consciousness (*The Hard Problem*, *Leading Scientific Theories*, *Panpsychism*), *Free Will*, *Personal Identity* and moral status (*Is Sentience What Matters Morally?*, animals, AI). Physicalism is now covered inside the hard problem and panpsychism; introspection and brain death were dropped from Nous in its 2026-12-02 redo and no skin now holds them as topics. Philos does not repeat them.
- Theori keeps mathematical objects (Platonism about numbers); Philos asks about properties and universals.
- Quanta keeps whether physics shows time flows, determinism, fine-tuning and the beginning of the universe; Philos asks the metaphysics of which times exist and why there is anything.
- Aesth keeps beauty, art and aesthetic testimony; Lingua keeps meaning and reference.
- Polis keeps law, policy and political economy; Philos keeps political philosophy as theory.
- Fores and Dharma keep faith-internal disputes; Philos treats God as a philosophical question.
- Praxi keeps probability and statistical method.

**Carried over from Nous.** Nous had no unheld pole, so nothing is carried over.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Three: The Religious-Body Representative, The Philosophy Curriculum Regulator and The National Ethics Council Member.

**Official and organiser statements first.** Religion is given in the Church's own words (*Dei Filius*, *Fides et Ratio*, Catechism §2373); future generations in the UN Declaration and the Wales Act; philosophy in schools in the French programme, UNESCO and the EEF reports; poverty in the World Bank's figures; giving in GWWC's own (organiser) count.

**Headline claims and their critiques.** Each headline claim is paired with a published critique, for example: Singer's demanding duty with Wolf's 'Moral Saints'; longtermism with Thorstad (2023); the 42-country trolley study with Claessens et al.'s reanalysis; the experience machine with De Brigard's status-quo reversal; Benatar with Harman; Street's debunking with Enoch and FitzPatrick; Rawls with Nozick and Cohen; epistocracy with Estlund; the first P4C trial with the null effectiveness trial.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the works that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "phi-humean-metaphysician":f'<circle cx="14" cy="32" r="6" {F}/><circle cx="32" cy="32" r="6" {F}/><circle cx="50" cy="32" r="6" {F}/><path d="M20 32h6M38 32h6" {F}/>',
 "phi-neo-aristotelian":f'<path d="M32 8l20 12v24L32 56 12 44V20z" {F}/><circle cx="32" cy="32" r="8" {F}/>',
 "phi-platonist-rationalist":f'<path d="M32 8l22 40H10z" {F}/><circle cx="32" cy="36" r="5" {F}/>',
 "phi-philosopher-of-religion":f'<path d="M32 6v52M18 20h28" {F}/><circle cx="32" cy="20" r="4" {F}/>',
 "phi-naturalist-atheist":f'<circle cx="32" cy="32" r="22" {F}/><path d="M16 48L48 16" {F}/>',
 "phi-religious-body-representative":f'<path d="M10 54V28l22-18 22 18v26z" {F}/><path d="M32 22v20M24 30h16" {F}/>',
 "phi-pyrrhonian-sceptic":f'<path d="M32 8v48M14 22h36M14 22l-6 14h12zM50 22l-6 14h12z" {F}/>',
 "phi-reliabilist-epistemologist":f'<path d="M8 32c8-12 40-12 48 0-8 12-40 12-48 0z" {F}/><circle cx="32" cy="32" r="6" {F}/><path d="M28 32l3 3 6-6" {F}/>',
 "phi-curriculum-regulator":f'<path d="M6 24l26-12 26 12-26 12z" {F}/><path d="M16 29v12c8 6 24 6 32 0V29M58 24v14" {F}/>',
 "phi-effective-altruist":f'<path d="M32 54s-20-12-20-28a10 10 0 0 1 20-4 10 10 0 0 1 20 4c0 16-20 28-20 28z" {F}/><path d="M24 30h16M32 22v16" {F}/>',
 "phi-kantian":f'<rect x="14" y="10" width="36" height="44" rx="2" {F}/><path d="M22 22h20M22 32h20M22 42h12" {F}/>',
 "phi-virtue-ethicist":f'<path d="M32 56V30M32 30c-12 0-18-8-18-18 10 0 18 6 18 18zM32 36c10 0 16-6 16-16-10 0-16 6-16 16z" {F}/>',
 "phi-moral-anti-realist":f'<path d="M12 12h40v28H30l-10 10V40h-8z" {F}/><path d="M24 26h16" {F}/>',
 "phi-ethics-council-member":f'<circle cx="20" cy="22" r="6" {F}/><circle cx="44" cy="22" r="6" {F}/><circle cx="32" cy="18" r="6" {F}/><path d="M8 52c2-12 22-14 24-14s22 2 24 14" {F}/>',
 "phi-rawlsian-liberal":f'<path d="M32 8v48M12 18h40M12 18l-6 16h12zM52 18l-6 16h12z" {F}/><rect x="24" y="44" width="16" height="8" {F}/>',
 "phi-libertarian":f'<path d="M20 28V20a12 12 0 0 1 24 0" {F}/><rect x="14" y="28" width="36" height="26" rx="3" {F}/>',
 "phi-comparative-philosopher":f'<circle cx="32" cy="32" r="22" {F}/><path d="M32 10a11 11 0 0 1 0 22 11 11 0 0 0 0 22" {F}/>',
 "phi-existentialist":f'<circle cx="32" cy="20" r="8" {F}/><path d="M32 28v16M20 58l12-14 12 14M18 36h28" {F}/>',
}
GLYPH_EXTRA = {
 "check":"M4 12l5 5L20 6",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "column":"M4 6l8-3 8 3zM6 6v13M10 6v13M14 6v13M18 6v13M3 21h18",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "dna":"M7 3c0 6 10 6 10 12S7 21 7 21M17 3c0 6-10 6-10 12s10 6 10 6M8 7h8M8 17h8",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "globe":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12h18M12 3c-4 5-4 13 0 18M12 3c4 5 4 13 0 18",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "hole":"M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0M3 12c2-5 16-5 18 0M3 12c2 5 16 5 18 0",
 "infinity":"M12 12c-2-3-6-4-8-2s0 6 3 5 3-2 5-3 3-4 6-5 5 3 3 5-6 1-8-2",
 "lambda":"M7 4l10 16M12 11l-5 9",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "speech":"M4 4h16v11H9l-5 4z",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
 "venn":"M9 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0M15 12m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0",
 "vote":"M4 12l5 5L20 6M3 21h18",
}
