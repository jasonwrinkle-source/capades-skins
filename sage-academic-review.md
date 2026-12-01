# SageCapades — Academic Review

> **Reviewer:** Clawdia (default reviewer, owner-ruled 2026-11-30; spec §3.1, §11.2). The reviewer did not create this skin.
> **Package reviewed:** branch `yobiche/aicapades-skin-2026-11-30` (tip `c9641b3`) in capades-skins — `sagecapades.json`, `sage-research.md`, `sage-proposal.md`, 16 emblems in `images/emblems/`.
> **Standard:** `ACADEMIC-REVIEW-WHOLE-CLOTH-SKINS-SPEC.md` §4–§6, including the research check (research guide §2) by reference, against the whole-cloth guide (`FRESH-AI-WHOLE-CLOTH-SKIN-GUIDE.md`) §§2–4.
> **Name note:** "SageCapades" is the builder's working name and the owner's lean, not a ruling; this review uses it for reference only.
> **Settled before review (not findings):** research size (~50 KB) is settled by the owner's ruling of 2026-11-30 and is not flagged anywhere below.

## 1. Verdict

**Revise** — a coherent, honestly researched map whose ratings need one mechanical correction (intensity ties, §4.4) and a short list of small fixes; nothing found requires rethinking the taxonomy or the research.

## 2. Per-area findings

### 4.1 Taxonomy coherence — **partial**

