# Meta-Indaba skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
import os
META = dict(name="MetaIndabacapades", skin="metaindabacapades", file_prefix="metaindaba", id_prefix="mid", date="2026", title="MetaIndabacapades",
 key_results=True,
 domain="The Indaba itself: disagreement, consensus and the practice of meeting. Decision rules (consensus, consent, blocks, fallbacks, deadlines); how meetings are run (facilitation, structure, techniques, agendas, discernment, silence); who gets a seat and a voice; dissent inside groups; meeting traditions and their travel (indaba, ubuntu, Quaker business method, sociocracy, holacracy, circles); mediation; and how meetings end.",
 meter="conviction",
 about="A map of the arguments about how people should meet when they disagree: consensus or majority by default, what counts as consensus (unanimity, no formal objection, rough consensus), consent, blocks, fallback votes and deadlines; neutral facilitators, structure and structurelessness, techniques, agendas, discerning the sense of the meeting and silence; random samples, stakeholders or open doors, equal or weighted voice, a seat for the absent and future generations, elders, speaking-time rules and closed doors; devil's advocates, recording dissent, standing aside, psychological safety, groupthink and unshared information; whether the indaba can travel, ubuntu, Quaker discernment for secular groups, sociocracy and holacracy, restorative circles and whether consensus is universal; facilitative or evaluative mediation, interests and values, spoilers, acknowledgement and ripeness; and whether no agreement is failure, agreeing to disagree, constructive ambiguity, package deals, too many meetings and minuting in the room.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of the texts that set meeting rules: Britain Yearly Meeting's Quaker Faith & Practice, the IETF's RFC 7282, the WTO Agreement, the IPCC's Principles, South Africa's 1993 interim Constitution, the Well-being of Future Generations (Wales) Act 2015, Jo Freeman's 'The Tyranny of Structurelessness', and the Earth Negotiations Bulletin and Reuters reports of the COP21 indabas. Sociocracy For All, Seeds for Change and Chatham House are quoted as labelled organisation claims. Research works were verified online (Crossref, OpenAlex abstracts, Open Library).",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of meeting practice, consensus and dissent: bring them together and let them show where they agree and where they do not.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study or document each figure reflects, and name the key texts it rests on; say plainly when no reliable statistic exists.",
            "Quote religious bodies, standards bodies, treaties, governments and organisations in their own published words, and label organisation statements as claims; treat experimental results as results of their stated setups.",
            "On elder authority, borrowing the indaba, ubuntu, whether consensus is universal, including spoilers and acknowledging harm, give each side's own published wording and reach no verdict.",
            "Do not assume that consensus is the right aim: majority rule, recorded dissent and ending without agreement are positions on the map with their own holders.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, test or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in group decision-making, mediation and deliberation research: state each position precisely, cite the studies and documents, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a housing cooperative deciding whether to keep its block rule, a standards working group calling rough consensus, a climate conference's late-night ministerial consultation, a Quaker business meeting, or a mediation between neighbours.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete rule, text, study or public dispute at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** The Indaba itself: disagreement, consensus and the practice of meeting (guide registry entry 'Meta-Indaba', treated as authoritative). The skin asks how groups should decide when they disagree, how meetings should be run, who should get a seat and a voice, how dissent should be treated, what meeting traditions teach and whether they travel, how mediators should work, and how meetings should end.

**Mode: stance, and why.** Every topic is a contested norm of meeting practice or a contested empirical claim about groups, held with varying conviction by clerks, chairs, facilitators, mediators, organisers, researchers and managers. Activity mode (how often a holder does something) was considered, since meeting is a practice, but the disputes are about how meetings should work, not how often people hold them; a stance map fits better. The one frequency topic, too many meetings (§3.40), is framed as a claim.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance stated by a rule text (Quaker Faith & Practice, RFC 7282, the WTO Agreement, the IPCC Principles); by a constitution or statute; by an organisation (labelled as an organisation claim); by a press or bulletin report (marked as reported); or by a verified research work. Experimental findings are reported as results of their stated setups.

**Stance of the skin.** No side is assumed right. In particular the map does not assume that meetings should aim at consensus: majority by default, fallback votes, no blocks, recorded dissent, a united front, 'it breeds groupthink' and 'no agreement can be legitimate' are all held poles with their own holders.

**Boundaries with neighbouring skins.**
- Discourse keeps argument, rhetoric, debate formats, deliberative polls as opinion tools, cross-party dialogue groups and listening; Meta-Indaba keeps decision rules, meeting process, seats and voice, dissent inside a deciding group, meeting traditions, mediation and endings.
- Praxi keeps voting methods; here the vote appears only as an alternative or fallback to consensus.
- Polis keeps law and constitutions; the 1993 Constitution and the Wales Act are quoted only for what they say about reconciliation and long-term voice.
- Philos keeps social-contract and moral theory; ubuntu appears only as a meeting ethic (§3.26).
- Flex keeps how the app runs its own Indaba.

**Carry-over.** Sex's unheld pole *Leave it to the cast* (intimacy coordinators) has no natural home here; it stays for Flex.

**Contamination note: two earlier exposures.** (1) Before this skin was started, the paused Flex attempt read public FlexCapades docs pages that define the app's Indaba as 'a meeting to talk and reach consensus' and 'not a debate'. (2) An inbox entry read earlier in the run revealed that production Meta-Indaba reframes its 'Shared possibilities' cluster onto the Foundation's 'cultivation of shared possibilities'. Neither framing was built around. The map has no 'shared possibilities' topic or category, and consensus is one contested aim among others (see Stance of the skin). The scribe's consensus closing follows the guide's template, not a view of the skin. A reader should still know the researcher had seen both wordings. Details: §5 and PROVENANCE.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (6 at 3, 6 at 2, 11 at 1; 3 central on none).

**Institutional archetypes.** Six: The COP Presidency Negotiation Official, The WTO Council Chair, The IETF Working-Group Chair, The Quaker Yearly Meeting Clerk, The IPCC Plenary Officer and The Future Generations Commission Officer.

**Official statements first; claims labelled.** Where a body has written its rule, it is quoted. Sociocracy For All, Seeds for Change and Chatham House are labelled organisation claims; the IETF is a standards body; the ENB and Reuters COP21 passages were read from search-index text because the sites blocked fetching, and are marked as such.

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
