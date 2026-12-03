# Quantacapades — interests: interest inventory layer — notes

**Status: post-comparison synthesis work, not frozen independent work.** Built 2026-12-02 on the owner's instruction to build the interest inventory layers from scratch, after the both-layers decision. It is a proposal file in `comparison/inventory/`; it does not replace or edit the frozen independent skin or the production skin.

- **File:** `quanta-inventory.json` (skin `quantacapades-inventory`, meter `interest`).
- **Topics:** 25 in 6 categories; all `type: "single"` (plain affinity: one number, negative = aversion), per AGENTS.md.
- **Archetypes:** 6 samples, `kind: "archetype"`, every topic rated.
- **Ids:** prefix `xqa` as on the stance map; topics numbered from `xqa5001` and categories from `xqac51` so they cannot collide with stance-map ids. This is a proposal; the owner and YoBiche decide final ids at wiring time.
- **Rating semantics:** interest or enthusiasm for doing, following or visiting something — not agreement with a position. Topic questions ask how much you enjoy or want to do an activity, worded neutrally.
- **Evidence:** each topic names a real, checkable activity, source or institution in its `reasons`. No statistics were used; every `statistic` field reads 'No reliable statistic found.' No figures were invented.
- **Archetype ratings are authored by rule** (a per-category affinity, a small deterministic spread, two or three named favourites at 85+, one or two named aversions, and a second pass that gives each otherwise-unheld topic one keen holder at 60–69: the archetype with the highest affinity for its category). They are illustrations of interest profiles, not survey-calibrated.
- **Left out, per AGENTS.md:** `defaultLayout`, community links, popularity or prevalence data. Glyphs and emblems were not drawn; topics have no `glyph` field yet.
- **Scribe and Scene Setter** follow the Quest block shape with prose rewritten for an interest map.

## Categories

- **Reading and learning** (4): Popular-science books; Working through textbooks; Online lecture courses; Reading research preprints
- **Big subjects you follow** (5): Black holes; Quantum foundations; Cosmology and the early universe; Particles and the Standard Model; Gravitational waves
- **Doing it yourself** (4): Solving problems; Derivations by hand; Coding simulations; Trying quantum computers
- **Talking and watching** (4): Physics videos and podcasts; Public lectures; Online physics forums; Arguing about physics with friends
- **Places and events** (4): Lab and observatory visits; Science museums and planetariums; Science festivals; Citizen science
- **History and culture** (4): Physicists' biographies; Physics in fiction and film; History of quantum theory; The beauty of equations

## Archetypes

- **The Armchair Cosmologist** — Reads every popular book and follows black holes and the Big Bang; rarely picks up a pencil.
- **The Problem Solver** — Learns physics by doing it: textbooks, problem sets and derivations.
- **The Code Tinkerer** — Simulates things and tries cloud quantum computers.
- **The Foundations Debater** — Loves the meaning of quantum mechanics and arguing it out.
- **The Day-Tripper** — Enjoys physics as an outing: museums, open days, festivals.
- **The History Buff** — Comes to physics through the people and the century that made it.
