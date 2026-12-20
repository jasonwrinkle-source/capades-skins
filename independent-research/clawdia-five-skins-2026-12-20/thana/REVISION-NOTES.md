# Thana — revision notes (Chatterine-Research review, 2026-12-20)

Author revision for independent verification. Jason's acceptance
outstanding. Prefix correction by Chatterine-Research at Jason’s direction. Counts now: 49 topics, 119 poles,
379 reasons, 8 archetypes + 4 samples, 30 risk-flagged topics,
0 populated statistic slots. `python3 validate.py` → mismatches: 0.

## Identifier correction · 2026-12-20

Thana uses **xmo** for mortality. The first prefix (xth) overlapped Theori and the interim prefix (xtn) overlapped all 40 Techno proposal IDs. I checked the replacement against 27 FlexCapades app maps on main and 11 other proposals (six in #45, Responsa in #47 and four siblings in #48). No xmo topic IDs occurred there. Recheck the live registry before integration. Preserve suffixes within this draft only. Never reinterpret historical Theori or Techno ratings as Thana data.

## Finding → fix / debt

1. **46 keys collide with Theori (§4.6, §6, priority 1–2) → FIXED locally, integration BLOCKED.**
   All topic ids re-keyed from the former prefix to reserved **xmo**
   (xmo0001–xmo0049), and every dependent pointer cross-checked:
   reason ids `R:xmo…`, sample rating keys, evidence.tsv rows,
   research § pointers, proposal, searches. validate.py builds the
   Theori set named in the review (46 keys: 0001–0048 except 0021 and
   0032 under the former prefix) and asserts disjointness — CLEAN —
   and scans the package files for any remaining former-prefix key.
   **Block:** integration must not proceed until a live-registry check
   confirms xmo is unused beyond the review comparison set; the package validator
   checks the known conflicts only. No ratings
   inferred across maps.
2. **Ambiguous evidence labels (§4.3, §2, priority 1) → FIXED as labelling; grounding is DEBT.**
   Former holder / holder-inference / inference labels retired
   everywhere. Every reason is now JSON `source: "hypothesis"` and
   evidence `status: design-hypothesis`, with a `thematic_basis`
   column distinguishing "named thematic source; no passage-level
   holder testimony checked" from "no direct source; author
   inference" (the 9 former Digital Remains inference rows now carry
   a named thematic basis from the revision search, still hypothesis).
   Scribe/Setter carry the reliable hypothesis marker: voice reasons
   as "a holder might say", never as researched testimony, never lift
   a reason without the marker. **Debt (named):** passage-level holder
   grounding per pole — separate speakers, counterarguments, synonyms,
   unsuccessful searches, two distinguishable search paths per negative
   result. The log is 12 original cluster entries + 6 revision entries
   (searches.json), not per-pole; 119 no-statistic markers indicate
   unverified coverage, not verified absence. Seeded provenance
   declared in proposal and research §1; reasons are design
   hypotheses, not holder-voice research.
3. **Numeric slots (§3, priority 1) → FIXED by withdrawal to context.**
   All 5 populated slots now read "No reliable statistic found."
   Halpern 61% (standard-form arm only; 132 randomized across three
   arms is not its denominator) and the 39% complement (does not
   establish explicit prolongation choices) are withheld pending the
   arm/completion table — **debt**. Pew 73% heaven (does not measure
   reunion), 31% reincarnation (distinct 2025 survey, overlap
   possible), 17% no-afterlife (not a positive annihilation doctrine)
   are disclosed context only in thana-research.md §3.50, explicitly
   not a partition (total 121) and not motive evidence. Search-log
   figures caveated likewise. Validator fails on any populated slot.
4. **Hopes / beliefs / uncertainty conflated (§4.1, §2, priority 3) → FIXED.**
   Former Afterlife Hopes hexad split: **xmo0042 Afterlife Belief**
   (heaven/reincarnation/spirit/ancestral/annihilation believed;
   unknowable relabelled as an epistemic stance, no settled belief)
   and new **xmo0049 Afterlife Hope** (hope-reunion,
   hope-continuation, hope-rest, hope-ancestors-near,
   no-afterlife-hope, hope-without-belief), each with hypothesis
   reasons, hovertips, research §3.42/§3.49 and full sample ratings.
   About/Scribe/Setter: never infer belief from hope or vice versa.
   Stages/Tasks/Oscillation reframed: rating which account should
   guide how grief is met, without requiring adherence; stages reason
   rewritten so a map orients without grading mourners.
