# Quest skin metadata and fixed research sections (Nole / Grok Bot independent run, 2026-12-02)
# Activity skin (guide §4.3): single-shape ratings, one-word meter, scribe/sceneSetter genre and output "story".
import os
META = dict(name="Questcapades", skin="questcapades", file_prefix="quest", id_prefix="que", date="2026", title="Questcapades",
 key_results=True, shape="activity", s4labels=("Practises","Avoids"),
 domain="Tabletop roleplaying games as a practice: GM styles and table roles; rules weight and play cultures (old-school, narrative, traditional); campaign formats; safety tools and table culture; actual play and streaming; publishing, open licences and crowdfunding; AI in design and play; representation, sensitivity reading and accessibility; therapy and schools; paid GMs, organised play, online and in-person play",
 meter="practice",
 about="A map of how people play tabletop roleplaying games: who has the final say, fudging dice, sandbox or story, GMless games, the forever GM, rules-heavy or rules-light, OSR, narrative and trad play, character death, session zero, open tables, solo play, the X-Card, lines and veils, content warnings, codes of conduct, dark themes, actual play, open licences after the 2023 OGL episode, crowdfunding, AI art and AI GMs, species and lineage, sensitivity reading, accessibility, therapy, paid GMs, organised play and online play. Rate how much you practise each way of playing and meet players who do it differently.",
 intro="Independent whole-cloth research (Nole / Grok Bot run, 2026-12-02). Activity skin: holders rate how strongly they practise or embrace each way of playing, running, publishing or hosting tabletop roleplaying games. It is grounded in play culture: licences and publisher statements are quoted in their own published words (Wizards of the Coast on OGL 1.0a, Creative Commons, SRD 5.2 and AI; Paizo on ORC, the remaster and AI; Blades in the Dark, Fate and Dungeon World licences), as are organised-play rules (Paizo Organized Play Code of Conduct, Pathfinder Society Guide, D&D Adventurers League DM's Guide), convention policies (Gen Con) and safety-tool texts (the X-Card, the TTRPG Safety Toolkit, Daggerheart's session-zero page, Level Up). Company and executive claims (Roll20, StartPlaying, Hasbro's CEO, Wyrmworks) are labelled as claims. Sensitive topics (safety tools, harassment, dark and sexual content, AI, race and representation) are flagged and framed from each side's own wording. Fast-moving items carry a *[Revision: …]* tag. Every Key-results citation was verified online; none is from memory.",
 scribe={"genre":"story","output":"story","explicitness":"none","panel":"story",
  "prompt":{"opening":"Write a story in which the holders on this map of tabletop roleplaying practice meet and talk about how and why they play the way they do, and find where they can meet.",
   "rules":["Stay with the practices on the map; do not introduce topics that are not on it.",
            "Attribute every practice to its holder and show how strongly they keep it; never flatten, soften or invert it.",
            "Let each holder give the reasons for their practice and the statistic behind it, drawn from the skin's research, naming the licence, rule, statement or study; say plainly when no reliable statistic exists.",
            "Quote publishers, organised-play programmes, conventions and safety-tool authors in their own published words; label company and executive claims as claims.",
            "Treat safety tools, harassment, dark and sexual content, AI and representation as sensitive: give each side's own wording and no verdict.",
            "Show the meeting points where holders already share a practice and the gaps where they part.",
            "End on the open question: what shared table, rule or practice would let this group play together?"],
   "rigor":"At maximum depth, ground every practice in a concrete licence, rule, statement or study, and show what would change each holder's practice."},
  "phases":[]},
 sceneSetter={"genre":"story","output":"story","explicitness":"none","panel":"story",
  "prompt":{"opening":"Set a story where the holders meet at a real tabletop occasion: a session zero, a Pathfinder Society table at a game store, a convention games hall, an actual-play recording, a school library club, a publisher's licensing meeting or an online one-shot. Choose the one that fits the topics they rated.",
   "rules":["Use only topics on the map.","Give each holder a plausible role that fits their practice.","Keep the story neutral and respectful of every play style and every player: it frames the meeting and takes no side."],
   "rigor":"At maximum depth, ground the setting in a concrete rule, licence, safety tool or game at stake."},
  "phases":[]})
