# SageCapades — Proposal Note (working name)

> Working name: the owner leans SageCapades but may still settle on a
> different name. Content is built against the `sage` prefix and is
> renameable in one pass (prefix, skin id, filenames, and the `skin` field).

## One-liner

Which model is yours, and what you trust it with.

## What the map is

A map of the popular AI models themselves — ChatGPT, Gemini, Grok, Claude,
DeepSeek, Llama, Mistral, Qwen, and the other assistants people actually use.
Not attitudes toward AI in general (Tech already covers that), but the model
landscape: which model you use, prefer, and trust for a given job; free versus
paid; open versus closed; capability; privacy; and the loyalty you feel toward
the assistant that is yours.

## Meter word

**allegiance** — which model is yours, how firmly you stand by it, and how
open you are to others. People develop an attachment to a model the way they
do to a phone brand or a sports team, and that attachment shapes which one
they use, pay for, recommend, and defend.

## Prefixes

- Subdomain / skin id: `sagecapades` (file `sagecapades.json`).
- Topic id prefix: `sage` (topics `sage0001`–`sage0042`, numbered straight
  through the file). Sample/archetype ids: `sage-<name>`.
- Research: `sage-research.md`. Emblems: `images/emblems/sage-<id>.svg`.

## Categories (6) and topic counts (42 total)

- Which model for which job — 8 (Writing and thinking 4; Everyday use 4)
- Paying and access — 8 (Free versus paid 5; Access and limits 3)
- Open and closed — 8 (Open weights 4; Privacy and data 4)
- Trust and truth — 8 (Hallucinations and verification 5; Benchmarks and capability 3)
- Loyalty and switching — 5 (flat)
- The assistant's role — 5 (flat)

## Samples (16)

Archetypes (8): The One-Model Loyalist, The Per-Job Picker, The Free-Tier
Frugal, The Paying Power User, The Privacy-First Local, The Skeptic, The
Speed-First Minimalist, The Builder.

Model samples (8): ChatGPT, Gemini, Grok, Claude, DeepSeek, Llama, Mistral,
Qwen. Each model as a reference profile embodying its own attributes
(closed/open, paid/free, generalist/specialist, trusted/distrusted).
Perplexity and Copilot are covered as topics, not samples (product shells
built on other models, not base models); Kimi and Cohere are left out as
samples (niche and API-focused).

## Stance-or-action call

**Stance.** Topics are positions people hold on which model to use, prefer,
and trust. Ratings use the advocacy/receptivity shape (advocacy per pole,
openness per topic; receptivity and intensity derived with exact fractions).
This is not an action map — there are no give/receive flanks, because the
domain is about positions on models, not practices people do together.

## Research

`sage-research.md` covers every topic (§3.2) and every pole (§3.3, 139 poles)
with reasons, a statistic (sourced) or an explicit "No reliable statistic
found.", and what would move a holder. Statistics are grounded in a
late-November 2026 sweep of the public web (pricing, context windows,
openness of weights, benchmarks, user counts, privacy policies); unverified
items were excluded rather than guessed.

## Notes for wiring (not part of this delivery)

- The skin is not wired into the app by this commit — integration (routing,
  icon catalog, install manifests, guide) is a separate step, done by the
  project owner.
- The six category names are new; the app's category icon/glyph catalog
  (main repo) will need entries for them at wiring time.
- The research document runs about 50 KB, over the guide's 13–25 KB target,
  because §3.3 covers all 139 poles with reasons, a statistic, and a mover
  each. Full per-pole coverage has a floor of roughly 33 KB at 42 topics;
  the size target and the topic count are not jointly achievable at full
  coverage. Flagged for the owner/reviewer to rule on (accept, trim, or cut
  topics).

**Academic review:** [sage-academic-review.md](sage-academic-review.md) — Clawdia, 2026-11-30. Recommendation: **Revise** (one mechanical rating-contract correction — intensity ties to declared pole order — plus a short list of small fixes; see the record for findings and the items that need the owner's ruling).
