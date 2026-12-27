# How much reverse distance makes the matching rectangle cheap?

FACE · `alg-dec27/bt-asymmetric` · candidate on the [face obligation](../../../../../../OBLIGATIONS.md) · [upper proof](cuts.md) · [sparse lower proof](sparse.md) · [dense controls](cliques.md) · [sources](sources.md)

**At unit shift the threshold for polynomial nonnegative rank is a reverse price of order $`1/\log n`$.** In particular $`\lambda=1/\lceil\log_2 n\rceil`$ works. The upper bound is a direct exact factorization. The matching lower scale uses an [external sparse matching theorem with public Lean statements](sources.md#the-input-to-the-lower-bound). Independent review and priority remain open.

## Rectangle and quantifiers

Take every perfect matching $x$ of the complete graph on $`n=2m\ge6`$ vertices and **every** graph $y$ with at least one odd-order component, including isolates. No relationship between $x$ and any pair used to pad a column is required. There are $`N=\binom n2`$ input bits. For reverse price $`0\le\lambda\le1`$ and subtracted shift $`0\lt t\le1`$ let $R$ be the nonnegative rank over the reals of

```math
A_{\lambda,t}(x,y)=|x\setminus y|+\lambda|y\setminus x|-t .
```

For every fixed $`C\ge0`$, uniformly in both parameters when $`n^{-C}\le t\le1`$, the two proofs give

```math
\log R=\Theta_C\big(\log n+\min\{n,t/\lambda\}\big),
```

where $`t/0=+\infty`$. At unit shift a polynomial envelope exists exactly when $`\lambda=\Omega(1/\log n)`$. In particular every $`\lambda=o(1/\log n)`$ gives superpolynomial width.

| Column family or restriction | Unit-shift conclusion |
| --- | --- |
| All rejects, original matching incidence functions only | They suffice exactly for $`\lambda\ge1/3`$. The [two triangles](cliques.md#exact-threshold-for-using-the-incidence-features-alone) force this boundary. |
| All rejects, arbitrary nonnegative factors | Polynomial threshold $`1/\log n`$. Maximum-degree-three columns with common outside pairs suffice for the hard scale. |
| Two odd cliques of variable sizes and placement, arbitrary outside pairs | Polynomial threshold $`1/\log^2 n`$ even with the cliques balanced. |
| Two odd cliques using all vertices | The reverse term covers the shift already at $`1/(n^2/4-n+[m\ \mathrm{even}])`$. Below any fixed fraction of this price the width is exponential. |

## Why the upper and lower scales meet

For a cover with $`m+b`$ edges the entry is $`(1+\lambda)|x\setminus y|+\lambda b-t`$. Isolates and $`\lambda b\ge t`$ columns have immediate incidence decompositions. For the rest, at most $6b$ vertices lie outside components that are single edges. Use a fixed list of cuts. A column chooses a cut whose restriction to those vertices is an odd union of components. It may split arbitrary outside pairs. The matching's crossing count and the number of crossing outside pairs differ by an odd integer. The two signs of this difference give [two nonnegative decompositions](cuts.md#the-two-signs). The row features record the cut count and one edge. They are shared across all placements.

For $`\lambda\gt0`$ put $`B=\lceil t/\lambda\rceil-1`$. If $B=0$ the count is at most $N$. Otherwise an explicit upper count on the exact terms is

```math
N+N(m+1)\min\left\{2^{n-1},
\left\lceil 2^{4B+1}\big(1+4B\log(N+1)\big)\right\rceil\right\}.
```

The smaller list estimate uses random choice once to prove existence. The [deterministic variant](sources.md#optional-deterministic-choice-of-the-cut-list) gives another polynomial bound in the target regime. Weights may be arbitrary nonnegative reals. At the opposite end take a bounded-degree hard graph on $k$ vertices with $`\lambda k\le t/2`$. Delete all edges of an odd cut and keep common matching pairs elsewhere. Adding a **single nonnegative column term** to the rescaled entries recovers a shifted matching slack matrix. [The reduction](sparse.md#paying-the-reverse-term-by-adding-one-column-function) bounds $R+1$ below by $`t\,2^{ck}/(2(1+\lambda))`$ for an absolute $`c\gt0`$ and large even $k$. In the [padded clique test](cliques.md#a-mobile-pair-of-cliques-with-arbitrary-common-pairs-outside), the edge excess is quadratic in the active size. This explains the different threshold.

## What survives shift optimization

For **every positive price**, even one shrinking arbitrarily fast, the minimum over all positive shifts is between $`N-n+1`$ and $N$. The incidence functions suffice through $`t=\min\{1,3\lambda\}`$. At zero price the sparse theorem bounds the oriented rank below by $`t\,2^{cn}`$, so a polynomial sequence could only occur at exponentially small shifts or smaller. That endpoint minimum remains open.

The [previous matching comparison at 4972d335b](https://github.com/amcnamara/research-complexity/blob/4972d335b667ca01f595f6931a4209353dbaefba/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-face/matching.md) already gives at most $N$ terms for ordinary distance, $`\lambda=1`$, at every legal shift. These results concern a row restriction. They leave unrestricted ordinary separation, the full yes-by-no matrix at constant shift and the Boolean circuit target open.

**Decision.** A fixed-shift lower bound from the oriented matching face cannot be transferred uniformly through this pricing operation and then minimized over shifts. A distinct remaining test is the zero-price odd-cut matrix with a shift below the exponential range in [the lower comparison](sparse.md#rates-and-the-order-of-optimization). That test also controls the shrinking window at the maximal-reject boundary.

## Replay and verification

Run from the repository root.

```sh
set -e
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-asymmetric
python3 -B "$d/factors.py"
python3 -B "$d/embed.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Counts.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

* [Feature reconstruction](factors.py) uses doubled integer weights. It covers every six-vertex reject and perfect matching at six parameter pairs, 493,110 entries. The moving tests place two triangles or two designated paths on two triples and vary all exterior pairings. They check 117,600 entries at eight vertices and 11,907,000 at ten. The ten-vertex test has 1,890,000 decreasing crossing counts. These tests offer the full cut list and check the selected coefficients. The size reduction is by hand.
* [Embedding checks](embed.py) test 2,250 additional incidence identities for covers with $b=1,2$ on six vertices. They check 7,768 sparse and 41,832 dense entries at each of two shifts, including columnwise agreement of the added weight. The sparse examples are small cubic graphs. The program checks the reduction and makes no empirical rank estimate.
* [Counts](Counts.lean) checks the size, parity, two-sign charge and sparse excess arithmetic under the stated counting hypotheses. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` across the four declarations. The factorization, list construction, graph reductions and asymptotics are hand arguments. The [external proof status](sources.md) is separate.
