# A score-based gain for every size from twelve on

Write $C_n=2\binom n3$ for the number of oriented cycles and $M_n=n+C_n$. In the [ordering model](five.md) the following lower bound holds for every $n\ge12$ with every literal refinement allowed.

```math
\sum_W |c_W| \ge n+\left(1+\frac{289}{56320}\right)C_n .
```

The signed dual depends only on the **sorted outdegrees**. Its cycle part is supported on tournaments without a minimum. Thus the same cycle bound, omitting the $n$ term, holds even for identities required only on inputs without a minimum. The gain over the nonnegative bound grows cubically. This leaves the order of growth of the optimum open.

## Transfer by a leading block

Let $D_k$ be the maximum total signed mass restricted to tournaments without a minimum on $k\ge3$ labels, subject to all absolute cycle-column bounds. Extend a feasible measure to $n\ge k$ by averaging over a uniform leading $k$-set and a uniform transitive order on its complement. The leading block beats the entire complement. Relabel the starting measure uniformly in its block.

A fixed cycle can occur only inside the block. The probability of containing its labels is $C_k/C_n$. For each placement and tail, added literals either contradict a fixed edge, agree with it or become internal literals. Hence the signed mass of any such column after averaging is at most $C_k/C_n$ in magnitude. There is no star anywhere in the support. Scaling by $C_n/C_k$ proves

```math
D_n/C_n \ge D_k/C_k .
```

For the full dual add mass $n$ distributed uniformly over transitive tournaments. Each star now has mass one, its refinements lie in $[0,1]$, and every cycle constraint is unchanged. Thus a **single** strict restricted improvement yields a persistent factor on the cycle term. A full dual with nonzero star components cannot use this argument directly, since its stars are inside the block with probability $k/n$.

## The twelve-label measure

Use $C_{12}=440$. Each of the following distributions is invariant under vertex permutations. A cycle block is a uniformly oriented three-cycle. Each earlier block beats each later block. Choose labels uniformly without replacement.

* $P$ has a leading cycle and a uniform transitive tail of nine.
* $L$ has two successive cycle blocks and a uniform transitive tail of six.
* $U$ gives each of the $2^{66}$ tournaments mass $2^{-66}$ and then deletes every tournament with a minimum, **without renormalizing**.

Set

```math
Y=440\left[\left(\frac32-\frac1{256}\right)P-\frac12L\right]+4U .
```

All three measures vanish on stars. The excluded stars for $U$ are disjoint, each of probability $2^{-11}$ before deletion. The mass is therefore

```math
Y(1)=440(1-1/256)+4(1-12/2^{11})=440+289/128 .
```

The second cycle in $L$ supplies negative mass when only a few outsiders are tested. Once many are tested, the independent edges of $U$ make its own contribution small.

## Proof for all cycle refinements

Fix an oriented cycle $T$ and a consistent refinement $W$ of it. Let $p$ be the probability of satisfying the additional literals in $P$ conditional on $T$ being the leading cycle. Define $q,r$ in $L$ conditional respectively on $T$ being first and second. Each placement of $T$ has probability $1/440$ and there are no other cycles. Write $u=4U(W)$. Then

```math
Y(W)=(3/2-1/256)p-(q+r)/2+u .
```

This is at least $-1$ since $q+r\le2$. For the upper bound remove repeats and split into two cases.

1. **A literal points into the triangle or compares two outsiders.** In the first case $p=0$. In the second, the uniform tail gives $p\le1/2$. At least one extra bit was fixed, so $u\le4/16=1/4$. Dropping the negative terms gives the upper bound one.
2. **All additional edges point from the triangle to outsiders.** This includes no extra edges. Let $S$ be the set of distinct tested outsiders and $`s=|S|`$. Then $p=q=1$. For $T$ in second position the leading triple must avoid $S$, so $r=\binom{9-s}3/84$. At least $s$ extra independent edges were fixed before the deletion in $U$, so $u\le2^{-s}/2$. It suffices that

```math
2^{-s}-\frac{\binom{9-s}3}{84}\le\frac1{128}\qquad(0\le s\le9).
```

Indeed the ten numerators of the binomial term are $84,56,35,20,10,4,1,0,0,0$. The maximum difference is at $s=7$. This proves the full absolute bound. In particular one must count distinct outsiders for the avoidance term, even if all three possible edges to a single outsider are tested.

## Scores, costs and verification

A transitive tail of length $b$ beaten by all other vertices is detected by scores $0,1,\ldots,b-1$. Peel the unique sink repeatedly, reducing each remaining score by one. On $m$ remaining vertices a leading cycle is detected by three scores equal to $m-2$. Those vertices already have three losses between them, exhausting their losses and forcing a cycle beating the rest. Remove it and iterate. A minimum is detected by score $m-1$. These tests recognize all the supports above. On each recognized support the relevant law is constant, including after placement because a qualifying transitive tail is unique.

Equivalently the three core weights per point before combination are the indicators divided respectively by $440\cdot9!$, $440\cdot168\cdot6!$ and $2^{66}$. The placement average divides by $\binom n{12}(n-12)!$ for the unique tail when present. The transitive addition contributes $n/n!$ there on fully transitive inputs. Thus the formula can be evaluated from the $\binom n2$ input bits using polynomial time and $O(n\log n)$ bits of rational precision. It certifies an unrestricted degree real lower bound with no change of model. There is no claim of a small explicit list of all weighted inputs or of a binary-to-unary simulation.

[Order.lean](Order.lean) checks the avoidance count and its ten inequalities (`avoid`), the two-case absolute estimate (`load`), the averaging inequality with a specified anchor weight (`lift`) and the objective arithmetic (`total`). From the repository root use the pinned sibling Mathlib tree at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Order.lean")
```

Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all four. The distributional reductions, interpretation of the placement weights, score recognition and proof-system comparison are hand arguments. No independent review of this claim yet.

[Potechin and Zhang, full version §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) already report that the restricted value differs from the cycle count at seven, without an exact value there. The transfer explains how a strict finite gap propagates. This bound uses no experimental premise. It supplies an explicit uniform factor from twelve. [ICALP 2024, §4 question 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) asks for a superpolynomial lower bound or an improved upper bound. The [parallel upper candidate](../ge-primal/proof.md) at `bd69bae5f5b897701484e3b7e60b639450b4a55f` gives a quasipolynomial comparison. Neither the lower proof nor the transfer uses that candidate. No priority assertion.
