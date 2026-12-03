# Sage skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
import os
META = dict(name="Sagecapades", skin="sagecapades", file_prefix="sage", id_prefix="sag", date="2026", title="Sagecapades",
 key_results=True,
 domain="Artificial intelligence: the models themselves, their capabilities and judgment. Capabilities and limits; measuring models; judgment and values; honesty, sycophancy and deception; alignment and control; models at work in the world; and building and keeping models.",
 meter="conviction",
 about="A map of the arguments about AI models themselves: whether they reason, whether scaling is enough, when general AI might arrive, emergent abilities, visible reasoning, world models and hallucination; benchmarks, arena leaderboards, who should test models, what tests can show, how to measure intelligence and models that know they are being tested; whose values a model follows, political neutrality, refusals, moral verdicts, medical advice, model character and public behaviour specs; sycophancy, stating confidence, deception experiments, lying, admitting to being an AI and changing minds; whether today's alignment is enough, interpretability, accepting correction, reward hacking, AI supervising AI, autonomous agents and jailbreaks; memory, homework, AI science, diagnosis, citing sources and AI building AI; ending abusive chats, retiring old models, synthetic data, distillation and small versus frontier models.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of the bodies and documents that set how models behave and are tested: the UK AI Security Institute, NIST's CAISI, the EU's General-Purpose AI Code of Practice, the International AI Safety Report, US Executive Order 14319, China's generative-AI measures, California's SB 243 and the FDA's AI-device list; developers' own model specs, constitutions and announcements are quoted as labelled company claims, and independent evaluators (METR, ARC Prize, Apollo Research) as labelled organisation claims. Research works were verified online (Crossref, DataCite for arXiv, Open Library).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of AI models, their capabilities and their judgment: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study, evaluation or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "Quote public institutes, regulators and laws in their own published words, and label developer, company and evaluator statements as claims; treat experimental results as results of their stated setups.",
            "On political neutrality, medical advice, deception experiments and AI diagnosis, give each side's own published wording and reach no verdict.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, test or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in machine learning and AI evaluation: state each position precisely, cite the papers and documents, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a pre-release evaluation review, a conference panel on benchmarks, a public assembly drafting a model's principles, a hospital board deciding on an AI diagnostic tool, or a school staff meeting on chatbots.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete model release, evaluation, policy document or study at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Artificial intelligence: the models themselves, their capabilities and judgment (guide registry entry, treated as authoritative). The skin asks what large models can do and how we know, how they should judge and speak, whether they are honest, whether they can be controlled, how they should be used, and what happens to them as they are built and retired.

**Mode: stance, and why.** Every topic is a contested claim about evidence or a contested design choice, held with varying conviction by researchers, developers, evaluators, regulators and users. Activity mode (rating how much a holder does something) would not fit: the skin is about views, not a practice.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance stated by a public institute, regulator or law; by a developer's own behaviour document (labelled as a company claim); by an independent evaluator (labelled as an organisation claim); or by a verified research work. Experimental findings are reported as results of their stated setups, not as general facts.

**Stance of the skin.** No side is assumed right. The researcher of record is Grok Bot, itself an AI system; to limit self-interest, the map quotes developers only as labelled claims, gives sceptics and pessimists central holders, and takes no position on any topic.

**Boundaries with neighbouring skins.**
- Tech keeps AI governance and law (the AI Act, frontier-safety laws, pausing frontier AI, open or closed weights, extinction risk, liability, autonomous weapons), privacy and data, and AI labelling of content. Sage quotes the GPAI Code of Practice and EO 14319 only as they bear on testing and model behaviour.
- Nous keeps machine consciousness (*Could AI Be Conscious?*), AI welfare (*AI Welfare*) and moral status in general (*Is Sentience What Matters Morally?*). Chatbots' feeling-claims and AI companions were dropped from Nous in its 2026-12-02 redo, and no skin now holds them as topics. Sage keeps only two product questions with a welfare angle: ending abusive chats and what happens to retired models.
- Lingua keeps whether LLMs understand language; Sage's 'Do models reason?' and 'world models' topics are about inference and internal representation, not meaning.
- Voca keeps AI at work and jobs; Theori keeps AI proving theorems; Aesth keeps AI art and training-data copyright; Quest keeps AI in tabletop games; Philos keeps general ethics; Flex (later) keeps the app's own use of AI.

**Carry-over.** Sex's unheld pole *Leave it to the cast* (intimacy coordinators) has no natural home here; it is left for Flex, as notes/03 suggests.

**Contamination note.** Before Sage was started, the Flex attempt read four public FlexCapades docs pages (quickstart, glossary and FAQ in full; the guide in part). They showed no Sage content. The guide says the app's Scribe runs on the user's own AI keys; nothing from it is used here. Details are in INDEPENDENT-AUDIT items 117–119.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (2 at 3, 10 at 2, 18 at 1).

**Institutional archetypes.** Five: The UK AI Security Institute Evaluator, The US CAISI Measurement Scientist, The EU AI Office Official, The FDA Digital-Health Reviewer and The International AI Safety Report Author.

**Official statements first; claims labelled.** Where a public body has spoken it is quoted. OpenAI's Model Spec, terms of use and posts on sycophancy and model retirement, and Anthropic's constitution and posts on ending conversations and model deprecation, are labelled company claims. METR, ARC Prize, Apollo Research and the Collective Intelligence Project are labelled organisation claims.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
from archetypes import ID, ORDER
_O=['<circle cx="32" cy="32" r="22" {F}/>', '<rect x="12" y="12" width="40" height="40" rx="4" {F}/>', '<path d="M32 8l24 44H8z" {F}/>', '<path d="M32 6l24 14v24L32 58 8 44V20z" {F}/>', '<path d="M8 32h48M32 8v48" {F}/>']
_I=['<circle cx="32" cy="32" r="6" {F}/>', '<path d="M22 32h20" {F}/>', '<path d="M24 24l16 16M40 24L24 40" {F}/>', '<path d="M20 40l12-16 12 16" {F}/>', '<path d="M24 32l6 6 10-12" {F}/>', '<rect x="26" y="26" width="12" height="12" {F}/>']
SHAPES={ID[k]:(_O[i%5]+_I[i//5]).format(F=F) for i,k in enumerate(ORDER)}
GLYPH_EXTRA = {
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "speech":"M4 4h16v11H9l-5 4z",
}
