# Voca skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Stance skin: advocacy/receptivity shape (openness in CSV); scribe and sceneSetter genre "discussion".
import os
META = dict(name="Vocacapades", skin="vocacapades", file_prefix="voca", id_prefix="voc", date="2026", title="Vocacapades",
 key_results=True,
 domain="Work and vocation: meaning and calling; careers and training; time, place and health at work; pay and contracts; voice and power; fairness and inclusion; and machines and the future of work",
 meter="conviction",
 about="A map of the arguments about work: whether it is a job, a career or a calling, whether to follow your passion, whether many jobs are pointless, whether lying flat is a boundary or a failure, degrees or skills, apprenticeships, unpaid internships, career breaks, licensing and retirement age, the office or home, the four-day week, long hours, the right to disconnect, burnout and wellness programmes, pay transparency, the gender pay gap, executive pay, tipping, gig work, noncompetes and living wages, unions, strikes, workers on boards, monitoring, whistleblowing and politics at work, DEI and diversity training, leave for fathers, disability accommodation, unpaid care and harassment, and AI, hiring algorithms, automation, side hustles and a post-work future. Rate your conviction on each view and meet those who see it differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Positions are quoted in the words of the bodies that set the rules of work: the ILO's Declaration of Philadelphia and Conventions, the International Court of Justice's 2026 opinion on the right to strike, WHO's burnout definition and the WHO/ILO long-hours estimates, EU directives on working time, work-life balance, whistleblowers, pay transparency and platform work, US federal texts (DOL fact sheets, the FTC's 2025 noncompete decision, Executive Order 14173, EEOC guidance), New York City's hiring-algorithm law, Australia's right to disconnect, GOV.UK on apprenticeships, and papal encyclicals on labour. Company and organisation claims (Amazon, Gallup, Microsoft, 4 Day Week Global, Basecamp) are labelled as claims. Research on work is cited from works verified online.",
 scribe={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Write an informed round-table conversation among the holders on this map of work and vocation: bring them together to find where they can agree.",
   "rules":["Explore the principles, rationale, trade-offs and implications of each stance in depth, without introducing topics that are not on the map.",
            "Attribute every position to its holder and state the strength with which it is held; never flatten, soften or invert an affirmed stance.",
            "For each position, list the reasons and the statistics that back it, drawn from the skin's research, with the study, survey or document each figure reflects, and name the key texts it rests on together with the published critique; say plainly when no reliable statistic exists.",
            "Quote laws, regulators, courts, international bodies and churches in their own published words, and label company and organisation figures as claims.",
            "On DEI and diversity training, the gender pay gap, politics at work, disability accommodation and harassment, give each side's official or primary wording and its critics, and do not take a side.",
            "Name the meeting points where holders already agree and the gaps where they part, ordering topics by the holders' receptivity.",
            "Close with the open question: what evidence, rule or shared experience would it take for this group to reach consensus?"],
   "rigor":"At maximum depth, write at the standard of a careful survey article in labour studies: state each position precisely, cite the numbers and their sources, give its strongest objection, and show what would move each holder."},
  "phases":[]},
 sceneSetter={"genre":"discussion","output":"discussion","explicitness":"none","panel":"discussion",
  "prompt":{"opening":"Set a scene where the holders on this map meet over a real occasion: a company town hall on a return-to-office mandate, a union bargaining session, a school careers fair, a tripartite ILO meeting, a parliamentary hearing on platform work, or an HR conference panel. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their stance.","Keep the scene neutral: it frames the meeting, it does not decide it."],
   "rigor":"At maximum depth, ground the setting in a concrete law, ruling, policy, memo or trial at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Work and vocation: what work is for and how people relate to it, how careers start and change, how working time, place and health are organised, how pay and contracts are set, how workers gain voice, how fairness and inclusion are pursued at work, and how machines are changing work.

**Meter.** *Conviction*: how strongly a holder affirms or rejects each position. Positive is for, negative is against. Openness (0–100) says how open the holder is on the topic.

**What counts as a position.** A stance that workers, employers, unions, professions, regulators, courts, international bodies, churches or researchers actually hold and publish about work. Survey and trial figures are evidence about positions, not positions.

**Stance of the skin.** Work seen from the shop floor, the office, the app, the boardroom, the union hall, the regulator's desk and the pulpit. No side of employer–worker disputes is assumed right. Rules are quoted in their own words, and where official texts conflict they are given side by side (for example the ICJ majority and Judge Tomka's dissent on strikes; Executive Order 14173 and EEOC guidance beside the European Commission's diversity charters). Company and organisation figures are labelled as claims.

**Boundaries with neighbouring skins.**
- Polis keeps political economy as policy: tax, welfare, universal basic income, minimum-wage law as macro policy and trade. Voca keeps what employers and workers owe each other (living wage, tipping, gig status).
- Tech (next) keeps AI governance, privacy and digital life in general. Voca keeps AI as it meets jobs and hiring (§3.39–3.41) and workplace monitoring (§3.30).
- Mental health as a field (diagnosis, treatment) was dropped from Nous in its 2026-12-02 redo, and no skin now holds it as a topic; Voca keeps burnout and wellness as workplace questions.
- Fores and Dharma keep religious doctrine; Voca quotes papal encyclicals only on work.
- Fast, Dance and Quest keep their activities; no topic repeats them.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (2 at 3, 13 at 2, 12 at 1).

**Institutional archetypes.** Three: The ILO Standards Officer (ILO Constitution, Declaration of Philadelphia, Conventions 87 and 190), The EU Employment Policy Officer (the Working Time, Work-Life Balance, Whistleblower, Pay Transparency and Platform Work Directives) and The US Federal Employment Official (DOL fact sheets, the FTC's 2025 noncompete decision, Executive Order 14173, EEOC guidance).

**Official statements first; company claims labelled.** Where an official body has spoken it is quoted. Amazon's return-to-office memo, Basecamp's politics ban, Gallup's engagement figures, Microsoft's AI-use survey and 4 Day Week Global's results are labelled as company or organisation claims.

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
SHAPES = {
 "voc-vocational-chaplain":f'<path d="M32 8v48M22 20h20" {F}/><circle cx="32" cy="44" r="8" {F}/>',
 "voc-school-careers-adviser":f'<path d="M8 24l24-12 24 12-24 12zM18 30v12c8 6 20 6 28 0V30" {F}/>',
 "voc-still-working-septuagenarian":f'<circle cx="32" cy="32" r="22" {F}/><path d="M32 18v14l10 8" {F}/>',
 "voc-post-work-writer":f'<path d="M14 50l30-30 6 6-30 30H14zM40 18l6 6" {F}/>',
 "voc-lying-flat-graduate":f'<path d="M8 44h48M12 44V34h40v10M16 34c0-6 8-6 8 0" {F}/>',
 "voc-family-business-owner":f'<path d="M10 54V26l22-14 22 14v28zM24 54V38h16v16" {F}/>',
 "voc-master-electrician":f'<path d="M36 6L18 36h14l-4 22 18-30H32z" {F}/>',
 "voc-ai-forward-analyst":f'<rect x="16" y="16" width="32" height="32" {F}/><path d="M24 8v8M40 8v8M24 48v8M40 48v8M8 24h8M8 40h8M48 24h8M48 40h8" {F}/>',
 "voc-working-parent-advocate":f'<circle cx="24" cy="20" r="6" {F}/><circle cx="42" cy="28" r="4" {F}/><path d="M14 54c0-12 4-20 10-20s10 8 10 20M36 54c0-8 2-14 6-14s6 6 6 14" {F}/>',
 "voc-remote-first-developer":f'<path d="M10 16h44v28H10zM4 50h56M24 26l-6 6 6 6M40 26l6 6-6 6" {F}/>',
 "voc-organisational-psychologist":f'<circle cx="32" cy="26" r="16" {F}/><path d="M26 42v12h12V42M26 26a6 6 0 0 1 12 0c0 4-6 4-6 8" {F}/>',
 "voc-startup-founder":f'<path d="M32 6c10 8 12 22 8 34H24c-4-12-2-26 8-34zM24 40l-8 10h8M40 40l8 10h-8M28 50l4 8 4-8" {F}/>',
 "voc-corporate-ceo":f'<path d="M12 56V12h40v44M20 20h8M36 20h8M20 30h8M36 30h8M20 40h8M36 40h8M28 56v-8h8v8" {F}/>',
 "voc-hr-director":f'<rect x="12" y="10" width="40" height="44" {F}/><path d="M22 6h20v8H22zM20 26h24M20 36h24M20 46h14" {F}/>',
 "voc-occupational-physician":f'<path d="M26 10h12v16h16v12H38v16H26V38H10V26h16z" {F}/>',
 "voc-labour-economist":f'<path d="M8 56h48M14 48V36M26 48V24M38 48V30M50 48V14" {F}/>',
 "voc-restaurant-server":f'<path d="M10 40h44M14 40c0-12 8-20 18-20s18 8 18 20M32 14v6M8 46h48" {F}/>',
 "voc-rideshare-driver":f'<path d="M10 42V32l6-12h32l6 12v10zM10 42h44" {F}/><circle cx="20" cy="44" r="5" {F}/><circle cx="44" cy="44" r="5" {F}/>',
 "voc-catholic-social-ethicist":f'<path d="M32 6v24M22 14h20" {F}/><path d="M14 56c0-12 8-20 18-20s18 8 18 20M24 46h16" {F}/>',
 "voc-union-organiser":f'<path d="M20 56V30M44 56V30M14 30h36M20 30c0-12 24-12 24 0M26 18V8M38 18V8" {F}/>',
 "voc-whistleblower-advocate":f'<path d="M12 28h10l20-14v36L22 36H12zM48 24c4 4 4 12 0 16M54 18c8 8 8 20 0 28" {F}/>',
 "voc-dei-officer":f'<circle cx="24" cy="28" r="14" {F}/><circle cx="40" cy="28" r="14" {F}/><circle cx="32" cy="42" r="14" {F}/>',
 "voc-merit-hiring-advocate":f'<path d="M32 8l6 14 16 2-12 10 4 16-14-8-14 8 4-16-12-10 16-2z" {F}/>',
 "voc-disability-employment-advocate":f'<circle cx="30" cy="12" r="5" {F}/><path d="M30 18v16h14l6 14M30 26h12" {F}/><path d="M24 30a14 14 0 1 0 16 18" {F}/>',
 "voc-ilo-standards-officer":f'<circle cx="32" cy="32" r="22" {F}/><path d="M10 32h44M32 10c-8 8-8 36 0 44M32 10c8 8 8 36 0 44M18 18l28 28" {F}/>',
 "voc-eu-employment-policy-officer":f'<circle cx="32" cy="32" r="20" {F}/><path d="M32 14l2 4h4l-3 3 1 4-4-2-4 2 1-4-3-3h4zM32 40l2 4h4l-3 3 1 4-4-2-4 2 1-4-3-3h4z" {F}/>',
 "voc-us-federal-employment-official":f'<path d="M8 56h48M12 50h40M16 50V26M26 50V26M38 50V26M48 50V26M8 26h48L32 10z" {F}/>',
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
