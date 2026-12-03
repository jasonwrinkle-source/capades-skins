# Dance skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Activity skin (guide §4.3): single-shape ratings, one-word meter, scribe/sceneSetter genre and output "story".
import os
META = dict(name="Dancecapades", skin="dancecapades", file_prefix="dance", id_prefix="dan", date="2026", title="Dancecapades",
 key_results=True, shape="activity", s4labels=("Practises","Avoids"),
 domain="Partner dance as a practice: ballroom and Latin (International and American style), swing and Lindy hop, Argentine tango, salsa, bachata and kizomba, West Coast Swing, blues and fusion, and contra and folk dance; leading and following and role choice; consent and floor culture; teaching; events and competition; music; health and injury; and cultural ownership and the dance economy",
 meter="practice",
 about="A map of how people partner-dance: who leads, role names and switching, the cabeceo, saying no, close embrace, aerials on the social floor, unsolicited teaching, codes of conduct and harassment reports, the line of dance, tango music, Lindy hop's sources, salsa timing, bachata and kizomba styles, judging, Jack and Jills, the Olympics, Pro-Am, dress rules for children, dance for Parkinson's, dancing through pain, heels, live bands, heritage listing and who owns a dance. Rate how much you practise each way of dancing and meet dancers who do it differently. It maps practices; it gives no medical advice.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Activity skin: holders rate how strongly they practise or embrace each way of partner dancing. It is grounded in floor practice: rules, codes and heritage texts are quoted in their own published words (WDSF Competition Rules 2026, NDCA rules, ISTD specifications, WSDC registry rules, the Reglamento of the Buenos Aires Mundial de Baile, Argentina's register entry for the Códigos de Milonga, UNESCO decisions, the CDSS Community Culture and Safety Toolkit, the U.S. Center for SafeSport, and festival codes from Herräng, Black Forest Hop, Dunedin and New Year's Swing Fling). Sensitive topics (consent and harassment, gender and roles, cultural ownership, dress rules for children) are flagged and framed from each side's own wording. Health findings come from trials and reviews with their limits stated. Fast-moving items (rules, Olympic status, heritage candidacies) carry a *[Revision: …]* tag. Every Key-results citation was verified online; none is from memory.",
 scribe={"genre":"story","output":"story","explicitness":"none","panel":"story",
  "prompt":{"opening":"Write a story in which the holders on this map of partner-dance practice meet and talk about how and why they dance the way they do, and find where they can meet.",
   "rules":["Stay with the practices on the map; do not introduce topics that are not on it.",
            "Attribute every practice to its holder and show how strongly they keep it; never flatten, soften or invert it.",
            "Let each holder give the reasons for their practice and the statistic behind it, drawn from the skin's research, naming the rule, code, survey or study; say plainly when no reliable statistic exists.",
            "Quote federations, festivals, heritage bodies and safeguarding bodies in their own published words; label marketing as marketing.",
            "Treat consent and harassment, gender and roles, cultural ownership and dress rules for children as sensitive: give each side's own wording and no verdict, and give no medical advice.",
            "Show the meeting points where holders already share a practice and the gaps where they part.",
            "End on the open question: what shared floor, rule or practice would let this group dance together?"],
   "rigor":"At maximum depth, ground every practice in a concrete rule, code, heritage text or study, and show what would change each holder's practice."},
  "phases":[]},
 sceneSetter={"genre":"story","output":"story","explicitness":"none","panel":"story",
  "prompt":{"opening":"Set a story where the holders meet at a real dance occasion: a milonga in Buenos Aires, a Lindy hop camp, a West Coast Swing convention, a contra dance with a live band, a dancesport championship, a salsa congress, a school dance showcase or a dance-for-Parkinson's class. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their practice.","Keep the story neutral and respectful of every style, culture and body: it frames the meeting and gives no medical advice."],
   "rigor":"At maximum depth, ground the setting in a concrete rule, code, tanda, contest or class at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Partner dance as a practice, in seven areas: leading and following; consent and floor culture; styles, music and lineage; learning and teaching; competition and judging; body, health and sound; ownership and money. Styles covered: ballroom and Latin (International and American style), swing and Lindy hop, Argentine tango, salsa, bachata and kizomba, West Coast Swing, blues and fusion, and contra and folk dance.

**Meter.** *Practice*: how strongly a holder practises or embraces each way of dancing or running a floor (positive) or avoids it (negative). Activity skin: one rating set per topic plus intensity; no advocacy/receptivity split and no openness CSV (guide §4.3).

**What counts as a position.** A way of dancing, teaching, organising or judging that dancers, teachers, organisers, federations or heritage bodies actually practise or publish. Rules and codes are quoted as written; studies are evidence about practices, not practices.

**Grounded in floor practice.** Positions come from the documents dancers dance under: federation rule books (WDSF, NDCA, WSDC), teaching-society specifications (ISTD), championship rules (Mundial de Baile), festival codes of conduct (Herräng, Black Forest Hop, Dunedin, New Year's Swing Fling), community toolkits (CDSS) and heritage decisions (UNESCO, Argentina's Ministry of Culture). Dance studies and dance science give context and limits.

**Sensitive topics (flagged).** Gender and roles (§3.1, 3.4, 3.5); consent and harassment (§3.8, 3.9, 3.12, 3.13, 3.26, 3.44, 3.45, 3.46); cultural ownership and appropriation (§3.19, 3.39, 3.40, 3.41); dress rules for children (§3.32). Each is framed from the parties' own published wording, with no verdict.

**Health topics are mapped, never advised on.** Each trial or review is reported with its size and its authors' stated limits (Hackney and Earhart 2009; Verghese et al. 2003, observational; Karkou et al. 2019; Keijsers et al. 2023; Fong Yan et al. 2011). Moore et al. 2015 on high heels is labelled as not specific to dancing.

**Boundaries with neighbouring skins.**
- Fast keeps exercising while fasting and Ramadan athletes; Dance does not repeat them.
- Aesth keeps general art judgement and taste; Dance keeps how partner dance is judged under its own rules.
- Bio keeps the biology of ageing; Dance keeps dance as a health practice.
- Quest (next) is outside Dance's domain.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (8 on 3, 8 on 2, 8 on 1, 3 on none; counts after the six directional topics were added, see below).

**Institutional archetypes.** Five: The Mundial Organiser (Reglamento Tango BA Mundial de Baile 2026), The Folk-Society Organiser (CDSS toolkit), The SafeSport Officer (U.S. Center for SafeSport Code), The Teaching-Society Examiner (ISTD specifications) and The DanceSport Federation Official (WDSF Competition Rules 2026).

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.

**Directional topics (added 2026-12-02, after the freeze).** §3.43–3.48 (*Taking the Lead, Taking the Follow*; *Asking and Being Asked*; *Saying No and Hearing No*; *Close Embrace: Holding and Being Held*; *Lifts and Dips: Basing and Flying*; *Feedback on the Floor*) are directional pairs of the action-map type: `type: "give_receive"` with `give_label` and `receive_label`, rated `{"give": v, "receive": v}` (AGENTS.md, "Directional pair"; BRIEFING_HYPERMAP_TYPES.md, "direction is never contracted"). Give is the part you play toward a partner; receive is the part you welcome from one. The two flanks are rated separately and never averaged. They are added at the end of the file so no existing topic id or §3 number changed. These topics were stopped at the freeze for lack of a storage format; the owner approved the give/receive flank shape on 2026-12-02, after the freeze (see PROVENANCE). They are directional companions to the stance-style topics §3.1, 3.7, 3.8, 3.9, 3.10 and 3.11; those were not edited.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
_C='M32 32m-22 0a22 22 0 1 0 44 0a22 22 0 1 0-44 0'
SHAPES = {
 "dan-milonguero":f'<path d="M22 14a6 6 0 1 0 0.1 0M42 14a6 6 0 1 0 0.1 0M22 22l10 10 10-10M22 22v32M42 22v32" {F}/>',
 "dan-neotango-dj":f'<path d="{_C}M32 32m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0" {F}/>',
 "dan-mundial-organiser":f'<path d="M20 10h24v10a12 12 0 0 1-24 0zM32 32v12M22 54h20M26 44h12" {F}/>',
 "dan-lindy-hop-historian":f'<path d="M14 12h36v40H14zM14 22h36M24 32l12 6-12 6z" {F}/>',
 "dan-black-vernacular-dance-artist":f'<path d="M32 10a6 6 0 1 0 0.1 0M32 18v18M32 36l-12 18M32 36l14 16M32 24l-14-8M32 24l16 4" {F}/>',
 "dan-west-coast-swing-pro":f'<path d="M10 32h44M18 24l-8 8 8 8M46 24l8 8-8 8" {F}/>',
 "dan-salsa-congress-instructor":f'<path d="M14 48l8-32h20l8 32zM24 30h16" {F}/>',
 "dan-cuban-casino-teacher":f'<path d="{_C}M32 10v8M32 46v8M10 32h8M46 32h8" {F}/>',
 "dan-sensual-bachata-instructor":f'<path d="M10 40c8-16 14-16 22 0s14 16 22 0" {F}/>',
 "dan-dominican-bachatero":f'<path d="M20 46a8 8 0 1 0 0.1 0M28 46V14l18-4v28" {F}/>',
 "dan-angolan-kizomba-teacher":f'<path d="M14 20c12 6 24 6 36 0M14 32c12 6 24 6 36 0M14 44c12 6 24 6 36 0" {F}/>',
 "dan-queer-switch-dancer":f'<path d="M14 24h30l-8-8M50 40H20l8 8" {F}/>',
 "dan-contra-caller":f'<path d="M20 24h10l14-10v36L30 40H20z" {F}/>',
 "dan-folk-society-organiser":f'<path d="M10 54V30l22-16 22 16v24M24 54V40h16v14" {F}/>',
 "dan-consent-educator":f'<path d="M14 28h36v16H14zM22 36h20" {F}/>',
 "dan-swing-festival-organiser":f'<path d="M12 54h40M16 54V28M48 54V28M12 28l20-16 20 16" {F}/>',
 "dan-safesport-officer":f'<path d="M32 8l20 8v14c0 12-8 20-20 26-12-6-20-14-20-26V16z" {F}/>',
 "dan-tea-dance-regular":f'<path d="M14 26h30v14a12 12 0 0 1-30 0zM44 30h6a4 4 0 0 1 0 8h-6M20 12v6M30 12v6" {F}/>',
 "dan-teaching-society-examiner":f'<path d="M32 10l22 10-22 10-22-10zM18 24v14c8 6 20 6 28 0V24" {F}/>',
 "dan-pro-am-studio-teacher":f'<path d="M12 54V14h40v40M12 24h40M24 54V34h16v20" {F}/>',
 "dan-dancesport-federation-official":f'<path d="M20 20m-8 0a8 8 0 1 0 16 0a8 8 0 1 0-16 0M44 20m-8 0a8 8 0 1 0 16 0a8 8 0 1 0-16 0M32 36m-8 0a8 8 0 1 0 16 0a8 8 0 1 0-16 0" {F}/>',
 "dan-amateur-ballroom-competitor":f'<path d="M32 10l6 14h14l-11 9 4 15-13-9-13 9 4-15-11-9h14z" {F}/>',
 "dan-schools-dance-teacher":f'<path d="M12 18h40v26H12zM24 54l8-10 8 10" {F}/>',
 "dan-dance-for-parkinsons-teacher":f'<path d="M32 56s-20-12-20-28a10 10 0 0 1 20-4 10 10 0 0 1 20 4c0 16-20 28-20 28z" {F}/>',
 "dan-dance-physiotherapist":f'<path d="M26 10h12v16h16v12H38v16H26V38H10V26h16z" {F}/>',
 "dan-casual-social-dancer":f'<path d="{_C}M22 26h2M40 26h2M22 38c6 6 14 6 20 0" {F}/>',
 "dan-dance-studies-scholar":f'<path d="M12 16c8-4 14-4 20 2 6-6 12-6 20-2v34c-8-4-14-4-20 2-6-6-12-6-20-2zM32 18v34" {F}/>',
}
GLYPH_EXTRA = {
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "speech":"M4 4h16v11H9l-5 4z",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "swirl":"M12 12m-2 0a2 2 0 1 0 4 0a5 5 0 1 0-10 0a8 8 0 1 0 16 0",
 "globe":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12h18M12 3c-4 5-4 13 0 18M12 3c4 5 4 13 0 18",
 "music":"M9 18a3 3 0 1 1-3-3h3V5l10-2v12a3 3 0 1 1-3-3h3",
 "check":"M4 12l5 5L20 6",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "shoe":"M3 17h18v2H3zM3 17V9l5 1 4 4h6a3 3 0 0 1 3 3",
}
