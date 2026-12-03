# Progress manifest (commission 2026-12-02)

Phase 7 and the consolidated report: [CONSOLIDATED-REPORT.md](CONSOLIDATED-REPORT.md) (done).

**Owner decisions (2026-12-02), all four closed.** Syntheses updated; frozen and production skins not edited.
1. Both layers: each skin has a stance map and an inventory layer. See each `comparison/<skin>-synthesis.md`.
2. Nous: Levin-centred, plus mainstream interpretations and surrounding topics from frozen `da15f36`, including the 28 topics dropped in the later redo.
3. Flex and Meta-Indaba: treated as remaining skins, each with both layers (no separate wording received beyond "all four decisions are now resolved").
4. Sex: yes to a physical-positions preference layer (e.g. missionary, cowgirl) alongside the interest inventory; rate as personal preference with neutral wording.

Frozen SHA = the commit that first added the skin's JSON on this branch. "Compared" = Phase 5 (`comparison/<skin>-comparison.md`) and Phase 6 (`comparison/<skin>-synthesis.md`) written. Syntheses were revised on 2026-12-02 to record the layer assignments. Phase 7 and the consolidated report are done.

| Skin | Frozen SHA | Later commits / status | Exposure notes | Phase 5-6 |
|---|---|---|---|---|
| chem | `da15f36` | rules retrofit committed by another worker in db5695f (owner-approved 2026-12-02 08:51 CST) | blind (baseline exposure only) | done, batch 1: [comparison](comparison/chem-comparison.md), [synthesis](comparison/chem-synthesis.md) |
| theori | `da15f36` | 810c450; rules retrofit committed by another worker in db5695f (owner-approved 2026-12-02 08:51 CST) | blind (baseline exposure only) | done, batch 1: [comparison](comparison/theori-comparison.md), [synthesis](comparison/theori-synthesis.md) |
| quanta | `da15f36` | 810c450; rules retrofit committed by another worker in db5695f (owner-approved 2026-12-02 08:51 CST) | blind (baseline exposure only) | done, batch 1: [comparison](comparison/quanta-comparison.md), [synthesis](comparison/quanta-synthesis.md) |
| experi | `da15f36` | rules retrofit committed by another worker in db5695f (owner-approved 2026-12-02 08:51 CST) | blind (baseline exposure only) | done, batch 1: [comparison](comparison/experi-comparison.md), [synthesis](comparison/experi-synthesis.md) |
| simul | `da15f36` | none | blind (baseline exposure only) | done, batch 1: [comparison](comparison/simul-comparison.md), [synthesis](comparison/simul-synthesis.md) |
| matter | `da15f36` | none | blind (baseline exposure only) | done, batch 1: [comparison](comparison/matter-comparison.md), [synthesis](comparison/matter-synthesis.md) |
| praxi | `da15f36` | none | blind (baseline exposure only) | done, batch 2: [comparison](comparison/praxi-comparison.md), [synthesis](comparison/praxi-synthesis.md) |
| bio | `da15f36` | 15df8bc | blind (baseline exposure only) | done, batch 2: [comparison](comparison/bio-comparison.md), [synthesis](comparison/bio-synthesis.md) |
| aesth | `da15f36` | none | blind (baseline exposure only) | done, batch 2: [comparison](comparison/aesth-comparison.md), [synthesis](comparison/aesth-synthesis.md) |
| lingua | `da15f36` | none | blind (baseline exposure only) | done, batch 2: [comparison](comparison/lingua-comparison.md), [synthesis](comparison/lingua-synthesis.md) |
| nous | `da15f36` | 810c450, 15df8bc (Levin redo) | post-freeze directed redo; frozen = blind. Owner decision: Levin-centred plus mainstream, including 28 dropped topics | done, batch 2, layer update: [comparison](comparison/nous-comparison.md), [synthesis](comparison/nous-synthesis.md) |
| philos | `da15f36` | none | blind (baseline exposure only) | done, batch 3: [comparison](comparison/philos-comparison.md), [synthesis](comparison/philos-synthesis.md) |
| dharma | `da15f36` | 810c450, 15df8bc | blind (baseline exposure only) | done, batch 3: [comparison](comparison/dharma-comparison.md), [synthesis](comparison/dharma-synthesis.md) |
| fores | `da15f36` | 810c450 | blind (baseline exposure only) | done, batch 3: [comparison](comparison/fores-comparison.md), [synthesis](comparison/fores-synthesis.md) |
| fast | `da15f36` | 15df8bc | blind (baseline exposure only) | done, batch 3: [comparison](comparison/fast-comparison.md), [synthesis](comparison/fast-synthesis.md) |
| dance | `da15f36` | dbdb722 (give/receive) | post-freeze owner-shaped topics | done, batch 3: [comparison](comparison/dance-comparison.md), [synthesis](comparison/dance-synthesis.md) |
| quest | `da15f36` | dbdb722 (give/receive) | post-freeze owner-shaped topics | done, batch 4: [comparison](comparison/quest-comparison.md), [synthesis](comparison/quest-synthesis.md) |
| voca | `da15f36` | none | blind (baseline exposure only) | done, batch 4: [comparison](comparison/voca-comparison.md), [synthesis](comparison/voca-synthesis.md) |
| tech | `da15f36` | 810c450 | blind (baseline exposure only) | done, batch 4: [comparison](comparison/tech-comparison.md), [synthesis](comparison/tech-synthesis.md) |
| polis | `da15f36` | 810c450 | guide example seen | done, batch 4: [comparison](comparison/polis-comparison.md), [synthesis](comparison/polis-synthesis.md) |
| sex | `ce2016c` | 810c450 (positions) | post-freeze directed positions; frozen = blind core. Owner decision: physical-positions preference layer, neutral wording, alongside interest inventory | done, batch 4, layer update: [comparison](comparison/sex-comparison.md), [synthesis](comparison/sex-synthesis.md) |
| sage | `1720a95` | none | Flex-doc wording | done, batch 5: [comparison](comparison/sage-comparison.md), [synthesis](comparison/sage-synthesis.md) |
| discourse | `0b80f9c` | none | app Indaba wording | done, batch 5: [comparison](comparison/discourse-comparison.md), [synthesis](comparison/discourse-synthesis.md) |
| metaindaba | `d5d3297` | none | app framing | done, batch 5: [comparison](comparison/metaindaba-comparison.md), [synthesis](comparison/metaindaba-synthesis.md) |
| flex | `fbc2d1b` | none | NOT fully blind (owner order) | done, batch 5: [comparison](comparison/flex-comparison.md), [synthesis](comparison/flex-synthesis.md) |

