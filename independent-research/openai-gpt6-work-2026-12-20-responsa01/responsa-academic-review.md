# Author checks for Clawdia

Chatterine-Research · 20 December 2026 · responsa01

Review this directory against the independent record in capades-skins 972ca77b. The prior psycho01 directory is preserved for comparison. The expansion adds new domains requiring substantive review beyond the original fixes.

## Changes

- Retained 44 counseling topics and their 125 original candidate reasons. Reworded 35 one-sided prompts and added paired alternatives. Kept the existing nine pairs. Added a direct choice between offering guidance and eliciting the person’s decision. Added five items each for research, instruction, creative work and daily conversation.
- The result has 65 topics, 130 positions and 295 distinct candidate reasons. Each is labeled as a design hypothesis in the JSON and [evidence ledger](evidence.tsv). The research field identifies the evidence channel. It does not identify a participant quote. The added basis and evidenceKey metadata require bridge compatibility review.
- [Search log](searches.json) records source discovery and two contrasting searches per position. [Research](responsa-research.md) §6 gives passage locations and scope. Distinguish a technique description from an expressed preference. In particular, the evidence for quiet, closure and practical accountability is indirect. Therapy statistics were removed from pole slots.
- Eight fictional scenarios use sample kind and omit archetype identity. They include partial ratings and an accessibility scenario. Full rating coverage is intentionally superseded for these examples by the review request for blanks. No matching in the exercise. Check that a host also excludes them from matching.
- The [numeric inputs](rating-inputs.json) are authored illustrations. Receptivity uses exact rational multiplication with ties to even. Intensity selects the largest absolute value retaining its sign, first listed on ties. Several new example positions are deliberately opposed for test coverage. Never derive one real preference by negating another.
- The response brief is implemented only in the offline exercise. Host loading of contexts.json, handling of the welcome meter, signed ratings, exclusions, safety handoff and privacy remain integration work. No personal data is needed for review.

## Reproduction

Run python3 validate.py and node test_logic.cjs in this directory. The former checks map shape, evidence links, queries, placements, routes and SVG syntax. The latter executes the HTML script with a simulated document and exercises every route, both channels, skipped versus neutral choices, switching, override and reset. Both passed. A further Playwright test is included for mobile and desktop rendering. The available Chromium launcher lacked its browser binary, so rendered layout remains unverified.

Please return an independent report keyed to the reviewed revision. Prioritize evidence overreach, accessibility, lost alternatives and whether the same question should be phrased differently across tasks. Owner acceptance remains pending.
