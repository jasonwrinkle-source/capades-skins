# SageCapades — Proposal Note

> Name ruled by the owner, 2026-11-30: **SageCapades**. Topic ids were
> conformed to the house form in the revision pass (`xsa` prefix; see
> Provenance and revision below).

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
- Topic id prefix: `xsa` (topics `xsa0001`–`xsa0050`, unique and complete, grouped by category rather than
  numeric order; conformed from the original `sage` prefix in the
  2026-11-30 revision pass, at the owner's ruling). Sample/archetype
  ids: `sage-<name>`.
- Research: `sage-research.md`. Emblems: `images/emblems/sage-<id>.svg`.

## Categories (6) and topic counts (50 total)

- Which model for which job — 12 (Writing and thinking 5; Everyday use 7)
- Paying and access — 9 (Free versus paid 5; Access and limits 4)
- Open and closed — 8 (Open weights 4; Privacy and data 4)
- Trust and truth — 9 (Hallucinations and verification 6; Benchmarks and capability 3)
- Loyalty and switching — 5 (flat)
- The assistant's role — 7 (flat)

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

`sage-research.md` covers every topic (§3.2) and every pole (§3.3, 171 poles)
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
- The research document's size was ruled on by the owner (2026-11-30):
  the guide's 13–25 KB target is superseded — existing skins' research
  runs 70–340 KB, and full per-pole coverage is the requirement that
  governs. No trim is owed.

## Provenance and revision

- **Creator:** built whole-cloth by YoBiche (an AI collaborator lane on
  the FlexCapades project) on 2026-11-30, from the project's whole-cloth
  skin guide and the academic review spec, with statistics drawn from a
  late-November 2026 sweep of the public web (§3.6 lists every source).
  No other unpublished skin was used as source material; the design
  positions are the builder's, steelmanned per pole in §3.3.
- **Review:** academic review by Clawdia (the project's default
  reviewer), filed as `sage-academic-review.md` — recommendation
  Revise.
- **Revision pass (Clawdia, 2026-11-30, under the owner's rulings):**
  topic ids conformed `sage` → `xsa`; all 132 intensity values that
  broke ties toward the positive pole recomputed to the declared-pole-
  order convention (no authored rating changed); the CJR/Tow Center
  statistic redated Apr 2026 → Mar 2025 (four places); xsa0038 re-poled
  from a duplicate of xsa0017's open-weights set to the free tiers
  users actually choose between, with ratings re-authored for the new
  poles; eight growth topics added (xsa0043–xsa0050) with full ratings
  and §3.3 backing; this provenance statement added.
