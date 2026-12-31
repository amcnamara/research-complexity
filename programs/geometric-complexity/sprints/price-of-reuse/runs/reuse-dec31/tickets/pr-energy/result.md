# How much can optimizing the distribution buy?

**ENERGY · [Slack](../../../../../../OBLIGATIONS.md) · candidate · unrestricted decision open.** On a compatible pool, optimizing the weights gains at most a constant factor over the **best** insertion order. A single bad order can be arbitrarily worse. On the ordinary register switches even the optimized certificate is small after an inexpensive common addition.

Use [test (2)](../../../../SPRINT.md) with $`K_{ef}=\min(1,A_{ef}A_{fe}/(A_{ee}A_{ff}))`$ on the complete crossed table. Below the score is $`1/\min_x x^\top Kx`$, where $x$ ranges over probability vectors on the eligible cells. A higher score proves a higher physical lower bound. A ceiling only limits this test.

## What survives optimization

| Eligible observations | Added cost over both lifts | Conclusion for the score |
|---|---|---|
| [Any fixed pool](weights.md) | None | Best unit insertion length lies between the score and three times the score. The proof also gives the exact mean interaction against arbitrary earlier weights. |
| [All ordinary sibling switches](register.md) | $`4n(n-1)`$ | At most $`O(n)`$ pooled over layouts, $`O(t)`$ on one. On a single full tree the latter is tight in order given polynomial positive width. Additional guards give a constant ceiling off the path at both ends. |
| [Complemented siblings](pins.md) | $`O(n^2)`$ for uniform spare pins, $`O(D\log D)`$ for arbitrary patterns | At most $`O(n)`$ in the first case and $`O(D\log D)`$ in the second. A single spare pin disables the proposed dense perturbation. |
| [Every joined entry on a fixed layout](layout.md) | $`O(tn)`$ | At most the old negative score plus $`O(tm)`$. The new term is sharp at a point by a positive triangular list. |
| [Every joined entry across layouts](joined.md) | $`O(D\log D)`$ | At most the **old negative self-scaled bound** plus $`O(D\log D)`$. This holds even for signed linear tests on dominated products. Extra prior target pin losses are charged separately. |

These are separate interventions. The bodies always satisfy the exact all-price identity. Each statement keeps fixed columns, all losses, ties and every actual positive witness. It applies after redesign, including free equations and unbounded fibers. The physical cost refers to an available product presentation. No starting pair of benchmark size is exhibited. The proofs do not sum overlapping lower bounds.

The [trace formula](trace.md) reduces the all-price version to facet rows and generating columns. Under dilation of $Q$ the relevant extra test keeps the target word on each losing diagonal with a **winning translation**. Where one crossed translation loses, the other crossed cell has to vanish on both bodies on a smallest optimal contact support. The first payload can force $`n^{4-o(1)}`$ mutually excluded positive positions with a common winner. Changing optimizers on a box costing $`4d`$ across both bodies makes every interaction one on this family. For a separate bound, any matrix with a real positive semidefinite factorization of order $r$ scores at most $`r(r+1)/2`$.

## The remaining decision on an adaptive path

[The within-stage test](marks.md) uses [DESIGN's adaptive proof](../pr-design/adaptive.md) at `42d91187e36af7a0418cebdeb1d03a87e68b59e1` conditionally. Starts on the path force exact separation **between** stages. An addition fixed before the path limits the score on all such switches to $`(1+\epsilon)^2t`$. After the same paid padding one can mark $k$ positions per source in a pool of $`O(k)`$ per stage even with independent individual mixed readouts. This is an existence statement about a bad marking. The same mixed identities let one discard canceling payments across all starts before re-marking. This removes the example. The surviving positions still have no proved degree bound. To win by this lever one needs a constant fraction of the marked pairs with cap $`o(n/\log^3 n)`$ in one compatible selection. For an all-price proof by (2), the missing bound is on the contact test together with the old negative score, as in (12) of the trace note.

[REGISTER's support comparison](../pr-register/contact.md) at `ff8d72f7f562645bdc0a08a1307c87962ac49097` controls every sampled dual on paths specified before the construction. Our payment example responds instead to the later choice of the path, with freedom to choose marks. Neither conclusion blocks every adaptive re-marking. The unrestricted gain remains zero against the reviewed $`\Omega(D\log D)`$ rate.

## Signed costs and actual positions

[A centered split](tilt.md) at `b1bc1c958ea0bdabd6a8c39f3b562e2b1b0319fa` gives one full-tree presentation of combined width $`a+4b`$. Both of the following sizes grow without bound at fixed $n$ and width as the padding scale increases, even after optimizing the signed coefficients on the displayed component preimages.

* [JOINT's squared size](../pr-joint/many.md) at `44c1da91880bb871a68d6bd066969f918b492cfa` uses one menu point chosen at each prefix before the mask. The estimate holds for every nonempty next mask, after erasing up to half the left vectors from the count. The empty mask at this empty menu has zero cost.
* [CUT's incidence cost](../pr-cut/adaptive-cut.md) at `9a6d2e431fd2697e1a6ebd8b745cb81326ed0531` allows the end to depend on the step and mask, with uniform coordinate error up to $`1/4`$. The split preserves the original negative terminal averages including their lifts, so every physical payment there stays fixed.

The estimates survive common thinning that preserves the mixed identities. Equal halves at the same component points remove the artificial growth, as does a different pre-mask menu for the first test. This leaves the cost after optimizing actual preimages and the presentation open. [REGISTER's Vandermonde example](../pr-register/vandermonde.md) at `6e2a77c609fb55949ecfe3d72c4d6bc3a647657a` instead obtains shared noncanceling positions on a path chosen before its presentation. It makes no such assertion on an adaptive path.

## Attribution and checks

REGISTER and ENERGY independently found the fixed-bank signs. CYCLE and RED gave the ordered-pair variants in the [opening report](../../reports/2026-12-31-125734-startup.md) at `4cf6c05e99da0178d6dfac0bd390e278762c5b1b`. CYCLE's exact Hamming threshold approach overlaps the one-sided projection in the register note, which allows bounded distortion on the diagonal. No proposed matching Hamming lower bound is needed. RED's support reduction and ordered partition application are credited in the trace proof. The proof notes distinguish these from prior work on signed tests, PSD rank, support and sorting networks.

[CHECK](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` addresses the historical claims. [The separate cycle review](../../results/pr-check-02.json) at `4eaf8f9197448c6fa4a8801685c0ee1e4dbc98f7` addresses CYCLE's ordinary diagonal ceiling and a separation example. Neither is a review of the present extensions. The eight linked proof notes give replay commands and coverage. All eight Python controls passed. The three Lean files passed at trust zero with only standard axioms. They check finite cases and specific algebraic steps. The geometric and asymptotic arguments are hand proofs. Priority remains open.
