# Pricing one network of cuts and decisions

**REVERSE · reuse · hand reductions.** With $`m=2^k`$ possible ranks, the least size of a network exposing *all* comparisons and decisions is within a factor $2m-1$ of the least possible **maximum** individual size for one common choice of outputs. An arbitrary circuit with $k$ negations supplies even this maximum at its original size. On the other hand a single joint network pays only a linear additive cost to select the answer. This bounds how far simultaneous charging alone can improve the exponent. It leaves room for expensive individual tests forced by the common choice of ranks.

## Fixed comparison

Fix once admissible constants of the [simultaneous construction](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). Use its skeleton order, socket cycles, tuple and unit trees, filler, request matching and cubic core. At each sufficiently large order $v$ use the lexicographically first valid labelled construction with the first core vertex alone charged one, ordering all choices by their ordered incidence lists and labels, before choosing a budget. This is nonuniform. The bounds work for every such choice with the same constants.

There are $P=16v$ port bits on the simple four-regular host. A row picks an address bit per edge and enables just the resulting tuple at each vertex. A column gives an arbitrary two-entry binary table per edge, enabling each tuple for which the four addressed bits sum modulo two to the vertex charge. Let $U$ consist of all supersets of rows and $V$ of all subsets of columns. A row below a column would count every selected edge bit twice against odd charge. Require exact deterministic acceptance on $U$, rejection on $V$ and arbitrary values elsewhere. Pay once per physical binary AND, binary OR and unary NOT gate including negated inputs and every producer. Wires, constants, inputs, fan-out and depth are free. Let $`C_k`$ minimize total size using at most $k$ NOTs and $`K_a(P)`$ minimize NOTs at total size at most $`P^a`$, with infinity allowed. Logs are binary.

### Three inputs to the lower comparison

Retain the [reviewed hypotheses](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md).

