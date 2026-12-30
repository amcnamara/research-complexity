# Static crossing rank on integer prices

BITS · [Signed work](../../../../../../OBLIGATIONS.md) · Author candidate

**Decision.** There is a finite, height-independent transfer at the bit costs below. At polynomial radius the entire displayed two-bank test, even enlarged to allow perturbations of every price coordinate within its slack, admits a low-rank matching control. Whether correctness on the **whole** polynomial box forces the quadratic static bound remains open.

Let $`D=n(n+1)/2`$, and fix any polynomial gate budget $`g=g(n)`$. Use one deterministic signed real affine graph with $`G\le g`$ physical binary maxima and absolute error at most one for the support of the correlation polytope $`C_n`$ at all integer prices of infinity norm at most $`R`$. Allow arbitrary biases, coefficients, bypass wires, reuse, depth and redesign. At cut $`k`$ in a topological order, $`r_k`$ is the real rank of the matrix of coefficients of the first $`k`$ formal hinge outputs in the remaining hinge gaps. The output itself is free. Put $`S=\sum_{k=0}^{G-1}r_k`$ and $`w_*=\max_{k\lt G}r_k`$.

| Observation regime | Consequence |
|---|---|
| Full integer box with a sufficient $`\log_2(2R)=O(\log(2n)+\min\{(1+g/D)^2,D^2\})`$ | [Every order](rank.md) satisfies $`G w_*\ge S=\Omega(D^2)`$. In particular $`O(D^2)`$ bits per coordinate suffice for any fixed polynomial budget. |
| Same guarantee at $`g=O(D\log D)`$ | $`O(\log^2 n)`$ bits suffice. This is a quasipolynomial sufficient radius. |
| [Two-bank prices and their specified neighborhoods](matching.md) only | At $`\log(2R)=o(n)`$ a single cardinality-one star matching reproduces the scalar and full winning labels with $`G=O(n^3\log(2nR))`$ and one order of $`w_*\le8`$. Both static charges are $`o(D^2)`$. |

