# The marked shift survives one simultaneous first change

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** A convex test on attainable decreases has a polynomial ceiling even when each candidate must answer polynomially many adaptive linear measurements **exactly** at a common limiting factorization. One family satisfying the whole first-order change retains the exact growth question. Neither conclusion requires differentiability.

## Decision

Use the [direct known-winner model](../../../../../objective-mixtures/MODEL.md), every mixture, all ties and losers, and the [admissible outer body formulation](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md) at `24cfbd204aaf82581923ec9ffea2e5de8a640bff`. At a fixed $P$ write $`p=\mathrm{xc}(P)`$, $S$ for facet slacks on the open winners, $`K=m\mathbf1^\top`$ for the marked decrease and $`\rho`$ for the minimum nonnegative rank of $S-eK$ over positive shifts. Pay $p$ and every term of the shifted payment. Permit new lifts throughout.

| Question | Result |
|---|---|
| [What defeats the previous numerical price?](opponent.md) | One flags dilation gives $`c_\infty\le c\le\tau_+\le d+a+1`$ uniformly over powers. The [optimized product failure and cube lower bound](../tp-price/result.md) at `e179894bd4c3b5b8ba23757f0865c1ac91d1cc38` stand. The comparison body is also admissible at polynomial $p$. |
| [How much can a convex test see?](probes.md) | Split one old factorization before queries. At width $`p(1+h+q)`$ with $q$ maximal subject to $`q(q+1)/2\le b+1`$, a finite mean of actual changes gives $K$. Each path matches $h$ full vector probes and $b$ scalar probes. A version even allows observing the second moments of the factor displacements. With scalar probes alone strict decrease everywhere marked is possible at $`p(b+2)`$. |
| [What survives without averaging?](precision.md) | Let $`\kappa`$ be the least width of a sequence matching the target to $o(e)$ in maximum entry error, exact on unmarked rows. Then $`\kappa\le\rho+1`$ and $`\rho\le2\kappa+d+2`$. One accurate sample suffices. This allows all rates of convergence and all cancellations between terms. |
| [How can one price the motion on fixed supports?](supports.md) | A signed decrease within each old marked rectangle pays ordinary rank. Their sum must be $J+W$ on marked rows, with $J$ all ones and $W$ paid at nonnegative rank. The minimum $`\lambda`$ is within $p$ of $`\rho`$ for **every** factorization supplied by an outer lift. Equivalently charge selected subspace dimensions and generators of one common cone. |
| [Can that be tested on the indicator lists?](gate.md) | One max-right monotone LP gate of size $g$ separates marked row supports from complements of winner column supports. At the minimum $`\lambda\le g+2p+1`$ and $`g\le5\lambda+2`$. Counting both rows and columns matters. Weighted or asymptotic payment for $W$ is insufficient to exclude polynomial cost. |
| [What fails if old factors move smoothly?](cycle.md) | On an actual marked block, negligible incoming diagonal mass forces square-root scale motion. Both a cyclic rotation and activation from zero pay the full shift at the same six-term base. |

In particular

```math
 B\le \min_P(2p+\lambda)\le 3(B+2),\qquad
 \min_P(p+\kappa)\le B+3,\qquad B\le2\min_P(p+\kappa)+1 .
```

The two charges of $p$ in the first comparison pay the outer body and the retained base terms separately. The admissible polynomial opponent uses [ESCAPE](../tp-escape/flags.md) at `0472b75f210815668f2ea2896af33010f7d6fefd`. That proof uses an established rational approximation result. No premise about the separate comparison preprint is required.

**Next decision.** Can the two prescribed lists for the flags lift be separated by a polynomial-size max-right gate, charging every inequality and variable as in (1) of the gate proof? A positive answer would give a polynomial upper bound for $B$ by the full physical conversion. A negative answer on one lift would still require a lower bound after every affordable redesign. The convex ceiling does not reach counting order. There is no new unrestricted $`\omega(D\log D)`$ bound, upper bound on $`V(C_n)`$, compiler result or class conclusion. Only $`B\le V(C_n)`$ is used to compare the two objectives.

## Earlier results and scope of the deductions

* [Hrubeš, Observation 3.8, Lemma 3.9, Theorem 3.10, Proposition 3.13 and Section 3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=15) studies line perturbations, positive additions, strict rank and monotone separation. His Theorem 3.16 and Observation 3.17 already give the shifted intersection mechanism and support comparison. [The support proof](supports.md) gives the two-list constants at the supplied lift and keeps the two kinds of first-order contributions separate.
* [Krone and Kubjas, Section 3](https://arxiv.org/pdf/1902.02868#page=8) analyze infinitesimal motions preserving a fixed product in the rank-sized setting. Here the product changes in a specified direction and the paid width can exceed ordinary rank. [Pataki, Theorem 2.2](https://gaborpataki.web.unc.edu/wp-content/uploads/sites/14119/2018/07/rankmultpublished.pdf#page=5) supplies the extreme rank bound for multiple positive semidefinite blocks. Applying it to the cross blocks of centred rotations after fixing vector readings gives the common-limit test.
* [Gál, conference Theorem 3.4](https://web.vu.lt/mif/s.jukna/boolean/Gal-span-programs.pdf#page=4) and [de Oliveira Oliveira and Pudlák, conference Definitions 1 and 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol079-ccc2017/LIPIcs.CCC.2017.3/LIPIcs.CCC.2017.3.pdf#page=4) give the real span and LP models compared here. The [earlier signed comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-075327-hamming.md) at `ff6899888e36814958d2dd2fe5b50cc579904cb4` already uses paired opposite motions in a different problem. The sharper general signed-error budget cited in [precision](precision.md) uses [Mikhalev and Oseledets, v4, Theorem 4.2](https://arxiv.org/pdf/1502.07838v4#page=5). The quarter-shift proof here needs only elementary determinant replacement. The separate comparison in [the gate note](gate.md) applies [SHIFT's finite block identity](../tp-shift/blocks.md) at `acc3b3a261df53036730376d4d1a72ae3dd82b04` directly to the excess matrix.

I searched the program and historical indexes by semantic and lexical terms for nonnegative rank perturbation, positive subtraction, rigidity, signed error correction, span programs and cone generators. The historical index was flagged stale. I checked public sources, offline titles and citation and reference records under the available journal and preprint identifiers for Krone–Kubjas and Mikhalev–Oseledets, journal records for Hrubeš and Pataki, and conference and journal identifiers for Gál and de Oliveira Oliveira–Pudlák. The two latter conference DOIs did not resolve to local paper records. The comparison uses the conference texts. The S2AG CS snapshot of 10 November 2026 limits citing years to 2020 onward. Crossref to arXiv is from July 2026, with arXiv updates through 29 December 2026. Missing references, non-CS work and later versions limit coverage. Priority and independent verification remain open.

## Verification

[Change.lean](Change.lean) and [Cycle.lean](Cycle.lean) prove nine finite identities and inequalities for centred changes, positivity, clipping, signed correction and the contrast test. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` at trust zero. [Exact rational checks](control.py) cover the direct control and the correction endpoints. The rank, compactness, geometry, separation and quantifier arguments are hand proofs.

From the repository root run

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-shrink
python3 -B "$d/control.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Change Cycle
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
