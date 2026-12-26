# What changes on reversing the translation or adding cells?

Use the [test space and cost convention](transfer.md#test-space-and-costs), with $`b=n^2-w\gt n`$ the weight threshold, and always the one majority continuation $`H_*`$. The statements concern conversion costs for this continuation. No claim here compares the optimal costs of repairs with and without additions.

## Can one implement a supplied marker?

To use an arbitrary local-oracle circuit it suffices to implement one admissible interpretation of each marker, sharing each resulting bit. For a replacement by $`H_*(x\cap M,1)`$ on a rectangle $`S\times T\subseteq U\times V`$, put $`M_0=\bigcup_{\pi\in S}\pi`$. The exact criterion is

```math
|X\cap M_0|\lt b\quad\text{for every }X\in T.
```

Every $`\pi\in S`$ must survive, forcing $`M_0\subseteq M`$. The negative data cannot have a matching, so each must be below threshold. This also suffices by taking $`M=M_0`$. Locality gives no such guarantee.

For a quantitative obstruction take $S$ to be all permutations using cell $(1,1)$ and $T=V$. This single marker has incidence one and locality $1/n$. Its minimum mask has $`1+(n-1)^2`$ entries. If $`w\ge u+2(n-1)`$ then even after deleting the $u$ holes of any negative the query meets threshold. Hence no such fixed-mask implementation exists.

**Conditional obstruction even with adaptive subgraph calls.** Suppose a positive DAG using $A$ gates and $q$ calls to $`H_*`$ on subgraphs implements this marker, with data contained in the input on all executions as in [the recipient's interface](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#interface-and-cost). For each possible column of the first row's partner, permute that column to position one and run a copy. OR the $n$ answers. Relabeling preserves the negative family and the same $`H_*`$ is used throughout. Every permutation passes one copy and every negative fails them all. The cost is at most $n(A+q)+n-1$. Thus in the range of [RESIDUAL's candidate bound (1)](https://github.com/amcnamara/research-complexity/blob/cef87522689c0e09f50c4f1655518a6194c8d03d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-subgraphs/subgraphs.md#bounds),

```math
200\le k\le n^{1/16},\quad 64kn\ln n\le w\lt n^2-n
\quad\Longrightarrow\quad
n(A+q)+n-1\gt n^{k/200}
```

for large $n$, **assuming that bound**. For growing $k$ this rules out a general polynomial implementation of even this one low-locality marker under those hypotheses. The numerical separation inherits that proof's review status. The relabeling reduction and single-mask obstruction are elementary.

## Changing the query promise

The successor `neg-residual-additions` asks about a per-execution allowance of new cells. Denote this allowance by $r$ to distinguish it from the threshold $b$. Without any subgraph guarantee, freeze actual traces and separate the two orientations in which the votes $`g_i=g(y_i)`$ and $`z_i`$ disagree.

| Marker | Original pair $`(g_i,z_i)`$ | Force on a positive | Force on a negative |
|---|---|---|---|
| $`a_i`$ | $(0,1)$ | one if $`P(y_i)=1`$ | zero if $`P(y_i)=0`$ |
| $`c_i`$ | $(1,0)$ | one if $`P(y_i)=1`$ | zero if $`P(y_i)=0`$ |

There is no obligation at a different pair for the indicated marker. In the positive DAG use

```math
(\widehat g_i\land\widehat z_i)\lor
(\widehat z_i\land a_i)\lor(\widehat g_i\land c_i),
\qquad \widehat g_i=g(\widehat y_i).
```

To prove direction, first evaluate at the original $`g_i,z_i`$ with arbitrary admissible marker values. Agreement of the votes fixes the answer. Disagreement selects exactly the corresponding marker and hence preserves a required one or zero. Monotonicity extends the inequality to translated arguments in topological order. Charge at most $N+2+A+q(2Nb+7)$ nodes including sources, using a prefix threshold table and five ordinary gates per reply. Positive incidence is at most $q$ because the two orientations at a given site are exclusive. Locality is the measure of the union of the two families of rectangles. Merging the orientations into one source can add cross pairs. Simply replacing each whole reply by one marker on its actual positive ones and negative zeros would cost at most $N+2+A+q$ nodes but can charge pairs even where both votes agree.

### When a single gated marker still works

If all actual positive tuples are below threshold, in particular if $`n+r\lt b`$, use just $`\widehat z_i\land a_i`$ at every call. Each required positive one still forces $`a_i`$. A negative original zero either has $`z_i=0`$ or has $`z_i=1`$ and $`g_i=P(y_i)=0`$. These cases suffice even if some negative boards can be repaired by additions. A negative with $`z_i=0`$ and $`g_i=P(y_i)=1`$ has original value one and replacement zero at the original control. The directed comparison permits this change. The cost returns to $N+2+A+2q$ without any threshold computation. If $`n+r\ge b`$, a permutation completed with enough extra cells to reach threshold can give a positive one at control zero, breaking this simplification.

For the receiver's proposed shape with $k$ restricted rows and $k-h$ available columns, any matching needs at least $h$ new cells, one for each missing partner. If $`h\gt r`$, no negative can be repaired, so $`V_i`$ again requires only a true control and a failed threshold. On a permutation, any different perfect matching has at least two edges outside the original one. With $r=1$, success still requires retaining the entire permutation. With $r=2$, swapping the partners of two rows while dropping their original cells is a concrete failure of that identity. These facts change the traces defining the rectangles. They do not by themselves bound union or incidence.

### A sufficient fixed-mask condition with additions

Suppose $`n+r\lt b`$, each query contains $`x\cap M_i`$ and has at most $r$ further cells **relative to that intersection**. Those cells may depend on the actual trace. Consider any negative shape of hole count $`u\le w`$. A nonempty $`V_i`$ for $`a_i`$ still implies $`v_i=|[n]^2\setminus M_i|\gt w-u`$. On the positive side a matching uses at least $n-r$ original masked edges, so $`U_i`$ requires $`Z_i=|\pi\setminus M_i|\le r`$.

Here is a direct estimate from [the fixed-set avoidance exponent](https://github.com/amcnamara/research-complexity/blob/a94ac4a2a68179d0e0d20c14c3dc001ce4f541b2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-055058-masks.md#how-often-can-a-sparse-mask-keep-a-permutation). Retain each mask hole independently with probability $t$ in a counting argument only. The probability a random permutation avoids the retained set equals $`\mathbb E(1-t)^{Z_i}`$. Conditioning first on that set and using the exponent $`\lambda_n`$ gives, for $`0\le t\lt1`$,

```math
\Pr[Z_i\le r]\le (1-t)^{-r}
  \left(1-t(1-e^{-\lambda_n/n})\right)^{v_i}
\le (1-t)^{-r} e^{-t c_i'},
\qquad c_i'=v_i(1-e^{-\lambda_n/n}).
```

For $`0\lt r\lt c_i'`$ take $`t=1-r/c_i'`$ to obtain $`\exp(-c_i'+r+r\ln(c_i'/r))`$. At zero take the limit, and for $`r\ge c_i'`$ use one. With $`c=(w-u+1)(1-e^{-\lambda_n/n})`$ and $r=o(c)$ this bounds the union by $`q\exp(-(1-o(1))c)`$ as $c$ grows. One can again use a single exception marker. For $`v_i\le w-u`$ return the control, otherwise zero, with exceptions on positives having $`Z_i\le r`$ at some latter site. The replacement direction follows just as for [fixed masks](transfer.md#fixed-masks). Pointwise success of a law is preserved by the directed construction per draw. For masks charged with multiplicity the union estimate averages linearly in the number of calls.

A bound only on $`|y_i\setminus x|`$ permits restoring arbitrarily many of the input cells omitted by $`M_i`$. For example $`y_i=x`$ with $`M_i`$ empty has no additions relative to $x$. Thus the displayed tail bound is for the stronger menu condition. It supplies no automatic estimate in the successor's unrestricted choice of subgraphs.
