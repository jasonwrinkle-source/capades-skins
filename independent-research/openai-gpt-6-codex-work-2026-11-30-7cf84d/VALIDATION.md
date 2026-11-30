# Creator validation

All 22 registry IDs passed the structural and arithmetic checks in `validation/validate_research.py`. No registry domain is missing. The validation used the exact exported JSON and the saved openness ledger for stance maps. A separate implementation recomputed each receptivity with signed integer arithmetic. The validator checked both intensity forms, full profile coverage, JSON field sets and uniqueness, widget-to-pole counts, evidence links, proposal presence, and emblem XML. It ran 7 rounding fixtures, two signed-intensity fixtures and a full signed integer grid of 20,301 advocacy and openness cases to confirm both implementations agree.

- Pole evidence blocks: 1,766.
- Reason bullets: 3,532.
- Numerical evidence entries: 33.
- Signed intensity checks: 13,136.
- Receptivity pole checks: 12,208.
- Profile topic ratings: 7,048.
- Profiles: 176.
- Svg emblems: 176.
- Skins: 22.
- Topics: 881.
- Openness profiles: 152.

## Research and evidence

The checker confirmed the six-section order, a rationale and stable evidence anchor for each topic, two to four reason bullets for each pole, explicit statistic availability, a reconsideration condition, a source key matching a source entry, and a research heading for each profile. Citations and stated access levels appear in each research file and in `validation/sources.json`. The 33 numeric evidence entries are indexed by pole in `validation/numerical-evidence.json`. These are use-by-use entries, so the same study statistic may appear more than once. Author-level verification was bounded by the passages and access levels reported. The program itself checks source keys and numerical formatting, rather than corroborating the claims from remote content.

The documents exceed the 13–25 KB size guidance where recorded below. The creation guide targets roughly 40–110 topics per skin, with a rationale and multiple reasons and evidence fields for each pole. This run preserved the item-level backing and contextualized citations. For app display, a separately curated short form could draw from this evidence base. Some domains have sparse or no directly applicable quantitative evidence.

Synthetic scores demonstrate input coherence. Across stance profiles, 118 have constant authored openness across topics and 34 have topic-varying inputs. A constant example is an editorial simplification, not a claim that an actual person's openness is stable. The SVG check parsed all 176 emblem paths and checked that they are nonempty and within their 24 × 24 viewBox. The structural check confirmed XML and prescribed locations. Accessibility, widget round trips, engine tie semantics, operating-mode interpretation, matching or Scribe runtime behavior, semantic duplication, research completeness, and comparative overlap need separate checks. Anchor existence in the Flex guide was checked in retrieved markup. The user-facing route after scripts and skin filtering remains untested.

| Skin | Topics | Poles | Sources used | Numeric entries | Research bytes | Editorial flags |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Aesthcapades | 40 | 80 | 6 | 1 | 42,210 | Research length 42210 bytes is outside the 13–25 KB guidance. |
| Biocapades | 40 | 80 | 10 | 1 | 45,105 | Research length 45105 bytes is outside the 13–25 KB guidance. |
| Chemcapades | 40 | 80 | 19 | 0 | 44,247 | Research length 44247 bytes is outside the 13–25 KB guidance. |
| Dancecapades | 40 | 80 | 4 | 1 | 39,961 | Research length 39961 bytes is outside the 13–25 KB guidance. |
| Dharmacapades | 40 | 80 | 6 | 0 | 38,287 | Research length 38287 bytes is outside the 13–25 KB guidance. |
| Expericapades | 40 | 80 | 3 | 2 | 43,268 | Research length 43268 bytes is outside the 13–25 KB guidance. |
| Fastcapades | 40 | 80 | 5 | 3 | 44,433 | Research length 44433 bytes is outside the 13–25 KB guidance. |
| FlexCapades | 40 | 82 | 6 | 0 | 47,426 | Research length 47426 bytes is outside the 13–25 KB guidance. |
| Forescapades | 40 | 81 | 11 | 0 | 41,681 | Research length 41681 bytes is outside the 13–25 KB guidance. |
| Linguacapades | 40 | 80 | 5 | 2 | 44,233 | Research length 44233 bytes is outside the 13–25 KB guidance. |
| Mattercapades | 40 | 80 | 8 | 1 | 44,817 | Research length 44817 bytes is outside the 13–25 KB guidance. |
| Nouscapades | 40 | 80 | 5 | 2 | 40,193 | Research length 40193 bytes is outside the 13–25 KB guidance. |
| Philoscapades | 40 | 80 | 12 | 0 | 43,881 | Research length 43881 bytes is outside the 13–25 KB guidance. |
| Poliscapades | 41 | 82 | 15 | 8 | 56,576 | Research length 56576 bytes is outside the 13–25 KB guidance. |
| Praxicapades | 40 | 80 | 4 | 0 | 38,790 | Research length 38790 bytes is outside the 13–25 KB guidance. |
| Quantacapades | 40 | 80 | 7 | 2 | 43,909 | Research length 43909 bytes is outside the 13–25 KB guidance. |
| Questcapades | 40 | 80 | 4 | 1 | 41,999 | Research length 41999 bytes is outside the 13–25 KB guidance. |
| Sexcapades | 40 | 80 | 4 | 2 | 44,459 | Research length 44459 bytes is outside the 13–25 KB guidance. |
| Simulcapades | 40 | 80 | 5 | 0 | 41,449 | Research length 41449 bytes is outside the 13–25 KB guidance. |
| Techcapades | 40 | 80 | 10 | 4 | 45,235 | Research length 45235 bytes is outside the 13–25 KB guidance. |
| Theoricapades | 40 | 80 | 10 | 0 | 40,647 | Research length 40647 bytes is outside the 13–25 KB guidance. |
| Vocacapades | 40 | 81 | 3 | 3 | 37,432 | Research length 37432 bytes is outside the 13–25 KB guidance. |

Additional selected citation cross-checks appear in [creator QA](validation/creator-qa.md).
