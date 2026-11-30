# Simulcapades research

## 1 Domain framing

Map the choices that make a simulation useful as a virtual laboratory, from discrete representation to numerical and physical checks.

**Perspective.** Treat ratings as conditional priorities for obtaining credible physical knowledge from computation. Keep solution of a mathematical model distinct from adequacy of that model for a real system.

**Meter.** confidence records the profile’s signed inclination toward the stated choices. A pole rating is a synthetic exemplar judgment or a self-report in use. It carries no population frequency or measured trait interpretation.

## 2 Topic rationale

### Representations

### Grid topology

Geometry representation determines cost and how boundaries enter. Index neighboring cells on a fixed coordinate lattice. Allow spatially varying cell shapes and neighbor relations.

### Spatial conservation

A visually plausible front can move at the wrong speed. Represent cell changes by shared interface fluxes. Use a derivative approximation at selected nodes.

### Spatial resolution

Refinement strategy assigns resolution to a definition of importance. Use one broadly comparable spatial scale. Refine regions flagged by a stated criterion.

### State representation

Interfaces and field averages can be natural in different coordinates. Evolve fields at fixed spatial locations. Evolve positions and states carried by moving markers.

### Scale closure

Subgrid assumptions can dominate the physical conclusion. Approximate unresolved contributions with a stated relation. Represent the relevant smaller scales explicitly.

### Boundary placement

Artificial boundaries contaminate observables through truncation and reflections. Place artificial boundaries farther from the region of interest. Represent the missing exterior by a tested boundary condition.

### Time integration

The stability bottleneck may differ from the temporal accuracy requirement. Advance from previously determined states with a stability-aware step. Advance by solving equations involving the new state.

### Error emphasis

A small field norm error need not imply a small error in the reported quantity. Check a norm across the simulated domain. Track convergence of the reported functional directly.

### Random methods

### Sampling strategy

Dimension and smoothness govern the two costs. Estimate the expectation using random draws. Evaluate selected nodes with fixed weights.

### Chain proposal

Proposal geometry determines how a chain traverses a target distribution. Update small pieces of the state at each transition. Generate proposals spanning strongly coupled coordinates.

### Initialization

Independent starts help detect failure to explore regions of the target. Use one long trace with explicit checks for stationarity. Start multiple chains in materially different plausible states.

### Correlated error

Error bars fail when serial dependence is mismeasured. Estimate error across blocks long enough to reduce dependence. Use differences among repeated independent runs with stated durations.

### Rare contributions

Ordinary sampling can spend nearly all effort off the consequential region. Draw from the target and estimate contributions directly. Use a proposal emphasizing consequential states and account for the proposal in the estimator.

### Random streams

Correlation can either improve a contrast or obscure independent reproduction. Use deliberately coupled random inputs when estimating a difference. Use recorded independent random streams for distinct runs.

### Stopping criterion

Stopping can depend on the fluctuations being estimated. Choose steps and replicates before observing the result. Continue until a prespecified uncertainty diagnostic meets a criterion.

### Estimator objective

Fast iteration counts can conceal high autocorrelation. Optimize updates per unit time as a preliminary screen. Rank by uncertainty for the actual observable and resources.

### Verification and validation

### Implementation reference

The comparison can control exactness or test realistic regimes. Compare results with a solved or constructed mathematical case. Compare with a substantially different verified numerical implementation.

### Physical benchmark

A full system offers realism and entangles error sources. Compare a chosen mechanism with targeted physical measurements. Compare the complete model with a realistic measured system.

### Calibration split

The same observations can support calibration and inflate apparent validation. Reserve part of existing records for prediction checks. Use a separately collected physical dataset for validation.

### Refinement plan

One error can hide another at a common resolution. Refine space and time separately while monitoring other errors. Refine the space-time pair according to a documented relation.

### Iteration convergence

A falling residual can fail to track the target quantity. Terminate when a scaled residual criterion is satisfied. Track changes in a reported physical output with iterations.

### Error reporting

One interval can hide distinct corrective actions. Lead with a convergence-based numerical error assessment. Report numerical, parameter, and model-discrepancy components explicitly.

### Transfer decision

Interpolation confidence cannot be carried unchanged into new physical regimes. Restrict decision use to validated conditions. Offer a forecast outside the range with transparent limitations.

### Defect diagnosis

A result can fail through equations implemented badly or equations inadequate for the system. Start by testing discrete implementation and convergence. Start by challenging boundary conditions and missing mechanisms.

