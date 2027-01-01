# Allowing the target and the translation to share the whole shift

**GROUP · Candidate extension of the [encoding test](cliques.md).** The previous argument needed zero target loss at each single hit. Here neither component has prescribed values. Only their sum must have the two levels in the reviewed grouped bound. The price is a weaker group rate for fixed shift and a charge for the actual negative lift.

Keep the [pair permutahedron addition](group.md#the-test-and-its-cost) $`Q'=Q+MH`$ with arbitrary $Q$. Let $`a'=\mathrm{xc}(Q')`$. As before there are $L$ groups of rows covering the nonempty subsets of $`[m]`$. For each group choose one word $`x_Y`$ and one point $`q_Y\in Q'`$ for every $`Y\subseteq[m]`$. Use any injective encoding into $`v\le m+d`$ varying displayed bits (including varying mode bits), $`d=O(m)`$, with choices independent between groups. Suppose the nonnegative target and negative losses in row $A$ at a mixture of its choice satisfy, for some $`\alpha_A>0`$,

```math
 \frac{G_A(Y)+T_A(q_Y)}{\alpha_A}=\mathbf1_{\{|A\cap Y|=0\}}+\delta_A
 \quad\text{if }|A\cap Y|\le1,\qquad 0\le\delta_A\le\rho-1 .          \qquad (14)
```

Let $`\rho\ge1`$ be fixed. For any fixed integer $`q\ge2`$ take $`h=\lfloor(m-1)/q\rfloor`$. As $m$ grows,

```math
 \ln L+\ln\left(a'+2^{(9/4)(h+d)+o(m)}\right)
 \ \ge\ \frac{h}{\rho}\left(\ln\frac{q}{16\rho}-\frac18\right)-o(m).    \qquad (15)
```

For example choose $`q=\lceil16\rho\exp(4\rho)\rceil`$. At $`d=o(m)`$ and $`\ln(1+a')=o(m)`$ this implies $`\ln L\ge2h`$ eventually. In particular this applies when $`m/\log n\to\infty`$ and the starting negative price is polynomial in $n$. The addition costs $`O(D\log D)`$ per side. It cannot by itself exclude exponential menus at every rate below the grouped threshold. The proof is independent of the positive width, which may already be large. As before, a single encoding for all groups is unnecessary.

## A weighted version of the tight-mask lemma

Let $X$ be a nonempty family of binary words on $v$ positions. A mask $T$ with nonnegative integer pin count $`c_T`$ now has nonnegative weight $`b_T`$. A list with repeats is allowed. Suppose pointwise on $X$,

```math
 \sum_T b_T g\left(c_T+\sum_{i\in T}x_i\right)\le W .
```

Draw the graph joining $i,j$ when $`\sum_{T\supseteq\{i,j\}} b_T\ge\theta`$, where $`\theta>0`$. If $`W/\theta=o(v^2)`$, the conclusion of [the clique lemma](cliques.md#a-combinatorial-lemma-about-tight-masks) holds with the same coefficient $`9/4`$. In detail, for every fixed $`0<\epsilon<1/8`$ one can delete at most $`(9/4)(v-\log_2|X|)+\epsilon v`$ positions leaving fewer than $`\epsilon^2v^2/4`$ edges, for sufficiently large $v$. This is uniform given an upper bound tending to zero for $`W/(\theta v^2)`$.

Here are all changes to [the proof](cliques.md#fixing-variables). Fixings preserve the pointwise hypothesis and the induced graph, since each mask retains its weight and acquires the appropriate fixed count. Expectations in this part use a uniform word from the **current** family.

1. Use $`R=256`$. Before each round, if any remaining mask on $`z\ge R`$ positions has expected loss at most $`z^2/8192`$, fix those positions at a discount. Indeed if at least $`z/16`$ of them are one, the loss is at least $`z^2/2048`$ by the formula for $g$ and $`z/16\ge16`$. At least half the words therefore have at most $`z/16`$ ones on the mask. The number of those strings is at most $`2^{z H_2(1/16)}`$, so fixing one costs at most $`1+z H_2(1/16)<5z/9`$ bits. Repeat until unavailable. The total weighted number of pair incidences on the remaining large masks is then at most $`4096 W`$.
2. Let $`\kappa=\epsilon^2/(8R)`$. Keep $`\delta=\epsilon\kappa/4096`$ and choose $`\eta`$ by the same inequality as before. Set $`\xi=\kappa\delta^R/(128t_0^2)`$ with $`t_0=135`$. The total weighted number of pair incidences from small masks whose probability of violating (5) exceeds $`\xi`$ is at most $`R^2 W/\xi`$, since each violation costs at least one. Hence at most $`(4096+R^2/\xi)W/\theta=o(v^2)`$ edges have no small witness mask with failure probability at most $`\xi`$. If the graph still has at least $`\epsilon^2v^2/4`$ edges, choose such witnesses on at least $`\epsilon^2v^2/8`$ of them. Partition their edges by the size of the remaining set $`P_{ij}`$ as in the unweighted proof. The largest class still has at least $`\kappa v^2`$ edges.
3. Before ordinary coordinate fixings in the round, retain a subfamily of at least half the words on which **each word** fails at most $`2\xi v^2`$ of the chosen edge tests, by averaging. Charge one extra bit for this restriction. Now apply the frequent-coordinate fixing and sampling argument to the lists as chosen. The sampling argument only uses the occurrences in these lists. It leaves at least $`\kappa\delta^p v^2/2`$ marked edges after any allowed deletions. At every subsequent step in this round omit edges whose current conditional failure probability exceeds $`1/(2t_0^2)`$. At most $`4t_0^2\xi v^2\le\kappa\delta^p v^2/32`$ edges are omitted by the per-word bound. There is still positive density. The omitted set may change after every fixing.
4. The selected complete bipartite graph now obeys all its constraints on at least half the current words by the union bound. All its pins are at most two, since each retained edge succeeds on some word. The fixed side and count argument therefore uses one of eight parts in the lower bound on the retained fraction, giving cost at most $`3+(8/15)z\le5z/9`$ for $`z\ge135`$. The same repetition pays for at least $`\kappa v/8`$ discounted coordinates per round. The extra one bit per round in step 3 increases the bound on discounted positions by at most $`(9/4)(8/\kappa)`$, absorbed by the unused part of $`\epsilon v`$ after the ordinary fixings.

This proves the weighted statement. The large threshold on $v$ can depend on $`\epsilon`$. No union bound over the continuum of later mixture choices is used.

## From the common order to low width with a small extra shift

Retain only rows containing 1 and exactly $h$ other labels. In each group the column $`\{1\}`$ has normalized negative loss at most $`\rho-1`$. Take [one permutation](group.md#one-order-for-a-group) by the same decomposition. Now declare a physical label pair significant at row $A$ if its mixture probability is at least $`\alpha_A m^{-3/2}`$. The rank-swap deficit bound is at most $`(\rho-1)(N+1)\alpha_A/M`$, smaller than half this threshold eventually since $`m\le k+2\le n`$. Choose the row $`A_0`$ with the latest significant pair in this order. Every pair significant anywhere in this group of retained rows has probability at least $`\alpha_{A_0}m^{-3/2}/2`$ at the anchor. The assertion is vacuous if none is significant.

Take $X$ to be the distinct hit words for $`A_0`$. For each of its pure masks take the weight in the mixture divided by $`\alpha_{A_0}`$ and the pin count and variable positions among the mask and $`s,1-t`$. Apply the weighted lemma with $`W=\rho-1`$ and $`\theta=m^{-3/2}/2`$, using (14). Here $`m\le v\le m+d`$, and the deficiency is at most $`h+1+d`$ by the [hit count](cliques.md#using-the-lemma-on-one-order). For fixed $`\epsilon`$ the lemma gives a common set $U$ of at most $`(9/4)(h+1+d)+\epsilon v+2`$ positions including the two modes if variable. Every significant pair between varying physical labels outside $U$ lies in the residual graph.

In each row use the normalized mask weights (dividing by that row's scale). A mask using more than $`2\epsilon v`$ positions outside $U$ contains at least $`\epsilon^2v^2`$ insignificant pairs there for large $v$. Indeed the total number of pairs inside those positions exceeds $`(3/2)\epsilon^2v^2`$ while the residual graph has fewer than $`\epsilon^2v^2/4`$ edges. Summing normalized probabilities over the insignificant pairs bounds the total normalized weight of these masks by $`m^{-3/2}/\epsilon^2`$.

Pay for each of these latter masks in full, with a **row constant** extra payment. For $z$ varying positions and pin count $c$ let $j$ count its active varying positions. For $`c\ge1`$,

```math
                  g(c+j)=g(c)+(c-1)j+\binom j2 .
```

For $`c=0`$ use $`g(j)+(z-1)=z-j+\binom j2`$. Here $`z\ge1`$. So constants, literals and pairs suffice at total width $`O(v^2)`$, with an extra normalized row shift between zero and $`v m^{-3/2}/\epsilon^2=o(1)`$. The other masks use only $`2\epsilon v`$ positions outside $U$, so the [indicator argument](cliques.md#using-the-lemma-on-one-order) gives log-base-two width at most $`|U|+(H_2(2\epsilon)+2\epsilon)v`$ for their sum. In the limit first in $m$ and then as $`\epsilon`$ tends to zero, this gives width $`2^{(9/4)(h+d)+o(m)}`$ for the entire normalized target part with extra shift $`o(1)`$. Equivalently use a sequence of fixed tolerances tending to zero, passing to the next one only once the bounds on size and shift hold uniformly. The row corrections are nonnegative and independent of the column, even on multiple hits.

Use the lift of $`Q'`$ for one more block of $`a'`$ factors per group, taking one preimage per translation and the actual support multipliers divided by the scale. This pays **every** negative entry. Combine the group blocks and use all subset columns excluding label 1. On the remaining $`m-1`$ labels the rows have size $h$. Divide each row by its new disjoint level. The resulting matrix has disjoint level one and single-hit entries at most $`1-1/(\rho+o(1))`$. Apply [the sparse estimate (9)](sparse.md) to get (15), since $`\lfloor(m-1)/h\rfloor\ge q`$. Here $L$ counts integral groups, including copies even if physical inequalities are shared. The target encodings, shifts, prices and negative points were otherwise arbitrary subject to (14).

## Boundary

The added body itself already fails the full positive-width test by the [complementary example](group.md#an-exact-escape-with-one-copy-per-bit). Equation (15) concerns what a proposed common-column proof must do in the presence of this addition. Adding it to a hypothetical solution at counting order would preserve that order. The argument neither produces such a solution nor prices avoiding all encodings with more varying labels. The [collision argument](collisions.md) uses separation by the target itself and does not transfer to arbitrary shared shifts in (14).

## Verification

The estimates and reduction are hand arguments. [The finite checks](test_shifted.py) use exact arithmetic for the integer threshold from 256 through 4096, conditional failure accounting on all 65,535 nonempty restrictions of a four-bit family and 65,024 mask cells for weighted row corrections including both varying modes. [Blocks.lean](Blocks.lean) and [Selector.lean](Selector.lean) cover only the previously specified ingredients. The weighted lemma, in particular the uniform asymptotics, has no formal or independent verification. Source and priority limitations for the [transversal count](cliques.md#comparison-and-verification) and the [shifted estimate](sparse.md) carry over.

```sh
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/test_shifted.py
```
