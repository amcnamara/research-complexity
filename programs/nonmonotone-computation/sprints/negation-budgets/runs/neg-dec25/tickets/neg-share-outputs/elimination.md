# What exposing shared outputs changes in a signed identity

Take all tournaments on $`n\ge3`$ labeled vertices, with one independent Boolean comparison per unordered pair. A deterministic nonuniform DAG computes $g$ bits $`h(x)`$. Count every distinct binary AND, OR and unary NOT once, including input complements. Constants, wires and fan-out are free. Require polynomial total DAG size. There is no tape. For arbitrary real coefficients consider

```math
F(x,y)=\sum_i c_i W_i(x) A_i(y),\qquad
|1-F(x,h(x))|\le\epsilon\quad\text{for every }x. \qquad (1)
```

Each $`W_i`$ is a conjunction of raw literals fixing every win of one vertex or all three edges of an oriented cycle of length three, with any extra comparisons. Each $`A_i`$ is any conjunction of output literals of either polarity. Empty extra tests are allowed. Merge duplicates, suppress repetitions and discard contradictions. Charge support $T$ and absolute mass $`M=\sum_i|c_i|`$ separately, in addition to preprocessing. The claim is about the sum alone. We need neither an answer tag nor just one summand firing. The $g$ outputs are shared by the entire list. Granting any function $h$ for free is a further relaxation.

Write $`C_0(n,\epsilon)`$ for the infimum of either cost with no helpers, always tracking the same cost on both sides. The exact inputs used here are the [support restriction bound](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md) and [reviewed real mass bound](https://github.com/amcnamara/research-complexity/blob/3ea46ef2d1480e6d754ac92f6c79df35fd3e2c9f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen/review.md). With $`L=\log_2 n`$ they give, respectively,

```math
\log_2 T_0(n,0)\ge L^2/4-O(L^{3/2}),\qquad
\log_2 M_0(n,0)\ge L^2/2-O(L\log L). \qquad (2)
```

The [reviewed upper construction](https://github.com/amcnamara/research-complexity/blob/56464b631f16faf61c752bee85b0ce4d15356ea7/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) costs $`2^{L^2/2+O(L)}`$ for both simultaneously. Separately, [the uniform-error theorem](https://github.com/amcnamara/research-complexity/blob/150524b8f2e26ccc14fed58822e53d323ee8a09f/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error/result.md) and [its review](https://github.com/amcnamara/research-complexity/blob/6cc19c7b636334ebc47c44d2caac9c798dd56303/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md) give superpolynomial cost for each fixed $`\epsilon\lt 1`$, including $`1/3`$. The estimates in (2) are used only at zero error.

## Eliminate a finite alphabet at zero error

Allow even a free arbitrary label in a set of size $a$, where one may take $`a=|\mathop{\mathrm{im}} h|\le 2^g`$. Freeze the outputs at $y$ to get $`F_y`$. For any fixed label, dropping the output tests from the surviving terms gives a legitimate raw list with each cost at most the old cost. Define

```math
G(x)=1-\prod_y (1-F_y(x)).
```

At zero error one factor vanishes on every input. Expand the product. The empty selection cancels and every other product still forces a genuine raw violation, or vanishes by contradiction. With $`C_y`$ denoting the cost on that slice, term counting for support and the triangle inequality for mass give

```math
1+C_0(n,0)\le \prod_y(1+C_y)\le (1+C)^a . \qquad (3)
```

No bound on coefficient size was used to count support. The product can be taken over any subcollection of slices that between them attain equality everywhere. In particular one output bit leaves both costs quasipolynomial, with lower leading constants $`1/8`$ for log support and $`1/4`$ for log mass. Polynomial cost for **either** requires $`2^g=\Omega(\log n)`$, hence $`g\ge\log_2\log_2 n-O(1)`$. This remains true with free, input-dependent labels.

If all $y$ are independently legal on every $x$, freeze just one word. This gives the original bound with **no loss**, at any error, regardless of preprocessing or the number of bits. Ignoring the outputs attains the original infimum.

At positive error the product has residual at most $`\epsilon B^{a-1}`$ if all other residuals are bounded by $B$. For fixed $a$ and fixed $`\epsilon B^{a-1}\lt 1`$, the same argument with that new error on the left still precludes polynomial cost. Nothing in (1) bounds $B$. As a direct test take a slice selected only on tournaments with a winner, and use $`2/3`$ times the sum of stars there. On a transitive input the residual is $`1/3`$. In the other slice use the exact raw list and add $D$ times the sum of stars. This works on every winnerless tournament. The residual product at the transitive input is $`-D/3`$ for arbitrary $D$. This is a test of the elimination rule, with no efficiency assertion for the second slice.

## A paid alphabet of size at most the number of vertices

Number vertices from one. Write $`P_j`$ for the conjunction saying that $j$ beats every earlier vertex. Expose just the binary index $j$ of the **last** true record $`P_j`$, using $`g=\lceil\log_2 n\rceil`$ bits to encode $`j-1`$. Compute all records by column conjunctions, a suffix of negated records to detect the last, and OR the selected positions for each digit. This costs $`O(n^2)`$ gates including complements. This uses the first step of [the binary selector](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md). No full triangle index is needed.

Use all bare stars. For each $`j\lt h`$ and $`k\lt h`$ distinct from $j$, gate one raw column by the code of $j$. Require $`P_j`$, require $h$ to be the **first** later vertex beating $j$, and $k$ to be the **first** earlier vertex beating $h$. These conditions are all conjunctions of literals. In particular $j$ beats $k$ by $`P_j`$ or the first condition on $h$. If there is a later upset then $`P_h=0`$, so $k$ exists. If there is none, $j$ wins. Hence exactly one raw witness fires on the graph, with coefficient one. There are $`n+\sum_{h=3}^n(h-1)(h-2)=n+2\binom n3`$ terms.

This is optimal even with unlimited free helper labels. Each star alone is realized by a transitive order with that winner. Each oriented triangle alone is realized by placing it above an ordered tail. A term can meet at most one of these private inputs because of its required raw literals. Thus for every $`\epsilon\lt 1`$ support is at least the displayed count and mass at least $`1-\epsilon`$ times that count. Scaling all the coefficients by $`1-\epsilon`$ attains both. In particular graph consistency can change the conversion even at zero error. A pointwise signed identity still need not give a one-hot circuit in general.