### Workflow and performance

### Optimization timing

Fast changes can make regressions hard to localize. Build a plain verified version before extensive optimization. Optimize necessary kernels while preserving a test reference.

### Floating precision

Accumulated rounding can change decisions even when runs complete. Use a wider numerical type in sensitive stages. Use wider types only where sensitivity demands.

### Work decomposition

Different decompositions incur different communication and uncertainty benefits. Divide a large simulation across cooperating processes. Assign distinct cases or replicates to workers.

### Reuse strategy

The decision trades verified infrastructure against assumptions and dependencies. Build on an established solver and tested components. Write a small solver around the exact model needed.

### Restart policy

Checkpoint payload determines recoverability and storage cost. Capture sufficient state to resume a run under stated dependencies. Keep the minimal data needed for analysis and diagnostic reconstruction.

### Runtime reproducibility

Hardware and reduction order affect the equality criterion. Require exact equality within a locked execution setting. Use prespecified tolerances and physical invariants across environments.

### Artifact packaging

Preservation and audit can fail through different dependency changes. Archive a tested runtime plus the inputs to rerun it. Archive source and inputs with documented dependencies and commands.

### Test allocation

Different tests localize different failures. Test algorithms and utilities independently. Check observables from complete project runs.

### Scientific use

### Parameter sweep

Coverage and interpretation pull in different directions. Evaluate intentionally spaced values of a few important inputs. Sample diverse points across the multivariate input range.

### Surrogate use

A fast emulator creates a new error source and deployment region. Keep the main result grounded in the verified expensive solver. Fit a substitute within a stated input and output region.

### Calibration strategy

A single feature can miss compensating errors and multiple features may require weighting choices. Calibrate to the observable most germane to the planned use. Estimate parameters from multiple agreed observables and modeled errors.

### Scenario policy

Scenario inclusion affects what an envelope means. Run edge cases selected to reveal breakpoints. Constrain central forecasts to empirically credible inputs.

### Figure strategy

Spatial diagnostics and uncertainty envelopes answer different questions. Present concrete fields with labeled scale and conditions. Present distributions or intervals across qualified realizations.

### Claim threshold

A computation can verify its equation and leave the physical mechanism uncertain. Make a strong claim conditioned on verified equations and parameter ranges. Present a simulation pattern as a proposal for observational or experimental checks.

### Effective result

Whether the two methods substitute depends on what has been validated. Use verified computation for scenarios demonstrably covered by validation. Use computation to find cases that separate rival explanations.

### Reporting failure

A report can communicate a failure rate and still hide where the solver fails. Release representative failed cases with observed error signatures. Report the distribution of outcomes across a documented case space.

## 3 Reasons and statistics backing each position

<a id="simul0001"></a>

### Grid topology

**Structured grid** [S1, S2]

- Regular stencils are easy to audit.
- Memory access is predictable.

Statistic. No reliable statistic found.  
What could move a holder. Boundary error dominating the target would favor irregular connectivity.

**Unstructured grid** [S1]

- Cells can follow intricate boundaries.
- Resolution can track physically significant geometry.

Statistic. No reliable statistic found.  
What could move a holder. An equally accurate structured map at lower cost would justify regular connectivity.

<a id="simul0002"></a>

### Spatial conservation

**Flux balance** [S2]

- Fluxes cancel at internal interfaces.
- Shock propagation respects the underlying balance law.

Statistic. No reliable statistic found.  
What could move a holder. A demonstrably smooth field with no consequential integral error would make a pointwise method worth evaluating.

**Pointwise accuracy** [S2]

- Smooth-field derivatives admit efficient high-order formulas.
- Local values can map naturally to sensors.

Statistic. No reliable statistic found.  
What could move a holder. An observed nonphysical shock speed would make flux balance decisive.

<a id="simul0003"></a>

### Spatial resolution

**Uniform resolution** [S1]

- Uniform cells simplify convergence comparisons.
- Features are protected from an erroneous refinement indicator.

Statistic. No reliable statistic found.  
What could move a holder. A stable localized error estimate with strong cost benefit would favor adaptation.

**Adaptive resolution** [S1, S2]

- Thin transients can be resolved without refining quiet regions.
- Limited memory can be spent where errors are consequential.

Statistic. No reliable statistic found.  
What could move a holder. A refinement indicator missing rare but important features would justify broader resolution.

<a id="simul0004"></a>

### State representation

