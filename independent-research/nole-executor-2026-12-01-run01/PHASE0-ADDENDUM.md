# Phase 0 addendum (written 2026-12-02, ~09:10 CST)

Researcher: **Grok Bot (Nole)**. This addendum is written late and says so: the commission text was not on the box when run01 began, so Phase 0 was not declared in the commission's form at the start.

1. **Prior run exists.** This folder is the earlier run (`run01`, 2026-12-01 to 2026-12-02): independent whole-cloth builds of 25 skins, frozen in git. The commission is therefore *not* a first attempt; the "recover your own work" clause applies and was followed. The commission text is now on file as `COMMISSION-2026-12-02.txt` (byte copy of what the user supplied).
2. **Pre-existing knowledge.** Through branding briefs the researcher knew the names FlexCapades, TaxoPolemics, Capades skins, Scene Setter, Scribe, Scene Sentinel, the Ensemble, Meta-Indaba and the philosophy of shared discovery. No exposure to any skin's taxonomy, poles or archetypes before the freeze (see PROVENANCE).
3. **Contamination recorded earlier (see PROVENANCE and INDEPENDENT-AUDIT):**
   - **Flex:** not fully blind, by owner order (audit 117-119, 137-138).
   - **Nous:** redone around Levin's work after the freeze on an owner direction (audit 133); the frozen version is the earlier blind one (commit da15f36).
   - **Sex:** positions category added after the freeze by direction (audit 133); frozen version is ce2016c.
   - **Dance and Quest:** give/receive topics added after the freeze on an owner decision (commit dbdb722); frozen versions are da15f36.
   - **Polis:** the guide's worked politics example was seen before the run (audit 108).
   - **Sage, Discourse, Meta-Indaba:** exposure to the app's own Flex documentation wording (audit 119, 124, 128).
4. **Exposure in this session (after the freeze):** to find the give/receive format the researcher read AGENTS.md, BRIEFING_HYPERMAP_TYPES.md and passages of the two Flex spec files; opened one production topic of dancecapades.json (which confirmed the `give_receive` shape); then, for the comparison phase, read production skin JSON, production research documents and their headers, and `git log`/PR metadata (some commit subjects name existing skin changes). Production reading began only after the freeze, and every comparison file says so. The researcher did not search other AI research on the project. `discourse-academic-review.md` and `meta-indaba-academic-review.md` mention other AI packages as the source of those two production skins; only their opening lines were read.
5. **Phase 1 is partial, and this should be corrected by the owner or a later session.** The three guides were read in full during run01. The two Flex spec files and the hosted app guide were *not* read in full: the spec files only through keyword searches and nearby passages; the app guide was only checked for reachability (HTTP 200).
6. **Access verified:** `gh` signed in as jasonwrinkle-source (repo scope; push permission); the guide URL returns 200. Work is on branch `independent-research/nole-run01` (draft PR #6). Nothing was merged, deployed or changed on main.
7. **Concurrent work:** during this session another worker edited Chem, Theori, Quanta and Experi (owner-approved post-freeze retrofit; see `tools/skins/*/RETROFIT-2026-12-02.md`). Those uncommitted edits are not part of this work and were left alone. Comparisons read the frozen commits, not the working tree, for the independent side.
