# Chemcapades — interests: interest inventory layer — notes

**Status: post-comparison synthesis work, not frozen independent work.** Built 2026-12-02 on the owner's instruction to build the interest inventory layers from scratch, after the both-layers decision. It is a proposal file in `comparison/inventory/`; it does not replace or edit the frozen independent skin or the production skin.

- **File:** `chem-inventory.json` (skin `chemcapades-inventory`, meter `interest`).
- **Topics:** 18 in 6 categories; all `type: "single"` (plain affinity: one number, negative = aversion), per AGENTS.md.
- **Archetypes:** 5 samples, `kind: "archetype"`, every topic rated.
- **Ids:** prefix `xch` as on the stance map; topics numbered from `xch5001` and categories from `xchc51` so they cannot collide with stance-map ids. This is a proposal; the owner and YoBiche decide final ids at wiring time.
- **Rating semantics:** interest or enthusiasm for doing, following or visiting something — not agreement with a position. Topic questions ask how much you enjoy or want to do an activity, worded neutrally.
- **Evidence:** each topic names a real, checkable activity, source or institution in its `reasons`. No statistics were used; every `statistic` field reads 'No reliable statistic found.' No figures were invented.
- **Archetype ratings are authored by rule** (a per-category affinity, a small deterministic spread, two or three named favourites at 85+, one or two named aversions, and a second pass that gives each otherwise-unheld topic one keen holder at 60–69: the archetype with the highest affinity for its category). They are illustrations of interest profiles, not survey-calibrated.
- **Left out, per AGENTS.md:** `defaultLayout`, community links, popularity or prevalence data. Glyphs and emblems were not drawn; topics have no `glyph` field yet.
- **Scribe and Scene Setter** follow the Quest block shape with prose rewritten for an interest map.

## Categories

- **Kitchen chemistry** (3): Food science cooking; Home brewing; Molecular gastronomy
- **Hobby bench** (3): Chemistry sets and kits; Crystal growing; Amateur chemistry forums
- **Making and crafts** (3): Soap making; Glazes and ceramics; Film photography and darkroom
- **Reading and watching** (3): Chemistry videos; Popular chemistry books; Chemistry news
- **Puzzles and collecting** (3): Element collecting; Mineral collecting; Chemistry olympiads and quizzes
- **Places and events** (3): Science museums; Public lectures and demonstrations; Lab open days

## Archetypes

- **The Kitchen Chemist** — Learns chemistry through food.
- **The Bench Hobbyist** — Wants to mix things and watch them react.
- **The Maker** — Chemistry is how the craft works.
- **The Armchair Chemist** — Reads and watches more than mixes.
- **The Collector** — Wants the whole table on a shelf.
