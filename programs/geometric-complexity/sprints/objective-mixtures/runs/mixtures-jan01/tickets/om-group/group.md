# A common near optimizer on a cube needs extra labels

**GROUP · Candidate for [slack](../../../../../../OBLIGATIONS.md).** An addition costing $`O(D\log D)`$ per side bars the grouped argument on any growing literal cube with sublinear extra labels, even when the extra bits are arbitrary functions. For that same addition alone, one complementary copy per bit suffices on a cube of dimension $`r=\lfloor n/12\rfloor`$. The two bounds concern the [mixture family](../../../../MODEL.md) and actual support losses. The positive width of the example alone is exponential. Existence of a cheap pair remains open.

## The test and its cost

Use the $`k=3r`$ labels of the model and $`N=\binom{k}{2}`$ physical label pairs. For a mixture $w$ write $`p_e(w)`$ for the probability that its mask contains pair $e$. Let $H$ put the **negative** of ranks $`1,\dots,N`$ in the corresponding pair slots, taking the convex hull over all permutations and setting other slots to zero. Thus its support maximizes the dot product of ranks with $`p(w)`$. Let $`M=4(n+1)^8`$. The test applies to **every** negative body of the form

```math
                         Q'=Q+MH
```

with $Q$ any nonempty polytope. Its cost relative to an arbitrary starting table is [at most twice the lift cost of the addition](model.md), including every losing column and tie. No starting width hypothesis is needed. The scale can be increased freely.

Cover the nonempty rows $`A\subseteq[m]`$ by $L$ groups. Within each group choose the following data afresh after seeing the bodies.

* For every $`Y\subseteq[m]`$, choose one word $`x_Y`$ and one point $`q_Y\in Q'`$, fixed across the rows of this group. The $m$ logical bits occur on distinct physical labels as themselves or their complements, with the choice fixed in the group. At most $d$ further varying bits among the labels and mode bits $s,t$ are allowed. They can be **any** functions of $Y$. Pins are free, and unused coordinates do not count.
* At row $A$ take any mixture $`w_A`$ and scale $`\alpha_A\gt0`$. Write $`G_A(Y)=-u_{w_A}(p(x_Y))`$ and $`T_A(q)=h_{Q'}(u_{w_A})-u_{w_A}(q)`$. Require only

```math
\begin{aligned}
 |A\cap Y|=1 &\ \Longrightarrow\ G_A(Y)=0,\qquad T_A(q_Y)\le n\alpha_A,\\[0pt]
 |A\cap Y|=0 &\ \Longrightarrow\ G_A(Y)\ge\alpha_A .
\end{aligned} \qquad (1)
```

There is no bound on negative loss at a miss. Even on a hit the negative loss may vary by cell. The ordinary grouped application with unit target gap and row shift $`0\le\delta_A\le\rho-1`$ is included for $`\rho\le n+1`$. Larger $`\rho`$ already gives $`2^{m/(8\rho)}\lt2`$ here. To allow any prescribed higher finite loss budget, increase $M$ proportionally. The target zero in (1) is essential to the proof.

**Claim.** For $`1\le m\le k`$,

```math
           L\,m(2m+1)(9/2)^d\ \ge\ (4/3)^{m-1}.                 \qquad (2)
```

Thus for $`d=o(m)`$ the group count alone eventually exceeds $`2^{m/(8\rho)}`$ for every $`\rho\ge1`$, before paying even one factor per group. In particular adding $`O(\log m)`$ bits for a binary count cannot suffice here. The same proof works with fractional group covers by counting each row with its covering weight.

## One order for a group

Keep only rows containing label 1. The point $`q_{\{1\}}`$ is shared on hits for all of them. Decompose it once in $`Q+MH`$, and write its $H$ component as a convex combination of at most $`N+1`$ rank permutations by affine dependence. Choose one permutation $`\pi`$ of weight at least $`1/(N+1)`$. All component losses are nonnegative, so its deficit in unscaled rank score at every retained row is at most $`n(N+1)\alpha_A/M`$.

Order the pairs by decreasing assigned rank in $`\pi`$. Call a pair significant at row $A$ when

```math
                 p_e(w_A)\ge\frac{\alpha_A}{2N(n+1)^2}.
```

Every pair earlier than a significant one has **positive** probability at this row. Otherwise swapping their ranks gains at least the displayed threshold, strictly more than the deficit bound since $`M\gt2nN(N+1)(n+1)^2`$. Ties, small scales and a point in the interior of the negative body cause no problem.

In any chosen nonempty subfamily of the retained group, select a row $`A_0`$ with the latest significant pair. If none exists choose any row. Consequently all significant pairs of every row in the subfamily occur in masks of positive weight at $`A_0`$. On each such mask every hit word of $`A_0`$ has exactly one or two active bits among the chosen labels, $s$ and $`1-t`$, by nonnegativity of every summand of its loss.