The sufficient radius in the first row is given explicitly in [sublevel (2)](sublevel.md#chart-and-parameters) with [the choices here](rank.md#choosing-the-radius-before-the-graph). There is no coefficient height assumption. At the matching control's larger gate budget this sufficient radius is well beyond the range of its small charge.

## Proof and first missing implication

[Ordered residuals (7), (9)–(13)](../ordered-residuals/cuts.md) at `73ab94fe21d7abd7bf255eb951a7734bb458527d` uses all real prices, drops biases by scaling and extracts independent ties from a common open patch. [The earlier simultaneous execution](../scalar-records/execution.md) at `4912abeb9d7a7895ca7728534c7d49556113ffff` already provides the projected row-selection idea. The finite proof retains the original two banks and the same static window charge. It changes how one gets the rows.

1. [Quantitative avoidance](packing.md) gives a single projection test $`T:X\mapsto AXC^\top`$ away from the raw spans of all relevant windows, controlling all but $`h`$ singular directions.
2. [The sublevel argument](sublevel.md) varies the compensation block $`Y`$ independently. Center the scalar by the mean of the $`d+1`$ distinct listed affine scores. Its sublevel restricts the transverse variable $`TX-Y`$. For one compatible binary branch restrict to the affine hull of many sublevel grid points. Averaging with a simplex there and rounding its coefficients down gives an actual integer witness against a long thin fiber. This uses neither continuity of the error nor a grid point in the interior of a sign cell.
3. A common basis of active equations yields a map of $`X`$ into $`Y`$ close to $`T`$ outside at most $`h`$ singular directions. With $`H=\lfloor m^2/4\rfloor`$, $`d=\lfloor m/64\rfloor^2`$, $`m=\lfloor n/3\rfloor`$, the [loss formula](rank.md#window-argument-with-losses) is $`S\ge H(d-1)-(3H+2G)h`$. At most one label is lost to the output threshold. Up to $`h`$ rows pay for the affine slice. At most $`2h`$ directions per window can be lost to the two estimates. At $`h=0`$ the loss is just $`H`$.

This argument does not transfer the derivative, independent backward responses or realizability on one open cell. The selected equations share a formal branch. They need not remain active on a real neighborhood of the original tied prices.

[Finite reversal](../finite-reversal/records.md) at `11b74064e5f032f3b2fba2c3ecbff8a44a68922c` converts a cap on compatible binary strings into strict sign changes. That step alone cannot give (3) of [the rank argument](rank.md#window-argument-with-losses). At adjacent tied integer prices even the first differing packed bit of the [matching control](matching.md#formal-cut-accounting) forces opposite strict signs, while only constantly many formal linear summaries cross any cut. The [individual branch reflection bound](../thin-cells/reflection.md) at `df3a232fc30972bd48a45a6d5b9db920dc7afd55` limits counts, with no common transverse basis inferred. The present lower bound uses neither of these earlier conclusions as a premise.

**Next test.** For a genuinely polynomial box, target one family of prices where binary tags cannot be read from the penalty coefficients. The first question is whether several different candidate lists can be forced to share the same local price information. A test still reducible to $`O(n^2)`$ explicit tags whose bits are individual raw thresholds admits the same star control. The current proof does not rule out better radii under additional normalized coefficient restrictions.

## Comparison with primary sources

* [Pernet, v2, Definition 1](https://arxiv.org/pdf/1602.01246v2#page=1) ([ISSAC](https://doi.org/10.1145/2930889.2930915)) defines the lower quasiseparable order used for $`w_*`$. That definition concerns a supplied matrix. The lower bound here quantifies over all allowed graphs for the function.
* [Bartlett, Harvey, Liaw and Mehrabian, JMLR 2019, Lemma 13](https://jmlr.org/papers/volume20/17-612/17-612.pdf#page=8) extracts leading binary digits and the remaining fraction with ReLU units. The use of bit extraction is classical. Here row masking, column packing and formal state accounting matter for the control. [Serra, Tjandraatmadja and Ramalingam, ICML 2018, Theorem 1](https://proceedings.mlr.press/v80/serra18b.html) concerns linear regions of layered networks. We only use an elementary arrangement count for isolated gates.
* [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) compares virtual extension complexity with network size for exact support computation. [Krishnan and Mossel, v2, Theorem 1.1](https://arxiv.org/pdf/2606.18540v2#page=2) treats exact real-valued products on Boolean inputs with a rational independence condition for the depth lower bound. Neither statement gives this finite absolute-error cut charge.
* Searched the shared program records and semantic index on cut ranks, packed scalars, affine regions, wildcard records and finite grids. Offline title and reference/citation checks included the above matrix and network papers, integer hulls and bit extraction. S2AG CS v2 of 10 November 2026 covers CS-to-CS links with citing years from 2020. The Crossref-to-arXiv slice runs through July 2026, with arXiv 316 and additions through 29 December and selected later updates. The Pernet preprint and publication resolve together. References for several preprints were sparse or absent. Coverage of the Hertrich–Loho journal identifier is separate in OpenAlex. Public primary pages were used for the locators above. The public PDF requests for the matrix, extraction, region-count and Boolean-depth papers remained pending in the shared queue at handback. No priority claim or independent verdict.

## Checks and scope

[Sublevel.lean](Sublevel.lean) verifies the general module identity for rounding at a simplex midpoint with integer coefficients on divided differences, the transverse error allowance, the contradiction at the outer radius, and the window-loss arithmetic from capacities and occurrences. Pinned Lean 4.19.0 with trust zero and warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. The choice of branch and basis, lattice coverage, quantitative packing, singular-value arguments, formal gap normalization and control remain hand proofs.

[checks.py](checks.py) compares every labeled star weight in 768 small tests covering all 256 pairs of two-by-two binary arrays, including 72 perturbed ties. All 192 designated consecutive pairs changed strict signs. It also builds the formal gap coefficients without substituting any signs and reduces every crossing block over the rationals. In the example $`G=2029`$, $`w_*=5`$, $`S=7830`$. Exact rounding checks covered 1,089 cases with basis shears up to $`10^{30}`$. The tests check fixed finite instances, including the full menu of the tractable control. They establish no asymptotic bound.

Run at repository root using the pinned toolchain and sibling Mathlib build.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/finite-cut-rank
python3 -B "$t/checks.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Sublevel.lean")
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```
