# How far a small set of columns can certify shared cost

Use the gate and domain conventions of [the deletion test](sharing.md). All calculations are exact. The starting prediction concerned a joint potential with unit increments and a possible ceiling when a small subset witnesses its value. The first comparison also challenged unreduced and optimized expansions separately. [The examples](diamonds.md) distinguish both failures.

## A ceiling and a matching scale

Say that $R$ takes its value on some subset of at most $k$ columns in every context, where $k\ge1$. This is a restriction on the certificate of value. It places no fan-out bound on circuits. It implies zero deletion loss at $k+1$ and hence a polynomial ceiling for polynomial $k$. The argument only uses the corresponding local condition at size $k+1$, and only on frontiers in a chosen tree. A polynomial additive deletion loss also gives a polynomial ceiling.

More precisely if $f$ has a fan-in-two realization of depth $d$, unfold it, pad early leaves by projections, and retain all gates in the **original** cost comparison. The tree in the pruning argument has free leaves. At zero loss it gives

```math
R(\{f\})\le \min\left(C(f),\ \sum_{i=0}^{d-1}\min(k,2^i)\right).
```

For $k=1$ the best such potential is exactly depth. Take the maximum over requested columns of their minimum depths and use the empty maximum zero. Depth on arbitrary $N$-bit promises is at most $`1+\lceil\log_2 N\rceil+N`$ by balanced OR of balanced minterms with negations. No cost-efficient construction of that large tree is assumed.

For general $k$ the linear dependence on $k$ cannot simply be dropped. Here is a witness using the actual joint optimum. It describes the strength of the method in principle, without giving an independent lower-bound technique. Omit free columns. Set $`h=\lceil k/2\rceil`$ and

```math
g(x)=\min_{j\in\mathbb Z_{\ge0}}\left(jh+\frac{x}{2^j}\right),\qquad
Q(A)=\max_{\substack{S\subseteq A\\[0pt]\lvert S\rvert\le k}}
\bigl(g(C(S)+\lvert S\rvert)-\lvert S\rvert\bigr).
```

The function $g$ is nondecreasing and one-Lipschitz on nonnegative inputs by its defining lines. The minimum exists since $h\ge1$. Shifting the index gives $g(2x)\le h+g(x)$. The empty set has value zero. Taking a maximizing set witnesses $Q$ on at most $k$ columns.

**Gate test.** Suppose a maximizing set $S$ uses the newly adjoined column. Replace it by its at most two parents to get $T$, omitting free columns. Then $`C(S)\le C(T)+1`$ and $`\lvert T\rvert\le \lvert S\rvert+1`$. Write $`x_U=C(U)+\lvert U\rvert`$. If $`\lvert T\rvert\le k`$, then $`x_S\le x_T+1+\lvert S\rvert-\lvert T\rvert`$. The nonnegative slack and the Lipschitz bound give the desired unit increment after subtracting the two cardinalities.

Otherwise $`\lvert S\rvert=k`$ and $`\lvert T\rvert=k+1`$. Partition $T$ as evenly as possible into two parts. Computing both independently gives $`x_S\le x_T\le 2x_U`$ for the part $U$ with larger $x$ value. Since $`\lvert U\rvert\le k+1-h`$,

```math
g(x_S)-k\le g(x_U)+h-k\le g(x_U)-\lvert U\rvert+1 .
```

Thus $Q$ passes the arbitrary-context gate test even when a common parent feeds both branches.

For a nonfree singleton $f$, $`Q(\{f\})\ge g(C(f)+1)-1`$. At $x\ge h$ we have $`g(x)\ge h\lfloor\log_2(x/h)\rfloor`$. Indeed for $`j\lt q=\lfloor\log_2(x/h)\rfloor`$ the second summand is at least $`h2^{q-j}\ge h(q-j)`$, and for $j\ge q$ the first suffices. Counting circuits as in [the grouping control](sharing.md) gives total Boolean functions on $N$ bits with $`C(f)\gt 2^{N/2}`$. For those functions and $`1\le k\le 2^{N/4}`$, the bounds match in order $`\Theta(kN)`$ for large $N$. These functions are counting controls only. No such estimate for the forced bit is known here.

## Scope and attribution

* [Razborov, On Submodular Complexity Measures, Theorem 2](https://people.cs.uchicago.edu/~razborov/files/sub.pdf#page=3) gives a linear ceiling under a scalar submodularity inequality on Boolean functions involving AND and OR. Our deletion condition concerns a set of simultaneously available columns. It assumes no submodularity. Whether submodularity on sets of columns by itself gives a similar ceiling is left open.
* [Robere and Zuiddam, FOCS 2021, Theorem II.1](https://ieee-focs.org/FOCS-2021-Papers/pdfs/FOCS2021-5stbVHiOp5jRHWlSl41FkR/205500a769/205500a769.pdf#page=3) relate formal measures to amortized copies on the same input. Here duplicates disappear, and the comparison optimizes circuits for distinct masked outputs before and after a deletion. No formal-measure duality is used.
* At repository revision `42aa24a52fe90123a9fdf7eb7d71019900045588`, [the shared-rank comparison](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/checks.md) warns against adding separate costs. [The complement comparison](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign/proof.md) freezes a shared sign in a different representation. [The redesign control](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-method/comparison.md) considers completions after observations. These are comparisons, with no proof premise imported.
* Local searches covered reconvergence, joint cost, prefix parity, gate elimination, formal complexity measures and submodular circuit bounds. Semantic searches included the paper and historical indexes. The historical vector index reported staleness, so the cited local comparisons were read at the revision above. The offline academic graph used S2AG CS v2 of 10 November 2026, arXiv release 316 with updates through 25 December 2026 and Crossref to arXiv links from July 2026.
* The graph trace covered both citation directions for [Razborov](https://doi.org/10.1017/CBO9780511526633.007), [Robere and Zuiddam](https://doi.org/10.1109/FOCS52979.2021.00079), [Chen and Kabanets](https://doi.org/10.1016/j.tcs.2016.05.005), [Basu et al.](https://doi.org/10.1007/s00037-008-0244-2) and [their preprint](https://arxiv.org/abs/math/0702773), and [Liao et al.](https://arxiv.org/abs/2612.13413). External primary statements and locators for the diamond comparisons are in [the proof](diamonds.md). The local graph lacks several outgoing bibliographies, resolves no S2AG ID for the recent exact-search preprint, and filters citing papers by field and year. Publication versions of the Lee manuscript and recent low-depth search paper were not reconciled. No search result establishes priority. No external theorem is needed for the estimates.

The sharpness construction here is a hand proof. The formal coverage of the pruning argument and the graph construction is recorded in the respective notes. No independent review is claimed.
