# Nous skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-01)
import os
META = dict(name="Nouscapades", skin="nouscapades", file_prefix="nous", id_prefix="nous", date="2026", title="Nouscapades",
 key_results=True,
 domain="consciousness and mind: theories of consciousness, machine minds, animal and edge-case minds, self, will and agency, mental health and diagnosis, and altered states, death and neurotechnology",
 meter="awareness",
 about="A map of the live disagreements about consciousness and mind: whether there is a hard problem, which scientific theory is right, whether AI could be conscious or deserves welfare, whether chatbots that say they have feelings should be believed, whether fish and octopuses feel pain, when a fetus could feel pain, whether we have free will, what mental disorders are, whether antidepressants and psychedelics work, whether autism is a difference or a disorder, whether brain death is death and whether we need neurorights. Rate your awareness and meet minds that differ.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-01). Every statistic below was checked online on 2026-12-01; fast-moving figures carry a *[Revision: …]* tag and were re-verified at build time, together with published critiques of headline findings (the Cogitate adversarial collaboration, the IIT 'pseudoscience' letter, covert-awareness testing, the Turing-test study, the serotonin review). Official and organiser sources come first (the RCOG, WHO and OHCHR, the Royal College of Psychiatrists, the TGA, the CDC, UNESCO, the AAN, the EU AI Act, the UK Mental Health Act 2025); company claims (Anthropic, Google, Neuralink, Compass Pathways) are labelled. Each pole carries a *Key results* line naming the works, papers or rulings it rests on (research doc only, no JSON key); the least-certain citations were spot-checked online (see §6). Much of this domain is philosophy: many poles have no reliable statistic, and say so.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the stances recorded on this map of consciousness and mind: bring the holders together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the date or report each figure reflects, and name the key works, trials or rulings it rests on; say plainly when no reliable statistic exists.",
            "On sensitive topics (fetal pain, antidepressants, psychedelics, autism, compulsory treatment, brain death), quote or paraphrase the official position of the body concerned (the RCOG, the Royal College of Psychiatrists, WHO and OHCHR, the TGA, the AAN, the diagnostic manuals) faithfully rather than inventing one, and give no medical advice.",
            "Label claims by companies about their own AI systems or devices as company claims.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what experiment, trial, review or ruling would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful review article in consciousness science and the philosophy of mind: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what evidence would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a consciousness-science conference session, a national bioethics council hearing, a diagnostic-manual revision meeting, an AI-safety regulator's consultation on chatbots, an animal-welfare evidence review or an intensive-care ethics round. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete experiment, patient case, guideline, trial, product or law at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Consciousness and mind: theories of consciousness; machine minds; animal and edge-case minds; self, will and agency; mental health and diagnosis; and altered states, death and neurotechnology.

**Meter.** *Awareness*: how strongly a holder favours or rejects each position. Positive is for, negative is against.

**What counts as a position.** A considered stance that philosophers of mind, consciousness scientists, AI researchers, regulators, animal-sentience scientists, welfare officials, neurologists, bioethics councils, psychiatrists, classification committees, critical-psychiatry and neurodiversity advocates, neurolaw scholars, contemplatives or neurotech founders actually hold and argue for. Facts (a survey result, a trial effect, a prevalence figure, a law) are not positions; what they mean and what should be done are.

**Stance of the skin.** Consciousness seen from the seminar room, the scanner, the AI lab, the farm, the intensive-care unit, the clinic and the courtroom. Disputes are mapped evenly, without assuming that any theory, discipline, company or policy is right. Medical topics are mapped, not advised on.

**Boundaries with neighbouring skins.** Nous owns consciousness, mind, the self, free will, mental disorder and diagnosis, and brain-based technology as questions about minds. Some neighbouring questions stay elsewhere:
- Lingua keeps whether language models *understand language*, linguistic relativity, language and thought, the bilingual advantage and the critical period. Nous asks whether AI could be *conscious*.
- Bio keeps evolution, genetics and biology in general; Nous takes animal minds and sentience.
- Philos gets general metaphysics, epistemology and ethics (realism, moral theory, the meaning of life). Nous keeps free will, personal identity and moral status only as they bear on minds.
- Polis gets law and politics in general (abortion law, assisted dying law, AI regulation as policy). Nous maps the science and the official positions those debates cite.
- Tech gets AI in daily life and work.
- Statistical method stays in Praxi.

**Carried over from Lingua.** Lingua had no unheld pole, so nothing is carried over. Nous has no unheld pole either.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Four: The AI-Safety Regulator, The Animal Welfare Policy Officer, The Bioethics Council Member and The Psychiatric Classification Committee Member.

**Official and organiser statements first.** The six sensitive topics are given in the official bodies' own words:
- fetal pain: the RCOG;
- antidepressants: the Royal College of Psychiatrists;
- psychedelic therapy: the TGA and the FDA;
- autism: the DSM-5-TR and the CDC;
- compulsory treatment: WHO and OHCHR, and the UK Mental Health Act 2025;
- brain death: the AAN consensus guideline.

Company claims about AI and devices are labelled: Anthropic's model welfare work, Google's LaMDA statement, Neuralink's participant counts and Compass Pathways' filing.

**Headline findings and their critiques.** Where a headline finding has a published challenge, both are given:
- the Cogitate results against both IIT and GNWT, and the IIT 'pseudoscience' letter with its rebuttals;
- covert awareness, with its between-site variation;
- the Turing-test study, as evidence of imitation and not of experience;
- the serotonin review, with the replies on efficacy;
- near-death recall, with dying-brain explanations;
- psychedelic trials, with blinding critiques.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the works, papers, trials or rulings that back it, or saying plainly that no single key text was identified.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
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
 "nou-biological-psychiatrist":f'<rect x="18" y="10" width="28" height="44" rx="14" {F}/><path d="M18 32h28" {F}/>',
 "nou-classification-committee":f'<rect x="10" y="10" width="44" height="44" {F}/><path d="M10 25h44M10 40h44M25 10v44M40 10v44" {F}/>',
 "nou-critical-psychiatry":f'<path d="M12 12h40v28H30l-10 10V40h-8z" {F}/><path d="M32 18v10M32 33v1" {F}/>',
 "nou-neurodiversity-advocate":f'<path d="M32 32m-24 0a24 24 0 1 0 48 0a24 24 0 1 0-48 0" {F}/><path d="M14 32c6-10 12 10 18 0s12 10 18 0" {F}/>',
 "nou-neurolaw-scholar":f'<path d="M32 8v48M12 16h40M12 16l-6 14h12zM52 16l-6 14h12z" {F}/><path d="M26 44c0-6 12-6 12 0" {F}/>',
 "nou-contemplative-teacher":f'<circle cx="32" cy="16" r="6" {F}/><path d="M32 22v14M14 50c6-10 30-10 36 0M20 36h24" {F}/>',
 "nou-neurotech-entrepreneur":f'<path d="M22 8v14M42 8v14M16 22h32v10c0 10-8 16-16 16s-16-6-16-16zM32 48v10" {F}/>',
}
GLYPH_EXTRA = {
 "brain":"M12 4C8 4 5 7 5 10c-2 1-2 5 0 6 0 3 3 5 7 5s7-2 7-5c2-1 2-5 0-6 0-3-3-6-7-6zM12 4v17",
 "chart":"M4 20V4M4 20h16M8 16v-5M12 16V8M16 16v-3",
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "speech":"M4 4h16v11H9l-5 4z",
}
