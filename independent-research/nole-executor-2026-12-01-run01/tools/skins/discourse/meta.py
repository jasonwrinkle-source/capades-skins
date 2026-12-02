# Discourse skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
import os
META = dict(name="Discoursecapades", skin="discoursecapades", file_prefix="discourse", id_prefix="dsc", date="2026", title="Discoursecapades",
 key_results=True,
 domain="Dialogue: rhetoric, argument and public discussion. Persuasion and rhetoric; the craft of argument; debate as a format; civility, tone and calling out; facts, corrections and truth-telling; deliberation and talking across divides; and discussion in institutions and online.",
 meter="conviction",
 about="A map of the arguments about how people should argue in public: whether rhetoric serves truth, emotional appeals, stories versus statistics, speaking to the other side's values, judging the speaker, arguing to win or to find truth, and repetition; steelmanning, naming fallacies, the burden of proof, answering every bad claim, admitting error and humility; the argument culture, arguing both sides, fast technical debate, debating cranks, TV election debates, who runs them and live fact-checking; civility, ridicule, calling out or in, cancel culture, content warnings, politics at the family table and heckling; whether corrections work, fact-check ratings, balance versus due weight, calling a lie a lie, sanctioning political lies and experts speaking with one voice; deliberative polls, group polarisation, long conversations, cross-party dialogue, seeking out the other side and listening first; university neutrality, teaching controversial issues, comment sections, pile-ons and arguing with strangers online.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of the texts that set norms for public argument: Aristotle's Rhetoric and Plato's Gorgias, Mill's On Liberty, the University of Chicago's free-expression and Kalven reports, the UK Department for Education's guidance on political impartiality in schools, the BBC's impartiality guidelines, the International Fact-Checking Network's code, the Commission on Presidential Debates and the Welsh Government's page on the 2026 Senedd accountability Act. Organisations (FIRE, Braver Angels, the Stanford Deliberative Democracy Lab, the National Speech & Debate Association) are quoted as labelled organisation claims. Research works were verified online (Crossref, OpenAlex abstracts, Open Library).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of rhetoric, argument and public discussion: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study or document each figure reflects, and name the key texts it rests on; say plainly when no reliable statistic exists.",
            "Quote universities, broadcasters, governments and codes in their own published words, and label organisation statements as claims; treat experimental results as results of their stated setups.",
            "On civility, cancel culture, content warnings, heckling, balance, sanctioning political lies, university stances and teaching controversial issues, give each side's own published wording and reach no verdict.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, test or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in argumentation and communication research: state each position precisely, cite the studies and documents, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a university deciding whether to issue a statement, a newsroom style meeting, a school staff meeting on teaching a divisive issue, a commission planning a televised candidates' forum, or a town-hall dialogue workshop.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete guideline, code, study or public dispute at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Dialogue: rhetoric, argument and public discussion (guide registry entry 'Discourse', treated as authoritative). The skin asks how people should try to persuade, how they should argue, what debate formats do, what tone public argument owes, how facts and corrections should be handled, what structured deliberation achieves, and how institutions and online spaces should host discussion.

**Mode: stance, and why.** Every topic is a contested norm or a contested empirical claim about public argument, held with varying conviction by teachers, debaters, journalists, researchers, organisers, officials and ordinary users. Activity mode (rating how much a holder does something) was considered, since arguing is a practice, but the disputes here are about what good practice is, not how often people do it; a stance map fits better.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance stated by a classical text (Aristotle, Plato, Mill, in public-domain translations); by a university, broadcaster, government or code of practice; by an organisation (labelled as an organisation claim); or by a verified research work. Experimental findings are reported as results of their stated setups.

**Stance of the skin.** No side is assumed right. The map does not assume that public discussion should aim at consensus, at victory or at clarified disagreement; those aims are themselves on the map (the argument culture, deliberative polls, cross-party dialogue).

**Boundaries with neighbouring skins.**
- Lingua keeps language structure and use (dialects, slurs, accent bias, plain language, prescriptivism); Discourse keeps how arguments are made and received.
- Philos keeps logic and epistemology as theory (peer disagreement, testimony, justification); Discourse keeps the practice (steelmanning, burden of proof in public disputes, naming fallacies).
- Polis keeps speech law (hate-speech law, protest limits) and election law; Discourse keeps norms of public argument. The one legal topic, sanctioning political lies (§3.32), is about the Welsh 2026 Act, which Polis did not cover, and is framed as a norm of truthful public argument.
- Tech keeps platform moderation law, fact-checks versus community notes on platforms, polarisation experiments on feeds and misinformation design; Discourse keeps journalistic fact-checking, whether corrections work, comment sections and pile-ons as norms.
- Sage keeps AI models persuading people (Costello 2024); Meta-Indaba (later) keeps consensus versus majority, facilitation, who gets a seat and dissent; Praxi keeps voting methods; Flex keeps in-app discussion features.

**Carry-over.** Sex's unheld pole *Leave it to the cast* (intimacy coordinators) has no natural home here; it is left for Flex.

**Contamination note.** Before Discourse was started, the paused Flex attempt read four public FlexCapades docs pages (quickstart, glossary and FAQ in full; the guide in part). They define the app's Indaba as 'a meeting to talk and reach consensus' and 'not a debate', and Circle Minus as the app's disagreement view; the Scribe rules in the build guide also ask for consensus-seeking, not debate. This skin was not built around that framing: debate is treated as a contested format with defenders (the Agonist Political Theorist is central on 'clash sharpens thinking'; the Public Forum Debate Coach and Circuit Policy Debater are central on switch-side and technical debate), and the scribe's consensus closing follows the guide's template, not a view of the skin. The Tannen topic (§3.14) is a standard topic in the literature, but a reader should know the researcher had seen the app's wording. Details: INDEPENDENT-AUDIT items 117–119 and 124.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (1 at 3, 12 at 2, 17 at 1).

**Institutional archetypes.** Six: The BBC Editorial Standards Adviser, The IFCN Signatory Fact-Checker, The University Free-Expression Officer, The DfE Schools Guidance Official, The Debate Commission Official and The Senedd Standards Official.

**Official statements first; claims labelled.** Where a public body has spoken it is quoted. FIRE, Braver Angels, the Stanford Deliberative Democracy Lab, the National Speech & Debate Association, the IFCN and the Commission on Presidential Debates are labelled organisation claims.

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
 "speech":"M4 4h16v11H9l-5 4z",
 "check":"M4 12l5 5L20 6",
}
