# Interest inventory layers (post-comparison synthesis work)

**Not frozen independent work.** These files were built on 2026-12-02, after Phases 5–7, on the owner's instruction to build the interest-inventory layers from scratch. That instruction followed the both-layers decision (every skin gets a stance map and an inventory layer). They do not edit the frozen independent skins (`skins/`, `frozen-da15f36/`) or any production skin.

- `<skin>-inventory.json`: a proposal file in the platform's format (AGENTS.md). Meter `interest`; every topic is a plain-affinity `single` (one number, −100…100, negative = aversion); samples are archetypes rating every topic; Scribe and Scene Setter use the Quest block shape.
- `<skin>-inventory-notes.md`: scope, sources, ids, and limits for each file.
- `validate_inventory.py`: checks the files against AGENTS.md rules (field order, ids, shapes, sample counts, the no-statistics rule, the 80+ cap of 3 per archetype, block shapes). run01's `tools/validate.py` targets the run01 stance-skin format, so it does not apply here.
- `build/`: the generator and per-skin data, so the files can be rebuilt with `python3 build/build_inv.py` (run from this folder with `build/` on the path).

**Rating semantics.** Each topic asks how much you enjoy doing, following or visiting something. It does not ask whether you agree with a position.

**Evidence.** Each topic's `reasons` names a real activity, source or institution. No statistics are used, and every `statistic` field reads "No reliable statistic found."

**Archetype ratings** are authored by a stated rule. They are not calibrated to any survey.
