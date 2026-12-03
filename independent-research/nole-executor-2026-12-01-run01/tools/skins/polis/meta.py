# Polis skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
import os
META = dict(name="Poliscapades", skin="poliscapades", file_prefix="polis", id_prefix="pol", date="2026", title="Poliscapades",
 key_results=True,
 domain="Politics, law and public policy: elections and representation; courts and constitutions; speech, protest and personal liberty; crime and justice; taxes, trade and welfare; borders, nations and history; and war, peace and the planet",
 meter="conviction",
 about="A map of the arguments about politics and public policy: voter ID, compulsory voting, votes at 16, money in politics, district-drawing and referendums; judicial review, judges' terms, the ECHR, immunity for leaders, emergency powers and sex in equality law; hate-speech law, protest limits, guns, assisted dying and race in admissions; policing, drug laws, prison, the death penalty, the age of criminal responsibility and jury trial; a wealth tax, tariffs, basic income, minimum-wage law, rent control, public debt and central-bank independence; immigration levels, offshore asylum, birthright citizenship, integration, secession, contested monuments and reparations; Ukraine, defence spending, military service, the nuclear ban treaty, the ICC, recognising Palestine and net zero.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of courts (US Supreme Court, UK Supreme Court, Court of Justice of the EU, International Criminal Court), treaties and laws (ICCPR, Rome Statute, TPNW, Canadian Charter and Multiculturalism Act, UK Climate Change Act), governments, NATO, the UN General Assembly and electoral bodies; campaign groups and politicians are labelled as claims. Fast-moving facts carry [Revision] tags checked on 2 December 2026.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of politics and public policy: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study, ruling or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly where no reliable statistic exists.",
            "Quote courts, legislatures, governments, electoral bodies and international bodies in their own published words, and label campaign-group and politician statements as claims.",
            "On sex in equality law, protest bans, guns, assisted dying, race in admissions, policing, the death penalty, offshore asylum, birthright citizenship, secession, monuments, reparations, Ukraine, the ICC and Palestine, give each side's own published wording and reach no verdict.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, rule or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in comparative politics and public law: state each position precisely, cite the rulings, laws and numbers, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a parliamentary committee on an elections bill, a citizens' assembly, a court hearing, a budget round, a town meeting on a statue, or a summit on security.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete bill, ruling, treaty, budget or vote at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Politics, law and public policy as argued in practice: how elections are run and who votes, what courts and constitutions may do, how far speech, protest and personal choices are protected, how crime is policed and punished, specific disputes in tax, trade and welfare, who belongs and how nations face their past, and questions of war, peace and the climate.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance that courts, legislatures, governments, electoral bodies, international organisations, campaigners, scholars or citizens actually hold and publish. Positions are stated in their own words where a text exists; where none does, the pole says so (*Key results* names no text).

**Stance of the skin.** No side is assumed right. Rulings, statutes and treaties are quoted in their own words; campaign groups and politicians are labelled as claims. Sensitive topics are mapped, not ruled on.

**How the framing was derived; guide example seen.** The run's guide carries a one-line Polis entry and a worked example (an economy topic with poles State/Market/Commons, a party-platform archetype and sample ratings). That example was seen before this run (notes/00, incident 3). To avoid anchoring on it, Polis has no three-pole state/market/commons topic and no party platform as an archetype; the economic topics are specific, current disputes (a wealth tax, tariffs, basic income, minimum-wage law, rent control, public debt, central-bank independence), each with its own pole wording drawn from rulings, laws and the research literature. Partisan-leaning views are carried by issue-based citizen archetypes (for example the Rural Small-Town Voter), not parties.

**Boundaries with neighbouring skins.**
- Philos keeps democracy, epistocracy and lottery as theory, political authority, liberty and distributive justice; Polis covers democracy in practice (ID, turnout, districts, referendums) without repeating those topics.
- Praxi keeps voting methods (ranked-choice and other systems as statistics); Polis has no voting-method topic.
- Tech keeps platform speech (Section 230, DSA, deplatforming, government pressure on platforms), digital ID, encryption and police facial recognition as a technology topic; Polis's hate-speech topic is about criminal law, and its policing topic is about police powers in public space generally.
- Voca keeps labour law at work (living wage as an employer duty, gig work, unions); Polis keeps the statutory minimum wage as macro policy.
- Dharma and Fores keep religion–state topics (state privilege for a religion, blasphemy law, conversion); Polis takes Khalistan only as an instance of secession, without religious doctrine.
- Aesth passed monuments to Polis; Lingua passed hate-speech law to Polis.
- Sex (later) keeps sexual and reproductive health, including abortion and gender medicine; Polis keeps legal sex in equality law and assisted dying as legislation.

**Carry-over.** Tech's unheld *Use it freely* pole (police facial recognition) is carried into §3.18 *Policing Public Space* as the pole *Broad powers, every tool* (stop, search and scan freely; use face matching like any other tool). It is held at 88 by The Hardline Security Minister.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics.

**Institutional archetypes.** Seven: The Australian Electoral Official (Australian Electoral Commission), The Council of Europe Lawyer (ECHR), The UN Human Rights Officer (ICCPR), The US Federal Executive Official (executive orders and litigation positions), The IMF Economist, The NATO Defence Planner (Hague Summit Declaration) and The ICC Prosecution Lawyer (Rome Statute).

**Official statements first; claims labelled.** Where a court, legislature or official body has spoken it is quoted. Amnesty International, the CARICOM Reparations Commission and Israeli Prime Minister Netanyahu (as reported by NBC News) are labelled as claims. Fast-moving facts (rulings, bills, elections, wars) carry [Revision] tags checked on 2 December 2026.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "pol-australian-electoral-official":f'<circle cx="32" cy="32" r="22" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "pol-council-of-europe-lawyer":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "pol-un-human-rights-officer":f'<path d="M32 8l24 44H8z" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "pol-us-federal-executive-official":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "pol-imf-economist":f'<path d="M8 32h48M32 8v48" {F}/><circle cx="32" cy="32" r="6" {F}/>',
 "pol-nato-defence-planner":f'<circle cx="32" cy="32" r="22" {F}/><path d="M22 32h20" {F}/>',
 "pol-icc-prosecution-lawyer":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><path d="M22 32h20" {F}/>',
 "pol-rural-small-town-voter":f'<path d="M32 8l24 44H8z" {F}/><path d="M22 32h20" {F}/>',
 "pol-urban-progressive-organiser":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M22 32h20" {F}/>',
 "pol-libertarian-economist":f'<path d="M8 32h48M32 8v48" {F}/><path d="M22 32h20" {F}/>',
 "pol-trade-union-economist":f'<circle cx="32" cy="32" r="22" {F}/><path d="M24 24l16 16M40 24L24 40" {F}/>',
 "pol-national-conservative-writer":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><path d="M24 24l16 16M40 24L24 40" {F}/>',
 "pol-civil-liberties-lawyer":f'<path d="M32 8l24 44H8z" {F}/><path d="M24 24l16 16M40 24L24 40" {F}/>',
 "pol-hardline-security-minister":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M24 24l16 16M40 24L24 40" {F}/>',
 "pol-prison-reform-campaigner":f'<path d="M8 32h48M32 8v48" {F}/><path d="M24 24l16 16M40 24L24 40" {F}/>',
 "pol-refugee-lawyer":f'<circle cx="32" cy="32" r="22" {F}/><path d="M20 40l12-16 12 16" {F}/>',
 "pol-independence-campaigner":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><path d="M20 40l12-16 12 16" {F}/>',
 "pol-unionist-constitutional-lawyer":f'<path d="M32 8l24 44H8z" {F}/><path d="M20 40l12-16 12 16" {F}/>',
 "pol-youth-climate-activist":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M20 40l12-16 12 16" {F}/>',
 "pol-fiscal-hawk":f'<path d="M8 32h48M32 8v48" {F}/><path d="M20 40l12-16 12 16" {F}/>',
 "pol-modern-monetary-theorist":f'<circle cx="32" cy="32" r="22" {F}/><path d="M24 32l6 6 10-12" {F}/>',
 "pol-gun-violence-prevention-advocate":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><path d="M24 32l6 6 10-12" {F}/>',
 "pol-disability-rights-campaigner":f'<path d="M32 8l24 44H8z" {F}/><path d="M24 32l6 6 10-12" {F}/>',
 "pol-right-to-die-campaigner":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M24 32l6 6 10-12" {F}/>',
 "pol-gender-critical-feminist":f'<path d="M8 32h48M32 8v48" {F}/><path d="M24 32l6 6 10-12" {F}/>',
 "pol-trans-rights-advocate":f'<circle cx="32" cy="32" r="22" {F}/><rect x="26" y="26" width="12" height="12" {F}/>',
 "pol-ukrainian-civil-society-advocate":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><rect x="26" y="26" width="12" height="12" {F}/>',
 "pol-realist-foreign-policy-scholar":f'<path d="M32 8l24 44H8z" {F}/><rect x="26" y="26" width="12" height="12" {F}/>',
 "pol-nuclear-disarmament-campaigner":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><rect x="26" y="26" width="12" height="12" {F}/>',
 "pol-palestinian-diplomat":f'<path d="M8 32h48M32 8v48" {F}/><rect x="26" y="26" width="12" height="12" {F}/>',
 "pol-israeli-security-hawk":f'<circle cx="32" cy="32" r="22" {F}/><path d="M32 20v24" {F}/>',
 "pol-caribbean-reparations-advocate":f'<rect x="12" y="12" width="40" height="40" rx="4" {F}/><path d="M32 20v24" {F}/>',
 "pol-swiss-direct-democracy-advocate":f'<path d="M32 8l24 44H8z" {F}/><path d="M32 20v24" {F}/>',
 "pol-voting-rights-lawyer":f'<path d="M32 6l20 8v16c0 14-10 22-20 26-10-4-20-12-20-26V14z" {F}/><path d="M32 20v24" {F}/>',
 "pol-factory-town-worker":f'<path d="M8 32h48M32 8v48" {F}/><path d="M32 20v24" {F}/>',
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
