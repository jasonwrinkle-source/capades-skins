# Functional Specification — The FlexCapades App (Authorized Snapshot)

> **Status:** AUTHORIZED functional specification, for the owner's ruling on the
> Flex map. Written by YoBiche (2026-11-30) from a read-only code investigation,
> at the owner's direction: whole app, used once or twice, to judge whether the
> Flex skin's usage topics are appropriate for a flex map.
> **Authorization:** the owner (Jason) ordered this spec and set its scope
> (2026-11-30): the whole app; a snapshot for this review, not a living document;
> no maintenance process. When this spec and another source disagree about what
> the app does, this spec wins — it is the authorized statement.
> **Evidence:** the feature catalog at
> `flex-app-feature-catalog-2026-11-30.md` (in this repo, alongside this spec;
> 71.5 KB, 44 features, each grounded in the code with file + line citations). This spec is
> the authoritative statement; the catalog is the evidence behind it. Where this
> spec states a feature, the catalog entry (F-number) gives the code citations.
> **Repo state this spec describes:** main at `690d153f` (2026-11-30); live build
> `2026-11-30_0637` on capades.io, sex.capades.io, flex.capades.io. The app's
> code did not change between the catalog and this spec.

---

## 0. What this spec is for (read first)

The Flex skin is a map of the app itself — its features and flows, rated by the
stake you have in each. An independent researcher judging that map cannot know
what the app actually does from general knowledge. This spec tells them: it
states, feature by feature, what the app does and how you use it, so the
researcher can compare the map against the reality and judge whether the
map's topics are appropriate.

The question this spec serves is the owner's: **are the Flex skin's usage
topics appropriate for a flex map?** The spec does not answer that question.
It gives the researcher the facts to answer it. How to use it for that
judgment is §7.

**Scope:** the whole app — every feature and flow, including the ones no Flex
topic names. A feature the map omits is as much a fact as a feature it names.

---

## 1. The count — 25 usage topics, not 22

The Flex skin has **25 usage topics and 7 advisory topics — 32 total.**

The "22" was the count when the Flex skin was built (2026-11-25). Three usage
topics were added after that:

| Added topic | id | Category |
|---|---|---|
| Branch ratings and limits | `xfl0030` | Rating |
| Scene Sentinel | `xfl0031` | Planning the night |
| Sample archetypes | `xfl0032` | Learning it |

All three carry the Guide link that marks a usage topic. **The review question
is therefore about 25 usage topics, not 22.** Any judgment that says "22
topics are appropriate" is answering the wrong count.

Usage vs advisory is told apart in the skin by the Guide link: usage topics
carry a Guide `communities` entry linking to
`/hosted/guide.html#flex-<slug>`; advisory topics carry none. All 25 topics in
Rating, Comparing, Planning the night, Keeping it, Guarding it, and Learning
it have the link; all 7 in Shaping it do not.

---

## 2. What the app does — the 44 features

Each feature is one plain sentence: what it does, and how you use it. The
catalog entry (F-number) gives the full description and the code citations.
Features are grouped by the Flex skin's categories, so the researcher can
compare each category's topics against its features directly.

### 2.1 Rating — the map, the placard, the widgets

- **F1. The hypermap.** A zoomable map of the active skin's topics, painted
  with your ratings (green into it, yellow curious, red not into it, gray
  unrated); tap a node to open its rating sheet, tap a line to select its
  branch, double-tap a node to edit its note and marks.
- **F2. The placard.** The rating sheet for a topic (or a branch): the sliders,
  the marks, the note, the prevalence data. This is where rating happens.
- **F3. The rating widgets.** The controls for a topic — triangle, tetrad,
  compass, pentad, hexad, heptad, octad, switchbox, linear sliders, and the
  cross slider — matched to the topic's pole count and shape.
- **F4. The rating model.** What a rating is: leaning (which pole), appetite
  (how much), intensity (how strongly), and marks (favorite, limit, not
  interested, fantasy only, already tried). The contract the engine scores on.
- **F5. Branch rollup and branch rating.** A branch's disc shows the rollup
  (the strongest / average) of the ratings inside it; and a rating set on a
  branch hub rolls down to unrated topics beneath it (see §5).
- **F6. The topic picker.** The "?" picker: jump to any topic by name instead
  of finding it on the map.
- **F7. Map detail control, legend, hanky code chart.** How much of the map
  shows (Compact / Medium / Full), the legend for the colors, and the hanky
  code chart for the branch symbols.

### 2.2 Comparing — pair views, groups, shared appetite