S1 = """## §1 Domain framing

**Domain.** Tabletop roleplaying games as a practice, in seven areas: the table and the GM; rules and play styles; campaigns and formats; safety and table culture; actual play and publishing; AI, representation and access; money and where we play.

**Meter.** *Practice*: how strongly a holder practises or embraces each way of playing, running, publishing or hosting (positive) or avoids it (negative). Activity skin: one rating set per topic plus intensity; no advocacy/receptivity split and no openness CSV (guide §4.3).

**What counts as a position.** A way of playing, running, publishing or hosting that players, GMs, designers, publishers, organised-play programmes or conventions actually practise or publish. Licences, rules and statements are quoted as written; studies are evidence about practices, not practices.

**Grounded in play culture.** Positions come from the documents tables play under: licences (OGL 1.0a, Creative Commons SRDs, ORC, the Forged in the Dark and Fate licences), organised-play rules (Paizo, Adventurers League), convention policies (Gen Con), safety-tool texts (the X-Card, the TTRPG Safety Toolkit, lines and veils) and design texts (Finch's old-school primer, the Dungeon World SRD). RPG studies give context and limits.

**Company claims are labelled.** Publisher policy statements are quoted as statements. User counts, earnings and executive remarks (Roll20, StartPlaying, Hasbro's CEO, Wyrmworks' 'first' claim, Wizards' own OGL survey) are labelled as claims.

**Sensitive topics (flagged).** Safety tools and table limits (§3.19–3.22, 3.47); codes of conduct and harassment (§3.23); dark and sexual content (§3.24, 3.25); AI in publishing and play (§3.34, 3.35); race, species and sensitivity reading (§3.36, 3.37). Each is framed from the parties' own published wording, with no verdict. Therapy (§3.39) is mapped, not advised on.

**Boundaries with neighbouring skins.**
- Dance keeps partner dance; Aesth keeps general art judgement. Quest keeps judging and making tabletop games only as play culture.
- Lingua keeps language; Quest keeps games' own texts and licences.
- Voca (next) is outside Quest's domain.

**Central-holder spread.** Exactly one archetype is the central (80+) holder of each topic, and no archetype is central on more than 3 topics (8 on 3, 7 on 2, 12 on 1; counts after the six directional topics were added, see below).

**Institutional archetypes.** Three: The Adventurers League Organiser (D&D Adventurers League DM's Guide v2026.2), The Pathfinder Society Venture-Officer (Paizo Organized Play Code of Conduct and Pathfinder Society Guide) and The Convention Safety Lead (Gen Con policies).

**Key results.** Every pole in §3 ends with a *Key results:* line naming the texts that back it.

**Directional topics (added 2026-12-02, after the freeze).** §3.45–3.50 (*Running the Game or Playing in It*; *Making Rulings and Accepting Them*; *Calling a Pause and Honouring It*; *Character Death: Dealing It and Facing It*; *Selling a GM's Time and Buying It*; *Shared Authorship: Handing Over and Taking*) are directional pairs of the action-map type: `type: "give_receive"` with `give_label` and `receive_label`, rated `{"give": v, "receive": v}` (AGENTS.md, "Directional pair"; BRIEFING_HYPERMAP_TYPES.md, "direction is never contracted"). Give is the part you take toward the table; receive is the part you welcome from the person who has it. The two flanks are rated separately and never averaged. They are added at the end of the file so no existing topic id or §3 number changed. These topics were stopped at the freeze for lack of a storage format; the owner approved the give/receive flank shape on 2026-12-02, after the freeze (see PROVENANCE). They are directional companions to the stance-style topics §3.1, 3.2, 3.5, 3.9, 3.20 and 3.41; those were not edited.
"""
_h=os.path.dirname(os.path.abspath(__file__))
def _r(n,d=""):
    p=os.path.join(_h,n); return open(p).read() if os.path.exists(p) else d
