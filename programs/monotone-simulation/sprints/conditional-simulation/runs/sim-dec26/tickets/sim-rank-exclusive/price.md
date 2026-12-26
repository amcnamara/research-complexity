# Comparison pool and conditional receiver

Use the exact nonuniform basis of binary AND and OR and unary NOT, counting input negations. Wires, constants and fan-out are free. Count every shared gate once. Use $`n=\binom v2`$ native labelled edge bits, with constant zero off the native lengths.

## Paying for the whole pool

In [test (5)](proof.md) take the three cutoffs independently for every test and labelled pair. [The positive table construction](tables.md) applies with at most $`t=6`$ bins for all such choices. More generally use any fixed upper bound $t$ on the number of internal degree bins supplying a pair histogram. There are at most $`J=2v^{4t}`$ histograms including the central bit.

For each real pair map with distinct attained values $`u_1\lt\cdots\lt u_l`$ write

```math
f=u_1+\sum_{a=2}^l(u_a-u_{a-1})[f\ge u_a].
```

Use (16) for every upper cut and move all constants into the outer threshold. There are at most $nJ$ Boolean features per comparison. A nonnegative weighted threshold on $m$ features costs at most $`B(m)=P(m)(m+P(m)+2)`$ binary gates using a fixed nondecreasing polynomial size bound $P$ from [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). Delete repeated predecessors before binary expansion of each unbounded gate. For real positive weights separate the largest rejected and smallest accepted feature sums on the finite Boolean cube by a strict cutoff. Choose positive rational weights and a rational cutoff with total error below the smaller margin, then clear denominators. Handle constants and zero weights separately.

The internal incidence and avoidance tables are shared across tests. A joint positive price is

```math
S_0=4nv^5+N\big(nJ\cdot256v^{17t+8}+B(nJ)\big).
\qquad (17)
```

In particular one polynomial degree covers the pool for **arbitrary graph-monotone maps of (5)** under a single polynomial bound on $N$. The same conclusion applies to polynomially many separately specified summands per pair by counting them in both the cut budget and feature count. When one cutoff is shared, [the adjacent-threshold argument](adjacent.md) also gives a smaller direct bound. There are at most $`2v^{12}`$ histograms. Use at most $`2^{12}`$ upward closed type sets with a fixed number of gates per label for membership and $`2v^2`$ gates for each population table. Taking an OR of accepted histograms after checking all the corresponding population thresholds is polynomial with no reference to the edge-avoidance tables.

The [profile obstruction](profiles.md) permits even unrestricted maps of the full three degree multisets if graph-monotone. A growing bin count in (17) would no longer give one fixed polynomial. This stronger representation result is independent of the implementation price.

## The remaining cuts and selector

The actual rank cuts $`E_i=[R\ge i]`$ require joint positive price $S$, including any tests used to compute them. For explicitly supplied ORs of $Z$ total conjunctions of at most $b$ tests, $`S_0+(b+1)Z`$ suffices. At fixed $b$ there are at most $`\sum_{i=0}^b\binom Ni`$ distinct terms per cut. Certificates at yes inputs alone do not give a circuit for each exact cut on the cube.

For a [same-length receiver](https://github.com/amcnamara/research-complexity/blob/c96282fde0e31d3c2f4b89f2f1a1432595fe79da/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors/price.md#what-the-restriction-implies-for-the-receiver) **assume** ordinary size $`s_0\le n^A`$ eventually for a fixed $A$. Use $K$ levels, $Q$ raw entries and $D$ raw input occurrences. At weight $j$ a threshold of $j$ on all other bits gives the complement of the omitted bit. Pay $`2n^2+2n(n-1)^2`$ gates for full and omission count tables and $`2(n+1)s_0`$ for positive two-sign copies of the source on all layers. Clip the layer answer to zero below and one above its named weight. Form the OR of enabled clipped answers at each level, mask by its lower cut and raise to one above that level. This costs at most $`2(n+1)+D+2Q+2K`$. The directional inequalities and exact ties give the correct answer at the actual rank. Bisection uses one shared midpoint inversion per depth, at most $`4(K-1)`$ binary gates for masks and splits, then $`2K-1`$ gates for output selection. The resulting budget is

```math
S+D+2Q+2(n+1)s_0+O(n^3+K)
\quad\text{binary gates and at most}\quad
\lceil\log_2 K\rceil\ \text{NOTs}.
\qquad (18)
```

## One retained schedule and the scalar consequence

In [the moving-window construction (4)–(8)](https://github.com/amcnamara/research-complexity/blob/a2d36e03150bfd6efa9d270c546850f27412fe2f/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-laws/windows.md#a-polynomial-number-of-schedules) follow the bins at the anchors of the first $K$ pairs of [list (4)](graph.md#exact-weights), if there are that many pairs. Increasing weights make the anchor bins nondecreasing and place interior bins between their anchors. There is a surviving leaf with at least one retained pair, containing every graph of the designated type at each retained weight. The [retained induction](proof.md#one-response-and-the-rank-induction) uses new indices while spending the original advances, as in [the retained-pairs comparison](https://github.com/amcnamara/research-complexity/blob/6782aa74535cb0831270123addf3395ad043a01a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/retained-pairs.md). Thus even independent choices of rank, pool and guards at different leaves fail under the stated certificate requirements. In a hypothetical successful construction with $L$ leaves of maximum joint positive leaf price $U$, [the gluing calculation](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/price.md#one-actual-surviving-schedule) charges $`2KL(1+\max(2n^2,U))+2K`$ before bisection and output. The exponent must cover all leaves together.

For any exact circuit with $q$ NOTs read their **inputs** in topological order as a binary integer $R$ with the first bit most significant. This is increasing since the earlier negation outputs agree at a first difference on comparable inputs. Suppose each yes of rank $i$ has at most $b$ true tests of the specified form implying $`2R+F\ge2i+1`$ everywhere. Every preserving no then has larger rank. Apply the scheduled theorem directly without a raw guard to obtain

```math
2^q b^2=\Omega(n),\qquad q\ge\log_2 n-2\log_2 b-O(1)
```

in range (6). The short certificates of these odd transcript cuts are the extra premise. The price of the cuts alone does not imply it.