**Eulerian field** [S2]

- Observations in a fixed frame can be compared directly.
- Intersections and mixing need no rearrangement of material coordinates.

Statistic. No reliable statistic found.  
What could move a holder. Diffusion of a resolved material boundary would increase the value of moving markers.

**Lagrangian markers** [S2]

- Advection of material identity is direct.
- Moving interfaces can persist without crossing a stationary grid each step.

Statistic. No reliable statistic found.  
What could move a holder. Crowding or voids causing unreliable resolution would favor fixed locations.

<a id="simul0005"></a>

### Scale closure

**Modeled closure** [S1]

- A closure can make extensive conditions computationally accessible.
- Parameters offer a compact way to test uncertainty.

Statistic. No reliable statistic found.  
What could move a holder. Systematic mismatches on observables sensitive to the closure would justify more resolution.

**Resolve scales** [S1]

- The computation depends less on the selected closure family.
- Fine dynamics yield independent tests of approximations.

Statistic. No reliable statistic found.  
What could move a holder. If resolving scales forces omission of decisive system-scale effects, a validated closure is preferable.

<a id="simul0006"></a>

### Boundary placement

**Expanded domain** [S1]

- Signals take longer to return to the observation region.
- Simple boundary conditions are easier to implement and verify.

Statistic. No reliable statistic found.  
What could move a holder. An infeasible cell count with a tested boundary model would favor the smaller domain.

**Refined boundary** [S1]

- The computational region stays small.
- Tested outgoing conditions can suppress reflections efficiently.

Statistic. No reliable statistic found.  
What could move a holder. A reflected signal overlapping the target would favor enlargement.

<a id="simul0007"></a>

### Time integration

**Explicit advance** [S2]

- The implementation avoids a nonlinear solve at each advance.
- Local operations are easier to parallelize.

Statistic. No reliable statistic found.  
What could move a holder. A prohibitive stable step on a slow observable would favor an implicit method.

**Implicit advance** [S1]

- Some implicit methods relax stability restrictions for stiff terms.
- Converged solves can follow slow changes without resolving every fast decay.

Statistic. No reliable statistic found.  
What could move a holder. Temporal error or poorly converged solves eliminating the stability advantage would favor explicit steps.

<a id="simul0008"></a>

### Error emphasis

**Field norm** [S1]

- Unexpected artifacts away from one output can be found.
- Several later analyses can reuse the result.

Statistic. No reliable statistic found.  
What could move a holder. A localized functional insensitive to most domain error would favor targeted checks.

**Output error** [S1]

- The stopping rule serves the physical inference.
- Resources can be allocated to errors with measurable impact on the output.

Statistic. No reliable statistic found.  
What could move a holder. The program acquiring new outputs with substantially different sensitivities would warrant broader checks.

<a id="simul0009"></a>

### Sampling strategy

**Random samples** [S4]

- Uncertainty can be assessed by replicate variability.
- High dimension does not force a tensor product grid.

Statistic. No reliable statistic found.  
What could move a holder. A low-dimensional smooth integrand with fast deterministic convergence would favor quadrature.

**Deterministic quadrature** [S4]

- Smooth low-dimensional integrands can converge quickly.
- Repeatability is independent of a draw sequence.

Statistic. No reliable statistic found.  
What could move a holder. An effectively high-dimensional integrand making quadrature costly would favor random samples.

<a id="simul0010"></a>

### Chain proposal

**Local proposal** [S4]

- A local update may be cheap to evaluate.
- Local distributions can sometimes be computed directly.

Statistic. No reliable statistic found.  
What could move a holder. Autocorrelation persisting over many updates would favor joint moves.

**Joint proposal** [S4]

- Moves can follow narrow correlated regions.
- A chain can traverse scales inaccessible to small updates.

Statistic. No reliable statistic found.  
What could move a holder. Unstable acceptance or much worse effective samples per computation would favor local moves.

<a id="simul0011"></a>

### Initialization

**Single chain** [S4]

- Initialization overhead is paid once.
- A long series supports within-chain correlation analysis.

Statistic. No reliable statistic found.  
What could move a holder. Widely separated likely states not visited by the trajectory would warrant multiple starts.

**Dispersed starts** [S4]

- Between-chain differences can expose nonmixing.
- Independent workloads can run concurrently.

Statistic. No reliable statistic found.  
What could move a holder. Comparable dispersed chains losing useful length to repeated warm-up would justify a longer production chain.

