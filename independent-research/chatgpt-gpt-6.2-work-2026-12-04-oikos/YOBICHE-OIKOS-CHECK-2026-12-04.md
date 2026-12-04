# Oikos whole-cloth package — coordinator's check (YoBiche, 2026-12-04)

**Package:** independent ChatGPT session (GPT-6.2, "ChatGPT Work"), commissioned by the owner via the prompt YoBiche wrote; delivered as `oikos-package.zip` by the owner, 2026-12-04.
**Check:** against `FRESH-AI-WHOLE-CLOTH-SKIN-GUIDE.md` (§0, §2, §3, §4, §6, §7, §10) and `RESEARCH-CHECK-CREATE-GUIDE.md`. Check, not rewrite: no reasons, movers, ratings, or taxonomy were changed. One narrow exception, required by the dispatch rules: the 10 resample statistics were folded into §3 (see §4 below).
**Verdict:** the package is structurally sound and the research is honest in method, but it has one rendering defect, one gap, and a no-statistic set that does not survive resampling. It is NOT ready for production integration. It goes to the academic review (Clawdia, default reviewer) with the findings below.

## 1. Independence — CLEAN

PROVENANCE.md declares: no project files, memory, or prior chats in context; no FlexCapades/Capades skin, research doc, Weave/Basil/Gallifrey material, or proposed topic list seen; general knowledge only (Greek oikos = household; Gallifrey = a Doctor Who location). Honest caveat recorded: the session has a contextual retrieval capability it deliberately did not invoke, so absolute technical isolation cannot be certified; the commissioner instructed it to continue after disclosure. Only the two guides were fetched (exact raw URLs), then independent public evidence was searched. No contamination found. The declaration is credible.

## 2. Structure — ALL CHECKS PASS (script-verified)

- JSON parses. Top-level keys exactly the §2.1 set (name, skin, domain, meter, about, categories, samples, scribe, sceneSetter). `defaultLayout` omitted. Skin id `oikoscapades`.
- 40 topics in the 40–110 band; 8 categories × 5 topics; ids unique, all `xoi`.
- Every topic has id/name/question/poles/widget/risk/source; 2 poles each; pole keys unique within topic.
- 12 profiles (8 archetype + 4 fictional samples); 480 ratings; every profile rated on every topic; `count` matches.
- Rating invariants hold on all 480: |receptivity| ≤ |advocacy| per pole with matching sign; intensity = signed largest-|value| pole.
- Research doc has all six sections in substance (§1 framing, §2 rationale §2.1–§2.40 matching the topic sources one-to-one, §3 reasons+statistics+movers for all 80 poles, §4 archetype research with emblem refs, §5 gap analysis, §6 sources with URLs); every topic named.
- Scribe and Scene Setter templates carry reasons, statistics, attribution, meeting points, gaps, and the open question; no debate/dialectic/winner language.
- 12 emblem SVGs, all parse.
- `xoi` is unused in every existing skin — no collision (checked by grep across capades-skins).

## 3. Defects and gaps

### 3a. Widget `slider` is not a widget the app implements — REAL DEFECT, blocks rendering

All 40 topics carry `widget: "slider"`. No existing skin uses that value, and the app's widget dispatch recognizes only `linear-sliders`, `trilinear-sliders`, `quad-sliders`, `monopole-slider`, `trilinear-line`, `xy-switchbox` (plus single-shape topics). The 9 `"slider"` hits in the app code are ARIA `role="slider"` attributes, not widget names. As delivered, the skin's rating UI has no renderer. **Fix:** the natural widget for 2 independent stance poles is `linear-sliders` (78 existing topics). I did NOT apply the fix: the widget choice is a taxonomy decision per topic (a few topics may genuinely be switchbox/line candidates), so it belongs to the academic review, not a silent one-word change.

### 3b. Zero glyphs — GAP

0/40 topics carry a `glyph`. Every production skin has glyphs on 100% of topics (Polis 111/111, Sex 382/382, Sage 54/54). The map paints leaf icons from glyphs, so the skin would render without icons. Not checklist-required, but a real gap: glyphs must be added at wiring or by the researcher.

### 3c. §4 archetype "why" lines are templated — QUALITY FLAG

All 8 archetypes' "why" cite one of only two reason-pairs (Tenure's "build equity; control alterations" or Building form's "reduce neighbor noise; gain outdoor privacy"), and every one reads "Open on X (secondary); closed to reversal on Y (core)". Same defect class as the Sex cuckold identical-Reasons issue (which the owner ordered fixed). The review should judge whether distinct per-archetype reasoning is needed.

### 3d. Research size

