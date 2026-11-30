# Flex App Feature Catalog — read-only code investigation

> **Purpose:** ground the authorized functional specification of the FlexCapades
> app, so an independent researcher can judge whether the Flex skin's usage topics
> are appropriate for the Flex map. This catalog says what the app actually does,
> from the code — not from general knowledge, and not from what the Flex skin
> claims.
> **Method:** read-only. Parsed the Flex skin JSON with Python; read the HTML
> parts (`app/html/`), the JS modules (`app/js/modules/`, 92 files), the skin
> loader, the view-nav and scene-sentinel code, and the site pages
> (`site-tree/public_html/hosted/`). Did not run the app or start a server. Every
> feature cites file + line. Where the code did not show a feature, that is
> recorded as unverified rather than guessed.
> **Repo state:** local clone `~/workspace/FlexCapades`, main at `690d153f`
> (the academic-review spec filing — a docs-only commit, 1 file, no app code
> touched; it sits on top of `c4062365`, the Quest rating-coherence fixes).
> Main moved during this investigation; the feature catalog is unaffected
> because the new commit touches no app code. Date: 2026-11-30. Git status
> clean at the end — the investigation was read-only on the repo.
> **Scope note from the owner (2026-11-30):** whole app; used once or twice,
> maybe — a snapshot for this review, not a living spec; no maintenance process.

---

## 0. The count problem — read this first

The brief said "22 usage topics." The Flex skin on main today has **25 usage
topics and 7 advisory topics — 32 total**, not 22 + 7 = 29. Three usage topics
were added after the Flex skin was built (2026-11-25):

| Added topic | id | Category |
|---|---|---|
| Branch ratings and limits | `xfl0030` | Rating |
| Scene Sentinel | `xfl0031` | Planning the night |
| Sample archetypes | `xfl0032` | Learning it |

All three carry a Guide `communities` link (the marker of a usage topic), so
they are usage topics. The "22" was the count at build time. **The review
question is therefore about 25 usage topics, not 22** — and the catalog below
covers all 25. The three newer topics are flagged where they appear.

**How usage vs advisory is told apart in the skin:** usage topics carry a Guide
`communities` entry linking to `/hosted/guide.html#flex-<slug>`; advisory topics
carry none. Verified by parsing the JSON: all 25 topics in Rating, Comparing,
Planning the night, Keeping it, Guarding it, and Learning it have the guide
link; all 7 in Shaping it do not.

---

## 1. The Flex skin's topics (the map under review)

Skin: Flexcapades, meter word `stake`, domain "the Flexcapades app itself"
(`app/data/skins/flexcapades.json`). About: "How you use Flexcapades, and how
you want it to grow: the features and flows of the app itself, rated by the
stake you have in each — plus the open questions the project is still
deciding, where the room gets its say."

### 1.1 Usage topics (25)

| # | Topic | id | Category | Widget |
|---|---|---|---|---|
| 1 | Where you rate | xfl0001 | Rating | trilinear-line |
| 2 | Leaning and appetite | xfl0002 | Rating | trilinear-line |
| 3 | The cross slider | xfl0003 | Rating | xy-switchbox |
| 4 | Intensity | xfl0004 | Rating | trilinear-line |
| 5 | Branch ratings and limits | xfl0030 | Rating | trilinear-line |
| 6 | The pair views | xfl0005 | Comparing | trilinear-line |
| 7 | Groups of three or more | xfl0006 | Comparing | trilinear-line |
| 8 | Shared appetite | xfl0007 | Comparing | xy-switchbox |
| 9 | What Minus is for | xfl0008 | Comparing | trilinear-line |
| 10 | The hot list | xfl0009 | Planning the night | trilinear-line |
| 11 | Scene Setter | xfl0010 | Planning the night | trilinear-line |
| 12 | Heat | xfl0011 | Planning the night | trilinear-line |
| 13 | Scribe | xfl0012 | Planning the night | trilinear-line |
| 14 | Scene Sentinel | xfl0031 | Planning the night | trilinear-line |
| 15 | Profiles | xfl0013 | Keeping it | trilinear-line |
| 16 | Palimpsest | xfl0014 | Keeping it | trilinear-line |
| 17 | Roster packs | xfl0015 | Keeping it | trilinear-line |
| 18 | Sync cards | xfl0016 | Keeping it | trilinear-line |
| 19 | The veil | xfl0017 | Guarding it | trilinear-line |
| 20 | Privacy | xfl0018 | Guarding it | trilinear-line |
| 21 | Analytics | xfl0019 | Guarding it | trilinear-line |
| 22 | The gate | xfl0020 | Learning it | trilinear-line |
| 23 | The quickstart | xfl0021 | Learning it | trilinear-line |
| 24 | The guide | xfl0022 | Learning it | trilinear-line |
| 25 | Sample archetypes | xfl0032 | Learning it | trilinear-line |

### 1.2 Advisory topics (7) — "Shaping it"

| # | Topic | id | What it asks |
|---|---|---|---|
| A1 | Roster hosting | xfl0023 | Where should roster packs live — hosted here, in the open, or on your own server? |
| A2 | The guide's version | xfl0024 | Stay at guide 5.0, steady, or step to 5.1, the new shape? |
| A3 | The DJ view | xfl0025 | Should a DJ-at-the-door room view be built? |
| A4 | Eastern stacks | xfl0026 | Should Forescapades add Hindu, Buddhist, or Taoist stacks? |
| A5 | The civilizational octad | xfl0027 | Should the drafted eight-pole civilizations topic be homed in Polis, or left out? |
| A6 | Who sees what | xfl0028 | More control over the veil, as it is, or more open by default? |
| A7 | The next skin | xfl0029 | Another stance map, another play map, or enough skins? |

---

## 2. Feature catalog

Each entry gives: plain-language name; what it does; how the user uses it;
what it depends on; and the Flex usage topic it maps to (or "no topic").

### 2.1 Rating — the map, the placard, the widgets

**F1. The hypermap (the map itself).**
What it does: a zoomable SVG mind map of the active skin's topics, branch by
branch, painted with the user's ratings (green into it, yellow curious, red not
into it, gray unrated); branch lines wear the average of the ratings inside
them as heat color. Tap a node icon or label to select the topic and open its
rating sheet; tap a line to select its branch; hold a node to read its
description; double-tap a node to edit its note and marks; tap a direction or
"everything" label to open its tangential scale. Zoom in/out/fit controls; a
legend; a detail control (Compact/Medium/Full — how many topics show per
expanded branch); a safe fallback (simplified hypermap) if rendering fails.
Depends on: the skin JSON, the active profile's ratings, the layout engine
(§2.10). Maps to: **Where you rate**.
Cites: `app/html/01-map.html` (mapSvg, mapZoomOut/Fit/In, legendControl,
detail-control, mapSafeFallback); `app/js/modules/03b-map-interaction.js`
(pointer/tap/double-tap, branch selection); `app/js/modules/03e-map-paint.js`
(painting); `app/js/modules/06-0-viewport-camera.js` (camera/zoom).

**F2. The placard (the rating sheet).**
What it does: the sheet that opens when you tap a topic — "where rating
belongs." It shows the topic's description, how common it is, community
ratings, popularity sources, learn links (Wikipedia, FetLife/Reddit/Discord
community picker), "Included from" sources, and imported notes; the rating
widgets (§F3); the marks (§F5); and a personal note field (800 chars) with a
"Share this note" checkbox (shared notes are read by Scribe and travel with
the profile; a private note stays on this device; a note already shared can't
be unshared from copies already sent). It also opens on a category or
subcategory (branch hub) and shows that branch's interest disc (the rollup of
the ratings inside it).
Depends on: the skin JSON, the active profile, the rating model (§F4).
Maps to: **Where you rate**.
Cites: `app/html/07-placard.html` (markMenu, markDescription, markPrevalence,
markCommunityRatings, markLearnLinks, markNoteInput, markNoteShared);
`app/js/modules/03e1-mark-dialog.js:221-230` (opens for Category/Subcategory
as well as topics; `sxCategoryInterestDisc` / `sxSubInterestDisc`).

**F3. The rating widgets (triangle, tetrad, compass, pentad, hexad, heptad, octad, switchbox, linear sliders, cross slider).**
What it does: the control for a topic, matched to its pole count. A 3-pole
topic gets a triangle canvas (Triad balance & intensity) with Advocacy (filled
disc) and Receptivity (open ring) intensity sliders; 4 poles a tetrad; a
political-compass topic a compass; 5/6/7/8 poles a pentad/hexad/heptad/octad;
a 4-pole two-axis topic a switchbox (the Cross Slider host); a 2-pole or
give/receive topic linear Give/Receive sliders (plus Role 3–8 rows where the
topic has more roles). The cross slider is the two-horizontal-sliders form
(ruled 2026-11-26): two lines, one puck each, circular thumb disc/ring motif.
Depends on: the topic's poles and widget field. Maps to: **The cross slider**
(switchbox/cross slider), **Leaning and appetite** (the two flanks), **Intensity**
(the Adv/Rec intensity sliders).
Cites: `app/html/07-placard.html` (markTriangleWrap, markTetradWrap,
markCompassWrap, markPentadWrap, markHexadWrap, markHeptadWrap, markOctadWrap,
markSwitchboxWrap + markCrossSliderHost, markRatings with markGive/markReceive
and markRole3–8 rows, markTriangleIntensity/markTriangleRecIntensity);
`app/js/modules/03f-polygon-widgets.js`, `03f1a-tri-tetrad-widgets.js`,
`03f1b-compass-pentad-widgets.js`, `03f2-switchbox-widget.js`,
`03f3-cross-slider.js` (495 lines).