<a id="simul0012"></a>

### Correlated error

**Batch variance** [S4]

- Blocks expose slow correlations ignored by the variance of raw draws.
- Sensitivity to block size can be shown directly.

Statistic. No reliable statistic found.  
What could move a holder. Important unresolved correlation beyond all feasible blocks would favor alternate simulation design.

**Replicated estimates** [S4]

- Replication checks the whole calculation including initialization.
- Estimate dispersion in the analyst's actual procedure.

Statistic. No reliable statistic found.  
What could move a holder. Substantial setup cost and a long trustworthy stationary record would justify batch variance.

<a id="simul0013"></a>

### Rare contributions

**Ordinary draws** [S4]

- The estimator has no unstable importance ratios.
- The sampling design remains easy to reproduce.

Statistic. No reliable statistic found.  
What could move a holder. A dominant tail almost never visited would favor corrected targeted sampling.

**Corrected targeting** [S4]

- More samples reach influential regions.
- Known weights can preserve the desired expectation.

Statistic. No reliable statistic found.  
What could move a holder. Extreme weights driving effective information downward would favor the native baseline.

<a id="simul0014"></a>

### Random streams

**Shared randomness** [S3, S4]

- Shared variation can cancel from a local contrast.
- Pairing supports focused debugging.

Statistic. No reliable statistic found.  
What could move a holder. Adverse covariance or an uncontrolled stream alignment would favor independence.

**Independent streams** [S4]

- Agreement does not depend on a lucky common stream.
- Parallel estimates support replicate-based error assessment.

Statistic. No reliable statistic found.  
What could move a holder. A repeatable large variance reduction on the exact contrast would justify shared draws during comparison.

<a id="simul0015"></a>

### Stopping criterion

**Fixed budget** [S4]

- Run costs are predictable.
- Selective stopping on an attractive estimate is prevented.

Statistic. No reliable statistic found.  
What could move a holder. Model changes yielding very unequal precision at the same fixed cost would favor an adaptive rule.

**Precision target** [S4]

- Cost tracks the observable's uncertainty.
- Routes with long correlation receive more computation.

Statistic. No reliable statistic found.  
What could move a holder. Poor error calibration under optional stopping would favor fixed runs or a redesigned rule.

<a id="simul0016"></a>

### Estimator objective

**Raw throughput** [S4]

- Throughput is cheap to benchmark at scale.
- Simple updates allow broad tuning experiments.

Statistic. No reliable statistic found.  
What could move a holder. An optimization producing slower effective precision would make raw throughput secondary.

**Effective information** [S4]

- A slow update can still improve mixing materially.
- The metric connects performance to the reported estimate.

Statistic. No reliable statistic found.  
What could move a holder. An unstable or unreliable effective-size diagnostic would motivate reporting conservative throughput and replication separately.

<a id="simul0017"></a>

### Implementation reference

**Analytic reference** [S1]

- The reference does not inherit software errors.
- A known answer supports explicit order checks.

Statistic. No reliable statistic found.  
What could move a holder. A narrow benchmark excluding the costly feature would justify independent-code testing.

**Independent solver** [S1]

- Realistic grids and physics can be tested.
- Different numerical methods reduce shared defects.

Statistic. No reliable statistic found.  
What could move a holder. Evidence of common approximation bias would make an analytic check decisive.

<a id="simul0018"></a>

### Physical benchmark

**Isolated benchmark** [S1, S5]

- Boundary and input uncertainties are easier to characterize.
- A mismatch can be traced to a smaller set of causes.

Statistic. No reliable statistic found.  
What could move a holder. A clear interaction absent from all component tests would favor a system comparison.

**System benchmark** [S5]

- Compensating errors and interaction failures may surface.
- The test matches intended use more closely.

Statistic. No reliable statistic found.  
What could move a holder. An ambiguous mismatch dominated by unknown conditions would favor component isolation.

<a id="simul0019"></a>

### Calibration split

**Held-out subset** [S5]

- Data requirements remain feasible when acquisition is rare.
- Input conditions may be directly comparable.

Statistic. No reliable statistic found.  
What could move a holder. Strong shared systematic error across subsets would favor new data.

**Independent experiment** [S5]

- Independence challenges the combined calibration pipeline.
- Test conditions can probe extrapolation deliberately.

Statistic. No reliable statistic found.  
What could move a holder. An irreplaceable observation could justify a clearly limited holdout.

<a id="simul0020"></a>

