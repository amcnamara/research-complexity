# Completion test for shared computation

**Decision for reuse.** The ambiguity question has different answers for separately matching terminals and for a single jointly reached path. With independently chosen proofs, few matching terminals give an exact low-rank nonnegative assignment even if the raw gate rectangles overlap. Many copies of a label require care about which copies are eligible. Uniqueness of the joint path by itself gives no such assignment on the reached terminal. An unrestricted polynomial circuit for the robust test remains open.

## Circuit and masks

A positive row is a binary word of length $N$ from a law with uniform projections through order $K$. The circuit accepts every singleton in the support. It has two input rails per position and only binary monotone gates. A star enables both rails. Unless stated otherwise $K$ and the mask size $h$ are positive constant fractions of $N$, and a uniform word with an independent uniform mask of size $h$ is rejected with probability bounded below by a positive constant. Exponentially small acceptance even with a word-dependent choice of up to $h$ erasures implies this premise.

| Quantity | Necessary cost or sharp distinction |
|---|---|
| [Physical gates and extra uses](sharing.md) | $`\Omega(N\log N)`$ binary gates. At subexponential size there must be $`\Omega(N\log N)`$ extra uses of **internal gates alone**, distributed across at least $`\Omega(N)`$ different reused gates. Internal wires spanning at most $u$ levels require $`\Omega(N^2/u)`$ gates. |
| [Depth and formula size](kernel.md) | Linear depth and exponentially many formula leaves for any law. [Block examples](blocks.md) make $`K=O(\log N)`$ the sharp scale for polynomial formulas at fixed small positive error exponent and erasure fraction. |
| [A single prescribed mask](masks.md) | For $`K=\lfloor\delta N\rfloor`$ and $`h=\lfloor\eta N\rfloor`$, exponential sparsity for that mask is possible with polynomial gates for some law exactly when $`2\delta\lt1-\eta`$. An affine example suffices. The mask is specified **before** choosing the family. |
| [Word-dependent masks](masks.md#one-spectral-test-for-a-family-of-masks) | Even unlimited size cannot give exponential sparsity if $`\delta\ge1/2`$ or if $`\delta\lt1/2`$ and $`\eta\ge1/2-\sqrt{\delta(1-\delta)}`$. For $`\delta,\eta\lt1/2`$ and $`H_2(\delta)+H_2(\eta)\lt1`$ an affine example works with exponential size. |
| [Individual proofs](reuse.md) | Under exponentially small acceptance and polynomial size, almost every row requires every proof to have large treewidth, many intermediate outputs even with unrestricted stops, and an unfolding of size $`2^{\Omega(N/\log N)}`$. Dual bounds apply to rejecting proofs. |
| [One-sided gate transfer](gates.md) | Multiple positive width tests use one common star mask. For a forbidden DNF, only a witness on known positions is excluded. The same polarity of stars on both sides fails on disjoint blocks. [Approximating a gate](blocks.md#even-a-simple-gate-can-require-expensive-errors) can also cost more than inverse-linear error. |

The [single-cut calculation](size.md) gives an explicit finite bound for a prescribed cut. The stronger physical result uses a public two-person pebbling strategy on a graph obtained by compressing private formulas. It charges neither the total number of unfolded occurrences nor an implicit description of a rectangle. The [previous tests](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md) used small independent parity systems or small alternating depth. These arguments allow arbitrary sharing, depth and gate spectra, at the indicated parameter costs.

## What low ambiguity means

Take any independently selected accepting proof per row and rejecting proof per rejected column. A physical terminal matches when **both** proofs contain it. Its two histories need not be the same. The supervisor's [rank and energy bound](https://github.com/amcnamara/research-complexity/blob/bfd478c8547ada5013b0dc63926db799d98268de/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-072445-hour-four.md#addendum-on-the-cost-of-overlap) then applies to nonnegative assignments to these matches. I found no mismatch with the kernel or the finite replay. This comparison does not have independent review status.

* [Actual physical matches](ambiguity.md). For polynomially many terminals, exponentially high total real rank is required even when the nonnegative weights may split. Merely bounding the **number of distinct overlap counts per column** gives the reciprocal interpolation test (18). Thus almost every rejected column must see $`\Omega(N/\log N)`$ different counts as the row varies for any fixed family of row proofs. For $O(N)$ terminals this grows to $`\Omega(N)`$.
* [Repeated labels](local.md). If at most $p$ different labels match at a pair, a protocol of cost $`O(p(1+\log_2(L/p))^2)`$ for $L$ rectangles can find a **legal** rail even with arbitrarily many matching copies. It need not name a matched copy. For actual copies, if at each copy the multiplicity of its own label can be predicted by a list of $t$ positive products of one row number and one column number, there is an exact assignment of log rank sum $`O(pt\log(2L))`$.
* [Mean overlap](labels.md). At the individual input wires let $`\mu_*`$ be the mean number of distinct labels on wires used by both proofs, with columns drawn conditionally on rejection. The number $g$ of physical gates obeys $`g\mu_*=\Omega(K^2)`$. This needs a linear number of stars but allows growing sublinear $K$. Bounded mean forces quadratically many gates for linear $K$. With a single terminal vertex per rail, counting the vertices used by both proofs always gives a linear mean for linear $K$.
* [Limits of averaging](average.md). Polynomially many copies permit mean arbitrarily close to one even on each line, yet exponential rank is still necessary. The guarded transformation preserves the exact circuit function on every nonempty partial word. For example the [six-position replay](guards.py) yields mean $17/16$ for common copies and $2$ after identifying their physical sources.
* [History agreement](history.md). In a polynomial binary rectangle DAG even checking a common suffix of $`O(\log N)`$ edges still leaves $`\Omega(N/\log^2 N)`$ different labels on some pair. Following one whole path can force exponential assignment rank even in a linear-size example on another product. In the actual test, [varying all rejecting proofs](paths.md) against one fixed accepting proof reveals at least $h+1$ feasible terminal positions on each word robust against $h$ erasures. Counting one tie-broken path instead misses that conclusion.

## Returning to the original graph comparison

Here is a direct quantitative use of the fixed-mask return bound, including outside the linear regime. Let $s$ be the size of the easy rectangle graph in the [earlier conversion](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md#returning-to-the-full-product) for two addresses and full tables. Suppose its circuit gives a nonnegative directional assignment of rank sum at most $`2^b`$ for each fixed **count** of uniformly located erasures. The assignments may depend on the count. The [sharing bound](sharing.md) supplies such a $`b=O(1+e/\log_2(e+2)+\log_2(g+2))`$ using the extra uses $e$. Take $`d=\lfloor K/2\rfloor`$ and set

```math
h=\min\left(N,\left\lceil\frac{N b\ln 2}{d+1}\right\rceil\right).
```

For $`h\lt N`$, (16) gives average rejection at most $`2^{b-1}\exp(-(d+1)h/N)\le1/2`$. For $h=N$ the all-star word accepts by monotonicity. Hence **one fixed mask** of this size has acceptance at least one half. The return inequality gives the full domain size

```math
D_*+1\le (s+1)2^h\lceil 2(N\ln2+1)\rceil.
```

Thus logarithmic rank cost gives polynomial return at linear $K$ and polynomial $s$. Sublinear rank cost gives subexponential return. A candidate exponential gap must escape these tests. Large overlap and many different counts do not construct the graph or prove an unrestricted lower bound.

## Handback

The next decision is whether a proposed use of sharing supplies an assignment on **actually matched copies** with small multiplicity descriptions, or only the ability to follow one joint path. Test (28) at a high-overlap gate and pay explicitly for its local continuation. The [history example](ambiguity.md#unique-joint-reach-does-not-give-the-same-conclusion) rules out relying on uniqueness alone. A successful unrestricted argument still needs a new way to obtain small assignment rank or an independent gate lower bound in the high-overlap regime.

See [verification](checks.md) for exact scope and [comparison record](prior.md) for external antecedents and gaps. The projection and mask hypotheses are essential. No conclusion on unrestricted Boolean circuits or the original class separation follows.
