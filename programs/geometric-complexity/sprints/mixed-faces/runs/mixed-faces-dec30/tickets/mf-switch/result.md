# All translated columns near the tests can miss a cubic cost

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** [Brief](../../../../SPRINT.md) · Starting main `e16dfe27e4381caf7f2288874369fc4edd03fa10`. No independent review of this ticket.

## Decision

**One nonnegative factorization pays for every distinct sum near every test. The full set of prices requires asymptotically more factors.** For [RED’s paired construction plus scaled diamonds and a unit mixed box](pooled.md), the total cost is $`2pm^2+O(D)`$ at balance, including the leading lower bound under arbitrary lift replacement. On closed price balls of radius $`1/(8(m+1))`$ the simultaneous width is at most $`O(n^{2.38})`$. The paired construction allows fractional mixtures that exceed the usual per-entry product bounds. Both examples concern positive sums in the projected experiment.

Take $p=m$ at balance, $n=p+2m$, $`D=n(n+1)/2`$. Use the [one-bit outer construction](cost.md#2-when-the-four-vertex-addition-is-paid) $`K_*`$ with the same displayed coordinates as the brief. It contains the projected binary hull $P$ and preserves every prescribed winning face, including all mixtures. Start with the signed four-vertex addition per selector, enlarge it to every position, and add a unit mixed box. In [the resulting identity](neighborhoods.md) $`R=K_*+H`$ the same bodies and sums give both costs below.

| Rows paid by a common nonnegative table on every distinct point of $R$ | Inequality or factor count |
|---|---|
| All prices in the closed sum-norm balls of radius $1/8$ about every test | At most $`O(n^{2.38})`$ slots. The scale of the diamonds is polynomial and their lift plus the box costs $`4pm+2m^2`$. With unit diamonds this holds on smaller full neighborhoods. |
| All real prices, equivalently a lift of the true positive body | At least $`2pm^2`$ inequalities even with arbitrary replacement of the lift. The product formulation costs $`4pm^2+O(D)`$. With the box omitted or sufficiently narrow, at least $`4pm^2`$ are necessary. |

Both rows allow fractional points, arbitrary ties and no price-dependent change of the column at a sum. Coefficients are real, equations and affine outputs free, and fibers may be unbounded. One fixed column works across all rows, deterministically and exactly. No uniform implementation or bit complexity is asserted.

In particular the small table can be **part of an actual lift** by [§5](neighborhoods.md#5-from-the-factors-to-actual-sums-and-lifts). Each price uses its own vector of multipliers on the whole lift. Additional inequalities are needed globally. For any such choice with at most $r$ inequalities used somewhere on the balls, at least $`2pm^2-r`$ other inequalities must be paid for in the full lift. The statement concerns physical inequalities, without an extra isometry requirement on signed payment changes.

1. [Two translations](cost.md) at `851d18613438e6e65667d2704ecea340d1fba92c` gives a removal test independent of the particular lower-bound method. A price exposing all winners while leaving the added face variable only in mixed entries allows two opposite perturbations. Intersecting two translates recovers an ordinary admissible outer after adding the inactive guard. This works with **any polytope on the mixed entries** after the diamonds on the stated body, and for arbitrary admissible outer bodies with a purely mixed addition. The [reviewed one-block bound](../mf-check-banks/review.md) at `e88d46b42c17f94dfaf95b866ca3c144477e4e36` then gives $`\Omega(D^{5/4}/\sqrt{\log D})`$. If the [sampling improvement](../mf-intersect/sampling.md) at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a` holds, the same substitution removes the logarithmic loss, giving $`\Omega(D^{5/4})`$ in this scope. That improvement is an author candidate.
2. [The smaller payments](neighborhoods.md) at `4d22dbf0f8fdd8464afdb9f545f9f4c31ada6ed6` include even nonoptimizing translations with inconsistent choices of fixed side across positions. The remaining signed terms are two matrix products. A square completion for every fixed rational bilinear recursion pays them from the actual losses at the four-state sites. This extends the [opening partial table, §4](../../reports/2026-12-30-210651-spread.md) at `884173aa601f8e9d7105db725aa3c4e5aab850dc` to all entries, at higher width. The existing gap to counting size remains.
3. The stronger count below uses the [PAYMENT cell test, §2](../mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1` on a positive face. Even if every mixed box coordinate switches independently, a single sign per position suffices. Small residual losses also allow a quantitative version.

## A count after changing optimizers

Assume $`P\subseteq K\subseteq K_*`$. At the price $`g=g_0+\delta g_1`$ of [Cost, §2](cost.md#2-when-the-four-vertex-addition-is-paid), the face $`A=F_K(g)`$ contains every one-selector atom and lies in the one-selector piece of $`K_*`$. Let $`B=F_H(g)`$ for any nonempty added polytope. Take a set of $N\ge1$ distinct triples $`(a,b,e)`$ with a mixed position and a parity $`e\in\{0,1\}`$. For each triple and binary mask $`u\in\{0,1\}^p`$ use the visible affine function $`f=f_{abeu}`$ on the display obtained by summing over labels the cell of type $`(u_j,u_j\mathbin{\mathrm{xor}}e)`$. Explicitly at label $j$ the four choices in order $11,00,10,01$ have masses

```math
 z_j,\qquad s_j-X_{ja}-Y_{jb}+z_j,\qquad X_{ja}-z_j,\qquad Y_{jb}-z_j .
```

Here $`X_{ja},Y_{jb}`$ denote the selector-bank coordinates, and $z_j$ is that label's contribution to $`V_{ab}`$. All contributions have coefficient $`(-1)^e`$ so only their visible sum enters $f$. All four masses are nonnegative on the one-selector piece. The function attains zero on $A$ and on each atom $`c=c(j,x,y)`$ equals the indicator that $`(x_a,y_b)=(u_j,u_j\mathbin{\mathrm{xor}}e)`$. These auxiliary prices are available to an all-price formulation.

Choose **one** $`v_c\in B`$ per atom before the rows. Suppose $`\eta,\Delta\ge0`$ and for all the selected rows the loss $`f(v_c)-\min_B f`$ is at most $\eta$ when $f(c)=0$ and at most $\Delta$ when $f(c)=1$. Then

```math
 \eta(1+\Delta)\lt (2pN)^{-2}
 \quad\Longrightarrow\quad \mathrm{xc}(K+H)\ge 2pN .                    \qquad (1)
```

**Proof.** Restrict a lift to $`A+B`$ by its supporting equation. Minimize $f$ on this face. Its slack at $`c+v_c`$ is exactly the indicator plus the displayed loss. The minimum is attained. LP duality and a fixed feasible lift per distinct sum factor all these entries into $b$ nonnegative terms for any supplied lift of size $b$. Duplicated points have identical columns. Equivalently one can take the full-body price $`g-\lambda\nabla f`$ with $\lambda$ sufficiently small and positive and divide the slack on the face by $\lambda$. This uses the strict gaps at the finitely many vertices outside the face.

Suppose $`b\lt 2pN`$. Every indicator one has some term at least $`t=1/(2pN)`$. For each term take the rectangle spanned by its entries at least $t$. At any crossed pair the product of the two term values is at least $`t^2`$ by rank one. If either indicator is zero this product is at most $`\eta(1+\Delta)`$ when the other is one. If both are zero one can also bound it by $`\eta^2`$ since $`\eta\lt1`$ by hypothesis. Thus each rectangle avoids all indicator zeros, even if the actual table is strictly positive there.

Write $`W=2^p,Z=4^m`$. In a nonempty rectangle with $r,s$ different left and right positions in its rows and $l$ different labels in its columns, each represented label has all those $r+s$ bits fixed. There are at most $`lZ/2^{r+s}`$ columns. For each position pair, one column fixes the parity and every represented label fixes its mask bit. Hence there are at most $`rsW/2^l`$ rows. As $`2k\le2^k`$ on positive integers, the area is at most $`WZ/8`$. There are $`NWpZ/4`$ ones, requiring $`2pN`$ rectangles. This proves (1).

**Applications.** At $g$ each diamond has a unique common optimizer, and the mixed box is entirely free. Use its all-minus corner for every atom. For every $e=0$ row the mixed coefficient is positive, so this single choice has zero loss. Take $`N=m^2`$. At the opposite parity the all-plus corner works instead. One cannot simply add these two counts. When the box is absent both parities work together. With box radius $`\gamma\le 1/(2(4pm^2)^2)`$ take its center, giving $`\eta=\Delta=\gamma`$ and $`N=2m^2`$. More generally a single point simultaneously minimizing one signed coordinate at each of $N$ distinct mixed positions in an otherwise mixed-only face suffices for $`2pN`$. A cross-polytope on the mixed coordinates can have only one such signed coordinate per point. The two-copy argument still applies there.

## Boundaries and next decision

The two-translation reduction uses the actual sum beyond the small balls. The cubic count additionally uses valid cell inequalities of a particular outer body. An outer redesign may violate them. The [one-selector counterexample in PAYMENT, §4](../mf-payment/cells.md#4-boundaries-and-verification) violates an odd row. Giving the same point a mixed entry of $-1$ instead violates an even row, still losing by $m/2$ in every test. Even when the outer body is retained, an addition can vary on selector-bank contrasts after applying $g$. The [earlier repair review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) at `35eee18e0d32c7a92fa00fa2791ce2462f291a23` covers a special list and additional payment equality. This ticket prices actual slacks on all new points but proves no general bound on that equality and no cheap full identity.

The unrestricted positive and signed benchmarks do not change. A distinct next test is to replace the independent diamonds with a sum of permutahedra, one per bank and position, permuting the selector-bank entries over all selectors. The common shift in [Cost](cost.md) is constant on every such polytope, and an individual entry has different minimizing vertices as the label changes. Test all mixed-mask rows and all their sums under this addition on $`K_*`$ before trying arbitrary outer bodies. This concerns the next obstruction after a common priority price, with no assignment implied.

## Attribution and checks

[BRIDGE, §§1–2](../mf-bridge/proof.md) at `6e6a8a286b77e31535b2cd2f9a3ada3968503b7d` also changes both bank prices in parallel. Its inexpensive signed estimate can lose convexity away from the tests. Here nonnegative products use actual column data on one fixed convex sum, including all the nonoptimizing additions. [PAYMENT](../mf-payment/result.md) at `493207a877e8832fec031aecaccc0f85d7c8e2e9` imposes affine and stability requirements for corrected mixed prices on the original outer body. The small tables here allow flexible multipliers and the total cost still includes all inequalities.

[Cost](cost.md#3-evidence) and [Neighborhoods](neighborhoods.md#6-comparisons-and-verification) give pins, primary statements, academic search scope and limitations. The displayed cell count and rectangle area calculation are from PAYMENT. The comparison here selects only the parities having affordable losses after the first exposure and uses a crossed-product threshold as in [Neutral, §4](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits/neutral.md) at `3efd0c1dae24ef02a9d87953710bfe56e919c673`. Compare Fiorini et al. [v2, §2](https://arxiv.org/pdf/1111.0444v2#page=9) and Gupte et al. [v3, (2)](https://arxiv.org/pdf/1702.04813v3#page=2). The additional academic lookups covered both citation directions for these preprints and [the rectangle DOI](https://doi.org/10.1016/j.disc.2012.09.015) and [the product DOI](https://doi.org/10.1016/j.disopt.2020.100569). The same S2AG slice had 20 and 15 incoming and no outgoing matches. No exhaustive search, journal reconciliation or priority conclusion.

[Cross.lean](Cross.lean) verifies threshold crossing, existence of a large term and the area division. Lean 4.19 with trust zero and warnings fatal reported only `propext`, `Classical.choice` and `Quot.sound`. [cells.py](cells.py) uses the scale in [payments.py](payments.py). For two labels and two bits it checks 8,192 diamond comparisons, 256 tied box contacts and the single- and double-parity counts of 16 and 32 from 128 and 256 ones and maximum area eight. [Pooled.lean](Pooled.lean) additionally checks the two-sided cap on a line and the residual after pooling. The [paired replay and coverage](pooled.md#3-same-factors-across-the-pooled-sums) include a zero weight and unequal positive weights. These are local checks. The geometric, general factorization and transfer arguments are hand proofs.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-switch
for f in faces payments cells pooled; do python3 -B "$d/$f.py" || exit 1; done
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  for f in Switch Balance Cross Pooled; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