- **F8. The pair views.** Cross (⋈), Straight (⊙), and Circle Minus (⊖): two
  profiles' maps laid over each other, showing where they meet and where they
  part, with a match score.
- **F9. Groups of three or more.** The same comparison for a group: the
  group's shared map, its shared appetite, and its match.
- **F10. Shared appetite.** A pair (or group) runs at the lower of its
  members' appetites — the bottleneck, not the average.
- **F11. Blind comparison.** Compare two profiles without either seeing the
  other's ratings until both have rated — the blind import and the blind mode.

### 2.3 Planning the night — Hot List, Scene Setter, Heat, Scribe, Sentinel

- **F12. The Hot List.** The Outline / list view: your topics as a list,
  ordered by popularity of answers, most popular first, with shared appetite
  as the paint color. Rating from the list.
- **F13. Scene Setter.** The negotiation guide and the play guide: it turns
  two profiles' ratings into a written guide for negotiating and playing a
  scene, with a discussion plan, an e-signature form, and BYOK AI generation.
- **F14. Heat.** The flame: a profile's (or a pair's) heat level, from the
  ratings, shown on the profile tab and the pair view.
- **F15. Scribe.** The writer: it composes a story or a discussion (indaba)
  from the profiles' positions, with their reasons and statistics, in the
  four operations (Cross, Straight, Minus, Full arc). BYOK AI generation.
- **F16. Scene Sentinel.** The live scene monitor: it runs during a scene,
  collecting changing ratings, with check-in timers and alerts, and a
  GibberWear watch link (BLE + ultrasound) for live metrics.

### 2.4 Keeping it — profiles, palimpsest, rosters, sync cards

- **F17. Profiles.** Create, edit, store, and switch profiles; each profile
  is a set of ratings on a skin, with its own notes, marks, veil, and heat.
- **F18. Archetype projection.** "Which archetype am I?": the app compares
  your ratings against the skin's archetypes and tells you which you are
  closest to.
- **F19. Palimpsest.** Dated layers: a sample that exists in several years
  (e.g. a party platform in 2008 and 2012) shares one emblem, and the year
  rides as a small inset number the app draws at display time.
- **F20. Roster packs + the roster freemium.** A roster is a set of profiles
  (up to 5 free; a $5 30-day window buys add/remove on one larger roster, via
  Patreon). Roster packs are shareable files of profiles.
- **F21. Sync cards + share links + QR.** How a profile travels: a sync card
  (a compact profile record), a share link, or a QR code — scanned or opened
  to import the profile.
- **F22. Export / capture.** Export a profile as a file, and capture the map
  as an image (PNG).

### 2.5 Guarding it — the veil, privacy, analytics

- **F23. The veil.** A per-profile visibility threshold (default 50): topics
  rated below it stay hidden from the other side. The veil popover sets it.
- **F24. Privacy.** What leaves the device, and with what in it: profile
  exports carry only shared notes (private notes stay home); the blind
  import strips identifying data; nothing is uploaded without the user
  sending it.
- **F25. Analytics.** The visitor counter and anonymous ratings: collected
  always (never disabled), with a consent toggle, sent to the server counter.

### 2.6 Learning it — gate, quickstart, guide, samples, About

- **F26. The gate.** The front door: the landing page that routes you to a
  skin (sex, polis, flex, and the rest) and explains what the app is.
- **F27. The quickstart.** The three-step onboarding path (54 topics, 3 per
  category, ~18 minutes) that gets a new user rated and on the map.
- **F28. The guide + the docs system.** The guide (How it works, Compare,
  Glossary, FAQ, Flyer, Methodology, Privacy, Sitemap, TaxoPolemics) — the
  written manual, linked from each usage topic's About panel.
- **F29. Sample archetypes.** The built-in profiles in the + menu: the
  archetypes and samples a user can load as a starting profile.
- **F30. About dialog + AI key dialog + External References.** The About
  dialog (version, build); the app-wide BYOK key manager (one saved key for
  Scribe, Scene Setter, and the guides); and the References dialog (the
  sources behind the statistics).

### 2.7 The app shell — views, skins, PWA, loading

- **F31. The view system.** The View menu and the six views (Map, Hot List,
  Scene Setter, Scribe, Scene Sentinel, and the profile view) under one app
  header.
- **F32. The skin system.** The catalog of skins, the loader, and switching
  between skins (each skin is a map of a domain, with its own topics,
  archetypes, and research).
- **F33. PWA.** The app installs as a Progressive Web App (service worker,
  app-update check) so it runs from the home screen.
- **F34. Lazy AI feature pack.** The feature loader: AI features (Scribe,
  Scene Setter generation) load on demand rather than at startup.

