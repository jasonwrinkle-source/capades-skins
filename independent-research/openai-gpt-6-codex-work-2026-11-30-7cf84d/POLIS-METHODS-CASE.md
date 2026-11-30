# Rating-method findings from Polis

The Polis positions are editorial descriptions of six invented ideal types and two fictional people. Their numeric values are illustrative inputs supplied by the author. Academic evidence supports or qualifies the institutional reasoning. It does not calibrate differences between scores, estimate the opinions of real people, or validate matching performance.

## What the computation identifies

For advocacy `a` in signed units and topic openness `o` in percent, the contract serializes `R(a,o) = round-half-even(a × o/100)`. The exact operation produces an advocacy vector attenuated by the same factor on every pole of a topic. It preserves weak order, up to ties created by rounding. Exact rational arithmetic solves binary floating-point errors at halfway values. It cannot establish that the result measures a psychological disposition.

| Case | Contract input | Serialized output | Interpretation limit |
|---|---|---|---|
| Exact halfway | +90 and −90, openness 35 | +32 and −32 | Exact rounding preserves directional symmetry for this case. |
| Skeptic who will listen | +85 for lease conditions, −80 for unrestricted access, openness 75 | +64 and −60 | The negative result retains opposition. It cannot say how willing the holder is to hear the unrestricted proposal. |
| Curious neutral | Advocacy [0, 0], openness 100 | [0, 0] | An attentive but uncommitted profile serializes like a completely closed neutral on this topic. |
| Closed advocate | Advocacy [84, −20], openness 0 | [0, 0] | A receptivity-only list cannot distinguish this closed advocate from the curious neutral. Advocacy still distinguishes the profiles if used. |
| Different willingness, same result | +87 advocacy and 65 openness, or +87 advocacy and 66 openness | +57 in either case | Even knowing advocacy, a consumer cannot recover the original openness reliably from rounded values. |
| Loss of weak direction | −1 advocacy, openness 50 | 0 | Local sign loss is inevitable at the integer serialization boundary. Preserve advocacy independently if direction matters. |
| Intensity tie from rounding | Advocacy [−81, +82], openness 25 | Receptivity [−20, +20] | Choosing the first receptive pole yields intensity −20. Attenuating the dominant advocacy intensity yields +20. Both conventions are plausible under the prose contract. |

A topic-level `openness` field would preserve the actual input. Pole-specific willingness would capture willingness to hear one proposal together with reluctance to entertain another. If the product intends its current derived vector to mean attenuated stance strength, name and describe it that way. Use willingness to govern facilitation and signed advocacy to represent endorsement. Keep the local math tests separate from whether either signal predicts a useful conversation.

## Structure changes scores even with fixed views

- **Dominant-value reduction loses institutional detail.** In a three-pole allocation decision, [+80, 0, 0] and [+80, +70, −70] both have +80 intensity. A display or aggregate that relies on intensity alone hides the difference. The vector should remain inspectable with its rationale.
- **The choice of tie policy can determine direction.** For advocacy [+80, −80], a first-in-order rule returns +80. Reordering the identical options returns −80. Prefer a documented deterministic display rule paired with a tie or mixed-stance indicator. Matching should operate on pole identities and remain invariant under a reordering that preserves those identities.
- **Zero conflates states.** A zero can represent studied neutrality, uncertainty, irrelevance, refusal to answer, or absence of evidence about a sample. A neutral councillor and a purchasing director who was never asked should tell different stories. Keep missingness or applicability separate. Where legacy schema requires zero, teach the Scribe to acknowledge uncertainty and expose profile provenance.
- **Clusters receive implicit weight when duplicated.** Suppose two independent decisions have pairwise similarities 0 and 100 under some score. Their equal-weight mean is 50. Duplicating the first decision yields 100/3, or approximately 33.33, with no new information about either holder. This is an aggregation counterexample, not a claim about the app's implementation. Use taxonomy review to remove repeated constructs, and report both category-balanced and item-weighted results before adopting an undocumented default.
- **Comparing cardinal differences requires a scale model.** Two respondents may use the same ordered categories while assigning different raw numbers. Even a strictly increasing rescaling can change nearest-neighbor order. With a reference of +50 and candidates +30 and +68, absolute distance first selects +68, with distances 20 and 18. Squaring magnitudes and dividing by 100 retains order but transforms the distances to 16 and 21.24, now selecting the lower candidate. A rating map may choose a numerical convention for display. A matching product needs evidence that the convention supports its intended interpretation.
- **A slider does not automatically make policies exclusive causes.** A credible housing policy can combine portable assistance with rent-increase protection. A single fixed budget constraint can still motivate a first-line priority prompt. If the app allows independent signs, expose that affordance. If the actual slider projects to a fixed total or one dimension, document the projection, test reversibility, and ask separately about instruments users might endorse together.

