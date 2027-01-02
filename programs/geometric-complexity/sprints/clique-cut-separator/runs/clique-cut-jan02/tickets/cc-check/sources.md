# Evidence for the direct-price check

## Reviewed bytes

The immutable review pin covers the first file only. I read the sources with `git show` at `d96e29b52e1a715b8189caa67121f0ccb9baf156`. Paths in the table are relative to [that run](https://github.com/amcnamara/research-complexity/tree/d96e29b52e1a715b8189caa67121f0ccb9baf156/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01). Each digest is SHA-256 of the file bytes.

| File | Use | Digest |
|---|---|---|
| `tickets/tp-price-flags/centers.md` | Direct bound in (1), through the bit estimate | `9d2c1c924e26e12a08036ad23510a7a1539643296f00adad7ae79decdb333ec6` |
| `tickets/tp-escape-plane/hit.md` | Exact cap lemma and interval identity | `fe48e7c14e379298d4665a6386e2db7add033306f203d0351d2fae2950d23f86` |
| `tickets/tp-check-grid/review.md` | Grid parameters and the checked implication from a separator to exact joint losses | `04ab19775541da88143df10d86bf37f9ea25b11132ead15eca8e4090d565b617` |
| `tickets/tp-check-joint/review.md` | Earlier cube-root bound for comparison only | `ed47832f6c8fa9937142f0200b6b6592073e93752d46decbf11abeacab3b415f` |
| `results/tp-price-flags.json` | Context on the larger claim excluded here | `0fb84a6d2131b1c730add0f4e4875aae728b5aae7787862ebf79ba814c29ba3e` |

At checkout revision `60b6b17981fd40c7e2126f7d24a3fea628649d0e` the [sprint](https://github.com/amcnamara/research-complexity/tree/60b6b17981fd40c7e2126f7d24a3fea628649d0e/programs/geometric-complexity/sprints/clique-cut-separator) supplied the model and boundary example. `MODEL.md` has digest `8a44bb0aca026336d09dd6d348f00e4dceab0cfcbfefc7059cd048aaa67ac79b`. I also replayed `controls.py`, digest `71e81bcc8b4de483c528f7b664a16407b8a3d83b49c49332a93586c166c31530`. Those sprint controls are background. The [two five-label blocks and five unused labels](controls.md) give a separate simultaneous test.

## Mathematical inputs and attribution

* **Established bit theorem.** Grötschel, Lovász and Schrijver as stated in [de Klerk and Vallentin, Theorem 1.1, pp. 1–2](https://arxiv.org/pdf/1507.03549v2#page=2), v2 of 16 July 2015, [journal record](https://doi.org/10.1137/15M103114X). For a rational affine slice of the positive semidefinite cone, given a rational feasible center and rational inner and outer radii in its equality space, one obtains a rational feasible point within prescribed additive objective error in time polynomial in the input lengths, dimensions, constraint count, log radius ratio and log inverse error. I checked these hypotheses in the application. The external theorem is used as established.
* **Comparison.** [Kiefer and Wolfowitz, 1960, pp. 363–364, conditions (1)–(3)](https://doi.org/10.4153/CJM-1960-030-4) relate optimal information determinant and worst prediction variance on a compact range with independent regressors. The present proof needs a penalized reading, explicit rounding and coverage of the surviving word evaluations while retaining earlier inequalities. I checked the determinant update directly.
* **Comparison.** [Kurpisz, Potechin and Wirth, v1, 8 July 2021, Theorem 1](https://arxiv.org/pdf/2107.04100v1#page=3) give a sum-of-squares bound for consecutive roots on the whole Boolean cube. The restricted count here comes from a localizing inequality on polynomials, even if the mask contains many more variables than the cap. The tolerance and repeated use of earlier constraints require additional arguments.

I searched the programs index for the joint grid, fourth-root bound, projected cubes and capped moment lemma. I also used semantic search on historical records for nonnegative rank and disjointness and on public sources for symmetric quadratic functions. The historical shard reported staleness. I checked the offline academic graph for symmetric quadratics and determinant design. Reference and citation probes covered `1507.03549`, `10.1137/15M103114X`, `2107.04100`, [the ICALP edition](https://doi.org/10.4230/LIPIcs.ICALP.2021.90), [the later journal edition](https://doi.org/10.1287/moor.2024.0422) and the Kiefer–Wolfowitz DOI. The cache reports S2AG CS of 10 November 2026, Crossref links of July 2026, and arXiv metadata through 29 December 2026. The design and later journal DOIs had no resolved S2AG record. I checked primary statements online and did not reconcile all editions or later overlap. Priority remains open.

## Reproduction and limits

Run from the repository root with the checkout's Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check
python3 -B "$d/stress.py"
node graph/github_math.cjs "$d"/*.md
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  for f in Reconstruction Repair Mass; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done)
```

All seven `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. The formal checks cover alternating reconstruction, correction and removal with explicit hypotheses, and the mask contraction through the last reading. The finite arithmetic checks are described [separately](controls.md). The cap polynomial, parameter bounds, matrix analysis, bit theorem application, grid transfer and polyhedral argument remain hand proofs. There is no end-to-end Lean verdict.