### 2.8 Tools and imports

- **F35. FetLife importer + mapping editor.** Import a FetLife fetish list
  and map it onto the Sex skin's topics, with a mapping editor for the
  matches that need a human call.
- **F36. Test imports.** Fill a profile from a KinkTest, BDSMtest, or
  Yes / No / Maybe result (pasted scores or answers).
- **F37. Scan or Import.** Import a profile from a QR code (camera) or a
  file — the import side of the sync cards.
- **F38. Pitch Pitcher.** A third writer, alongside Scribe and Scene Setter:
  it pitches a scene (a short, vivid proposal) from the active profile's map.
- **F39. NovelAI story fields.** A Scribe output path: the story's fields
  (setting, characters, and the rest) for NovelAI.
- **F40. Local communities finder.** Opt-in discovery of nearby communities
  (OpenStreetMap), for finding people and places.
- **F41. Image export + Ninja Transfers.** Export the map as an image, and
  order it printed on a shirt (Ninja Transfers).
- **F42. Celebration and milestone dialogs.** The completion dialog, the
  54-topic milestone, and the first-pass payoff — small celebrations as you
  rate.
- **F43. Songbook + avatar music.** The songs; clicking the avatar plays a
  verse.
- **F44. Layout editor.** The power-user map-tuning tool: Anneal and autofit,
  Measure, Text and center, Node shrink, One branch, One topic, and Tilt —
  for reshaping how the map lays out.

---

## 3. The topic-to-feature mapping — all 25 usage topics verified

Every usage topic names a real feature. The table gives, for each topic, the
feature(s) behind it and the catalog entry where the code citations live. No
usage topic lacks a feature (see §5 for the one the catalog wrongly flagged).

| # | Usage topic | Feature(s) behind it | Catalog |
|---|---|---|---|
| 1 | Where you rate | The hypermap, the placard, the topic picker, the map detail control | F1, F2, F6, F7 |
| 2 | Leaning and appetite | The rating model (leaning, appetite) | F4 |
| 3 | The cross slider | The rating widgets (cross slider) | F3 |
| 4 | Intensity | The rating model (intensity) | F4 |
| 5 | Branch ratings and limits | Branch rollup and branch rating; branch Limit gating | F5 (§5) |
| 6 | The pair views | The pair views (Cross / Straight / Circle Minus) | F8 |
| 7 | Groups of three or more | Groups of three or more | F9 |
| 8 | Shared appetite | Shared appetite | F10 |
| 9 | What Minus is for | The pair views (Circle Minus) | F8 |
| 10 | The hot list | The Hot List | F12 |
| 11 | Scene Setter | Scene Setter | F13 |
| 12 | Heat | Heat | F14 |
| 13 | Scribe | Scribe | F15 |
| 14 | Scene Sentinel | Scene Sentinel (incl. GibberWear watch link) | F16 |
| 15 | Profiles | Profiles; export / capture (profile files) | F17, F22 |
| 16 | Palimpsest | Palimpsest | F19 |
| 17 | Roster packs | Roster packs + the roster freemium | F20 |
| 18 | Sync cards | Sync cards + share links + QR; Scan or Import | F21, F37 |
| 19 | The veil | The veil | F23 |
| 20 | Privacy | Privacy (incl. blind comparison) | F24, F11 |
| 21 | Analytics | Analytics | F25 |
| 22 | The gate | The gate | F26 |
| 23 | The quickstart | The quickstart | F27 |
| 24 | The guide | The guide + the docs system | F28 |
| 25 | Sample archetypes | Sample archetypes; archetype projection | F29, F18 |

**Reading:** 25 of 25 usage topics map to a verified feature. The map does not
name a feature that does not exist. (Whether it names every feature it ought
to is §4.)

---

## 4. Features with no Flex usage topic — 16

These exist in the app but no usage topic names them. They are the heart of
the "is 25 appropriate" question: if the map is supposed to be "how you use
the app," a substantial feature with no topic is a gap; a sub-feature or a
piece of supporting UI is not necessarily one. They fall into three groups.

### 4.1 Genuine omissions — substantial features the map arguably ought to name (4)

| Feature | Catalog | Why it matters |
|---|---|---|
| Layout editor (Anneal, Measure, Tilt, etc.) | F44 | The largest unmapped feature. A real surface for reshaping the map. A power-user tool, so it may be out of scope for a "how you use the app" map — but it is substantial, and the researcher should weigh it. |
| FetLife importer + mapping editor | F35 | A major import path. No topic names importing from FetLife. |
| Test imports (KinkTest / BDSMtest / Yes-No-Maybe) | F36 | Ways of filling a profile. No topic names them. |
| Pitch Pitcher (the third writer) | F38 | A whole writer, alongside Scribe and Scene Setter — both of which have topics. A writer with no topic is the clearest omission of the four. |

