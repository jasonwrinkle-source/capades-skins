# FlexCapades whole-cloth research contribution

Open [the contents index](INDEX.md) to find each skin, its research, and its proposal. The [provenance statement](PROVENANCE.md) identifies the run and its authorized-source exposure. The [methodological audit](INDEPENDENT-AUDIT.md) discusses how taxonomy, rating math and Scribe behavior can affect interpretation. The [Flex evaluation](FLEX-MANUAL-EVALUATION.md) covers manual tasks and advisory decisions. The [validation report](VALIDATION.md) gives coverage, checks and exceptions.

The archive root contains the versioned path under `independent-research/`. Preserve that path when extracting into a clean worktree. The candidate skin files are under `skins/`, research and proposals are in their named directories, and emblem references resolve from the contribution root. Preserve that root during review. App integration may need a loader or copy mapping and a regression test of evidence retrieval.

To reproduce the structural and arithmetic checks from the contribution root, run:

```sh
python3 validation/validate_research.py .
sha256sum -c MANIFEST.sha256
```

The normalized author inputs and generator are in `validation/`. The recorded validation results apply to this snapshot. Review the research guidance exceptions before using the records in production.

The [Polis case](POLIS-METHODS-CASE.md) and [formal-domain case](FORMAL-METHODS-CASE.md) contain additional rating and taxonomy counterexamples.
