# Biocapades — interests: interest inventory layer — notes

**Status: post-comparison synthesis work, not frozen independent work.** Built 2026-12-02 on the owner's instruction to build the interest inventory layers from scratch, after the both-layers decision. It is a proposal file in `comparison/inventory/`; it does not replace or edit the frozen independent skin or the production skin.

- **File:** `bio-inventory.json` (skin `biocapades-inventory`, meter `interest`).
- **Topics:** 24 in 6 categories; all `type: "single"` (plain affinity: one number, negative = aversion), per AGENTS.md.
- **Archetypes:** 6 samples, `kind: "archetype"`, every topic rated.
- **Ids:** prefix `xbi` as on the stance map; topics numbered from `xbi5001` and categories from `xbic51` so they cannot collide with stance-map ids. This is a proposal; the owner and YoBiche decide final ids at wiring time.
- **Rating semantics:** interest or enthusiasm for doing, following or visiting something — not agreement with a position. Topic questions ask how much you enjoy or want to do an activity, worded neutrally.
- **Evidence:** each topic names a real, checkable activity, source or institution in its `reasons`. No statistics were used; every `statistic` field reads 'No reliable statistic found.' No figures were invented.
- **Archetype ratings are authored by rule** (a per-category affinity, a small deterministic spread, two or three named favourites at 85+, one or two named aversions, and a second pass that gives each otherwise-unheld topic one keen holder at 60–69: the archetype with the highest affinity for its category). They are illustrations of interest profiles, not survey-calibrated.
- **Left out, per AGENTS.md:** `defaultLayout`, community links, popularity or prevalence data. Glyphs and emblems were not drawn; topics have no `glyph` field yet.
- **Scribe and Scene Setter** follow the Quest block shape with prose rewritten for an interest map.

## Categories

- **Watching wildlife** (4): Birdwatching; Insects and small creatures; Rock pools and the shore; Wildflowers and trees
- **Growing and keeping** (4): Gardening; Houseplants; Aquariums and terrariums; Fermenting
- **Citizen science** (4): Recording observations; Bird counts; Puzzle games for science; BioBlitz events
- **Reading and watching** (4): Nature documentaries; Books on evolution; Books on the body and microbes; Genetics news
- **Hands-on lab** (4): Microscopy at home; Community biology labs; Anatomy and dissection classes; Exploring your own DNA results
- **Places** (4): Natural history museums; Zoos and aquariums; Botanic gardens; Nature reserves and parks

## Archetypes

- **The Birder** — Up at dawn with binoculars; keeps lists.
- **The Grower** — Happiest with soil on their hands.
- **The Documentary Watcher** — Loves nature on screen and in books.
- **The Bench Tinkerer** — Wants to see cells and run experiments.
- **The Citizen Scientist** — Logs everything and likes knowing it counts.
- **The Day Visitor** — Enjoys biology as an outing.