### Refinement plan

**Independent sweeps** [S1]

- Cancellation is easier to find.
- Each observed order has a clearer interpretation.

Statistic. No reliable statistic found.  
What could move a holder. A stability constraint making independent refinement impractical would favor paired runs.

**Coupled sweep** [S1, S2]

- The tested configurations are usable in production.
- Resources target the error in the actual deployment regime.

Statistic. No reliable statistic found.  
What could move a holder. Unexpected nonmonotonic behavior would motivate isolated sweeps.

<a id="simul0021"></a>

### Iteration convergence

**Residual tolerance** [S1]

- The threshold can be automated across cases.
- A large defect shows a clear failure to solve the discrete equations.

Statistic. No reliable statistic found.  
What could move a holder. A small residual with a still drifting observable would require a target check.

**Output stabilization** [S1]

- The test measures relevance to the reported result.
- Slow components of the output can remain visible.

Statistic. No reliable statistic found.  
What could move a holder. Stable output while constraints remain violated would make residual or balance checks necessary.

<a id="simul0022"></a>

### Error reporting

**Discretization band** [S1]

- Readers can see the calculation's resolution limits.
- A concise band facilitates solver comparison.

Statistic. No reliable statistic found.  
What could move a holder. Comparable or greater uncertainty from model parameters would favor decomposition.

**Decomposed budget** [S1, S5]

- Each component suggests a different improvement.
- Independence assumptions and cancellation can be examined.

Statistic. No reliable statistic found.  
What could move a holder. A screening study where other terms are known immaterial would permit a discretization-first report.

<a id="simul0023"></a>

### Transfer decision

**Limit deployment** [S5]

- The stated evidence directly covers operating conditions.
- Regime changes cannot silently defeat a closure.

Statistic. No reliable statistic found.  
What could move a holder. A compelling mechanistic bound on extrapolation error would support conditional extension.

**Conditional extension** [S5]

- A sensitivity range can guide new experiments.
- The extrapolation may be useful when a decision cannot wait.

Statistic. No reliable statistic found.  
What could move a holder. A physically relevant threshold or phase change would make extrapolation too weak.

<a id="simul0024"></a>

### Defect diagnosis

**Code first** [S1]

- A software defect can invalidate all subsequent inference.
- Exact or benchmark solutions can isolate numerical origins.

Statistic. No reliable statistic found.  
What could move a holder. A verified implementation with residual physical mismatch would move effort to model assumptions.

**Model first** [S5]

- A well implemented model can still solve the wrong physical problem.
- A structured discrepancy can indicate omitted physics.

Statistic. No reliable statistic found.  
What could move a holder. Convergence inconsistent with method order would reprioritize numerical diagnosis.

<a id="simul0025"></a>

### Optimization timing

**Baseline first** [S3]

- Regression comparisons remain interpretable.
- Profiling locates real bottlenecks.

Statistic. No reliable statistic found.  
What could move a holder. A problem too large to exercise the baseline would favor an early limited optimization.

**Early optimization** [S3]

- A feasible full-scale prototype can expose memory constraints.
- Algorithm choices can depend on real hardware throughput.

Statistic. No reliable statistic found.  
What could move a holder. Unexplained output divergence would justify retreating to a verified simpler baseline.

<a id="simul0026"></a>

### Floating precision

**Higher precision** [S1, S3]

- Cancellation is less likely to erase important information.
- A higher precision reference aids diagnosis.

Statistic. No reliable statistic found.  
What could move a holder. Matched target estimates across precision with clear resource savings would support mixed precision.

**Mixed precision** [S3]

- Memory bandwidth and storage can improve.
- Larger sample sizes can fit the same compute budget.

Statistic. No reliable statistic found.  
What could move a holder. Failures of conservation or reproducibility under representative tests would favor wider precision.

<a id="simul0027"></a>

### Work decomposition

**Within-run decomposition** [S3]

- One case can exceed local memory limits.
- Large cases can finish within a fixed deadline.

Statistic. No reliable statistic found.  
What could move a holder. Communication overhead dominating useful work would favor independent runs.

**Between-run parallelism** [S3, S4]

- Workers communicate infrequently.
- Independent output supports uncertainty assessment.

Statistic. No reliable statistic found.  
What could move a holder. One indispensable case exceeding a single worker would favor within-run splitting.

<a id="simul0028"></a>

### Reuse strategy

**Common framework** [S3]

