# Paying separately for strict comparisons and the surviving cut problem

Keep [the control costs](batch.md) and the hypotheses of its lower direction, in particular the selector simplex and box bounds. For a gate budget $G$ with $R$ ties reserved write

```math
C(G,R)=\sum_{j=0}^{G-R}2^j\binom Gj .
```

Use $`Q(b)`$ for the least all-real cost of the single output

```math
\max_{1\le i\le b}\big(c_i+h_{B_b}(a_i,W)\big) ,                               \qquad (1)
```

where $`B_b`$ is the complete McCormick body, unary vectors $`a_i`$ and offsets are arbitrary, and all selectors share the same arbitrary signed pair prices $W$. In particular $`A(b)\le Q(b)`$ by the right-side restriction in [the cut comparison](batch.md#lower-direction).

## Same price, disjoint gates

For any graph of cost $G$ passing those tests, and any matching with $m$ matched selectors,

```math
(b!)^{b-m}((b-1)!)^m\ \le\ C(G,A(b)).                                        \qquad (2)
```

For the specified full control the right side can be replaced by $`C(G,Q(b))`$. In the other direction

```math
G_K(b)\le 2Q(b)+O(b^2).
```

Indeed the forced-label bonuses of [the upper comparison](batch.md#upper-direction) give one call to (1) per side and the remaining maximum of the empty branches. Thus for the control we can also compare the two costs at **identical** parameter, without assuming regularity under dilation.

To prove (2), take the directional graph at the primary price. For each selector independently choose a total order of the left labels, putting its matched label first whenever present. Expose with the following price, summing over all unordered left pairs.

```math
\sum_{\{u,v\}}\left(g_{uv}-\sum_i g_{i,\mathrm{later}_i(u,v)}\right).
```

Each term is nonpositive by overlap. At a true word the price vanishes exactly when the left set is a prefix of its selector order. The full-right true words include every such prefix containing the matched label, or all prefixes if unmatched. They distinguish any two different orders, since the chain of prefix sets determines the order. Yet every true right subset with left set $`S_i`$ still wins, including the case of no left match.

Different exposed faces require different ternary gate patterns, with entries strict first, strict second and tied. Indeed fixing all entries defines a relatively open polyhedral region on which the graph is affine. Between two points of that region one can extend the line a little past each while preserving all entries. A linear score attaining the support at either point must agree at the other by affine extrapolation and domination. Thus the set of winners agrees. This proof uses signs, without any generic resolution of the ties being counted.

At each order price the remaining ties alone must support the new exposed face, by one more directional derivative. This face retains (2) of [the scalar comparison](batch.md) and overlap, and **all** the right witnesses for the lower direction there. Thus at least $`A(b)`$ gates tie. For the specified $K$, all free right McCormick branches survive in full, since their left bits are $`S_i`$. Projecting to selector singles, selector-right entries and right pairs gives exactly the hull for (1), since the other branches add only empty or full right data already included. Hence at least $`Q(b)`$ gates tie in that case. Counting the possible sets and signs of the remaining strict gates gives (2), since the primary graph has at most $G$ labels.

In particular at $`G=O(b^2\log b)`$ this forces $`G-A(b)=\Omega(b^2\log b)`$, or $`G-Q(b)=\Omega(b^2\log b)`$ for the control. Otherwise the log of the binomial sum is $`o(b^2\log b)`$ on a subsequence, whereas the left log is $`(1-o(1))b^2\log b`$. Even for any polynomial $G$ the gap is $`\Omega(b^2)`$ by $`C(G,R)\le(1+2G)^{G-R}`$ for $`G\ge1`$. These are additive necessary costs, with no assumption of a disjoint architecture. They do not add such gaps over distinct primary prices.

## Inside the scalar cut problem

Let $A(s,n)$ denote the same cut output with $s$ scenarios on $n$ internal labels, so $`A(b)=A(b,b)`$. For $n=0$ the output is the largest offset. Every circuit of cost $G$ for this scalar problem satisfies for $`1\le k\le n`$

```math
(k!)^s\ \le\ C(G,A(s,n-k)).                                               \qquad (3)
```

On $k$ labels take unit capacity in both directions of every pair. In each scenario prescribe an arbitrary order of those labels. Each earlier-later pair contributes $+1$ to the unary coefficient of the earlier label and $-1$ to that of the later one. For net coefficient $a$ use source and sink capacities $`1+[a]_+,1+[-a]_+`$ and add the source capacity to the offset. All other capacities are zero. At bits $x,y$ of an earlier and later label the contribution is

```math
x-y-|x-y|=-2(1-x)y .
```

The winning cuts in each scenario are precisely prefixes with arbitrary remaining bits. All scenarios tie. Thus the maximizing scenario-cut pairs distinguish the orders. All constrained capacities have identical zero patterns across the tests, so the extrapolation argument remains within the valid domain. On the tied gates differentiate in the directions of the unused labels' internal and terminal data, with arbitrary offset increments. These are feasible one-sided perturbations. Every remaining cut is available in every scenario. The derivative must give exactly the smaller problem in (3). This proves the bound, including for circuits with biases.

For example $`G\ge s\log_3(n!)`$ follows already at $k=n$. The common internal graph in this test is fixed in advance. Iterating the resulting losses on blocks of disjoint labels does not give a super-counting result by this estimate, since the sum of the block log factorials is at most $`\log(n!)`$. An improvement would need to account for interactions across those restrictions or otherwise increase the required cost.

[Orders.lean](Orders.lean) checks the face extrapolation, orientation identity and terminal offset, with only `propext`, `Classical.choice` and `Quot.sound`. [orders.py](orders.py) checks 216, 8 and 24 distinct faces for three matching patterns on three labels, retaining the full set of 36 right projections in each, and 50,362 binary scores through six ordered labels. The face and resource accounting is by hand.