1. The [simultaneous induced packing](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) gives, for each large $n$, one simple graph of constant maximum degree $`\Delta`$ with disjoint induced $t$-vertex expanders of expansion at least $`h\gt0`$ covering at least $`\rho n`$ vertices for each integer $`\lceil\log n\rceil\le t\le n`$. Both constants are fixed and positive.
2. McGuire's [full Index lifting](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/RectangleLower.lean#L10-L19) at the [fixed alphabet](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/AllDegrees.lean#L23-L30) $`q=2^{32784}`$ gives a rational polynomial-calculus derivation of one of degree at most $`d=256\lceil\log(2s)\rceil`$ from a size $s$ binary rectangle DAG on the full odd-charge product. Count all physical nodes including sinks, with child covers, overlap, enlargement and reuse allowed.
3. The [connected Tseitin degree theorem](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/TseitinPC.lean#L74-L83) excludes this derivation on a simple connected source of order at least four when every set in the inclusive middle third has more than $3d$ boundary edges.

The conditional bound from that proof is $`\log(2C_k+1)\ge c(\log v+v/2^k)`$ with a fixed $`c\gt0`$. I use its proof and review as inputs, without rebuilding the external release. The following conversions use none of these three premises.

## Joint and maximum costs

For any two required sets of words, choose increasing functions $`B_1,\ldots,B_{m-1}`$ nested in decreasing order of values, with $`B_0=1`$ and $`B_m=0`$. Set $`r=\sum_{i=1}^{m-1}B_i`$, so $`B_i=[r\ge i]`$. Empty ranks are allowed. Choose arbitrary increasing $`D_0,\ldots,D_{m-1}`$ subject only to $`D_{r(x)}(x)`$ answering correctly on required words. The decisions need no mutual order and may be wrong at every other rank.

* $`J_m`$ minimizes the size of a **single** monotone DAG exposing these outputs, optimizing the functions as well as the wiring.
* $`H_m`$ minimizes, over the same valid choices, the **maximum** of the individual minimum monotone sizes for their $2m-1$ outputs. These functions must all work together, even though their individual implementations may differ.

These are finite minima for the present promise. For any such joint network we can take each output cone. Conversely a disjoint union of minimum circuits for a minimizer of the maximum suffices. Thus

```math
H_m\le J_m\le(2m-1)H_m. \qquad (1)
```

In particular a sum of separately minimized prices gives no converse lower bound. If normalized cuts are wanted, $`A_i=B_{i+1}\lor(B_i\land D_i)`$ interlace the $B$ cuts and $`\sum_i A_i-\sum_{i=1}^{m-1}B_i=D_r`$ pointwise, for at most $2m$ extra gates. This is the [nested count construction](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md#forward-implication-with-a-cut-for-every-count) with free off-rank decisions.

### Open an arbitrary circuit

Suppose the circuit uses $`j\le k`$ unary gates, $b$ binary gates and $s=b+j$. In topological order let $z$ be the string of **inputs** to the NOTs, most significant first. As the external word increases, the first changing producer sees identical earlier NOT outputs and is monotone in the external word. Thus $z$ increases lexicographically. For each proposed string $u$ replace every NOT output by $`1-u_i`$, keeping all binary gates including the producer cones. Let $`p_i^u`$ be the resulting producer and $`D_u`$ the resulting answer. The latter is correct when $z=u$.

The $`2^j`$ frozen DAGs cost at most $`2^j b`$. At a tree node representing a prefix interval $`[\ell,h)`$ of string values, take its midpoint $t$. Given both endpoint cuts, compute

```math
B_t=B_h\lor(B_\ell\land p_i^u), \qquad (2)
```

where $i$ is the next bit and $u$ any leaf of this subtree. Below and above the interval the endpoints force the right result. Within the interval all earlier bits agree, so this producer is the actual next bit. Start at endpoints one and zero. All cuts together cost at most $`2(2^j-1)`$ further gates. No recomputation of the producers is needed. Padding higher ranks by zeros gives, for $`m=2^k`$,

```math
J_m\le 2^j b+2(2^j-1)\le m s+2(m-1). \qquad (3)
```

For **one** cut $`[z\ge u]`$ the [host comparator](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate) costs even less. From tail one go backwards, taking OR with $`p_i^u`$ at a zero of $u$ and AND at a one. Equal bits pass the tail and the first unequal bit decides. The cost is at most $b+j$ and each $`D_u`$ costs at most $b$. This proves $`H_{2^k}\le C_k`$.

### Select one decision

For $m$ leaves use a binary tree splitting consecutive intervals as evenly as possible, with depth at most $`\lceil\log m\rceil`$. Give the root flag one. At a depth with $d$ internal nodes form the OR of their flags ANDed with their split cuts. It is the live node's right turn if there is a live internal node. Keep these $d$ terms as the right flags. Use a single NOT of the OR and AND its result with each of the $d$ parent flags to get the left flags. Finished leaves retain their flags. A depth costs at most $3d$ gates including that NOT. The unique live path ends at rank $r$. OR the $m$ leaf flags ANDed with their decisions for at most $2m-1$ gates. For $m=1$ output the decision directly. Thus

```math
C_{\lceil\log m\rceil}\le J_m+6(m-1). \qquad (4)
```

This is a selector using the [shared inversion idea of Fischer](https://doi.org/10.1007/3-540-07407-4_9). It works even when a cut or decision is an internal wire of many others. All implications include $k=0$.

## What a lower bound must overcome

First use the $`P^8`$ cap. For $`k\le\lceil\log P\rceil`$ we have $`m=2^k\lt 2P`$. At $m=o(P)$ a qualifying separator supplies $`H_m\le P^8`$ and $`J_m\le P^9`$ eventually. Throughout the larger range (3) gives $`J_m\le 2P^9+4P`$. A lower bound exceeding $`mP^8+2(m-1)`$ would exclude that separator by (3). A bound exceeding just $`P^8`$ leaves a loss in that argument. Conversely $`H_m\le P^7`$ suffices for a separator at cap eight when $m=o(P)$.

By the reviewed inequality and the supervisor's [grouped rank control](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md), the current comparison on the **full** promise at all sufficiently large orders is

```math
\log P-\log\log P-O(1)\le K_8(P)\le\lceil\log P\rceil-5.
```

Here the upper bound is an unreviewed construction. It groups connected sets of size five through twenty-one, uses the sum of affine dimensions of the feasible boundary lists of total range at most $12v/5$, and selects one interval of five ranks before the recursive computation. It costs $`O(P^7)`$ and uses at most $`\lceil\log\lceil v/2\rceil\rceil`$ NOTs. Exposing every decision separately this way costs $`O(P^8)`$, which alone does not certify the exact cap. For a control with the original total port weight, the [width construction](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget) gives joint size $`O_L(P^{L+3})`$ at fixed width $L$, hence width four fits. Selecting once and sharing also gives width five for the ordinary circuit. Ignore weights below $v$ by a monotone guard, with those words assigned rank zero. The remaining $15v+1$ weights need at most $`\lceil(15v+1)/L\rceil`$ decisions.

For any fixed $`a\gt1`$ use $a,a+1,a-1$ in the forward joint, worst-case degree and sufficient maximum tests above. For $`a\le1`$ the reviewed port sensitivity forces at least $P-1$ binary gates and the conditional lower bound forces more than one NOT eventually, so the cap fails. For fixed $a$ in general the conditional lower comparison remains $`\log P-\log\log P-O_a(1)`$. Each fixed $`L\ge1`$ with $`L+2\lt a`$ gives the grouped upper bound $`\lceil\log\lceil(12v/5+1)/L\rceil\rceil`$ by the same selector. No subsequence or degree varying with the order enters these comparisons.

In particular for $`m\le 2P`$ polynomial affordability of $`J_m`$ is **equivalent** to polynomial affordability of $`H_m`$ on any given size sequence. If one needs superpolynomial joint cost, some individual output of each candidate list must itself have superpolynomial cost in the corresponding minimum-maximum sense. No bound here makes that output a single surviving host restriction. Whether a compatible list with a small maximum exists is still the question.