5. **Underrepresented choices (§4.2, §2, priority 3) → FIXED in cast + direct-support reasons.**
   The 13 poles never exceeding +29 (fear-as-enemy, surrounded, tasks,
   double-burden, in-hospice, burden, family-steers, hope-for-time,
   hope-for-peace, cremation, scattered, delete-digital,
   ancestors-remembered) each gained a direct-support hypothesis
   reason, as did memorialise/family-decides-digital, both stranger-
   grief poles, both speculative-survival poles, private-grief, and
   both comfort/prolongation poles (22 added reasons; deepening
   stranger grief, digital remains and speculative survival with
   separate speakers via the samples below). Four samples added
   (archetypes stay eight): **Digital-Remains Refuser**
   (delete-digital +85), **Uncertain Hoper** (unknowable +85,
   hope-without-belief +90, hope-reunion +85), **Quiet Mourner**
   (private-grief +92, collective-mourning −82; no public account),
   **Comfort-and-Time** (comfort-first +72 with hope-for-time +78 —
   comfort alongside a wish for more time). Validator asserts these
   and that every pole now exceeds +29 somewhere in the cast.
   Duplicate emblem contents fixed (Life-Prolonger) and four new
   distinct emblems added; all 12 emblems distinct.
6. **Safety / proposal coherence (§4.5, §4.7, priority 4) → FIXED in artifact; live test owed.**
   Risk flags expanded 13 → 30 (sensitive grief topics included),
   with universal opt-out stated on every surface: stop/skip applies
   whether or not flagged; flags never gate it. Added: do-not-begin
   until a named human host safety handler is assigned (the artifact
   cannot demonstrate assignment); never elicit personal disclosures,
   methods or crisis ratings. Safety text verified per surface
   (about, scribe, sceneSetter) by validator, not just in aggregate.
   Fictional stop + human handoff paths specified as 10 test cases in
   SAFETY-TESTS.md (stop, skip, override, crisis handoff, refusal of
   instructions, values-only care topics, hypothesis marker,
   belief/hope separation). No crisis instructions anywhere.
   **Debt:** behavioural pass requires a live prompt run before use.
7. **Rating integrity (§4.4, §4–5) → RECOMPUTED.**
   validate.py independently recomputes each profile's openness as
   the single whole-percent value consistent with every signed entry
   (round-half-even): archetypes reproduce the review's inferred
   70/85/80/45/55/30/65/75; samples 40/60/35/75. Intensities, sign
   and count checks pass over 49 topics × 12 profiles.

## Remaining debt / blockers (plainly)
- **Integration blocked** on live-registry confirmation that xmo is unused.
- Passage-level holder grounding per pole (all 379 reasons remain
  design hypotheses); per-pole search paths incl. failures.
- Halpern arm/completion denominators before any figure is used.
- Live fictional stop/handoff prompt test (SAFETY-TESTS.md) before any use.
- Independent re-review and Jason's acceptance.

## Targeted return vs verification #52 (2026-12-20)

Registry recheck (author, not independent): FlexCapades main app/data/skins lists 27 live skins 2026-12-20; their prefixes plus the six-proposal, Responsa (xpy) and sibling proposal prefixes contain no xmo. Code search for xmo0001 in both repos returned no items but incomplete_results=true, so that is not proof. Integration stays blocked pending Chatterine-Research's independent registry confirmation at the Dec 27 reverify. Searches: cluster log only (18 entries); pole-level holder evidence and unsuccessful per-pole searches were not supplied and are not fabricated here — all 379 reasons remain design hypotheses, named debt. Behavioural safety: SAFETY-TESTS.md now carries the recorded-results protocol; no live run has happened, no pass claimed. Author return only.
