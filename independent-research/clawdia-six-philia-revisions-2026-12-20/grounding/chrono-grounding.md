# Chrono grounding — 78 hypothesis reasons (2026-12-20)

**Result: 58 grounded-narrower, 20 thin-hypothesis.** Machine file: `chrono-grounding.json`
(all 78 IDs, fields `{id, verdict, new_text, source_title, url, locator ≤25 words, holder, searches[]}`).
Thin rows have `new_text/source_title/url/locator/holder = null` — the original stays a labelled
design hypothesis; nothing was promoted on adjacent or advice content.

## Method

- Inputs: supplement `chrono.json` (78 reasons, 26 poles × 3), `searches.json` (pole queries,
  carried into each row's `searches[]` after my own), supplement README, Chrono proposal folder.
- Per pole I ran first-person searches (essays, interviews, named bloggers) and grounded only where
  a holder endorses the preference for roughly that reason; `new_text` is narrowed to what the
  holder actually said, never the original's full claim. Generic how-to/advice/psychology-explainer
  pages were rejected as holders even when on-topic (this is most of the thin list).
- Spot-opened and verified in full: Luke Burrage "Spoilers!", Carol's stopped-counting-birthdays
  essay, Gregg Guetschow "Setting", Nishi Goel "Luxury Is a Feeling", the Medium empty-time essay,
  and the figsandnorthave seasonal post. Other locators are from indexed page text returned by search.

## The 8 narrower candidates from the supplement

- **Verified by opening:** empty-time-avoided#1 (Medium, sia — "I hate having free time"; adopted,
  candidate wording kept). Seasonal-calendar#1 (figsandnorthave — July reflection verified on the
  page, but a birthday/season coincidence is weak for the pole; replaced with Kyla James's seasonal
  living account).
- **Reddit candidates could not be opened** (reddit.com is blocked to this lane's page fetcher):
  no-preview#2, revisiting-regret#1, no-daily-anchor#2, empty-time-welcome#1,
  refusing-imposed-waiting#1, messages-as-they-come#3. Five of the six were re-grounded in openable
  holder sources with equivalent narrower wording. **messages-as-they-come#3 stays thin** — its
  "reply while I remember" holder is unverified, and the openable sources were mechanism/advice,
  not holders. Do not promote it on the supplement snippet alone.
- Supplement cautions honoured: clustered meetings on a high-energy day were **not** used for a
  full calendar (no-slack#3 grounded instead in a student who loves tight schedules, narrowed to
  that); the yearly-planning horizon was **not** used for mortality awareness
  (time-left-in-view#3 thin); busyness-as-status sought affirmatively — found holders are partly
  retrospective/conflicted (city-girl "more going on, more valuable" is past-tense; Stephien signals
  relevance while questioning it), so wording stays at felt value/judgment, not proud status.
  Open-to-interruption found a genuine welcomer (Guetschow: interrupters do him a favor).

## Thin — named, keep as hypothesis (20)

| ID | Original text | Why thin |
|---|---|---|
| R:xcr0002:no-preview#3 | I trust myself to handle what I find | Spoiler-avoiders cite surprise/shock, not self-trust |
| R:xcr0041:time-left-in-view#3 | A deadline at life scale concentrates like no other | Only advice/annual-planning sources; no mortality holder |
| R:xcr0042:decades-ahead#2 | A decades view makes today's sacrifice legible | Long-horizon holders cite compounding, not sacrifice-legibility |
| R:xcr0042:near-horizon#2 | The world changes faster than my plans mature | Only a summarized social post; no openable holder |
| R:xcr0017:letting-occasions-pass#2 | An unmarked year still happened and was lived | Indifference to greetings ≠ this claim |
| R:xcr0045:uniform-weeks#1 | Seasonal observance is another obligation stack | No holder found against seasonal observance |
| R:xcr0045:uniform-weeks#2 | My work and body do not run on agricultural time | No holder found |
| R:xcr0045:uniform-weeks#3 | Uniform weeks are predictable, and predictability is kindness to plan around | Routine sources are advice/clinical, not holders; supplement lead is a countervoice |
| R:xcr0024:no-backup-plan#2 | Improvising when things break is a skill worth keeping | No-plan-B holders cite commitment, not improvisation skill |
| R:xcr0044:busyness-as-status#2 | A full calendar is a portfolio of relationships kept warm | No holder found |
| R:xcr0044:unhurried-as-status#3 | The people I admire most are hard to rush | No holder found |
| R:xcr0046:empty-time-avoided#2 | Work and plans are how I stay connected to people | Busy-holders cite avoidance/shape, not connection |
| R:xcr0046:empty-time-avoided#3 | Empty days make the next start harder, not easier | No holder found |
| R:xcr0028:event-time#2 | Clock-watching imports factory discipline into friendship | Event-time sources describe convention, not this motive |
| R:xcr0047:accepting-imposed-waiting#1 | Raging at a queue changes nothing but my blood pressure | No holder found |
| R:xcr0047:accepting-imposed-waiting#3 | Institutions run on their clock; peace is cheaper than protest | No holder found |
| R:xcr0036:messages-as-they-come#1 | Batching makes people wait for my convenience and call it a system | Only advice/mechanism sources |
| R:xcr0036:messages-as-they-come#2 | A quick reply is a small kindness with outsized effect | Only advice sources |
| R:xcr0036:messages-as-they-come#3 | The pile a batch creates is its own stress | Candidate holder on Reddit, unverifiable here |
| R:xcr0037:lively-evenings#3 | A full evening makes the next morning feel earned | Night-owl holders cite energy/social life, not earned mornings |

Whole-pole thin: **uniform-weeks (3/3)** and **messages-as-they-come (3/3)** — interview targets,
not wording problems. No statistic was verified for any pole; none is claimed.

## Caveats for integration

- Several grounded rows share a holder across a pole's reasons (Carol, Guetschow, Her Campus busy
  essay, Fast Company deadlines, Antipton regret, Chua event-time) with distinct locators — one
  voice each, not three independent holders. Count coverage accordingly.
- refusing-imposed-waiting#3: exit is grounded; "a vote that gets counted" (institutional impact)
  is not — new_text drops it.
- deadlines-from-outside#1/#3 holders generalize ("we tend to…") alongside their own practice;
  wording narrowed to the practice.
- No repo writes made.

## Pass 2 (2026-12-20, Jason: do better than 144 thin)

Applied {'grounded': 3, 'grounded-narrower': 14, 'replace': 3} of 20 pass-1 thin. Records: grounding/chrono-grounding.json (pass=2 rows). Sources opened/verified by research lane; YoBiche/Chatterine revalidate.


## Repair 2026-12-21 (Chatterine-Research pass 2)

Flagged rows relabelled honestly: mismatch/context rows out of holder counts, unretrieved passages unverified, narrowing applied, practitioner advice labelled, Philia gift-contract stays design hypothesis. See JSON repair_2026_12_21 fields. Counts overall: 424 grounded, 10 context/mismatch, 8 unverified, 1 thin, of 443 retained (1 retired).