- Existing tests lower the chance of standard implementation faults.
- Users gain common analysis interfaces.

Statistic. No reliable statistic found.  
What could move a holder. Hidden defaults influencing the target would justify a focused implementation.

**Focused implementation** [S3]

- Assumptions and data flow can be inspected end to end.
- Specialized use may avoid unnecessary overhead.

Statistic. No reliable statistic found.  
What could move a holder. Repeated defects in routine components would increase the value of reuse.

<a id="simul0029"></a>

### Restart policy

**Full checkpoints** [S3]

- Work can survive interruptions.
- Restart diagnostics can help reproduce failures.

Statistic. No reliable statistic found.  
What could move a holder. Checkpoint cost changing attainable resolution would motivate reduced frequency or payload.

**Lean checkpoints** [S3]

- I/O overhead stays low.
- Storage can support additional runs.

Statistic. No reliable statistic found.  
What could move a holder. Frequent interruptions wasting large amounts of computation would favor full state checkpoints.

<a id="simul0030"></a>

### Runtime reproducibility

**Bit-identical output** [S3]

- Subtle code changes can be pinpointed.
- An exact baseline makes debugging straightforward.

Statistic. No reliable statistic found.  
What could move a holder. Architecture-dependent low-order variation with sound numerical accuracy would justify tolerance-based comparison.

**Qualified agreement** [S1, S3]

- A verified result can survive reasonable architecture changes.
- Checks measure meaningful differences in the output.

Statistic. No reliable statistic found.  
What could move a holder. Divergence exceeding decision tolerances would require stricter diagnostics.

<a id="simul0031"></a>

### Artifact packaging

**Runnable snapshot** [S3]

- Dependencies stay consistent for immediate reproduction.
- Maintenance work by a reader is reduced.

Statistic. No reliable statistic found.  
What could move a holder. Unsupported runtime images blocking execution would increase the value of portable source.

**Portable source** [S3]

- Readers can inspect and port an artifact.
- The work can survive loss of one binary ecosystem.

Statistic. No reliable statistic found.  
What could move a holder. Repeated build failures outside the team's environment would favor a runnable snapshot as well.

<a id="simul0032"></a>

### Test allocation

**Unit tests** [S3]

- A failing test localizes the suspect component.
- Frequent inexpensive tests encourage incremental changes.

Statistic. No reliable statistic found.  
What could move a holder. System failures despite passing units would justify more integrated cases.

**End-to-end cases** [S1, S3]

- Cross-component errors appear in the full pipeline.
- Inputs and outputs mirror scientific use.

Statistic. No reliable statistic found.  
What could move a holder. High run cost and poor localization of failures would justify more unit-level checks.

<a id="simul0033"></a>

### Parameter sweep

**Focused grid** [S1]

- Patterns and local transitions are easy to visualize.
- A fixed design supports targeted convergence comparisons.

Statistic. No reliable statistic found.  
What could move a holder. High-order interactions across overlooked factors would favor broader sampling.

**Broad design** [S4, S5]

- Important interactions can become visible.
- Exploration can prioritize later detailed runs.

Statistic. No reliable statistic found.  
What could move a holder. Sparse points around a critical transition would warrant a focused grid.

<a id="simul0034"></a>

### Surrogate use

**Mechanistic solver** [S1, S5]

- Output retains modeled constraints.
- Extrapolation failures from emulator fit are avoided.

Statistic. No reliable statistic found.  
What could move a holder. Well characterized surrogate error much smaller than physical uncertainty would justify emulation.

**Validated surrogate** [S5]

- Ensembles become cheaper.
- Repeated parameter exploration can expose sensitivity patterns.

Statistic. No reliable statistic found.  
What could move a holder. Violation of an essential conservation property would favor direct solves.

<a id="simul0035"></a>

### Calibration strategy

**Selected feature** [S5]

- The estimate is interpretable in target units.
- Irrelevant discrepancies need not dominate the fit.

Statistic. No reliable statistic found.  
What could move a holder. Nonidentifiability or failure on related observables would warrant joint calibration.

**Joint observable fit** [S5]

- Complementary outputs can break parameter trade-offs.
- Disagreement across quantities exposes model inadequacy.

Statistic. No reliable statistic found.  
What could move a holder. A fit dominated by noisy or irrelevant outputs would favor calibrated feature selection.

<a id="simul0036"></a>

### Scenario policy

**Stress cases** [S1, S5]