- **Pass:** The six categories partition the domain cleanly (Which model for which job 8, Paying and access 8, Open and closed 8, Trust and truth 8, Loyalty and switching 5, The assistant's role 5); no catch-all, no two categories whose topics could be swapped without loss. Every topic carries `id`, `name`, `question`, `poles`, `hovertip` (object form, one text per pole), `glyph`, `risk`, `source`, and `archetype` (42/42). Every question is one plain, answerable question. Pole counts match widgets throughout, per whole-cloth guide §2.3: 2 poles → slider (sage0008), 3 poles → triangle (28 topics), 4 poles → switchbox (13 topics). Names are distinct and plain.
- **Near-duplicate pair (flag):** **sage0017 Best open model** and **sage0038 Best free model** have *identical* pole sets (`deepseek`, `llama`, `mistral`, `qwen`) and their §3.3 backing overlaps heavily (both cite the DeepSeek API price, Mistral Large 4, and Qwen's SWE-bench score). "Open" and "free" are different questions in principle — a model can be open but paid, and closed models have free tiers — but as delivered, with only open models as poles on both, the two topics measure nearly the same thing. One of them should be re-poled (e.g. Best free model could include the free tiers of closed models) or the pair merged.
- **Minor:** sage0011 Stacking subscriptions asks "How many AI subscriptions do you pay for?" but its poles are strategies (`one`, `several`, `per-use`) — per-use is not a count. The question should ask about strategy, not number.
- **Minor:** sage0010 Free-tier limits mixes two verdicts on the current limits (`generous`, `tight`) with a policy demand (`unlimited`) as its third pole. Defensible, but the poles are not three of the same kind of thing.
- **Wiring note (for the owner/YoBiche, not a builder defect):** the 13 four-pole topics use `widget: "switchbox"` in the whole-cloth guide's sense (a four-way pick). The app's xy-switchbox is two crossed yes/no axes. At integration, confirm the app renders a four-pole pick-one topic as intended; the skin follows the creation guide it was built under.

### 4.2 Coverage — **partial**

- **Pass:** 42 topics is inside the workable band (40–110, whole-cloth guide §2.2). The major live positions are present: per-job model choice, paying, openness, privacy, trust/verification, loyalty/switching, and the assistant's role. The research §3.5 gap analysis is honest and specific — it names the enterprise buyer, the companion-first user, and the multilingual user as positions with no archetype; names the thin poles (sage0006's dedicated-tool pole, sage0019's "it matters" pole); and names its deliberate omissions with reasons. No gap found by this review is hidden by §3.5's account of itself, except the two items below.
- **Copilot has no rated presence (flag):** the proposal states "Perplexity and Copilot are covered as topics, not samples." Perplexity is delivered (a pole on sage0004). **Copilot appears nowhere in the skin JSON** — zero mentions; it surfaces only inside two research statistics (sage0021, sage0031). A user cannot rate any position on the assistant most office workers actually meet. Either give Copilot a pole where it belongs (a work/office topic) or correct the proposal's claim.
- **No topic on non-English performance (minor):** §3.5 names the multilingual *archetype* gap but not the *topic* gap — there is no topic asking which model serves a user's language best, a real axis of model choice for most of the world's users.
- **Thin embodiment (minor):** The Speed-First Minimalist is the named archetype for exactly one topic (sage0028). It rates all 42 topics and has a full §3.4 receptivity story, so this is thinness of embodiment, not a missing archetype.

### 4.3 Research grounding — **partial** (research check included, per spec §4.3)

Research check (research guide §2), run in full:

- **§2.1 Structure — pass, with a numbering note.** All six sections are present, in order, none merged or renamed in substance. The document numbers them §3.1–§3.6 (the whole-cloth guide's §3 numbering) rather than §1–§6 (the research guide's). Every topic's `source` field points at the document's own §3.3 numbering and resolves — no source points nowhere. Recommend the two guides' numberings be reconciled by the owner so the next builder is not caught between them.
- **§2.2 Coverage — pass.** §3.2 covers all 42 topics in category order; §3.3 covers all 42 topics and all 139 poles; §3.4 covers all 8 archetypes (kind `"archetype"`); §3.5 exists and names gaps.
- **§2.3 Reasons and statistics — partial.** Every pole has reasons, a statistic or an explicit `No reliable statistic found.`, and a "what would move a holder" sentence — no pole is missing any of the three, and no mover is a dressed-up "nothing could move them." Reasons are steelmanned throughout; this review found no straw man, dismissal, or caricature in any pole's reasons. Two qualifications:
  - *Reason count sits at the floor.* The standard is 2–4 reasons per pole. Most poles carry exactly two, compressed into one line. A handful carry one reason, or restate the position instead of arguing it: sage0020 "Privacy barely factors" ("privacy does not change which model I use"), sage0024 "Trust it" ("I take the model's answers at face value"), sage0032 "Don't care about personality" ("I want answers, not a personality"), sage0022 "Overblown" ("hallucinations are rare and mostly a non-issue now").
  - *Statistics — spot-checks verify; one misdating; several unverifiable secondaries.* Three statistics were traced to their cited sources (research guide §2.3): the Profound survey (Claude beats ChatGPT 59% head-to-head on trust among users of both; n=1,999 US adults, Jun 2026) **verifies exactly**; the Goodwater 2026 survey figures (46% of AI users pay, 57% of daily users pay, ChatGPT 46% trust / 43% primary, n=1,554) **verify exactly**; the Columbia Journalism Review / Tow Center figure (Perplexity 37%) is a **real number from the named source, but misdated** — the study is March 2025, not "Apr 2026" as cited in sage0004, sage0022, sage0023, and §3.6 — and it measured incorrect answers on a source-identification task, which the research's "error rate on cited sources" phrasing slightly overstates. **No invented statistic was found.** However, a share of the remaining statistics rest on obscure secondary blogs (BenchLeader, Picassoia, claude.vi.ki, Revoyant, Cloudorian, Remio, BlueTree, Andrew.ooo) that this review could not verify against a primary source; they are attributed (name + year) everywhere, internally consistent where repeated (the DeepSeek API price, the Gemini 950M figure, and the Grok 117M figure recur identically), and the LMArena cluster is partially corroborated independently (Claude Opus 5.5 at 1507, fifth, matches a second source) — but the owner should know the grounding is uneven: survey and benchmark numbers from named research firms check out; several product facts ride on SEO blogs.
  - *One mismatched backing:* sage0003's Claude pole (a *reasoning* position) is backed with a SWE-bench *coding* score (Opus 4.5, 80.9%). The number is real; it does not back the pole it sits on.
  - *One internal tension:* sage0002's Claude pole claims the strongest coding standing on an 80.9% SWE-bench figure while the same topic's ChatGPT pole cites 88.7% on the same benchmark. The research's own framing (reputation vs benchmark, §3.2 and sage0027) makes this defensible, but a reader lifting sage0002 alone gets a contradiction.
- **§2.4 Archetypes — pass.** Each of the 8 archetype sections ties its "why" back to §3.3 by topic reference, names what the archetype is receptive to *and* closed to, with whys, and names its emblem file; all 16 emblem files exist and match the sample ids.
- **§2.5 Sources — partial.** One orphan: **Sensor Tower** is listed in §3.6 ("Claude about 245M monthly users") but the figure is never used in §3.3 — a source listed but not drawn on. Every other §3.6 source is drawn on.
- **§2.6 Sizing — not flagged.** Settled by the owner's ruling (see headnote).
- **Stance match — pass.** §3.1 states the skin's stance in one sentence ("the user's side") and the rationales and reasons follow it; no framing imported from another skin's research was found (comparison made against the existing research documents).

### 4.4 Rating integrity — **partial** (computed, not eyeballed)

- **Completeness — pass.** All 16 profiles (8 archetypes, 8 model samples) rate all 42 topics; `count` = len(ratings) = 42 for every profile (672 ratings checked).
- **Shape — pass.** Every rating uses the stance shape (`advocacy` + `receptivity`, per pole plus `intensity`); the two shapes are never mixed.
- **Receptivity is derived — pass.** For all 672 profile-topic ratings, a single per-topic openness percentage exists that reproduces every pole's receptivity from its advocacy under round-half-even with exact fractions. No receptivity value failed to derive. Openness clusters tightly per profile (e.g. the Picker at ~85, the Loyalist at ~35), as expected for honestly authored profiles.
- **Intensity — fail on ties only.** Where one pole is the unique largest by |value|, intensity is correct in every case (advocacy and receptivity). Where two or more poles **tie** at the largest |value|, Sage takes the *positive* tied value; the contract convention — confirmed by the owner on 2026-11-30 and followed without exception in the production skins (Polis: 551 of 551 ties take the first-declared pole, including 236 ties where that pole is negative and a positive tied pole exists; Chem: 78 of 78) — is **declared pole order**. Sage departs from it in **132 intensity values** (66 profile-topics × advocacy and receptivity), listed in §5 below. No pole value is wrong; only the derived `intensity` fields in tie cases. The fix is mechanical and touches no authored rating.
- **Direction — pass.** No sign is flipped, folded, or normalized; spot-checked signature ratings all carry the sign the profile's stated position requires (the Frugal rates `pay` −90 / `stay-free` +90 on sage0008; the Local rates `closed-ok` −95 on sage0015; the Skeptic rates `trust` −90 on sage0024).
- **Coherence over sympathy — pass.** Sixteen signature ratings were checked against the research's account of each profile; all say what the profile actually holds, including unpopular positions (the Skeptic's deal-breaker stance on hallucinations, the Local's rejection of closed models). One stylistic note, not a violation: the ratings lean on a symmetric template (favoured pole +90/+95, opposed pole −90/−95), and each model sample favours itself at 95 on the "best model" topics — which is the proposal's stated design for the model samples ("embodying its own attributes"), so it is recorded as design, not softening.

### 4.5 Scribe-usability — **pass**

- **Liftability — pass.** §3.3 is a compact list per pole (reasons; statistic as number + source; mover), directly liftable by the Scribe.
- **Genre — pass.** `genre: "discussion"` on both templates, matching a stance skin.
- **Indaba — pass.** The Scribe rules ask for principles/rationale/trade-offs in depth; attribution of every position to its holder with conviction; the reasons and statistics backing each position; the meeting points and the gaps; and the open question ("what would it take for this group to reach a shared understanding?"). They do **not** ask for a debate, a dialectic, or a winner. (The word "winner" occurs once in the skin, in sage0027's hovertip — "No single winner — it depends what you ask" — which denies a winner rather than crowning one, and does not appear in either prompt template.)
- **Receptivity in words — pass.** §3.4 states, for each archetype, what it is receptive to and closed to, with whys.
- **Scene Setter — pass, with a note.** The Setter's opening does say what a scene is for this skin ("a setting in which the recorded stances can be explored and compared"), and no text is copied from another skin's template. But the Setter's `rules` and `rigor` are the Scribe's, verbatim — they do no scene-specific work (no setting, participants, or scenario). A Setter that moderates a scene should have rules of its own.

### 4.6 Originality and overlap — **pass**

- **No duplication.** The one plausible neighbour is Tech, and the fence is explicit and real: Tech's 40 topics are attitudes toward AI and technology (impact, governance, autonomy, companionship in general); Sage's are choices among models. The nearest pairs are adjacent, not duplicate — Tech's "Big Tech trust" vs sage0041 "Most responsible company" (general platform trust vs which AI lab is most responsible), Tech's "AI Companionship" vs sage0033's companion pole (AI companionship as a phenomenon vs how you regard your own assistant). No Sage topic exists, by name or substance, in another skin.
- **No transplants.** Topic wording, poles, and framings are native to the model-choice domain; the research's reasons do not lift passages or framings from existing research documents.
- **Archetypes are original.** Generic type-names recur across skins by nature (a Skeptic, a Builder), but each Sage archetype is defined by model-choice positions no other skin's archetype holds.
- **Meter word — pass.** "Allegiance" names what the skin measures — which model is yours, how firmly, and how open you are to others — and is argued for in §3.1 rather than chosen for novelty. (Meter words need not be unique; this one also happens to fit better than the obvious alternatives.)

### 4.7 Proposal coherence — **partial**

- **Pass:** The meter word delivered is the meter proposed. The six categories and their topic counts match the proposal exactly (8/8/8/8/5/5 = 42). All 16 proposed samples are delivered, with the proposed kinds (8 archetypes, 8 model samples). The stance-or-action call (stance; advocacy/receptivity shape; no give/receive flanks) matches the delivered skin. The skin is not wired into the app, as the proposal states.
- **Copilot claim overstates delivery** — see §4.2. The proposal's one-liner ("Which model is yours, and what you trust it with") also holds against the delivered skin.
- **Numbering (minor):** the proposal says topics are "numbered straight through the file"; the delivered file places sage0038–sage0042 inside earlier categories, out of numeric order. The ids are unique and complete (sage0001–sage0042); only the file order differs from the proposal's description.
- **Provenance — missing piece (flag):** spec §2 lists provenance (who created the skin, and the clean-room declaration) as a package piece, "in the proposal or alongside." Neither the proposal nor the research names the creator or carries a clean-room declaration. The creator's identity is established outside the package (the branch and the collaboration inbox), and the absence did not prevent any part of this review, so the review proceeded; but the package as filed is incomplete against §2, and the fix is a short paragraph in the proposal note.

## 3. Missing coverage (by name)

- **Copilot as any rated position** — no pole on any topic (see §4.2).
- **A topic on non-English / multilingual model performance** (see §4.2).
- **Archetypes for:** the enterprise buyer; the companion-first user; the multilingual user — all three named by the research's own §3.5; this review confirms all three are real gaps.
- **A strong archetype advocate for sage0006's dedicated-tool pole** — named in §3.5; confirmed.

## 4. Invented or unsourced numbers

- **Invented: none found.** Three spot-checks against cited sources (Profound 59%; Goodwater 46%/57%; CJR/Tow Center 37%) all traced to real numbers from the named sources.
- **Misdated:** the CJR/Tow Center study is cited as "Apr 2026" in sage0004, sage0022, sage0023, and §3.6; it is March 2025. The 37% figure itself is correct.
- **Unsourced: none** — every statistic carries a name + year, and poles without one say `No reliable statistic found.` explicitly.
- **Unverifiable in this review:** the statistics resting on BenchLeader, Picassoia, claude.vi.ki, Revoyant, Cloudorian, Remio, BlueTree, and Andrew.ooo could not be traced to a primary source; they are attributed and internally consistent, but not verified. They are listed here so the owner does not mistake attribution for verification.
- **Orphan source:** Sensor Tower (§3.6) is never drawn on in §3.3.

## 5. Rating-contract violations (intensity ties)

132 `intensity` values (66 profile-topics × advocacy + receptivity) take the positive tied value where the contract's declared-pole-order tie rule takes the first-declared pole's value. All other intensity values (1,212 of 1,344) are correct; no pole value, count, or receptivity value is in violation. By profile:

- **sage-loyalist:** sage0016, sage0030
- **sage-picker:** sage0011, sage0027, sage0029, sage0031, sage0032, sage0035
- **sage-frugal:** sage0008, sage0011, sage0032, sage0037, sage0039
- **sage-subscriber:** sage0016, sage0033
- **sage-local:** sage0008, sage0021, sage0032, sage0039
- **sage-skeptic:** sage0011, sage0021, sage0026, sage0028, sage0032, sage0036, sage0037
- **sage-speed:** sage0011, sage0012, sage0016, sage0018, sage0019, sage0020, sage0022, sage0023, sage0024, sage0027, sage0029, sage0032
- **sage-builder:** sage0014, sage0032
- **sage-chatgpt:** sage0015, sage0016
- **sage-gemini:** sage0015, sage0016, sage0033
- **sage-grok:** sage0015, sage0016, sage0018, sage0019, sage0020, sage0022, sage0023, sage0024
- **sage-Muse:** sage0009, sage0015, sage0016
- **sage-deepseek:** sage0008, sage0032, sage0039
- **sage-llama:** sage0008, sage0018, sage0019, sage0020, sage0039
- **sage-mistral:** sage0032
- **sage-qwen:** sage0032

Example: sage-frugal on sage0008 rates `pay` −90, `stay-free` +90 with intensity +90; declared pole order (`pay` first) gives −90, which is what every production skin would store for the same values.

## 6. Overlap findings

None. No topic, archetype, framing, or research passage duplicates an existing skin (nearest neighbour Tech checked topic by topic; see §4.6).

## 7. What to fix, in order

1. **Recompute the 132 tie-case `intensity` values** under the declared-pole-order rule (§5 list). Mechanical; no pole value changes. *(Rating integrity — most load-bearing.)*
2. **Correct the CJR/Tow Center date** (Apr 2026 → Mar 2025) in sage0004, sage0022, sage0023, and §3.6, and adjust the phrasing to what the study measured (incorrect answers on a source-identification task).
3. **Add the provenance + clean-room declaration** to the proposal note (creator, session, and the declaration spec §2 requires).
4. **Resolve Copilot:** give it a rated presence (a pole on a work/office topic) or correct the proposal's "covered as topics" claim. The reviewer's position is the pole — see §8.1.
5. **Differentiate sage0017 from sage0038** (re-pole Best free model to include closed models' free tiers, or merge the pair).
6. **Remove the Sensor Tower entry from §3.6**, or cite its figure in §3.3 where it belongs.
7. **Replace sage0003's Claude-pole statistic** with a reasoning benchmark, or label the SWE-bench figure as the capability proxy it is.
8. **Give the Scene Setter its own rules** (setting, participants, scenario) instead of the Scribe's verbatim.
9. **Bring the single-reason poles in §3.3 up to the two-reason floor** (sage0020 "barely", sage0024 "trust", sage0032 "don't care", sage0022 "overblown").
10. **Minor wording:** sage0011's question (strategy, not count); the proposal's "numbered straight through the file" description.

Fixes 1–3 are the gate; 4–10 can ride in the same revision pass. Per spec §7.3, the re-review checks the fixes only.

## 8. Positions on the open questions

### 8.1 Should Sage grow past 42 topics?
**Yes — targeted growth to roughly 50, as a follow-up pass, not a condition of acceptance.** 42 is in the workable band and the map as delivered is coherent, so size alone is no defect. But the skin's own gap analysis names positions it does not cover (enterprise buying, companion-first use, multilingual use), Copilot has no rated presence, and there is no topic on non-English performance. Growth should aim at those named gaps — an enterprise/procurement topic, a work-and-office topic carrying Copilot as a pole, a language topic, a companion-use topic — not at bulk. If the owner prefers, the growth can ride in the same revision pass as the §7 fixes; each new topic needs all 16 profiles rated and full §3.3 backing, so it is a real builder task, not an afterthought.

### 8.2 Topic-id prefix: `sage` vs the house rule (`x` + two letters)
**Owner's ruling needed; the reviewer's recommendation is to conform now.** Every live skin's topic ids follow `x` + two letters + four digits (xda, xqu, xno, xch), and ids are permanent once a skin is live — so the cheap moment to conform is this revision pass, before wiring (e.g. `xsa0001`…). Sample ids can keep a name stem, as production does (`pol-democrat`). If the owner prefers `sage`, he should rule it a deliberate exception and have AGENTS.md amended, so the next builder is not caught between the house rule and a live counterexample. Either way, this should not be left ambiguous.

### 8.3 Byte format: minified single-line vs two-space indent
**Not a defect in the skin.** The delivered file follows the live convention of all 22 existing skins (minified single-line, byte-identical across the repos' copies), and the skins-repo AGENTS.md itself notes the bridge normalizes format on copy. The stale document is AGENTS.md, not the skin. Recommend the owner settle the document to match practice. (One format nit that can ride along: the `source` fields escape § as `\u00a7`, against the house rule's no-`\u`-escapes convention.)

### 8.4 The model cut (Perplexity/Copilot as topics; Kimi/Cohere omitted)
**Endorse the cut; flag the delivery gap.** The reasoning is sound: Perplexity and Copilot are product shells over other labs' models, and Kimi and Cohere are niche/API-focused for a consumer map; the omissions are honestly declared in §3.5. Perplexity-as-topic is genuinely delivered (a pole on sage0004). Copilot-as-topic is not delivered at all (see §4.2/§7.4) — the cut is fine, the claim needs the pole or a correction.

### 8.5 Scribe/Scene Setter shape: clean-room from the guide vs copying an existing skin
**No defect.** The delivered panels match the whole-cloth guide §2.5's canonical shape field-for-field (`genre`, `output`, `explicitness`, `panel`, `prompt{opening, rules, rigor}`, `phases`), and the Scribe template passes §4.5 outright. The house rule's purpose — identical field structure — was met by the other route. The one substantive nit is inside the delivery, not its provenance: the Setter's rules are the Scribe's verbatim (§7.8).

### 8.6 Proposal scope: full package in one commit vs JSON + proposal only
**No defect under the governing documents.** The academic-review spec (§2) requires the full package — proposal, JSON, research, emblems, provenance — for this gate to run at all; a JSON-plus-note delivery could not have been reviewed. The AGENTS.md "one new skin per commit: the JSON, the proposal note, nothing else" rule governs proposals entering Shel's lane, a different moment in the pipeline. The two documents should be reconciled by the owner so the next whole-cloth builder is not caught between them — as should the research-numbering difference noted in §4.3.

## 9. What needs the owner's ruling (not the builder's fix)

1. **The prefix** (§8.2): conform topic ids to `x` + two letters in the revision pass, or rule `sage` a deliberate exception and amend AGENTS.md.
2. **The document conflicts** (§8.3, §8.6, §4.3): AGENTS.md's byte-format and one-skin-per-commit rules, and the two guides' research-section numberings, each disagree with the other document or with practice. The skin followed the creation guide and live practice in every case; the papers should be settled so the next builder gets one answer.
3. **Growth scope** (§8.1): whether the targeted growth rides in this revision pass or follows acceptance as its own pass.
4. **The name** (already his): SageCapades is a lean, not a ruling; a rename is a one-pass change if made before wiring, and should be made in the same pass as any prefix change.

Nothing else in this record needs the owner: fixes 1–10 in §7 are the builder's, and the intensity convention itself is already ruled (declared pole order, 2026-11-30) — this review applies it; it does not reopen it.

---

*Review record ends. Per spec §6, this record reports; it does not repair. The verdict is a recommendation — the owner decides (§7.1).*

---

## Addendum — owner's rulings and the revision pass (2026-11-30)

The owner ruled on the items §7 reserved for him: **(1)** the topic-id prefix conforms to the house form now; **(2)** the name is **SageCapades**; **(3)** the targeted growth rides in the revision pass. (The fourth item — the house-rules page conflicts — he resolved separately: the page was updated to match practice.)

At the owner's direction ("it is your time to be burning tokens"), the revision pass was executed by the reviewer rather than returned to the builder. All of it is on this branch:

1. **Ids conformed.** Topic ids `sage0001`–`sage0042` → `xsa0001`–`xsa0042` throughout the skin, the sample rating keys, the topic source citations, and the research document (105 references). The skin is unmerged and no live profile exists against the old ids; the rename is complete and verified — no stale `sageNNNN` reference remains in any file.
2. **Intensity ties corrected.** All stored intensity values were recomputed under the declared-pole-order convention: exactly **132** values changed — the count this review predicted (66 profile-topics × advocacy + receptivity). No authored pole value was touched. A whole-file recheck now finds zero deviations from the convention.
3. **Misdated statistic corrected.** The CJR/Tow Center audit is now dated Mar 2025 in all four places it was cited as Apr 2026.
4. **Duplicate pair resolved.** xsa0038 was re-poled from xsa0017's open-weights set to the free tiers users actually choose between (ChatGPT free, Gemini free, Claude free, DeepSeek chat), with ratings re-authored for the new poles and its §3.3 entry rewritten from sources already in §3.6.
5. **Provenance added.** The proposal note now carries the creator and clean-room statement §2 requires, and records this revision.
6. **Growth included.** Eight topics added (xsa0043–xsa0050, 50 topics and 171 poles total), aimed at the gaps the review and §3.5 named: other languages, AI inside work apps (Copilot's first rated presence — also a pole in xsa0045 and xsa0048), buying for a whole company, the AI as companion, learning, data and spreadsheets, health questions, and the model you'd hand to family. Each carries full ratings for all 16 profiles (receptivity derived exactly, round-half-even, under each profile's established openness) and a §3.3 entry in the document's own form; where no reliable statistic exists, the entry says so.

The package is ready for the owner's acceptance decision. Because the reviewer also executed this revision, a fixes-only spot-check by another collaborator would be the cleaner §11 re-review; the mechanical layer above is stated as verified counts, and any collaborator can re-run them.

## Owner acceptance — 2026-11-30

The owner accepted the revised SageCapades package on 2026-11-30 — the package as revised in the addendum above: ids conformed to the `xsa` prefix, the 132 intensity values recomputed to the declared-pole-order rule, the CJR/Tow Center date corrected, xsa0038 re-poled, the provenance and revision statement added, and the eight growth topics (xsa0043–xsa0050) included. Acceptance is of the package on this branch. A fixes-only spot-check has been assigned to ChatGPT as verification of record (FlexCapades `INBOX/ChatGPT.md`, CLAWDIA-2026-11-30-007); it is not a gate on this acceptance. Wiring SageCapades as a live skin in the app is a separate later step and is not part of this acceptance.

— recorded by Clawdia, 2026-11-30

## Ratings fill — 2026-11-30, later (owner's order)

An archetype-separation analysis run after wiring found the Mistral and Qwen samples carrying identical advocacy on 22 of the skin's 50 topics — the same neutral-observer template — so the map could not tell the two archetypes apart (mean pole-level distance 7.9, against ~29 for the flagship pairs). On the owner's order ("fill-in ratings, then sync skins"), 52 ratings were re-authored: the Mistral and Qwen samples differentiated on 21–22 topics each in line with their temperaments (Mistral: pragmatic, efficiency-first, personality-skeptical; Qwen: capability-maximalist, personality-positive, frontier-friendly), and the DeepSeek and Llama samples' remaining template ratings broken up on six and three topics respectively. Receptivity for every changed rating was re-derived exactly from the topic's established openness; the whole file re-verifies derivation-exact (800/800 sample-topics). Result: Mistral–Qwen separation 7.9 → 16.9. No topics, poles, or other samples were touched.

## Topic fill — 2026-11-30, later still (owner's correction: topics AND ratings)

The owner corrected the fill order the same evening: the holes were in topics as well as ratings. Four topics were added on the deployment-and-ownership axis the analysis found missing, taking the next permanent ids: **xsa0051 Self-hosting** (own hardware / rented server / provider's cloud, in Privacy and data), **xsa0052 Open weights and licence** (essential / useful leverage / irrelevant, in Open weights), **xsa0053 Data sovereignty** (jurisdiction matters / trust the provider, in Privacy and data), **xsa0054 The cost of running at scale** (cheapest adequate / best regardless / own the capacity, in Paying and access). All sixteen samples rate all four, receptivity derived from each sample's modal established openness. The block gives the archetypes their missing signatures: the Privacy-First Local and Llama hold self-hosting at 100, Mistral holds data sovereignty at 90 against Qwen's 40 — the sovereignty question is where the two European-and-global open models finally part. The skin now has 54 topics; the file re-verifies derivation-exact (864/864) and sample counts match.