26,744 bytes as delivered; 30,336 after the §4 fold-in. The guide's sizing is ~13–18 KB with "much over 25 KB, trim §3.2 and §3.4". The excess is §3.3 bulk (verified statistics), which the guide says carries the document — noted, not a problem. The review may still trim.

## 4. Statistics — spot-checks pass; the no-stat set does NOT survive resampling

**Spot-checks on the researcher's real statistics (both confirmed exactly):**
- NAR 2023, 47% detached / 53% attached — confirmed against the NAR release.
- NYFed 2025, 48.9% of renters strongly prefer owning — confirmed against the primary source itself (SCE Housing chart packet 2025, p. 23, question QR8). (Note: 48.9% also happens to be the NYC renter share in ACS 2025 — a coincidence, not an error; the chart-packet cell settles it.)

**Resample of the no-stat markers (required by the dispatch rules: no absence claim is accepted without recorded searches, and the package carries none — only a methodology sentence):**
10 poles resampled, each with a fresh second-angle search. **10 of 10 flipped.** The no-stat verdicts are not reliable.

| Pole | Found statistic | Class |
|---|---|---|
| Small (Home size) | Trulia/Harris 2017: 60.6% of >2,000 sq ft occupants would choose smaller; 70.3% of >3,200 sq ft | Direct |
| Shared (Household sharing) | AARP 2018: 50% currently share or would consider sharing their home | Direct |
| Protected free time (Work time) | YouGov 2021: 67% prefer a four-day week (10-hour days, same pay); 72% of full-time workers | Direct |
| Solitary (Rest) | Verasight Aug 2025: 30.1% would rather spend free time by themselves; 81% feel favorably toward alone time (CivicScience) | Direct |
| Few (Possessions) | Becoming Minimalist 2021: 27% have too much; 24% say more would decrease happiness | Direct |
| Independent (Energy supply) | Pew 2019: 46% gave serious thought to rooftop solar; Jan 2022: 39% + 8% installed | Direct |
| Limited (Digital presence) | Pew 2026: 53% spend too much time on smartphone; 45% tried to cut back; 75% say simpler tech is a lifestyle upgrade (Harris/Quad 2026) | Direct |
| Farther (Travel range) | MMGY Winter 2025: ~8 in 10 plan a vacation in 12 months; 41% name visiting somewhere new as top 2026 resolution | Neighbour |
| Plant-centered (Food pattern) | Gallup: 5% vegetarian (2018), 4% (2023); ~1 in 4 cut back on meat (2019) | Neighbour |
| Pool (Household finance) | Bankrate/YouGov Dec 2025: 38% fully combine, 26% separate, 36% mix | Neighbour (prevalence, same class as the AVMA dog-ownership figure the researcher accepted) |

**Fold-in:** all 10 were folded into §3 with their sources added to §6 (direct figures stated plainly, neighbours honestly marked), plus a dated coordinator's note in the research doc. The researcher's reasons and movers are untouched. §3 no-stat count: 57 → 47.

**Why this happened:** the researcher's stated principle ("behavior is not desire") is coherent, and the two no-stat cases I examined before resampling (Animal-free, Water use) are defensible under it. But the principle does not explain these 10 misses — the YouGov four-day-week figure, the Pew solar figure, and the AARP sharing figure are all stated preferences that a genuine "pole labels + survey/statistics" search surfaces immediately. Either the searches were not genuinely done per pole, or the bar applied was far stricter than the principle states. Note also an inconsistency: the researcher accepted a prevalence figure for the Animals pole (AVMA 43.7% own dogs) while marking Pool no-stat when an equivalent prevalence figure (Bankrate 38/26/36) exists.

**Recommendation:** the remaining 47 markers should be treated as unverified, and the academic review should rule whether they need a full re-do with genuine per-pole searches — the same treatment the marker re-run gave Worker C's failed blocks (276/419 flipped on re-do). At a 10/10 flip rate, a patch is not enough; the question is only who does the re-do and when. My recommendation is a full re-do; the review decides.

## 5. Owner rulings queued (from the proposal + audit — NOT decided here)

- Meter: `commitment` proposed (alternatives: preference, orientation). Owner rules.
- Stance mode proposed (behavior can arise from choice or constraint, so advocacy ≠ conduct). Owner rules; action mode remains an option.
- `xoi` prefix: collision check DONE by this check — no collision. Needs only the owner's confirmation.
- How to record actual circumstances vs desired life (conditional preference? constraints? ambivalence?). No new JSON fields proposed as settled.
- Whether mostly-US evidence is appropriate for an international audience; seek broader evidence at review.
- Receptivity-formula limitation: it cannot represent openness to a pole with zero advocacy. Owner to assess, not treat derived receptivity as a direct psychological measure.
- Tie-ordering for intensity (first pole in stable order when magnitudes tie) and the equal-openness-across-topics simplification — both provisional.
- No recommendation to adopt any way of living; conventional and alternative forms equally legitimate subject to feasibility and consent.