- Unexpected transitions can be documented.
- Sensitivity to assumptions becomes visible.

Statistic. No reliable statistic found.  
What could move a holder. Readers treating stress-case spread as probability would warrant clearer separation.

**Supported cases** [S5]

- The output envelope has a transparent relevance to use.
- Resources can resolve realistic regions more finely.

Statistic. No reliable statistic found.  
What could move a holder. A near-boundary operating decision sensitive to adverse conditions would justify stress tests.

<a id="simul0037"></a>

### Figure strategy

**Field views** [S1]

- Anomalies lost by averaging remain visible.
- Readers can assess localization and geometry.

Statistic. No reliable statistic found.  
What could move a holder. Strong variability across representative runs would favor accompanying ensemble summaries.

**Ensemble views** [S4, S5]

- A single attractive trajectory cannot dominate interpretation.
- Sensitivity across inputs becomes visible.

Statistic. No reliable statistic found.  
What could move a holder. Severe spatial discontinuities hidden in averages would put representative fields first.

<a id="simul0038"></a>

### Claim threshold

**Within-model claim** [S1]

- The calculation can answer a precise mathematical question.
- Explicit scope preserves the finding under later model revision.

Statistic. No reliable statistic found.  
What could move a holder. Lack of convergence over the claimed regime would force a candidate statement.

**Candidate phenomenon** [S5]

- Physical generalization remains proportionate to validation.
- The result can guide discriminating measurements.

Statistic. No reliable statistic found.  
What could move a holder. Independent physical support and converged benchmarks would justify a stronger scoped claim.

<a id="simul0039"></a>

### Effective result

**Conditional substitution** [S1, S5]

- Resources can cover more operating conditions.
- The analysis can reproduce inaccessible modeled quantities.

Statistic. No reliable statistic found.  
What could move a holder. An unvalidated change in physical mechanism would favor an experiment.

**Experimental targeting** [S5]

- A targeted experiment reduces dominant uncertainty.
- Unexpected discrepancies can improve the model.

Statistic. No reliable statistic found.  
What could move a holder. Repeated independent validation over the intended range would justify conditional substitution.

<a id="simul0040"></a>

### Reporting failure

**Case diagnostics** [S1, S3]

- Readers can reproduce the failure mechanism.
- Specific fixes can be tested against it.

Statistic. No reliable statistic found.  
What could move a holder. A large heterogeneous run set would justify a summary alongside cases.

**Aggregate feasibility** [S1]

- The operating envelope is easy to compare.
- Concentration of failures can guide targeted analysis.

Statistic. No reliable statistic found.  
What could move a holder. An aggregate concealing a serious failure mode would require explicit case diagnostics.

## 4 Archetype research

### Conservation auditor