### 4.2 Sub-features of a mapped feature — the question is whether the parent topic's scope includes them (6)

| Feature | Catalog | Parent topic |
|---|---|---|
| NovelAI story fields | F39 | Scribe |
| Blind comparison (mode + blind import) | F11 | Privacy / Sync cards |
| GibberWear watch link (hardware, setup, metrics) | F16 | Scene Sentinel (the topic's hovertip names it in passing) |
| Archetype projection ("Which archetype am I?") | F18 | Sample archetypes |
| The AI key dialog (app-wide BYOK key manager) | F30 | Scribe / Scene Setter |
| Image export + Ninja Transfers shirt | F41 | Profiles (borderline — it is an export, and the profile-file export sits under Profiles; the shirt is its own thing) |

These do not necessarily need their own topics. The researcher should judge
whether the parent topic, as written, is understood to include them — and if
not, whether that is a gap or a reasonable scope line.

### 4.3 Supporting UI and ambience — arguably out of scope for the map (6)

| Feature | Catalog | Note |
|---|---|---|
| Celebration / milestone dialogs | F42 | Ambience, not a feature you use. |
| Songbook + avatar music | F43 | Ambience. |
| PWA (installable app, app-update) | F33 | The shell, not a feature of the map. No topic names installing the app. |
| External References dialog | F30 | Supporting UI (the sources behind the statistics). |
| Local communities finder | F40 | Opt-in discovery; a small surface. |
| The view system / skin system / lazy AI pack | F31, F32, F34 | The shell and the substrate, not features you use. |

---

## 5. Correction — Branch ratings and limits IS verified (the catalog was wrong)

The feature catalog (§4, §6, §7) flagged the topic **Branch ratings and
limits** (xfl0030) as UNVERIFIED — "no roll-down and no branch-level Limit
gate were found." That finding is wrong. Both halves of the topic are in the
code, and this spec corrects the record. The catalog's error was searching
for the mechanism under the wrong names (`rateBranch`, `branchRating`,
`rollDown`); the actual mechanisms are named differently.

**The topic's claim** (its question, verbatim): "You don't have to rate every
leaf one by one — you can rate a whole branch hub (which rolls down to
unrated topics beneath it) or mark a branch as a Limit (which gates every
topic under it: a branch Limit beats a topic Favorite). How do you rate the
tree?"

**Half 1 — rate a branch hub, rolls down to unrated topics: VERIFIED.**
`sxFillAncestorFlanks` (`app/js/modules/02o-ratings-scales.js:382-399`):
for a topic, if a flank (give or receive) is not known on the topic itself,
it walks up the ancestors (branch/category nodes) and fills that flank from
the nearest ancestor that has it. Used in pair classification (`RaSingle`,
same file). The placard opens for Category and Subcategory nodes too
(`sxOpenMarkPlacard`, `app/js/modules/03e1-mark-dialog.js:220-230`), with
rating inputs that store a flank rating on the branch node
(`sxStoreFlankRating`), so a user can rate a branch hub and the rating rolls
down to topics beneath it that lack that flank. Nuance: it is per-flank, not
whole-topic — a topic rated on give but not receive inherits only receive
from the branch.

**Half 2 — mark a branch as a Limit, gates every topic under it: VERIFIED.**
Ancestor-limit propagation, in three places:
- `sxScoreTopicForVeil` (`02o-ratings-scales.js:299-302`): if any ancestor
  is marked "limit" (`isBranchLimited`), the topic scores -100.
- `sxIsBranchLimited` (`02o-ratings-scales.js:490-499`): a dedicated
  function checking whether a branch is limited via its ancestors.
- `sxAnnotationState` (`02o-ratings-scales.js:514-516`) and
  `sxHasAppliedMarker` (`02o-ratings-scales.js:528-535`): a topic counts as
  having the "limit" marker when an ancestor has it.
- "A branch Limit beats a topic Favorite" is explicit at line 302: a
  favorite scores 100 only `&& !isBranchLimited` — a branch limit overrides
  a topic favorite.

**Consequence for the counts:** 25 of 25 usage topics map to a verified
feature (not 24 of 25). Zero usage topics lack a feature. The catalog's §7
counts are corrected accordingly.

---

## 6. Advisory topics — what the code says about each

These are open questions, not features. The code check says whether there is
anything behind each one, so the researcher can tell a live question from a
settled one.

| Advisory topic | What the code says |
|---|---|
| Roster hosting | **Genuine open question.** The roster freemium exists (F20), but there is no "roster hosting" feature — no server, no hosting model, no place rosters live in the code. The hosting model is unruled. |
| The guide's version | **A version decision, not a feature.** The app reports Version 5.0 (About dialog). Whether the guide steps to 5.1 is a decision, not something the code can settle. |
| The DJ view | **Not built. Genuine open question.** No DJ view, room view, or DJ-at-the-door surface exists in the code. The Straight match already shows a group's shared liking, which the topic itself names as the alternative. |
| Eastern stacks | **Real gap, verified.** Forescapades has 58 samples, all archetypes, all Abrahamic creeds. Zero Hindu, Buddhist, Taoist, Jain, Sikh, Shinto, or Confucian samples (checked by parsing `app/data/skins/forescapades.json`). |
| The civilizational octad | **Ruled forgotten — moot.** Per the project's record, the Civilizational Octad was ruled forgotten on 2026-11-26 and is not to be re-raised. The topic is still on the map, but the question is settled; treat it as a historical entry, not a live question. |
| Who sees what | **The veil exists; the question is its policy.** The veil (F23) is implemented. The topic asks whether there should be more control, as it is, or more open by default — a policy question about an existing feature. |
| The next skin | **A question, not a feature.** There is no feature behind "what should the next skin be." (The skin system, F32, is the substrate for adding one.) |

---

## 7. How to use this spec to judge the question

The question is: **are the Flex skin's usage topics appropriate for a flex
map?** This spec gives the researcher the facts; the judgment is theirs (and
then the owner's). The framework:

1. **Every topic must name something real.** §3 shows all 25 do. If any topic
   had named nothing, that would count against the map. None does.
2. **The features that matter for "how you use the app" should be named.**
   §4.1 lists four substantial features with no topic (Layout editor, FetLife
   importer, test imports, Pitch Pitcher). The researcher should judge each:
   is it a feature a "how you use the app" map ought to name, or is it
   reasonably out of scope (a power-user tool, an import path, a third writer
   the map's author chose not to include)? Pitch Pitcher is the sharpest case
   — a whole writer with no topic, while the other two writers have one.
3. **Sub-features and supporting UI do not necessarily need topics.** §4.2
   and §4.3 list ten features with no topic that are sub-features of a mapped
   feature or supporting UI. The researcher should judge whether the parent
   topic's scope, as written, includes them — and not count their absence as
   a gap unless the parent topic plainly does not cover them.
4. **The count follows from the answers.** If the researcher finds that one
   or more of the §4.1 features ought to be named, the appropriate count is
   higher than 25. If they find that some of the 25 topics name something too
   small to be a topic (a sub-feature that should fold into its parent), the
   appropriate count is lower. The spec does not presume 25 is right; it
   gives the researcher the feature list to test it against.
5. **The advisory topics are not part of the count.** They are open questions
   (the room's say on what to build or decide), not features. Judge them by
   §6 — whether each is a live question or a settled one — not by whether
   they map to a feature.

---

## 8. Limitations and provenance

- **Code-only.** Nothing was run; no behavior was observed in a browser. A
  feature verified in the code could still be broken, hidden, or unreachable
  in the live app, and a feature not found in the searched modules could live
  somewhere not searched. The catalog names the modules it read per entry;
  the main risk is a feature implemented in a file the investigation did not
  open.
- **Snapshot.** This spec describes the app at main `690d153f` (2026-11-30)
  and live build `2026-11-30_0637`. The app changes with every deploy. This
  spec is not maintained; if the app changes, the spec goes stale. That is by
  design (owner's ruling: used once or twice, no maintenance process) — but a
  researcher using it after a later deploy should check whether the feature
  they are judging still behaves as stated here.
- **The catalog is the evidence.** Every feature in §2 cites its catalog
  entry (F-number), and the catalog cites file + line. If this spec and the
  catalog disagree, this spec wins (it is the authorized statement) — except
  where this spec itself corrects the catalog (§5), in which case the
  correction and its citations are the authority.
- **What was not verified from the code:** the exact Quick Start count per
  skin (the legend says 54 topics, 3 per category, ~18 min; whether it is
  exactly 3 per category on every skin was not verified); the palimpsest
  year-overlay rendering rule (stack loading verified in code; the overlay
  rule comes from the project's record, 2026-11-28); the analytics server
  endpoint (client side verified; the server was not read).

---
*End of authorized functional specification. Awaiting the researcher's
judgment — and then the owner's ruling on whether the Flex map's topics are
appropriate.*