**F4. The rating model (leaning, appetite, intensity, marks).**
What it does: a rating has two flanks — Give and Receive on play maps, or
Advocacy (filled disc, what you argue for) and Receptivity (open ring, what
you're open to hearing) on stance maps — each with its own leaning
(−100 to +100) and intensity. Intensity is the third number: how strongly you
hold the position. Receptivity is derived (round-half-even of openness ×
advocacy, exact fractions); intensity is the signed largest-|value| pole;
negative means aversion. Marks are discrete labels, never slider positions:
Favorite ★, Neutral ●, Not Interested ⊘, Hard Limit ×, Fantasy-only ☁,
Already Tried ✓, plus a Note 📝.
Depends on: the rating contract (whole-cloth guide §4). Maps to: **Leaning
and appetite**, **Intensity**.
Cites: `app/html/07-placard.html` (mark-toggle: favorite/neutral/
notinterested/limit; topic-flag-toggles: fantasy/tried);
`app/js/modules/02g-definitions-ratings.js`;
`app/js/modules/02o-ratings-scales.js`;
`app/js/modules/02o2-stance-scales.js`;
`app/js/modules/02q-mark-labels.js` (rating-mark display labels, engine keys:
favorite, limit, notinterested, fantasyonly).

**F5. Branch rollup (what a branch shows) — and the unverified branch rating.**
What it does: a category or subcategory takes the **average of every rating
inside it** and wears that average as heat color on its line and icon (the
legend says so; the code computes it as an interest disc). Favorites pull a
branch toward green; Hard Limits and Not Interested pull it toward red; a
branch with nothing rated keeps its neutral color. The placard, when opened on
a branch, shows this rollup disc.
What it does **not** do (unverified — see §4): the Flex topic "Branch ratings
and limits" says you can "rate a whole branch hub (which rolls down to unrated
topics beneath it) or mark a branch as a Limit (which gates every topic under
it)." No roll-down and no branch-level Limit gate were found in the searched
modules. The direction the code shows is children → branch (rollup), not
branch → children (roll-down). The placard opens on a branch, but only to show
the rollup.
Depends on: the ratings inside the branch. Maps to: **Branch ratings and
limits** — but see §4 (unverified).
Cites (rollup): `app/html/01-map.html` (legend section "Category &
subcategory heat": "A category or subcategory instead takes the average of
every rating inside it"); `app/js/modules/02o-ratings-scales.js:63,75`
(`sxCategoryInterestDisc`, `sxSubInterestDisc`); `:157,185` (rollup);
`app/js/modules/03e4-paint-generator.js:251` (paints the category disc).
Searched for roll-down / branch limit with no hit:
`02o-ratings-scales.js`, `02o1-node-engine.js`, `03e1-mark-dialog.js`,
`02g-definitions-ratings.js`, `03b-map-interaction.js`, `03d-outline.js`
(no `rateBranch`, `branchRating`, `branchLimit`, `rollDown`).

**F6. The topic picker (the "?" picker).**
What it does: a searchable topic-tree menu (branch toggles, icons, labels) for
jumping to a topic; it previews the topic on the map as you move through it
and commits (opens) the topic you pick. The "?" button opens the Docs
pull-down; double-clicking the skin name opens About.
Depends on: the skin's taxonomy. Maps to: **Where you rate** (it is a way of
reaching a topic to rate).
Cites: `app/js/modules/04-topic-picker.js` (`sxRenderPickerMenu`,
`sxOpenPickerMenu`, `sxCommitPickerItem`, `sxPreviewTopicOnMap`,
`sxRefreshPickerButton`).

**F7. Map detail control + legend + hanky code chart.**
What it does: the detail control (Compact/Medium/Full) sets how many topics
show per expanded branch (4 / 7 / every topic; rated topics always show). The
legend explains the ratings, branch heat, marks, At-a-Glance rings, lines, and
the hanky code (with a zoomable hanky-code chart lightbox). The center node's
At-a-Glance rings list shared-appetite matches; tapping a ring opens its topic
list. A branch "+N" box counts hidden topics in that branch and flips it
between rated and unrated; the center "+N" box flips the whole map at once.
Depends on: the map. Maps to: **Where you rate** (a map-reading aid).
Cites: `app/html/01-map.html` (legendControl + legendPopup with ratings /
branch-heat / marks / rings / lines / hanky sections; detail-control
Compact/Medium/Full; hankyChartLightbox).

### 2.2 Comparing — pair views, groups, shared appetite, Minus

**F8. The pair views (Cross / Straight / Circle Minus).**
What it does: open two profiles together and three views answer three
questions — Cross (⋈, what do we share for play), Straight (⊙, what do we
share for talk), Circle Minus (⊖, what needs talking through / the feud). Each
is a tab over the map stage with ranked topic lists, buckets, and match rings.
Straight bands its list into equal thirds; Minus buckets the feud. A group
profile can be auto-created (or found) for a pair, so opening a pair lands on
the group's tab and map with the group as the active profile.
Depends on: two (or more) profiles with ratings; the pair engine. Maps to:
**The pair views**, **What Minus is for**.
Cites: `app/js/modules/05-0-pair-engine.js`;
`app/js/modules/05-1-match-tabs.js:195-346` (sxMatchStage, Cross/Straight/
Minus tabs, `sxRenderStraightTab`, `sxRenderMinusTab`, `sxStraightBands`,
`sxMinusBuckets`, match rings); `app/html/01-map.html` (sxMatchStage).

**F9. Groups of three or more (group scoring).**
What it does: three or more profiles can be scored together as one group — a
room, a polycule, a party. A topic is group-shared when a strict majority
shares it; group entries carry Play Kink Factor / Play Match Score; a topic
whose group max is zero contributes zero (no invented average); group Charted
and pair unanimity are tracked. A group can be saved as a profile in its own
right (the group as the active profile).
Depends on: the profiles in the group; the pair engine. Maps to: **Groups of
three or more**.
Cites: `app/js/modules/05b1-sync-compute.js:22,27,40-59` (groupLimited,
group entries, group-shared, group max, group Charted, pair unanimity);
`app/js/modules/05b1b-pair-compute.js`.

**F10. Shared appetite (the pair runs at the lower).**
What it does: when two people want something differently, the pair's line
shows the lower appetite — the bottleneck, the careful value. A member's heat
change updates dependent groups' default heat (the lower of the members'
heats) and refreshes the pair/group map. The pair flame is the lower of the
two members' heats.
Depends on: the pair/group scoring. Maps to: **Shared appetite**.
Cites: `app/js/modules/02k-compare-dials.js:147-153` (session heat; "A
member's heat change updates dependent groups' default heat (the lower of the
members' heats)"); the Flex hovertip for Shared appetite states the same rule.

**F11. Blind comparison.**
What it does: a mode in which only shared green interests are visible and
individual ratings stay hidden ("You match on N topics"). On import, a blind
file only keeps topics that everyone in the selected comparison group has
rated; everything else is permanently discarded from memory (the original file
keeps its full data). Export can mark a file for blind comparison (on by
default). The map shows a blind-mode summary ("Only shared green interests
are visible").
Depends on: the comparison group; the import/export pipeline. Maps to:
**Privacy** (partially) and **Sync cards** (partially) — it is a distinct
feature with no topic of its own; see §3.
Cites: `app/html/01-map.html` (blindModeSummary: "Only shared green
interests are visible. Individual ratings stay hidden.");
`app/html/05-export.html` (blindProfileExport checkbox, "Blind comparison
(recommended)"); `app/html/04-profile.html` (profileImportDialog blind
comparison note).

### 2.3 Planning the night — Hot List, Scene Setter, Heat, Scribe, Scene Sentinel

**F12. The Hot List (the Outline / list view).**
What it does: a popularity-ordered checklist for rating topic by topic. Two
modes: Guided Ladder (Phase 1 separates the map's archetypes first — 24 topics
~7m; Phase 2 balances every category round-robin — 54 topics ~18m; Phase 3
deeper — 108 topics ~36m; then Full) and By Category (browse freely). It has
search, "Show prior ratings," "Show On Deck" (topics from imports that still
need full ratings: broad branch matches, topics with only a mark or flag,
topics rated in one direction only, coarse import values, unreviewed test
ratings), a progress bar with phase milestones, an elapsed timer (pause/reset),
and a "Submit what you've got" button. A first-pass payoff dialog offers
"Write a story" or "Share sync card." It also carries a survey-consent
checkbox (share anonymous ratings, on by default).
Depends on: the skin's topics and synthesized popularity; the active profile.
Maps to: **The hot list**, and to **Where you rate** (rating from the list).
Cites: `app/html/02-hot-list.html` (outlineDialog, outlineModeLadder/
outlineModeCategory, outlineSearch, outlineShowRated, outlineShowOnDeck,
outline-progress with ladder marks 24 · ~7m / 54 · ~18m / 108 · ~36m,
outlineTimerToggle/Reset, doneOutlineButton, surveyContributionConsent);
`app/js/modules/03d-outline.js`, `03d0-outline-state.js`,
`03d1-outline-ladder.js`, `03d2-outline-timer.js`, `03d3-outline-rows.js`,
`03d4-outline-ondeck.js`, `03d5-outline-render.js`;
`app/html/03-views.html` (outlinePayoffDialog).

**F13. Scene Setter (negotiation guide + play guide).**
What it does: turns a profile overlap into two documents. (1) A negotiation
guide — the completed checklist as a finished, standalone agreement document
(or, on stance/moderation skins, a discussion agreement + a timed moderation /
discussion plan), with Copy, Download .txt, and Download PDFs (the written
guide + the conversation-time attestation, both marked DRAFT if not fully
signed). (2) A play guide — an AI play-guide prompt with the negotiation
checklist embedded as its binding layer, in a fixed structured format with
elapsed time codes ([00:00-05:00]) so Scene Sentinel can read it back. Both
can be generated directly in the browser with your own API key (BYOK: Gemini /
Grok / OpenAI, one key per provider, set once in the app-wide AI key dialog,
keys live only in localStorage), or the prompt can be copied/downloaded for
another AI. The negotiation guide also has a Direct AI Discussion Plan &
Readable Version panel (discussion plan in the warm pre-scene-interview
register; readable version dry and precise), an e-signature form (typed name +
date + timestamp; signatures in-memory only; a text change after signing voids
signatures; per-profile scene gate — each participant signs one or the other
form), and a "Play in Scene Sentinel" button. A discussion plan can be played
in Scene Sentinel; "Send to Scribe" carries a play guide into Scribe as the
creative brief. Operation radio (Communion ⋈ / Common ground ⊙ / Indaba ⊖ /
Full arc ⋈⊙⊖), a Scene details box (2000 chars; now with framing chips — see
the Clawdia build), play-guide and negotiation-guide lengths, and scene phases
(warm-up / main / cool-down, each with intensity + duration).
Depends on: two or more profiles (the overlap); the pair engine; BYOK keys
for AI generation. Maps to: **Scene Setter**.
Cites: `app/html/03-views.html:241-424` (negotiationDialog, setterOperation
radio, setterDetails, setterLength / setterNegotiationLength, setter phases,
copyNegotiationGuide / downloadNegotiationGuide / negGuideDownloadPdfsBtn,
negGuideAiPanel with negGuideModePlanBtn / negGuideModeReadableBtn /
negGuideGenerateBtn / negGuidePlayBtn, negGuideSignatureSection,
setterAiPanel with setterGeneratePlayGuideBtn / setterSendToScribeBtn,
setterPlaybackBar); `app/js/modules/05d-scene-setter.js:352`
(`playGuidePromptText`), `:375` (`negotiationDiscussionPlanPromptText`),
`:478` (`sxComposeSetterModeration`); `app/js/modules/10e-setter-ai-byok.js`
(1670 lines).

**F14. Heat (the flame).**
What it does: the flame on every profile tab — the night's temperature, from
withdrawn (−100) to burning (+100) on Sex (Burning / Withdrawn on vanilla
skins; Horndog / Turned off on Sex). A pair runs at the lower of the two
members' heats; a group at the lower of its members'. Heat is session state
(it does not join the stored profile); a member's heat change updates
dependent groups' default heat. A heat popover (slider + value + profile name)
opens from the profile tab; from it you can also set up a watch for the
profile (GibberLink) and sync the profile's heat to the watch.
Depends on: the profile tab; the pair/group scoring. Maps to: **Heat**.
Cites: `app/js/modules/02k-compare-dials.js:147-169` (session heat,
group heat = lower of members', heatPopover with heatSlider/heatValue/
heatProfileName, heat zones); the Flex hovertip for Heat.

**F15. Scribe (story / discussion writer).**
What it does: turns one profile or a group overlap into an AI prompt — an
erotic story on Sex, an informed discussion between stances on stance skins
(indaba: topic named, each voice states its position with reasons, meeting
points named, gaps named, an open question posed; full arc antisymmetric both
ways). Operation radio (Communion ⋈ / Common ground ⊙ / Indaba ⊖ / Full arc
⋈⊙⊖); a Story details box (2000 chars) and a Play Guide brief box (from Scene
Setter); target length (words / paragraphs / pages / minutes / chapters);
scene phases (warm-up / main / cool-down, each with intensity + duration);
explicitness slider (1 Tame → 5 Extreme; limits always hard-excluded). The
prompt can be copied/downloaded as .txt, or generated directly in the browser
with your own API key (BYOK: Gemini / Grok / OpenAI; model select; streamed
output, editable before narrating/copying/downloading), and narrated live
(Gemini Voice TTS with voice select — Aoede/Kore/Fenrir/Puck/Charon — and
speed, or Device Speech offline). A "Play" button plays the story/discussion
in Scene Sentinel. Scribe reads the participant's shared personal notes and
the archetype research (reasons + real statistics) as the backing for each
stance.
Depends on: the selected profile(s); the skin's Scribe template and research;
BYOK keys for AI generation/narration. Maps to: **Scribe**.
Cites: `app/html/03-views.html:425-602` (scribeChoiceDialog, scribeOperation
radio, scribeDetails, scribeGuideBrief, scribePageCount / scribeLengthUnit /
scribeDetailLevel, scribe phases, scribeExplicitness, generateScribePrompt /
scribeGenerateBtn / scribePlayBtn, scribeAiPanel with scribeAiProvider /
scribeGenerateStoryBtn / scribeStoryText, scribe narration bar with
scribeNarrateEngine / scribeNarrateModel / scribeGeminiVoice /
scribeNarrateSpeed / scribeStartNarrateBtn);
`app/js/modules/05b-scribe.js`; `app/js/modules/05b2-scribe-prompts.js:100`
(`sxCreativeRequestText`), `:641` (`sxComposeScribeDiscussion`), `:822`
(`sxFinishScribePrompt`); `app/js/modules/10c-scribe-story-gen.js`;
`app/js/modules/10d-scribe-tts-narration.js`.

**F16. Scene Sentinel (live scene monitor).**
What it does: the live scene monitor, a top-level view (in the View menu).
It loads a timed Scene Setter play guide (paste the guide text — "Way B" — or
queue it from Scene Setter), runs the clock and scheduled check-in prompts,
and receives green/yellow/red traffic-light signals. Its cards: (a) GibberWear
listener — live scene (ultrasound GGWave chirps + Bluetooth BLE link to a
watch; watch setup CFG:key:timer; check-in CHK:key:P/T or broadcast CHK:ALL;
GibberLink OUT/IN log; live two-way view — sub's latest tap, Dom's latest
rating; metrics Enjoyment (E) / Heat (H) / Endurance (N); broadcast watch
signals; mismatch banner; Dom prompt — speak the activity via Web Speech API
(opt-in, voice sent to Google) or type it + Attach; Dom rating Loving it /
Enjoying / Mixed / Not enjoying); (b) Dom play-by-play (Now/Next activity,
scene clock, check-in pulse, Start/Pause/Stop playback, coming-up list);
(c) Safe signal (one button: tap = check in, hold = slow down, double-tap =
stop, now; signal log); (d) Check-in timer (interval 5–60 min; phone buzzes;
notifications so alerts reach you with the phone locked; "I'm OK"; a missed
check-in escalates to emergency contacts); (e) Emergency contacts (one tap to
call or text; the first contact is the escalation target); (f) Pre-scene
checklist (hard limits reviewed, safe words agreed, aftercare plan set);
(g) Post-scene check-in (schedule a follow-up in 30 min / 2 h / 24 h; mood
Great / Good / Okay / Tender / Rough; past check-ins log); (h) Scene journal
& aftercare (download journal .txt, clear journal). Everything in Sentinel is
stored only in this browser.
Depends on: a play guide (for timed playback) and/or a watch (for GibberWear);
the browser Notification + service worker APIs for check-in alerts. Maps to:
**Scene Sentinel**.
Cites: `app/html/03-views.html:1-240` (safetyDialog; gwListenToggle /
gwBleToggle / gwCfgSend / gwChkSend / gwLinkLog / gwLiveSub / gwLiveDom /
gwMetricE / gwMetricH / gwMetricN / gwMismatchBanner / gwDomPrompt /
gwSpeakBtn / gwActivitySave / gwDomRateBox / gwDomPanel with gwPlayBtn /
gwPauseBtn / gwStopBtn / gwGuideInput / gwGuideQueueBtn / safetySignalButton /
safetyCheckinToggle / safetyCheckinOk / safetyCheckinAck / safetyNotifEnable /
safetyContactAdd / safetyPreLimitsCheck / safetyPreWordsCheck /
safetyPreCareCheck / safetyPostSchedule / safetyPostNow / safety-mood-btn /
gwExportBtn / gwClearBtn); `app/js/scene-sentinel.js`;
`app/js/scene-sentinel/01-checkin.js` (Notification + serviceWorker),
`02-watch-link.js`, `03-guide.js`; `app/html/01-map.html` (legend glossary:
Scene Sentinel, GibberLink, Watch setup CFG, Check-ins CHK, Heat on sync,
Bluetooth BLE, GibberLink log).

### 2.4 Keeping it — profiles, palimpsest, rosters, sync cards

**F17. Profiles (create, edit, store, switch).**
What it does: a profile is your map of yourself — ratings, layers, identity.
Create one from the + / Add menu (New profile, New profile in Hot list, Scan
or Import) or from the profile details dialog: name, gender (pick up to 3,
from a list with population shares), pronouns (preset or free text; used
verbatim by the story/scene writers), orientation (up to 5), role (up to 5),
age (18–120), email, phone, location, usernames/contact blocks, About Me (975
chars), Terms of Engagement (325 chars), photos (up to 8, with a crop editor —
drag to position, rotate, zoom; only the first photo is used in the center
node). The profile dialog also shows an overview (identity, ratings summary),
"Which archetype am I?" (Project to Archetype — see F18), About Me, Terms,
Contact, Matching community groups, Edit profile, Add as local sample,
Compare hypermaps?, Pitch Pitcher, Share overlap. Profiles are kept in the
browser: "Remember this tab's profiles on this device" (About dialog checkbox)
saves them to localStorage (schema v3, key `sexcapades_2x_remembered_profiles`);
"Flush profiles" clears them. A profile tab strip lets you switch the active
profile; holding a tab adds it to a comparison; Ctrl/Cmd-click also works.
Unsaved-changes protection (Save to memory / Export now / Discard and reload).
Depends on: localStorage; the skin. Maps to: **Profiles**.
Cites: `app/html/04-profile.html` (profileDetailsDialog with
profileDetailsName / genderPicker / profileDetailsPronouns /
profileDetailsSexuality / profileDetailsRole / profileDetailsAge /
profileDetailsEmail / Phone / Location / contact blocks / profileDetailsAbout
/ profileDetailsTerms / profile photos + profileCropDialog;
profileDialogAbout with profileArchetypeBtn / profileCommunityMatches /
addLocalSampleBtn / openOpener / openPitchPitcher / shareOverlapBtn);
`app/js/modules/02j-profile-state.js`; `app/js/modules/06d-profile-sheet.js`
(tab strip coordinator, sample/archetype menus);
`app/js/modules/09-profile-storage.js:5,10-12` (storage key, v3,
remember flag); `app/html/03-views.html` (appAboutDialog:
rememberProfileCheckbox2x, flushProfilesBtn2x).

**F18. Archetype projection ("Which archetype am I?").**
What it does: from the profile dialog, "Project to Archetype" shows which
built-in archetype your profile matches most closely.
Depends on: the skin's archetypes; your ratings. Maps to: **Sample
archetypes** (partially — it uses the archetypes; the topic is about the
built-in samples as a whole).
Cites: `app/html/04-profile.html` (profileArchetypeSection,
profileArchetypeBtn "Project to Archetype", profileArchetypeResults);
`app/js/modules/06d3-profile-about.js` (archetype projection).

**F19. Palimpsest (dated layers).**
What it does: a palimpsest is a profile in dated layers — the same person at
different times, stacked so you can see how they changed. Dated samples carry
a `date` (a 4-digit year or 'present') and a `stackKey` grouping the layers;
the app draws the year as a small inset number overlay on the shared emblem
at display time (2-digit default, 4-digit where needed; undated/'present' get
none). Whole-stack loading loads all layers at once; the Samples menu shows a
palimpsest stack's parent row with a flyout of its layers.
Depends on: dated samples in the skin; the emblem. Maps to: **Palimpsest**.
Cites: `app/js/modules/06d-profile-sheet.js:101,181,318` (palimpsest stack
parent row in Samples; whole-stack loading; roster + palimpsest stack
flyouts); `app/js/modules/03d0-outline-state.js:150` (palimpsest scoping);
`app/js/modules/06d3-profile-about.js` (palimpsest handling). (The
year-overlay rendering rule is recorded in the project's memory, 2026-11-28;
the stack-loading code above is what was verified in the code.)

**F20. Roster packs + the roster freemium (Patreon).**
What it does: a roster pack loads a whole group at once — the room, the
party, the regulars — from one file (a chapter roster: a local chapter puts
its main members' profiles in one pack). Roster entries get their own entry
in the Add menu beside Archetypes, with stack/roster flyouts; a member
updating their own roster profile stays in the roster (roster tags preserved).
The freemium: free roster creation up to 5 individuals (a couple = 2); a $5
one-off purchase buys a 30-day window to ADD/REMOVE members on ONE roster
(the window binds to a roster on first use; a new window can re-open ADD/REMOVE
on an existing roster or create a new 10+ roster). Members never pay.
Verification is Patreon OAuth (PKCE), app "Capades Roster"; the app opens a
Patreon login, learns the user's Patreon identity with consent, and calls
Patreon's API from the browser. Windows live in localStorage
(`sexcapades_roster_windows`). Gating is by roster, not group.
Depends on: the roster file; Patreon OAuth for the $5 window. Maps to:
**Roster packs**. (The advisory topic "Roster hosting" — where rosters live —
is a separate, unruled question; see §5.)
Cites: `app/js/skin-loader/02-samples-rosters.js` (local samples store,
chapter roster, roster tags, member update preserves roster);
`app/js/skin-loader/05-roster-freemium.js:3-44` (free cap 5, $5/30-day
window, one roster, Patreon OAuth PKCE, "Capades Roster", localStorage key);
`app/js/modules/06d-profile-sheet.js:22,270-272` (roster submenus,
roster gets its own Add-menu entry).

**F21. Sync cards + share links + QR (how profiles travel).**
What it does: a sync card shares a profile — a QR code scanned at the door,
or a file sent later. The app can export a sync card (front + back pages,
10-up PNG on US Letter / A4), profile QR codes (.jpg, data only), and a
numbered QR sheet (unbounded — holds every piece of a large profile). A share
link (`#share=` URL, base45-encoded token) imports into a running app without
a reload; a cut-off or damaged link is refused with a message pointing at the
QR sheet. The compact record (v7) is the share format; the serializer is the
share choke point (only shared notes travel; private notes are stripped; the
compact record carries no `noteShared` field). Import accepts a QR scan (camera
or uploaded JPEG/PNG, including a whole numbered QR sheet at once), an exported
file (.CapadesIO, SVG/SVGZ, PNG, PDF, sync card), or a share link. "Share this
overlap" sends a PNG of what profiles have in common — not the full profiles.
Depends on: the profile; the camera (for QR scan) or a file. Maps to: **Sync
cards**.
Cites: `app/js/modules/06c0-sync-card.js` (compact record v7, serialize
export/card payloads, merge as profile/shared);
`app/js/modules/05c-share-qr.js:14,69,104-156` (share hash import, base45,
share token, QR sheet unbounded, oversize handling);
`app/html/05-export.html` (profileExportFormat: card = sync card 10-up,
qr = profile QR codes); `app/html/04-profile.html` (profileImportDialog:
startQrCamera / chooseQrImage / chooseFile; blind comparison note);
`app/html/09-tail.html` (overlapShareDialog).

**F22. Export / capture (profile files and images).**
What it does: "Capture profile" exports what is currently visible on the map,
as: a Hypermap profile file (.CapadesIO — recommended, compact JSON, pure
data, re-importable), Sync hypermap SVG / compressed SVGZ, high-resolution
PNG (2880 px), low-res PNG (under 2 MB), vector PDF, sync card (10-up PNG),
or profile QR codes (.jpg). Options: include profile info (name, contact —
off by default; shared exports contain ratings and markers without name or
contact), blind comparison (on by default), About Me text (printed on the
export), photo picker (avatar always included; choose additional pictures),
background (black/white/transparent), paper size (US Letter Avery 5371 / A4).
A low-res photo dialog reduces selected photos to 400 px. Share-safely
guidance is printed (use AirDrop/USB/email/Signal-as-file/Drive-Restricted;
avoid WhatsApp/Messenger/iMessage photos/Instagram — they compress and strip
the embedded data; screenshots contain no profile data). An "Upload to
FetLife" link is offered.
Depends on: the visible map / active profile. Maps to: **Profiles** (it is
how a profile is kept/shared) and **Privacy** (the include-contact and blind
controls) — but as a feature it has no topic of its own; see §3.
Cites: `app/html/05-export.html` (profileExportDialog, profileExportFormat
with hypermap/svg/svgz/full/zoom/pdf/card/qr, includeContactInfo,
blindProfileExport, exportAboutMe, exportPhotoPicker, exportBackgroundRow,
syncCardPaperSize, runProfileExport, exportFetlifeLink);
`app/js/modules/06a-export-renderers.js` (jsPDF, SVG/PNG renderers);
`app/js/modules/06d1-export-dialog.js` (export dialogs, low-res preview,
file preparation, photo cropping).

### 2.5 Guarding it — the veil, privacy, analytics

**F23. The veil (per-profile visibility threshold).**
What it does: the veil hides what you don't want shown — a topic, a person,
a whole layer. It is a per-profile threshold (default 50): a topic is shown
only if its score meets the threshold (a level of 83 hides a 73 and keeps a
93). It can be enabled per profile (and per tab), with an audience control
(audience veil slider + value + zone + profile) and a veil popover. In pair
scoring, only profiles with the veil enabled are filtered through it; a Hard
Limit mark passes only if the threshold is at its floor. The veil is the
user's threshold — marks never touch it.
Depends on: the profile's ratings; the veil setting. Maps to: **The veil**.
Cites: `app/js/modules/02o-ratings-scales.js:295,334-378` (veil threshold,
"a level of 83 hides a 73 and keeps a 93"; `sxClampVeilThreshold`;
veilEnabled per profile; sourceProfiles filtering);
`app/js/modules/06d2-profile-editor.js` (veilControl, veilTrigger,
veilEnabled, tabVeilEnabled, veilPopover, audienceVeilSlider,
audienceVeilValue, audienceVeilZone, audienceVeilProfile);
`app/js/modules/02k-compare-dials.js:19-20` (veil in the tab data).

**F24. Privacy (what leaves the device, and with what in it).**
What it does: the app is private by default. What leaves the device is
controlled at each exit point: export has "Include profile info" (off by
default) and blind comparison (on by default); share links / QR / sync cards
carry only shared notes (private notes are stripped by the serializer);
photos travel inside exported PNGs only if chosen; the survey-consent checkbox
(share anonymous ratings — on by default, opt-out) sends only ratings and an
anonymous profile identifier; the FetLife import's "share unmatched fetish
names" box (on by default, opt-out) sends only those names + an anonymous
UUID. The Privacy Policy page states zero-knowledge storage. The About dialog
has "Remember this tab's profiles on this device" (opt-in) and "Flush
profiles" (clear all saved profiles from this device).
Depends on: the export/share/import surfaces. Maps to: **Privacy**.
Cites: `app/html/05-export.html` (includeContactInfo off by default;
blindProfileExport on); `app/js/modules/05c-share-qr.js` (serializer strips
private notes); `app/html/02-hot-list.html` + `04-profile.html`
(survey-consent, on by default); `app/html/06-tools.html` (shareUnmappedFetishes,
on by default); `app/html/03-views.html` (appAboutDialog:
rememberProfileCheckbox2x, flushProfilesBtn2x);
`site-tree/public_html/hosted/privacy.html` ("Privacy, without the fine
print").

**F25. Analytics (the visitor counter + anonymous ratings).**
What it does: the gate counts visits — anonymous, no names — so the project
knows how many people come through. The count is fetched from
`/hosted/api/collect.php` and shown in the About dialog ("Site visitors"). In
parallel, the survey-consent checkbox (on by default, opt-out) shares
anonymous ratings with community statistics (only ratings + an anonymous
profile identifier). Analytics is never disabled (standing rule).
Depends on: the server counter endpoint; the user's consent toggle. Maps to:
**Analytics**.
Cites: `app/js/modules/08-ui-wiring.js:3,8-83` (SX_SHELL_COLLECT_URL =
'/hosted/api/collect.php'; visitor-counter; renders into
`.about-visitor-count` in the About dialog); `app/html/03-views.html`
(appAboutDialog); `app/html/02-hot-list.html` (surveyContributionConsent).
(Note: the Flex topic's poles are about the gate count; the anonymous-ratings
contribution is the second half of the analytics surface and is covered by the
same topic.)

### 2.6 Learning it — gate, quickstart, guide, samples, About, references

**F26. The gate (the front door).**
What it does: the front door — an adults-only age gate (title "Sexcapades —
Adults Only") with a few lines about what this is, then in. The gate is the
sole per-phase reject (it holds the age gate); the app itself is served from
`/hosted/app.html` behind it. The gate page also loads the songbook and the
docs-skin rendering.
Depends on: nothing (it is the entry page). Maps to: **The gate**.
Cites: `site-tree/public_html/hosted/gate.html:24,30-31` (title "Sexcapades
— Adults Only"; ageGate panel); `app/js/docs-skin.js` (skin-aware rendering
for gate-linked docs).

**F27. The quickstart (three steps and you're in).**
What it does: a standalone page ("Find what clicks—in about 20 minutes") and
an in-app onboarding path: rate 3 topics per category (54 topics, ~18 min) —
the Hot List's Phase 1–2 is the same path (Phase 1: 24 topics ~7m; Phase 2:
54 topics ~18m). The Hot List shows a "Guided Ladder" tip explaining the
phases. The legend's glossary defines Quick Start as "The 54-topic onboarding
path (3 per category, ~18 min)."
Depends on: the skin's topics; the Hot List. Maps to: **The quickstart**.
Cites: `site-tree/public_html/hosted/quickstart.html:9,22` (title;
"Find what clicks—in about 20 minutes"); `app/html/01-map.html`
(legend glossary: Quick Start = 54-topic onboarding path);
`app/html/02-hot-list.html` (outlineQuickstartTip; ladder marks 24 · ~7m /
54 · ~18m).

**F28. The guide + the docs system (How it works, Compare, Glossary, FAQ, Flyer, Methodology, Privacy, Sitemap, TaxoPolemics).**
What it does: the guide is the manual — the whole app, written down
("Syncing Sexcapades Guide"). It is reached from the Docs pull-down (the "?"
button), from each Flex usage topic's About-panel community block (a Guide
link to `/hosted/guide.html#flex-<slug>`), and from the app's docs menu, which
also links: How it works (the 5-step loop from first rating to deep insight),
Quick Start, Compare (a page comparing Sexcapades with MojoUpgrade, Spicer,
Kink Checklist, BeMoreKinky, matchmykink, etc., on rating depth, privacy,
blind matching, speed, price, and what happens after the results), Glossary
(terms, metrics, definitions), FAQ (loading, profile disappeared, compare,
privacy, import, list vs map view, sharing, colors), Flyer (overview sheet
and quick reference), Privacy Policy, Methodology (how community stats are
computed), Sitemap, and TaxoPolemics (the underlying taxonomy engine
architecture). The docs pages render skin-aware (SFW Vanilla baseline) via
docs-skin.js.
Depends on: the static site pages. Maps to: **The guide**.
Cites: `site-tree/public_html/hosted/guide.html:22,55` (title "Syncing
Sexcapades Guide"); `app/html/09-tail.html` (appDocsMenu with How it works /
Quick Start / Guide / Compare / Glossary / FAQ / Flyer / Privacy /
Methodology / Sitemap / TaxoPolemics); `app/js/docs-skin.js`;
`site-tree/public_html/hosted/compare.html:8,18` (compares Sexcapades with
MojoUpgrade, Spicer, etc.); `site-tree/public_html/hosted/methodology.html:7,23`
(Statistical Methodology); `site-tree/public_html/hosted/privacy.html:23,298`.

**F29. Sample archetypes (built-in profiles in the + menu).**
What it does: every skin ships with built-in sample archetypes in the + menu
— ready-made profiles and historical/philosophical stacks — so a solo newcomer
can test-drive Cross, Straight, and Circle Minus comparisons immediately,
without another real person. The Add menu lists Archetypes (with stack/roster
flyouts) beside New profile and Scan or Import; the Load menu lists Samples.
"Add as local sample" saves a profile as a local sample for the skin.
Depends on: the skin's `samples` (archetypes + samples). Maps to: **Sample
archetypes**.
Cites: `app/js/modules/06d-profile-sheet.js` (profileSampleMenu /
profileArchetypeMenu; roster + palimpsest stack flyouts);
`app/html/08-layout-editor.html:21-25` (profileAddMenu: New profile, New
profile in Hot list, Scan or Import, Archetypes…);
`app/html/04-profile.html` (addLocalSampleBtn);
`app/js/skin-loader/02-samples-rosters.js` (local samples store).

**F30. About dialog + AI key dialog + External References.**
What it does: About shows the version and build (Version 5.0 · Build
2026-11-30_0637), the visitor count, the "Remember this tab's profiles"
checkbox, "Flush profiles," a Patreon support link, credits, and links
(Methodology, External References, Privacy, Discord, help email). The AI key
dialog is the app-wide BYOK key manager: one key per provider (Gemini / Grok /
OpenAI), set once, shared by Scribe, Scene Setter, and the negotiation guide;
keys live only in localStorage, never sent to the project's servers; a "Get
free Google AI Studio key" link is offered. External References lists the
sources behind the statistics, popularity scores, and test/import features,
with links to the originals (population surveys, BDSM role prevalence, test
sources, FetLife import how-it-works + the anonymous importer-feedback
opt-out).
Depends on: the app build; the BYOK providers. Maps to: no topic (supporting
UI; the AI key dialog supports **Scribe** and **Scene Setter**).
Cites: `app/html/03-views.html` (appAboutDialog: "Version 5.0 · Build
2026-11-30_0637", rememberProfileCheckbox2x, flushProfilesBtn2x;
aiKeyDialog: "One key per provider, shared by Scribe, Scene Setter, and the
negotiation guide"; referencesDialog with population / roles / tests /
FetLife sections).

### 2.7 The app shell — views, skins, PWA, loading

**F31. The view system (View menu + six views).**
What it does: the app has six views, switched from the View menu (the "Hot
List ▾" / view-nav button): Scan or Import, Hypermap (the map), Hot List (the
list), Scene Setter, Scene Sentinel, Scribe. Scribe, Scene Setter, Hot List,
and Scene Sentinel are queued as views under the same app header. The skin
name (brand title) opens the skin menu (choose a skin, populated from the skin
catalog); single-click opens the menu, double-click opens About; the "?"
button opens the Docs pull-down.
Depends on: the views; the skin catalog. Maps to: no single topic (it is the
shell that holds **The hot list**, **Scene Setter**, **Scene Sentinel**,
**Scribe**, and the map).
Cites: `app/html/09-tail.html` (viewNavMenu with Scan or Import / Hypermap /
Hot List / Scene Setter / Scene Sentinel / Scribe; skinMenu; appDocsMenu);
`app/js/view-nav.js` (dialog helpers, view menu);
`app/js/view-nav/02-view-menu.js`, `03-skin-menu.js`,
`04-docs-dropdown-breadcrumbs.js`.

**F32. The skin system (catalog, loader, switching).**
What it does: the authoritative catalog of all 22 hypermap skins (3 activity
maps — Dance, Quest, Sex — plus stance maps). The skin loader loads a skin's
JSON, resolves its taxonomy/widgets/descriptions/topic count, and gates the
boot on the skin being ready (`__SX_WHEN_SKIN_READY`); switching skins
transitions the active skin and re-renders. Each skin's topics link nowhere
except the Flex guide links; the map is the manual for Flex. The loader also
registers roster submenus and applies the skin's panel details (labels,
placeholders, framing chips).
Depends on: the skin JSONs in `app/data/skins/` (+ the hosted copy). Maps to:
no topic (it is the substrate every topic sits on).
Cites: `app/js/skin-catalog.js` ("authoritative catalog of all 22 hypermap
skins: 3 Activity Maps (dancecapades, questcapades, sexcapades) …");
`app/js/skin-loader.js` (`__SX_WHEN_SKIN_READY`, `__SX_ACTIVE_SKIN`,
skin widgets/descriptions/topic-count registries);
`app/js/skin-loader/01-lifecycle-gate.js`,
`03-taxonomy-loader-layout.js`, `04-domain-terms-skinning.js`.

**F33. PWA (installable app + service worker + app-update).**
What it does: the app is installable (manifest.json, theme-color, Apple touch
icon) and registers a service worker (`/sw.js`) for offline/cached operation;
check-in alerts use the Notification API via the service worker. The
app-update check (whether the installed PWA has the new build) is read from
the installed PWA itself.
Depends on: the browser's PWA support. Maps to: no topic (see §3).
Cites: `app/html/00-head.html:16-18` (manifest.json, theme-color,
apple-touch-icon); `app/js/shell-head.js:152-154` (registers '/sw.js');
`app/js/scene-sentinel/01-checkin.js:41,47` (Notification + serviceWorker for
check-in alerts).

**F34. Lazy AI feature pack (feature loader).**
What it does: the AI feature modules (BYOK core, Scribe story generation,
Scribe TTS narration, Scene Setter AI) ship as a separate bundle
(`app/data/data-features.js`) instead of inside the main data bundle. They load
automatically on the first pointer or key interaction, so the pack is in place
before any AI button can be pressed.
Depends on: the main bundle. Maps to: **Scribe** and **Scene Setter** (it is
how their AI reaches the browser).
Cites: `app/js/modules/01c-feature-loader.js` (lazy feature pack; "loads
automatically on the first pointer or key interaction").

### 2.8 Tools and imports — the features with no Flex topic

**F35. FetLife importer (+ mapping editor).**
What it does: load a saved FetLife profile page (Save Page As HTML, after
opening every "View all" link in the Fetishes section) — or paste the HTML —
and the importer extracts the Into and Curious-about lists, looks each fetish
up in a mapping table, and applies ratings (Into → interested/green;
Curious-about → curious/yellow; Favorites → Favorite; Not into / soft limits
→ Not Interested; hard limits → Hard Limit). Fetishes with no mapping go to
an "unmapped" list shown with a warning, never silently dropped; a truncation
warning appears if a "View all" link remains. The FetLife mapping editor lets
you search the table, look a fetish up, or change its mapping (give + receive
/ give only / receive only); edits last for this session only (download your
edits to keep a copy). An opt-out checkbox shares unmatched fetish names
anonymously to improve the tables. Broad FetLife terms that match a broad area
instead of a specific kink open a dialog ("Some FetLife terms need more
detail") to rate the categories they map to.
Depends on: a saved FetLife page (supplied by the user); the mapping table.
Maps to: **no topic** (see §3).
Cites: `app/html/06-tools.html` (converterDialog with the 12-step "How
FetLife import works"; fetlifeMapDialog — the mapping editor;
fetlifeBroadDialog); `app/js/modules/06b-fetlife-importer.js` (1117 lines);
`app/js/modules/06c-converter-pipeline.js` (`sxScrapeFetLifeProfile`).

**F36. Test imports (KinkTest, BDSMtest, Yes / No / Maybe).**
What it does: three ways to get ratings without rating topic by topic. (a)
Take KinkTest: a guided questionnaire based on KinkTest (71 activities,
four-point preference scale), answered right here in the app; nothing is sent
to KinkTest. (b) Import BDSM test: paste your BDSMtest.org role scores (e.g.
100% Dominant) and they become ratings; nothing is sent to BDSMtest.org.
(c) Take Yes/No/Maybe: the classic Yes / No / Maybe checklist (based on
thatotherpaper.com/austin/yes_no_maybe), answered in the app; answers apply
to give and receive. All three are offered from the "Get ratings" menu, the
test chooser dialog, and the test-result loader dialog.
Depends on: the user's answers / pasted scores. Maps to: **no topic** (see
§3). (They are ways of filling a profile, so they sit under **Profiles** in
spirit, but no Flex topic names them.)
Cites: `app/html/06-tools.html` (testChooserDialog: KinkTest 71 activities;
Yes / No / Maybe; Rate in Hot list); `app/html/04-profile.html`
(profileDetailsDialog "Get ratings" menu: Hot list · KinkTest · BDSMtest ·
Yes / No / Maybe · FetLife); `app/js/modules/06e-kinktest-routes.js`
(1261 lines); `app/html/03-views.html` (testResultLoaderDialog).

**F37. Scan or Import (QR / file import).**
What it does: the front door for bringing a profile in — scan a Sync Card or
QR Sheet with the camera, upload a JPEG/PNG image of a QR code (a numbered QR
Sheet uploads once and every code is read together), or upload an exported
file (.CapadesIO, SVG/SVGZ, PNG, PDF, sync card). Blind-comparison files need
a comparison group selected first (only topics everyone in the group rated
are kept; the rest are permanently discarded from memory). A survey-consent
checkbox (on by default) shares anonymous ratings.
Depends on: the camera or a file. Maps to: **Sync cards** (it is the import
half of sync) and **Profiles**.
Cites: `app/html/04-profile.html` (profileImportDialog: startQrCamera /
chooseQrImage / qrImageInput / chooseFile / fileInput; blind comparison
note); `app/html/09-tail.html` (viewNavMenu: "Scan or Import").

**F38. Pitch Pitcher (the third writer).**
What it does: the third writer (alongside Scribe and Scene Setter). It builds
a ready-to-post pitch or a one-to-one opener from the profile's own map —
broadcast pitch (for a community) or directed opener (for a specific person),
pitch type (Magnetic — names top kinks outright; Gestured — hints without
naming; SFW — the communication tool only), tone (playful / sincere / bold),
an optional "looking for" and your own one-liner, and (for a directed opener)
their name. Copy, Regenerate, Another version, or an AI prompt packet. It is
template-based: no AI-server API, no self-hosted AI server. A "Compare
hypermaps?" opener builds a direct, paste-ready opener from a profile.
Depends on: the active profile's map. Maps to: **no topic** (see §3).
Cites: `app/html/06-tools.html` (pitchPitcherDialog with ppKind / ppType /
ppTone / ppLookingFor / ppWords / ppName; openerDialog "Compare
hypermaps?"); `app/js/pitch-pitcher.js` ("PITCH PITCHER — the third writer
(alongside Scribe and Scene Setter)… no AI-server API, no self-hosted AI
server"); `app/js/modules/06d1-export-dialog.js` (opener wiring);
`app/html/04-profile.html` (openOpener, openPitchPitcher buttons).

**F39. NovelAI story fields.**
What it does: for a Scribe story, a dialog that splits the story into
NovelAI's fields — Genre, Title, Character Name, Personality, World, Prompt —
with a Copy button per field, so you paste each value into NovelAI's matching
field (Create Novel). The Prompt includes the scene, target length, and PDF
instructions.
Depends on: a Scribe story. Maps to: **Scribe** (it is a Scribe output path),
but no topic names it; see §3.
Cites: `app/html/06-tools.html` (novelAiDialog with novelAiGenre /
novelAiTitleField / novelAiCharacterName / novelAiPersonality / novelAiWorld /
novelAiPrompt, each with a Copy button).

**F40. Local communities finder.**
What it does: opt-in discovery for groups and events near you. "Use my
location" sends your coordinates once to OpenStreetMap's Nominatim service to
identify your area (never stored, never added to profiles/exports/files;
stays in memory for this session only); FetLife or Reddit receive only a
search term if you choose one of their links. Results show FetLife links,
Reddit links, and national groups for your top kinks. Reached from the About
Me dialog ("Local communities") and the profile dialog ("Matching community
groups").
Depends on: the user's location (opt-in); OpenStreetMap Nominatim. Maps to:
**no topic** (see §3).
Cites: `app/html/06-tools.html` (localCommunitiesDialog: findLocalCommunities,
localCommunityStatus, localFetlifeLinks / localRedditLinks /
nationalCommunityList); `app/html/08-layout-editor.html`
(localCommunitiesButton in the About Me dialog);
`app/html/04-profile.html` (profileCommunityMatches).

**F41. Image export + Ninja Transfers (make a shirt).**
What it does: "Preparing image" builds a shareable PNG of the map (with a
progress bar, a full-resolution preview with zoom/fit, and Download); a
"Ninja Transfers" button offers to make a shirt (download the PNG, then upload
it on the Ninja Transfers page). A secondary file (back PNG) can be prepared
alongside.
Depends on: the visible map. Maps to: **no topic** (see §3). (It is an export,
so it sits under **Profiles** in spirit.)
Cites: `app/html/06-tools.html` (fileDialog: fileProgress, fileReady,
preparedImage, preparedImageLink, ninjaTransferLink, ninjaTransferHint,
secondaryFile).

**F42. Celebration and milestone dialogs.**
What it does: the app celebrates progress — "You rated the whole hypermap!"
(with confetti; Continue rating / Compare with a partner / Export) when the
map is fully rated; a milestone dialog at 54 topics rated ("Your hypermap has
enough detail to be useful now"); and a first-pass payoff dialog ("Your first
pass is in" — Write a story / Share sync card / Keep exploring).
Depends on: the rating count. Maps to: **no topic** (see §3).
Cites: `app/html/03-views.html` (completionCelebrationDialog,
milestoneCelebrationDialog, outlinePayoffDialog).

**F43. Songbook + avatar music.**
What it does: a canonical song list with a cueing rule, shared by all six
surfaces (app, gate, guide, quickstart, flyer, privacy). Clicking the avatar
plays the current display's verse (audio at fixed paths). The About dialog
notes the songs are made with Suno.
Depends on: the song list; audio files. Maps to: **no topic** (see §3).
Cites: `app/js/sx-songbook.js` ("SX-SONGBOOK — canonical song list +
cueing rule, shared by all six surfaces"); `app/js/avatar-music.js`
("Clicking the avatar plays the current display's verse");
`app/html/09-tail.html` (sx-songbook.js, avatar-music.js scripts);
`app/html/03-views.html` (appAboutDialog Suno note).

### 2.9 The layout editor (power-user map tuning)

**F44. Layout editor (Anneal & autofit, Measure, Text & center, Node shrink, One branch, One topic, Tilt).**
What it does: a power-user panel for tuning the map's geometry. Anneal &
autofit runs the Nested Nodal Anneal (the "deknotter") on selected branches
or the whole map: throw the branch out on the square-root ladder, shrink it
to fit, then settle it back (a branch whose crossing number is below 5 skips
the throw); a run is kept only if the branch's crossing area improves or
holds. It has diagnostics (back-out confirmation gates, step-through
checkpoints, on-demand full paints, throw-bracket paints), a minimise-to-strip
mode (an Anneal run keeps going while minimised), and fullscreen. Measure
computes per-branch and whole-map numbers for: area where lines cross, zoom
needed for tappable buttons, crossing number, crowded labels area,
overlapping buttons, tightest control spacing — drawn as yellow numbers on the
map itself. Text & center, Node shrink, One branch, One topic (override a
single topic's spoke length — useful for fixing spoke crossings on specific
kinks), and Tilt each branch (the 18 branches start 20° apart; each can be
tilted individually; "Restore shipped tilts" returns the baked tilts).
Depends on: the rendered map; the deknotter/anneal engine. Maps to: **no
topic** (see §3).
Cites: `app/html/08-layout-editor.html:74-155` (layoutEditor; Anneal &
autofit with layoutAnnealBtn / layoutDeknotterStatus / layoutDeknotterCancel /
back-out gates / diagnostics; Measure with layoutMetricSelect /
layoutMetricMeasure / layoutMetricOverlay; Text & center; Node shrink; One
branch; One topic with layoutKink; Tilt each branch with layoutSpokeAngles /
layoutSpokeAnglesReset / layoutSpokeAnglesRestore);
`app/js/modules/02l-deknotter-session.js` (deknotter.baseState),
`02n-deknotter-cascade.js` (anneal closing-paint, anneal-final-paint),
`02n1-deknotter-diagnostics.js`, `02n2-deknotter-solver.js`,
`02n3-cascade-steps.js`, `02n4-cascade-shrink.js`;
`app/js/layout-editor/` (01-config-overrides, 02-deknotter-anneal,
03-target-nodes-state, 04-metrics-engine, 05-actuators-autofit,
06-capsules-transfer-sync); `app/js/layout-editor.js`.

### 2.10 The layout engine (deknotter / midline solver / settle engine) — substrate, not a feature

For completeness: the map's geometry is computed by the midline solver
(`03a-midline-solver.js`, `03a0-midline-tree.js`, `03a1-midline-energy.js`),
the layout solver (`02c-layout-solver.js`), the spoke geometry
(`02f-spoke-geometry.js`, `02f1-spoke-math.js`), the deknotter/anneal
(§F44), and the two-pass settle engine (`03e2-settle-engine.js`). These are
substrate — they make the map render — not user-facing features, and no Flex
topic names them. They are listed here so the spec writer does not mistake
them for features.

---

## 3. Features with NO Flex usage topic

These exist in the code but no usage topic names them. (Advisory topics are
excluded here — they are open questions, not features; see §5.)

| # | Feature | Where it lives | Note |
|---|---|---|---|
| N1 | Layout editor (Anneal, Measure, Tilt, etc.) | §F44 — `app/html/08-layout-editor.html`, `app/js/layout-editor/` | The largest unmapped feature. A power-user tool; arguably out of scope for a "how you use the app" map, but it is a real surface. |
| N2 | FetLife importer + mapping editor | §F35 — `app/html/06-tools.html`, `06b-fetlife-importer.js` | A major import path. No topic names importing from FetLife. |
| N3 | Test imports (KinkTest / BDSMtest / Yes-No-Maybe) | §F36 — `06-tools.html`, `06e-kinktest-routes.js` | Ways of filling a profile. No topic names them. |
| N4 | Pitch Pitcher (third writer) | §F38 — `06-tools.html`, `app/js/pitch-pitcher.js` | A whole writer, alongside Scribe and Scene Setter (both of which have topics). |
| N5 | NovelAI story fields | §F39 — `06-tools.html` | A Scribe output path. |
| N6 | Local communities finder | §F40 — `06-tools.html` | Opt-in discovery. |
| N7 | Image export + Ninja Transfers shirt | §F41 — `06-tools.html` | The PNG/shirt export. (The profile-file export, §F22, is arguably under Profiles/Privacy.) |
| N8 | Compare hypermaps? opener + Share overlap | §F38 / §F21 — `06-tools.html` (openerDialog), `09-tail.html` (overlapShareDialog) | The paste-ready opener and the overlap PNG. |
| N9 | Celebration / milestone dialogs | §F42 — `03-views.html` | Completion, 54-topic milestone, first-pass payoff. |
| N10 | Songbook + avatar music | §F43 — `app/js/sx-songbook.js`, `avatar-music.js` | The songs; clicking the avatar plays a verse. |
| N11 | PWA (installable app, service worker, app-update) | §F33 — `00-head.html`, `shell-head.js` | No topic names installing the app or updating it. |
| N12 | Blind comparison (mode + blind import) | §F11 — `01-map.html`, `05-export.html`, `04-profile.html` | Partially under Privacy / Sync cards, but it is a distinct feature with no topic of its own. |
| N13 | GibberWear watch link (BLE + ultrasound, watch setup, metrics E/H/N) | §F16 — `03-views.html` (safetyDialog), `scene-sentinel/02-watch-link.js` | Named inside the Scene Sentinel topic's hovertip ("including from a G…"), so it is arguably covered — but the watch link itself (hardware, setup, metrics) is a large sub-feature the topic does not name. |
| N14 | Archetype projection ("Which archetype am I?") | §F18 — `04-profile.html`, `06d3-profile-about.js` | Uses the archetypes; the Sample archetypes topic is about the built-in samples as a whole, not the projection. Borderline — listed here as a distinct sub-feature. |
| N15 | The AI key dialog (app-wide BYOK key manager) | §F30 — `03-views.html` (aiKeyDialog) | Supports Scribe and Scene Setter, but no topic names key management. Borderline — it is supporting UI. |
| N16 | External References dialog | §F30 — `03-views.html` (referencesDialog) | The sources behind the statistics. Supporting UI. |

**Reading of this list for the spec:** the unmapped features fall into three
groups. (a) Genuine omissions from the Flex map — the Layout editor, the
importers (FetLife, KinkTest/BDSMtest/Yes-No-Maybe), Pitch Pitcher, and the
image export are substantial features a "how you use the app" map arguably
ought to name. (b) Sub-features of a mapped feature — NovelAI fields (Scribe),
blind comparison (Privacy/Sync cards), GibberWear (Scene Sentinel), archetype
projection (Sample archetypes), the AI key dialog (Scribe/Scene Setter). These
do not necessarily need their own topics; the question is whether the parent
topic's scope is understood to include them. (c) Supporting UI and ambience —
celebrations, songbook/avatar music, PWA, External References. These are
arguably out of scope for the Flex map (they are not "features and flows" in
the sense the map means).

---

## 4. Flex usage topics with NO clear feature behind them

| Topic | Finding |
|---|---|
| **Branch ratings and limits (xfl0030)** | **UNVERIFIED — the one usage topic with no feature behind it in the code.** The topic says you can "rate a whole branch hub (which rolls down to unrated topics beneath it) or mark a branch as a Limit (which gates every topic under it)." No roll-down and no branch-level Limit gate were found in the searched modules (`02o-ratings-scales.js`, `02o1-node-engine.js`, `03e1-mark-dialog.js`, `02g-definitions-ratings.js`, `03b-map-interaction.js`, `03d-outline.js` — no `rateBranch`, `branchRating`, `branchLimit`, `rollDown`). What the code does show is the opposite direction: a branch's disc is a **rollup** (average) of the ratings inside it (`02o-ratings-scales.js:63,75,157,185`; legend in `01-map.html`), and the placard opens on a branch only to show that rollup. Limits are per-topic marks (Hard Limit ×); the pair engine's "limiters"/"groupLimited" (`05b1-sync-compute.js:22,27`) is about topics with limit marks blocking a group, not a branch-level gate. Either the feature lives somewhere not searched, or the topic describes intended/aspirational behavior, or the roll-down happens through a mechanism this investigation did not identify. The functional spec should resolve this before the topic is treated as describing the app. |
| All other 24 usage topics | Each maps to a verified feature (§2). No other usage topic lacks a feature. |

---

## 5. Advisory topics — what the code says about each

These are open questions, not features. The code check below says whether
there is anything behind each one, so the researcher can tell a live question
from a settled one.

| Topic | Code finding |
|---|---|
| Roster hosting (A1) | **Genuine open question.** The roster freemium exists (§F20), but there is no "roster hosting" feature — no server, no hosting model, no place rosters live in the code. The hosting model is unruled (see the project's memory). |
| The guide's version (A2) | **A version decision, not a feature.** The app reports Version 5.0 (About dialog, `03-views.html`: "Version 5.0 · Build 2026-11-30_0637"). Whether the guide steps to 5.1 is a decision, not something the code can settle. |
| The DJ view (A3) | **Not built.** No DJ view, room view, or DJ-at-the-door surface exists in the code (searched `app/js/`, `app/html/` — no hits). The Straight match already shows a group's shared liking, which the topic itself names as the alternative. Genuine open question. |
| Eastern stacks (A4) | **Real gap, verified.** Forescapades has 58 samples, all archetypes, all Abrahamic creeds (Catholic, Orthodox, Lutheran, Reformed, Baptist, and their dated stacks). **Zero** Hindu, Buddhist, Taoist, Jain, Sikh, Shinto, or Confucian samples (checked by parsing `app/data/skins/forescapades.json`). |
| The civilizational octad (A5) | **Ruled forgotten — moot.** Per the project's record, the Civilizational Octad was ruled forgotten on 2026-11-26 and is not to be re-raised. The topic is still on the Flex map, but the question is settled. The researcher should treat it as a historical entry, not a live question. |
| Who sees what (A6) | **The veil exists; the question is its policy.** The veil (§F23) is implemented (per-profile threshold, audience control, veil popover). The topic asks whether there should be more control, as it is, or more open by default — a policy question about an existing feature, not a missing one. |
| The next skin (A7) | **A question, not a feature.** There is no feature behind "what should the next skin be." (The skin system, §F32, is the substrate for adding one.) |

---

## 6. What I could not verify from the code

- **Branch ratings and limits (xfl0030)** — see §4. The roll-down and the
  branch-level Limit gate were not found in the searched modules. This is the
  single most important unverified item in this catalog, because it is a usage
  topic (a claim about the app) rather than an advisory question.
- **The exact Quick Start count** — the legend's glossary says the Quick Start
  is "The 54-topic onboarding path (3 per category, ~18 min)"
  (`01-map.html`), and the Hot List's Phase 2 is 54 topics ~18m
  (`02-hot-list.html`). Whether it is exactly 3 per category on every skin
  (skins have different category counts) was not verified per skin.
- **Live behavior** — this is a code-only catalog. Nothing was run; no behavior
  was observed in a browser. A feature verified in the code could still be
  broken, hidden, or unreachable in the live app, and a feature not found in
  the searched modules could live somewhere not searched. The searched modules
  are listed per entry; the main risk is a feature implemented in a file this
  investigation did not open (92 modules; the HTML parts and the modules named
  in each entry were read, but not every line of every module).
- **The palimpsest year-overlay rendering** — the stack loading and flyouts
  were verified in the code (§F19), but the rule that the app draws the year
  as a small inset number overlay on the shared emblem at display time comes
  from the project's record (2026-11-28), not from a line of code read in
  this investigation.
- **Analytics server side** — the visitor counter's client side was verified
  (`08-ui-wiring.js`, `/hosted/api/collect.php`); the server endpoint itself
  (`collect.php`) was not read.

---

## 7. Counts (for the spec)

- **Features catalogued:** 44 (§F1–§F44), plus the layout engine substrate
  (§2.10, not counted as a feature).
- **Flex usage topics:** 25 (the brief said 22; the skin now has 25 — see §0).
  **24 of 25 map to a verified feature. 1 does not** (Branch ratings and
  limits, unverified — §4).
- **Features with no Flex usage topic:** 16 (§3, N1–N16), of which 4 are
  genuine omissions a "how you use the app" map arguably ought to name
  (Layout editor, FetLife importer, test imports, Pitch Pitcher), 6 are
  sub-features of a mapped feature (NovelAI fields, blind comparison,
  GibberWear, archetype projection, AI key dialog, image export is borderline),
  and the rest are supporting UI/ambience.
- **Advisory topics:** 7. Of these, 3 are genuine live questions with a real
  gap behind them (Roster hosting, DJ view, Eastern stacks), 1 is a version
  decision (guide's version), 1 is a policy question about an existing feature
  (Who sees what / the veil), 1 is a question with no feature (the next skin),
  and 1 is settled/mooot (civilizational octad — ruled forgotten).

---

## 8. Sources consulted

- `app/data/skins/flexcapades.json` (parsed with Python; 32 topics, 25 usage +
  7 advisory) and `app/data/skins/forescapades.json` (58 samples, all
  Abrahamic, zero Eastern — §5).
- `app/html/00-head.html`, `01-map.html`, `02-hot-list.html`,
  `03-views.html` (782 lines, read in full), `04-profile.html`,
  `05-export.html`, `06-tools.html`, `07-placard.html`,
  `08-layout-editor.html`, `09-tail.html`.
- `app/js/modules/` (92 files; the modules named in each entry were read or
  grepped; the full list is in the investigation log).
- `app/js/skin-loader.js` + `app/js/skin-loader/` (5 files),
  `app/js/view-nav.js` + `app/js/view-nav/` (4 files),
  `app/js/scene-sentinel.js` + `app/js/scene-sentinel/` (3 files),
  `app/js/skin-catalog.js`, `app/js/docs-skin.js`, `app/js/sx-songbook.js`,
  `app/js/avatar-music.js`, `app/js/pitch-pitcher.js`,
  `app/js/shell-head.js`, `app/js/layout-editor.js` +
  `app/js/layout-editor/` (6 files).
- `site-tree/public_html/hosted/gate.html`, `quickstart.html`, `guide.html`,
  `compare.html`, `methodology.html`, `privacy.html`, `how-it-works.html`
  (titles / headings only, except where cited).
- Project record (memory) for: the Flex skin's build date and guide-link rule
  (2026-11-25); the palimpsest year-overlay rule and the civilizational
  octad's "ruled forgotten" status (2026-11-26/28); the roster freemium
  (2026-11-27); the Clawdia Setter details + chips build (2026-11-30).