Ideal type checking fluxes, boundaries and orders before accepting an output. Leading commitments and their backing are [Grid topology / Structured grid](#simul0001); [Spatial conservation / Flux balance](#simul0002); [State representation / Eulerian field](#simul0004). Receptive: Open to adaptivity if the critical flux and refinement indicators agree. Closed: Closed to a plausible shape when its conservative transport is demonstrably wrong. Emblem: `images/emblems/simul-conservation-auditor.svg`.

### Sampler diagnostician

Ideal type choosing estimators from independent information rather than raw draw counts. Leading commitments and their backing are [Sampling strategy / Random samples](#simul0009); [Physical benchmark / Isolated benchmark](#simul0018); [Test allocation / Unit tests](#simul0032). Receptive: Open to deterministic quadrature when a low-dimensional benchmark warrants it. Closed: Closed to treating serially correlated draws as independent. Emblem: `images/emblems/simul-sampler-diagnostician.svg`.

### Validation architect

Ideal type assembling physical comparisons across a hierarchy of experiments. Leading commitments and their backing are [Implementation reference / Analytic reference](#simul0017); [Refinement plan / Independent sweeps](#simul0020); [Transfer decision / Limit deployment](#simul0023). Receptive: Open to monitored extrapolation as a proposal for new tests. Closed: Closed to qualifying a new regime with code-to-code agreement alone. Emblem: `images/emblems/simul-validation-architect.svg`.

### Throughput builder

Ideal type making a checked pipeline cover realistic scales. Leading commitments and their backing are [Grid topology / Structured grid](#simul0001); [Spatial conservation / Flux balance](#simul0002); [Scale closure / Modeled closure](#simul0005). Receptive: Open to higher precision where a targeted sensitivity test shows a material difference. Closed: Closed to choosing a faster implementation while unable to recover the reference result within a tolerance. Emblem: `images/emblems/simul-throughput-builder.svg`.

### Reproducibility maintainer

Ideal type preserving auditable working numerical artifacts. Leading commitments and their backing are [Error emphasis / Field norm](#simul0008); [Implementation reference / Analytic reference](#simul0017); [Physical benchmark / Isolated benchmark](#simul0018). Receptive: Open to tolerance-based comparison after documented error bounds. Closed: Closed to publishing a figure with no retained settings or inputs. Emblem: `images/emblems/simul-reproducibility-maintainer.svg`.

### Mechanism explorer

Ideal type using numerical experiments to expose unexpected causes and suggest physical measurements. Leading commitments and their backing are [Spatial conservation / Flux balance](#simul0002); [Error emphasis / Field norm](#simul0008); [Rare contributions / Ordinary draws](#simul0013). Receptive: Open to surrogate sweeps when a direct solver checks the consequential boundaries. Closed: Closed to equating a novel simulated pattern with an established real effect. Emblem: `images/emblems/simul-mechanism-explorer.svg`.

### Fictional sample profiles

### Mika on the coarse mesh

Fictional student comparing transport across a sharp interface on a laptop. Leading commitments and their backing are [Grid topology / Structured grid](#simul0001); [Spatial conservation / Flux balance](#simul0002); [State representation / Eulerian field](#simul0004). Receptive: Open to unstructured meshes if the boundary error controls the result. Closed: Closed to selecting a solver solely from the most attractive image. Emblem: `images/emblems/simul-mika-on-the-coarse-mesh.svg`.

### Ada at the shared cluster

Fictional analyst commissioning an ensemble after prior single-run agreement. Leading commitments and their backing are [Scale closure / Modeled closure](#simul0005); [Sampling strategy / Random samples](#simul0009); [Reuse strategy / Common framework](#simul0028). Receptive: Open to a locked snapshot if a collaborator cannot yet rebuild the code. Closed: Closed to hiding a persistent physical mismatch inside a broad aggregate. Emblem: `images/emblems/simul-ada-at-the-shared-cluster.svg`.

## 5 Gap analysis

This map emphasizes numerical inference, general workflows and PDE and stochastic examples. Molecular force fields, electronic-structure solvers, specialized lattice gauge methods, and operator learning need dedicated extensions. Most pairings are competing allocations, not mutual exclusions. Lack of a reliable transferable statistic is common because the observed benefit depends on target error, resolution, and hardware.

Poles without a strongly affirming archetype in this synthetic roster: Spatial conservation / Pointwise accuracy (approximate local derivatives); Sampling strategy / Deterministic quadrature (fixed evaluation nodes); Estimator objective / Raw throughput (cheap transitions).

## 6 Sources

- [S1] NASA Glenn NPARC Alliance (2021 web revision), Verification Assessment. Access: Full tutorial page consulted. Grounds grid, temporal, iterative and analytic checks and the risk of errors canceling. [https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html](https://www.grc.nasa.gov/www/wind/valid/tutorial/verassess.html)
- [S2] Ketcheson, LeVeque, and del Razo (2020), Riemann Problems and Jupyter Solutions, Part II. Access: Full selected chapter consulted. Grounds conservative fluxes, shocks and the CFL stability restriction. [https://www.clawpack.org/riemann_book/html/Approximate_solvers.html](https://www.clawpack.org/riemann_book/html/Approximate_solvers.html)
- [S3] Wilson et al. (2014), Best Practices for Scientific Computing, PLOS Biology 12, e1001745. Access: Full article accessed and selected text consulted. Grounds incremental development, test cases, profiling and traceable software changes. [https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1001745](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1001745)
- [S4] Hastings (1970), Monte Carlo sampling methods using Markov chains and their applications, Biometrika 57, 97–109. Access: Full PDF accessed and selected text consulted. Grounds proposal construction, irreducibility and estimation with serial dependence. Adjacent modern choices are editorial extensions. [https://probability.ca/hastings/hastings.pdf](https://probability.ca/hastings/hastings.pdf)
- [S5] NASA Glenn NPARC Alliance (2021 web revision), Validation Assessment. Access: Full tutorial page consulted. Grounds physical comparison, benchmark hierarchy, use-specific uncertainty and experimental error. [https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html](https://www.grc.nasa.gov/www/wind/valid/tutorial/valassess.html)