## 6. What this check did not do

No rewrite of reasons, movers, ratings, or taxonomy. No widget fix applied (see §3a). No production integration, embed, or deploy — those wait on the academic review and the owner's rulings. No claim about the skin's quality as a map (taxonomy soundness, pole boundaries, archetype quality) — that is the academic review's judgment.

— *YoBiche, 2026-12-04*

## Addendum — re-do, widget fix, glyphs (YoBiche, 2026-12-04, owner-ordered)

### Statistic re-do — DONE (owner: "you do full re-do")
Three workers re-searched all 47 remaining no-stat markers with second-angle searches; YoBiche audited (8 found statistics verified exactly against their sources; all 3 confirmed no-stats re-searched on a fresh angle). **Result: 45 of 47 flipped.** Final: **42 direct preference figures, 3 neighbours honestly marked** (Animal-free, Separate, Just-in-time), **2 confirmed no-stat** (Specialize; Passive-first). The audit flipped Household autonomy (Angi 2023: 51% of men want total ownership of home-investment decisions) and upgraded Distributed to direct (Pew-Knight 2026: 34% of US adults say online relationships can be just as meaningful). All 45 were folded into §3 with sources in §6; the Pool/Separate Bankrate year labels were aligned (Dec 2025 fieldwork, published Feb 2026). **The research now carries statistics on 78 of 80 poles (97.5%).** The 2 remaining markers are honest no-stats, not search gaps. Findings files: `~/workspace/scratch/oikos-redo-2026-12-04/findings-{A,B,C}.json`.

### Widget fix — DONE (owner: "change to linear-sliders if appropriate or other if not")
All 40 topics carried the non-existent `slider`. Decided per topic from the pole semantics and the rating data (profiles rate these mostly as leans, but the poles are the question):
- **`trilinear-line` (17):** the two poles are ends of one continuous dimension — Building form, Settlement, Home size, Rootedness, Household sharing, Generations, Parenthood, Household animals, Daily transport, Travel range, Work time, Possessions, Financial margin, Food pattern, Water use, Neighbor ties, Digital presence.
- **`linear-sliders` (23):** the two poles are independent endorsements (two kinds/arrangements you can hold separately) — Tenure, Care provision, Work location, Mobility equipment, Access planning, Daily rhythm, Household labor, Provisioning, Rest, Product lifetime, Acquisition, Household finance, Food preparation, Food sourcing, Outdoor space, Mutual aid, Decision making, Social venue, Belonging, Energy supply, Thermal comfort, Waste handling, Household resilience.
No topic needed `xy-switchbox`. `archetype` left as `null` (matches the 57 existing two-pole `trilinear-line` topics; the house rule's `archetype: "line"` describes the 3-pole Line shape, and the app reads no topic `archetype` field). **Rating migration (required, not cosmetic):** the app stores a line topic's rating as a single scalar under the `line` key (`06c1-profile-ingest.js`, `02o2-stance-scales.js`) and cannot derive one from 2 pole keys (`sxDeriveTrilinearLine` returns null below 3 keys), so the 17 line topics' 204 ratings were migrated from per-pole keys to `{intensity, line}`: `line = clamp(pole1 − pole0, −100, 100)`, positive toward the RIGHT (last) pole, intensity unchanged (the signed largest-|value| pole). Convention verified against the app code (derivation sign; cross-slider "RIGHT (+100)") and the production Bio example (line −52 / intensity 60 fits pole0=60, pole1=8). The 23 `linear-sliders` topics' ratings are byte-identical (hash-verified); the pre-migration JSON is backed up at `~/workspace/scratch/oikos-json-pre-line-migration-2026-12-04.json`. The migration is lossy by design — two pole values become one lean, which is the line's semantic for one-dimension topics.

### Glyphs — DONE (owner: "do the glyphs")
All 40 topics now carry a `glyph` (simple stroke path, 24×24, in the existing skins' register) and a `glyphLabel`. Paths syntax-validated (strict per-command argument counts); no SVG renderer is available on this VM, so they have not been visually rendered here — the first live render (or the owner's eye) confirms them.

### What changed since the original check
§3 no-stat count: 57 → 2. Research: 26,744 → 41,758 bytes. Skin JSON: 40 topics, 23 linear-sliders / 17 trilinear-line, 40/40 glyphs, 480 ratings, 0 invariant violations, structural check still 0 problems. The widget, glyph, and §4-templating items from §3 of this check are now closed by the owner's direct orders (not the review); the §4 templating flag and the owner's queued rulings (meter, stance mode, actual-vs-desired, US evidence) remain for the academic review and the owner.