## Evidence, values, and organizational use

In a San Francisco quasi-experiment, tenants benefiting from expanded rent regulation remained at their baseline addresses more often, while treated landlords reduced the supply of rental housing. The competing outcomes are relevant to both poles on Tenant Displacement. They do not identify an optimal weighting of present and future residents, establish that portable subsidies work in the same setting, or convert directly to an advocacy score. Present the claim, population and design, and cross-link the evidence across holders when it bears on both positions. [Diamond, McQuade and Qian, 2019, study body and conclusion](https://web.stanford.edu/~diamondr/DMQ.pdf)

The political setting can make public consensus a poor test of reasoning quality. An organized actor may be able to withhold cooperation while an affected group lacks bargaining access. A polished narrative of consensus can conceal this difference. The Scribe should attribute power constraints and leave explicit unresolved questions, especially rights claims that participants cannot settle by preference averaging. [World Bank, 2017, overview and chapter 2](https://ppp.worldbank.org/sites/default/files/2022-05/WDR_2017.pdf)

Recommended evaluation uses cognitive interviews to observe how users interpret stakes, opposition, neutrality and openness, then compares across stakeholder groups, repeated ratings and alternate wordings. Predefine a use-specific success condition, such as fewer inversions of a stated position in a generated discussion. Retain exact arithmetic tests and add metamorphic tests for pole permutation, topic duplication, sign inversion, and rank sensitivity. Matching should surface sensitivity or uncertainty when reasonable scoring conventions change the result. [Boateng et al., 2018, scale-development and validation primer](https://www.frontiersin.org/journals/public-health/articles/10.3389/fpubh.2018.00149/full)

## Independent reproduction

```python
from fractions import Fraction

def attenuate(advocacy, openness):
    return round(Fraction(advocacy * openness, 100))

assert [attenuate(a, 35) for a in [90, -90]] == [32, -32]
assert [attenuate(a, 75) for a in [85, -80]] == [64, -60]
assert [attenuate(a, 100) for a in [0, 0]] == [0, 0]
assert [attenuate(a, 0) for a in [84, -20]] == [0, 0]
assert attenuate(87, 65) == attenuate(87, 66) == 57
assert attenuate(-1, 50) == 0
assert [attenuate(a, 25) for a in [-81, 82]] == [-20, 20]
assert attenuate(max([-81, 82], key=abs), 25) == 20
assert max([-20, 20], key=abs) == -20
assert abs(50-68) < abs(50-30)
assert abs(50**2-68**2) > abs(50**2-30**2)
```

All assertions were run and passed with Python's exact Fraction arithmetic in this workspace. These checks reproduce what is mathematically implied by the stated contract and examples. Runtime scoring and user-facing widget behavior were outside this investigation.

## Polis authoring and later review

Polis contains 41 edited decision prompts, all paired, in five groups. Each paired prompt asks for a default, allocation rule, priority or first-line intervention under stated conditions. It permits positive advocacy for both options when the holder sees a role for each. This design leaves triangles and switchboxes untested by Polis. The source set does not justify claiming exhaustive coverage of public administration across jurisdictions. In particular, many integrity and administrative trade-offs apply the general governance framework analytically. Those premises merit targeted comparative evidence during review.

For constructed profiles I selected a pair of ordinal magnitudes for every prompt, mapped them to 0, 42, 65 or 87, and assigned a negative sign to a lower nonzero advocacy code. Equal codes represent joint support, or a zero stake when both are zero. A negative score is opposition to making an option the default in the named setting. It need not imply opposition in every case. Openness is an independently chosen fictional input, shared across a profile's topics for this first version. That restrictive choice makes the arithmetic fully reproducible but cannot capture within-person willingness varying by issue. The profiles' narrative receptivity identifies concrete exceptions.

The authorized creation guide contains a political schema example and a real-party archetype example. I saw those in the guide while learning the authorized format. I did not access existing project taxonomies, reports, scores, or profile files. The examples supplied neither party labels nor category framing to this reconstruction. The authorized registry supplied the scope.

For the later merge, first check whether similar topic names refer to the same decision, conditions and affected people. Review empirical claims, axis compatibility, and profile reasoning independently. If a topic's question or poles are materially changed, rate every profile against the revised item and record the change. A high convergence count would not by itself establish coverage or validity, because broad governance sources and common institutional vocabulary can lead independent investigators toward similar framings.