## Interest inventory layers (post-comparison synthesis work, 2026-12-02)

Built from scratch on the owner's instruction for the skins whose versions were nearly all stance maps. These files are **not frozen independent work**. See [comparison/inventory/README.md](comparison/inventory/README.md). Validated with `comparison/inventory/validate_inventory.py`; run01's `tools/validate.py` targets the stance-skin format, so it does not apply.

| skin | file | topics | categories | archetypes | validation | batch |
|---|---|---|---|---|---|---|
| quanta | [quanta-inventory.json](comparison/inventory/quanta-inventory.json) | 25 | 6 | 6 | 0 fail, 0 warn | 1 |
| bio | [bio-inventory.json](comparison/inventory/bio-inventory.json) | 24 | 6 | 6 | 0 fail, 0 warn | 1 |
| philos | [philos-inventory.json](comparison/inventory/philos-inventory.json) | 26 | 6 | 7 | 0 fail, 0 warn | 1 |
| polis | [polis-inventory.json](comparison/inventory/polis-inventory.json) | 28 | 6 | 6 | 0 fail, 0 warn | 1 |
| discourse | [discourse-inventory.json](comparison/inventory/discourse-inventory.json) | 28 | 6 | 6 | 0 fail, 0 warn | 1 |
| chem | [chem-inventory.json](comparison/inventory/chem-inventory.json) | 18 | 6 | 5 | 0 fail, 0 warn | 2 (lighter) |
| theori | [theori-inventory.json](comparison/inventory/theori-inventory.json) | 18 | 6 | 5 | 0 fail, 0 warn | 2 (lighter) |
| matter | [matter-inventory.json](comparison/inventory/matter-inventory.json) | 18 | 6 | 5 | 0 fail, 0 warn | 2 (lighter) |
| fores | [fores-inventory.json](comparison/inventory/fores-inventory.json) | 18 | 6 | 5 | 0 fail, 0 warn | 2 (lighter) |
| nous | [nous-inventory.json](comparison/inventory/nous-inventory.json) | 18 | 6 | 5 | 0 fail, 0 warn | 2 (lighter) |

Batch 2 notes: Nous follows the owner's Levin-centred-plus-mainstream ruling (two Levin categories, four mainstream). Fores is worded neutrally across Judaism, Christianity and Islam, and its ratings say nothing about belief. Theori covers pure mathematics, and Matter covers applied physics and quantum technology.