S5=_r("s5.md","## §5 Gap analysis\n\nPLACEHOLDER\n"); S6=_r("s6.md","## §6 Sources\n\nPLACEHOLDER\n")
F='fill="none"'
_C='M32 32m-22 0a22 22 0 1 0 44 0a22 22 0 1 0-44 0'
_D20='M32 6l22 13v26L32 58 10 45V19z'
SHAPES = {
 "que-old-school-referee":f'<path d="M10 54V30h12V18h20v12h12v24zM28 54V40h8v14" {F}/>',
 "que-narrative-game-designer":f'<path d="M14 12h36v40H14zM22 24h20M22 32h20M22 40h12" {F}/>',
 "que-campaign-dungeon-master":f'<path d="M12 18h40v28H12zM12 18l8 28M52 18l-8 28" {F}/>',
 "que-forever-gm":f'<path d="{_D20}M32 6v52M10 19l44 26M54 19L10 45" {F}/>',
 "que-casual-player":f'<path d="{_C}M22 26h2M40 26h2M22 38c6 6 14 6 20 0" {F}/>',
 "que-rules-master":f'<path d="M14 10h28l8 8v36H14zM22 26h20M22 34h20M22 42h20" {F}/>',
 "que-actual-play-performer":f'<path d="M26 10h12v24a6 6 0 0 1-12 0zM20 30a12 12 0 0 0 24 0M32 42v12M24 54h16" {F}/>',
 "que-actual-play-newcomer":f'<path d="M12 16h40v28H12zM28 24l10 6-10 6z" {F}/>',
 "que-indie-zine-designer":f'<path d="M14 12h18v40H14zM32 12h18v40H32zM32 12v40" {F}/>',
 "que-third-party-5e-publisher":f'<path d="M16 54V10h24l8 8v36zM24 30h16M24 38h16" {F}/>',
 "que-brand-licensing-manager":f'<path d="M12 22h40v30H12zM24 22v-8h16v8" {F}/>',
 "que-adventurers-league-organiser":f'<path d="M32 8l20 8v14c0 12-8 20-20 26-12-6-20-14-20-26V16zM24 30l6 6 12-12" {F}/>',
 "que-pathfinder-society-venture-officer":f'<path d="{_C}M32 10l6 22-6 22-6-22z" {F}/>',
 "que-convention-safety-lead":f'<path d="M14 54V24l18-14 18 14v30zM26 54V38h12v16" {F}/>',
 "que-safety-tools-advocate":f'<path d="M16 16h32v32H16zM22 22l20 20M42 22L22 42" {F}/>',
 "que-sensitivity-consultant":f'<path d="M6 32c8-14 44-14 52 0-8 14-44 14-52 0zM32 32m-6 0a6 6 0 1 0 12 0a6 6 0 1 0-12 0" {F}/>',
 "que-horror-keeper":f'<path d="M20 30a12 12 0 1 1 24 0v20l-4-4-4 4-4-4-4 4-4-4-4 4zM26 28h2M36 28h2" {F}/>',
 "que-accessibility-advocate":f'<path d="M32 10a4 4 0 1 0 0.1 0M32 18v16h12l4 14M32 26h12M26 32a12 12 0 1 0 14 16" {F}/>',
 "que-drama-therapist":f'<path d="M32 56s-20-12-20-28a10 10 0 0 1 20-4 10 10 0 0 1 20 4c0 16-20 28-20 28z" {F}/>',
 "que-professional-gm":f'<path d="{_C}M32 18v28M38 22h-9a4 4 0 0 0 0 8h6a4 4 0 0 1 0 8h-9" {F}/>',
 "que-freelance-rpg-illustrator":f'<path d="M46 10l8 8-28 28H18v-8zM14 54h36" {F}/>',
 "que-ai-tools-gm":f'<path d="M18 18h28v28H18zM26 10v8M38 10v8M26 46v8M38 46v8M10 26h8M10 38h8M46 26h8M46 38h8" {F}/>',
 "que-online-only-player":f'<path d="M10 14h44v28H10zM24 52h16M32 42v10" {F}/>',
 "que-solo-journaling-player":f'<path d="M16 10h30v44H16zM22 10v44M28 22h12M28 30h12" {F}/>',
 "que-game-store-owner":f'<path d="M10 26l6-14h32l6 14zM14 26v28h36V26M26 54V40h12v14" {F}/>',
 "que-school-library-club-leader":f'<path d="M32 12l22 10-22 10-22-10zM18 26v14c8 6 20 6 28 0V26" {F}/>',
 "que-rpg-studies-scholar":f'<path d="M12 16c8-4 14-4 20 2 6-6 12-6 20-2v34c-8-4-14-4-20 2-6-6-12-6-20-2zM32 18v34" {F}/>',
}
GLYPH_EXTRA = {
 "clock":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M12 7v5l3 3",
 "compass":"M12 3v3M12 6l-6 15M12 6l6 15M8 15h8",
 "flag":"M5 21V3M5 4h12l-3 4 3 4H5",
 "globe":"M12 12m-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M3 12h18M12 3c-4 5-4 13 0 18M12 3c4 5 4 13 0 18",
 "heart":"M12 20s-7-4.5-9-9c-1.5-3.5 1-7 4.5-7 2 0 3.5 1 4.5 2.5C13 5 14.5 4 16.5 4 20 4 22.5 7.5 21 11c-2 4.5-9 9-9 9z",
 "hole":"M12 12m-3 0a3 3 0 1 0 6 0a3 3 0 1 0-6 0M3 12c2-5 16-5 18 0M3 12c2 5 16 5 18 0",
 "layers":"M12 4l9 4-9 4-9-4zM3 12l9 4 9-4M3 16l9 4 9-4",
 "link":"M9 15l6-6M7 11l-2 2a4 4 0 0 0 6 6l2-2M17 13l2-2a4 4 0 0 0-6-6l-2 2",
 "mask":"M4 6c5-2 11-2 16 0 0 8-3 14-8 14S4 14 4 6zM8 10h2M14 10h2M9 15c2 1 4 1 6 0",
 "people":"M8 8a3 3 0 1 0 0.1 0M16 8a3 3 0 1 0 0.1 0M3 20c0-4 3-6 5-6s5 2 5 6M11 20c0-4 3-6 5-6s5 2 5 6",
 "question":"M8 8a4 4 0 1 1 6 3c-1 1-2 2-2 4M12 19v1",
 "speech":"M4 4h16v11H9l-5 4z",
 "split":"M12 3v7M12 10l-7 10M12 10l7 10",
 "tree":"M12 22V12M12 12l-6-6M12 12l6-6M12 16l-4-3M12 16l4-3",
}