## Why each disjoint pair can cost a helper bit

On the logical labels outside $`A_0`$ draw an edge if the corresponding physical pair has positive probability at $`A_0`$. For each edge choose one witnessing mask. Vary the outside physical bits freely, fixing the logical bits in $`A_0`$ with just label 1 active. All these are hit words. A witnessing mask contains no other outside primary label, since three could be active at once. Nor can it contain a permanently active bit or one active under the fixing, since both endpoints can be active.

Take a matching. For each matched edge $e$, make its physical endpoints zero and every other outside primary bit one. Its witnessing mask must read at least one active helper. On this word every other matched mask has both endpoints active, so **none** of its helpers is active. Hence the chosen helpers are distinct. This includes a possible helper $`1-t`$ in place of $t$. The matching size is at most $d$. Deleting both endpoints of a maximal matching therefore gives an independent set $S$ with

```math
                   m-|S|\le |A_0|+2d.                             \qquad (3)
```

In every row of the subfamily discard masks containing at least two primary labels from $S$. Every such pair is insignificant. By the union bound the total weight discarded is at most $`\alpha_A/(2(n+1)^2)`$. A pure target loss is at most $`(n+1)^2`$. Without renormalizing, the remaining target loss is still zero on hits and at least $`\alpha_A/2`$ on misses.

## Paying for all groups

Restrict columns to $`Y\subseteq S`$ and keep one row per distinct trace $`A\cap S`$. The truncated **target** table has nonnegative width at most $`(2|S|+1)2^d`$. Indeed fix the helper outputs in a column. Each surviving mask reads at most one free primary bit. For each helper string use its indicator and its indicator times each of the two literals on every free position. The coefficient of a literal is the corresponding nonnegative loss with that bit fixed, summed with the surviving mask weights for that position. Constant losses use the first indicator. This reasoning allows inconsistent helper assignments since $g$ is nonnegative at all integer counts. These are counting factors for the restricted target alone.

Each factor's positive rectangle avoids single hits and therefore contains at most $`2^{|S|}`$ disjoint entries by [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Counting the $`2^{|S|-|J|}`$ misses in each trace $J$ gives

```math
             \sum_{J\text{ distinct}}2^{-|J|}\le(2m+1)2^d.
```

Now take the subfamily of rows $`A=\{1\}\cup B`$ with $`|B|=h`$, for fixed $`0\le h\le m-1`$. Outside $S$ and label 1 there are at most $`h+2d`$ positions by (3). Sum $`2^{-|B|}`$ over the group's retained rows, allowing every choice on those outside positions. The sum is at most $`(3/2)^{h+2d}(2m+1)2^d`$. The number of these rows per group is thus at most $`3^h(9/2)^d(2m+1)`$. Divide the coverage inequality for $`\binom{m-1}{h}`$ by $`3^h`$ and sum over $h$. This proves (2) without summing ranks across overlapping tests.

## An exact escape with one copy per bit

Take $`Q=\{0\}`$ so the only negative term is $`MH`$. Let $`m=r\ge4`$. Use $r$ pairs of labels carrying $`y_i,1-y_i`$ and $r$ fillers set to zero. Set $`s=0,t=1`$. Use the following masks padded in every possible way to size $r$ by fillers.

1. Both members of one pair.
2. Both members of one pair and one member of another.

All masks are tight on all encoded columns. There is a mixture $v$ of them with **all physical pair probabilities distinct**. For each physical pair the intersection of all listed masks containing it is just that pair. For a cross pair one can complete either endpoint's block. For a full block use the first type. For one endpoint and one filler one may include its partner or complete a different block instead. For two fillers vary the block. In each case any further filler can be omitted. Thus the pair incidence profiles differ, and a positive average avoiding finitely many hyperplanes suffices.

For each $A$ let $`C_A`$ consist of its original members and enough fillers. Put $`w_A=(1-\epsilon)v+\epsilon\,\delta_{C_A}`$ with one sufficiently small $`\epsilon\gt0`$ to preserve the strict order. A single permutation wins throughout. At its translated columns the loss is exactly $`\epsilon g(|A\cap Y|)`$. In particular $`L=\rho=1`$ is possible at scale $`\epsilon`$. The full width for this body is at least $`(3/2)^r`$ by the same disjoint count including the empty row, even though its negative lift is small.

The obstruction and escape together give linear order for the number of extra varying bits needed on this example with $`\log L=o(m)`$. Neither part rules out changing the negative body, using further encodings, or tightening and recomputing supports. See [the model and comparison](model.md) for costs, source scope and checks.
