# Removing the covered words from the lower-bound question

**REVERSE · reuse · structural reduction.** This compares the two **full** closures with a residual problem on the very same port bits. It does not claim that the residual problem is easy. Use the [fixed family and exact model](rank.md#fixed-comparison). The construction here needs no lifting or packing theorem. Keep the [three premises](rank.md#three-inputs-to-the-lower-comparison) for the lower comparisons in the other notes.

Fix $`\ell=\log P`$ and $`R=\lceil(\log\ell)^2\rceil`$. Take $`Y_0=V_R`$ from [the radius test](host.md#one-test-for-all-bounded-radius-placements). Choose any fixed partition $`\Pi`$ into parts of order $`O(\ell)`$, for instance [the hard packing](host.md#a-sharp-comparison-with-both-kinds-of-overlap) for cap eight. Let $`X_0=U_\Pi`$. Choose it once across comparisons. Equally one may take the union of $`P^{o(1)}`$ such positive tests with different partitions and fixed crossing addresses. Use the same width in their disjoint sorts and OR the answers at each rank. One may also take $`X_0`$ empty. Set

```math
X_*=U\setminus X_0,\qquad Y_*=V\setminus Y_0.
```

In words, the residual positives contain no addressed row of the tested types. The residual negatives have **no** witness with an odd component fitting in any ball of radius $R$. These are residual sets of words. Taking their order closures again would change the question. There is no oracle specifying which part a word is in.

## Joint ranks add

Consider two joint networks with $`m_1,m_2`$ ranks and actual selected outputs $`F_1,F_2`$ everywhere on the cube. Their interlaced lists of [cuts](rank.md#joint-and-maximum-costs) have populations $`2r_i+F_i`$ from the $A$ and internal $B$ bits combined. Indeed exactly $`r_i`$ decisions are forced high by the next cut, the current one is unconstrained and later ones are forced low. Take $`r=r_1+r_2`$. Sort the internal $B$ bits together for the new cuts. Sort both interlaced lists together as well. On rank $r$, the threshold at $2r+2$ gives AND and that at $2r+1$ gives OR. Thus each composition needs

```math
m_1+m_2-1\ \text{ ranks and }\ O((m_1+m_2)\log^2(2+m_1+m_2))\ \text{ additional binary gates}.
\qquad (1)
```

This is a joint implementation even when the two ranks bear no relation. Each input network's old gates are retained once.

Let $`L_+`$ separate $`(X_0,V)`$, let $`L_-`$ separate $`(U,Y_0)`$ and let $`F_*`$ answer only $`(X_*,Y_*)`$. Use

```math
F=L_+\lor(L_-\land F_*). \qquad (2)
```

On every positive $`L_-`$ is true, and either $`L_+`$ or $`F_*`$ is true. On every negative $`L_+`$ is false, and either $`L_-`$ or $`F_*`$ is false. In particular even an arbitrary answer by $`F_*`$ outside its promise is safe.

At cap **$`P^8`$** one may choose the local widths with enough slack for both local networks to cost $`o(P^8)`$. Their total number of ranks is $`O(P(1+R)/\ell)`$. For $m=O(P)$ this gives

```math
J_m(X_*,Y_*)\le J_m(U,V),\qquad
J_{m+d}(U,V)\le J_m(X_*,Y_*)+o(P^8),
\qquad d=O\left(\frac{P(1+R)}{\ell}\right).
\qquad (3)
```

Here $d$ is the sum of the two local rank counts minus two. For **any** fixed $`a\gt1`$ the same comparison holds with $`o(P^a)`$, by adjusting the fixed constants in the local widths. The extra ranks are $`o(P/\ell^\beta)`$ for every fixed $`\beta\lt1`$. The additive size term matters if a putative optimal residual DAG already exhausts the exact cap. For example any fixed fractional headroom suffices at the same exponent.

If desired, for $`a\gt3`$ enlarge $`Y_0`$ by all negatives rejected by the [one-NOT uniqueness test](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation), in particular every raw column and all words obtained by at most three deletions per vertex. Its $`O(P^3)`$ price stays of that order after opening its two settings. Use AND in (1). The [damaged independent set](host.md#where-these-tests-fail) remains outside this enlarged set. This option is unnecessary for (3).

## Arbitrary circuits with arbitrarily small fixed degree loss

A direct detour through all frozen settings in [the conversion](rank.md#open-an-arbitrary-circuit) can lose one full degree. A shorter detour suffices when combining a constant number of independent computations. The following holds for arbitrary serial dependencies **within** each circuit.

Take $`D\ge2`$ circuits on the same input, with total size $s$ and at most $k$ NOTs **each**. They can all be evaluated on the entire cube in one circuit with, for any positive integer $g$,

```math
\begin{aligned}
\#\mathrm{NOT}&\le k+g\lceil\log D\rceil,\\[0pt]
\mathrm{size}&\le O_D\big(2^b s+g4^b\big),\qquad b=\lceil k/g\rceil .
\end{aligned} \qquad (4)
```

The size includes all unary gates. A fixed AND/OR combination of the returned bits costs its additional binary gates. There is no requirement that the original outputs be increasing.

1. Split the $k$ ordered NOT positions into $g$ consecutive blocks of widths $`b_j\le b`$ summing to $k$, using dummy positions only at the end for a shorter computation. Cut each original topological list just after the last actual NOT of each block. Trailing binary gates may be evaluated at the very end. Retain all earlier actual binary and unary outputs with free fan-out.
2. In block $j$ treat those earlier outputs as additional input wires. Use the [prefix construction](rank.md#open-an-arbitrary-circuit) within each current segment, exposing only the cuts of the string of inputs to its NOTs. There are $`m_i=2^{u_i}`$ possible ranks for stream $i$ with $`u_i\le b_j`$ actual NOTs. Its producer gates are replicated at most $`m_i`$ times, plus at most $`2(m_i-1)`$ prefix gates. When $`u_i=0`$ its rank is just zero. No order between the true values of earlier wires is needed. The construction is exact for every assignment to them.
3. Sum the resulting ranks $`r_i`$ by counting their internal cuts. For each stream also count all cuts except its own. Simple prefix threshold tables for all these counts cost $`O_D(4^{b_j})`$. Use the [balanced selector](rank.md#select-one-decision) to get flags $`E_t`$ for the exact total $`t=\sum_i r_i`$. There are $`1+\sum_i(m_i-1)\le D2^{b_j}`$ possibilities, so this costs at most $`b_j+\lceil\log D\rceil`$ NOTs. All other gates in the block are binary.
4. For each possible individual value $p$ construct its flag by

```math
[r_i\ge p]\ \land\space
\bigvee_t\left(E_t\land
\left[\sum_{h\ne i}r_h\ge t-p\right]\right).
\qquad (5)
```

At the selected total the second inequality says $`r_i\le p`$, even if $t-p$ is negative and the threshold is constant true. Thus these are exact flags. OR the flags whose indicated producer bit is zero to recover each actual NOT output. All flags and outputs together cost $`O_D(4^{b_j})`$ further gates. Replay the original binary gates of the block **once** with the recovered NOT outputs to keep every intermediate wire available to later blocks. This handles arbitrary long-range reuse and bypasses. The frozen copies are earlier in the new circuit, so there is no cycle. Induction on blocks proves the promised exactness and summing the costs gives (4).

## Consequence for the requested lower bound

Write $`K_a^*(P)=K_a(P;X_*,Y_*)`$. For every fixed $`1\lt a'\lt8`$, at all sufficiently large orders,

```math
K_8^*(P)\le K_8(P)\le
\max\{K_{a'}^*(P),\ \ell-\log\ell+\log(1+R)+O_{a'}(1)\}
+O_{a'}(1). \qquad (6)
```

Use the base sets for this statement. For the enlarged negative set take $`a'\gt3`$. To prove the second inequality take circuits for (2) at cap $`P^{a'}`$ and apply (4) with $D=3$. It suffices to consider a residual budget at most $`\lceil\ell\rceil`$, since the [full upper control](rank.md#what-a-lower-bound-must-overcome) at eight is smaller. The local budgets meet that range eventually. Choose $g$ fixed with $`1/g\lt 8-a'`$ and $`2/g\lt8`$. Then the whole size is $`O_g(P^{a'+1/g}+P^{2/g})=o(P^8)`$. The selector and any additional binary output gates fit. For example $a'=31/4$ and $g=5$ give exponent $159/20$ and at most ten extra NOTs beyond the larger budget.

For general fixed $`1\lt a'\lt a`$ use $`1/g\lt a-a'`$ and $`2/g\lt a`$. Without a separate full upper control at small $a$ the upper implication is stated for residual budgets at most $`\lceil\ell\rceil`$. This suffices for the lower-bound transfer. For every fixed $`\beta\lt1`$ the local term in (6) lies below $`\ell-\beta\log\ell`$ by a quantity tending to infinity. Thus a full lower bound of the requested form at $a$ forces the same form on the residual tests at every such $a'$ with a possibly changed additive constant. Conversely a residual lower bound at $a$ immediately holds on the full promise at that same cap. In particular for the assertion at **every fixed exponent above one** the two lower questions are equivalent. The forward transfer for one particular cap has the indicated slack. Every construction and implication is pointwise in sufficiently large $P$ and so respects a specified subsequence as well.

This separates the cost of simultaneously repairing all the local products from the open lower bound. To improve the coefficient it is necessary to handle an obstruction that still exists on the residual sets. No assertion here forces a particular rank choice, monotone extension, producer, or way of combining the residual words.
