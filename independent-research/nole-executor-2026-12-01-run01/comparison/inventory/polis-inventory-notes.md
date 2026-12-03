# Poliscapades — interests: interest inventory layer — notes

**Status: post-comparison synthesis work, not frozen independent work.** Built 2026-12-02 on the owner's instruction to build the interest inventory layers from scratch, after the both-layers decision. It is a proposal file in `comparison/inventory/`; it does not replace or edit the frozen independent skin or the production skin.

- **File:** `polis-inventory.json` (skin `poliscapades-inventory`, meter `interest`).
- **Topics:** 28 in 6 categories; all `type: "single"` (plain affinity: one number, negative = aversion), per AGENTS.md.
- **Archetypes:** 6 samples, `kind: "archetype"`, every topic rated.
- **Ids:** prefix `xpo` as on the stance map; topics numbered from `xpo5001` and categories from `xpoc51` so they cannot collide with stance-map ids. This is a proposal; the owner and YoBiche decide final ids at wiring time.
- **Rating semantics:** interest or enthusiasm for doing, following or visiting something — not agreement with a position. Topic questions ask how much you enjoy or want to do an activity, worded neutrally.
- **Evidence:** each topic names a real, checkable activity, source or institution in its `reasons`. No statistics were used; every `statistic` field reads 'No reliable statistic found.' No figures were invented.
- **Archetype ratings are authored by rule** (a per-category affinity, a small deterministic spread, two or three named favourites at 85+, one or two named aversions, and a second pass that gives each otherwise-unheld topic one keen holder at 60–69: the archetype with the highest affinity for its category). They are illustrations of interest profiles, not survey-calibrated.
- **Left out, per AGENTS.md:** `defaultLayout`, community links, popularity or prevalence data. Glyphs and emblems were not drawn; topics have no `glyph` field yet.
- **Scribe and Scene Setter** follow the Quest block shape with prose rewritten for an interest map.

## Categories

- **Following politics** (5): Daily political news; Long-form political journalism; Watching debates; Elections and polling; Political podcasts
- **Taking part** (5): Voting in local elections; Campaign volunteering; Public meetings; Contacting representatives; Petitions and consultations
- **Community and service** (5): Neighbourhood groups; Serving on boards; Local volunteering; Citizens' assemblies; Jury service
- **Learning how it works** (5): Political history and biography; Constitutions and courts; Political theory classics; Politics in other countries; Model UN and debate clubs
- **Talking politics** (4): Politics with family and friends; Arguing politics online; Political comedy and satire; Cross-party dialogue
- **Places and events** (4): Visiting legislatures; Marches and rallies; Political museums and sites; Election nights

## Archetypes

- **The News Junkie** — Follows everything, every day.
- **The Local Volunteer** — Civic life is the street and the school board.
- **The Campaigner** — Likes doing politics: doors, phones, marches.
- **The Student of Government** — Enjoys how systems work more than the daily fight.
- **The Reluctant Citizen** — Votes, avoids most of the rest.
- **The Dinner-Table Debater** — Loves talking politics, with anyone.

## Scope note

Every topic here is about engagement (how much you enjoy doing something), not about which side you take. Wording avoids naming parties or causes. Topic ids use the stance map's `xpo` prefix from 5001; note that `xpo` ids also appear in production Discourse, Meta-Indaba and Sage, so the owner should confirm the prefix at wiring time.
