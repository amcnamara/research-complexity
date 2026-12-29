# The sharp loss for a matching of unwitnessed pairs

**Candidate theorem · circuit.** Let $S$ be any set of binary words of length $k$, in increasing lexicographic order. Call a pair of positions $`i\lt j`$ witnessed if there are two words $`x\lt y`$ of $S$ satisfying

```math
           x_j=1,\quad y_j=0,\qquad
           \{h\lt j:x_h=0,\ y_h=1\}=\{i\}.
```

If $r$ unwitnessed pairs have $2r$ distinct endpoints, then for an absolute constant $C$

```math
                          |S|\le C\,\frac{2^k}{(1+r)^{3/2}}.            \qquad (9)
```

The bound holds for every interleaving of the pairs. Its order is attained when all first endpoints come before all second endpoints, for **every** permutation matching those two groups, by [the central level](selector.md#a-large-list-without-a-separate-header). More restrictive placements can have larger losses. No size or host hypothesis enters (9).

In a circuit the actual words of NOT inputs on one increasing raw chain have this property for any matching of missing direct arcs, by [cutting at the earlier NOT outputs](variation.md#the-restriction-and-many-usable-pairs). This includes arbitrary raw bypasses. A witness is stronger than a physical path, since such a path could be present without a witnessing pair on this chain.

The [supervisor bound](../../reports/2026-12-29-070129-missing-pairs.md#a-graph-on-physical-gates) at `7cbe7a37a033cb0842d4aa40d81f8d877365f3ca` charges one erasure and gives a linear loss. Our [preliminary variation argument](variation.md) charges two erasures and gives exponent $5/4$. The new step uses a change at a zero as well as a change at a one. Charge a square to a single edge on its other path, keeping track of the actual integer difference at that edge.

## Three choices per word

Write $`i_a\lt j_a`$ for the matched positions, $`1\le a\le r`$, in increasing order of $`i_a`$. Split the indices into $A$ of the first $`\lfloor r/2\rfloor`$ and $B$ of the rest. An index $a$ is usable at $`w\in S`$ with sign $`s\in\{0,1\}`$ if both matched bits are $s$ and a word of $S$ agrees with $w$ strictly before $`j_a`$ but has bit $1-s$ there. Its suffix can be arbitrary. In all that follows only the first endpoints will be toggled in forming auxiliary points of the cube.

Except for at most $`C_1 2^k e^{-\eta r}`$ words of $S$, there are at least $r/64$ choices in **each** of the following three classes, for absolute $`C_1,\eta\gt0`$ and $`r\ge2`$.

* $`a\in A`$ usable with sign one.
* $`b\in B`$ usable with sign one.
* $`c\in B`$ usable with sign zero.

Indeed on the entire uniform cube each of the three counts before requiring the alternative is binomial with at least $r/3$ trials of probability $1/4$. Each falls below $r/32$ with probability at most $`2^{r/32}(7/8)^{r/3}`$ by the moment of two to the negative count. No joint independence is required. In the prefix tree of nonempty $S$ the sum of $`2^{u(w)-k}`$ over its words is one, where $u(w)$ counts the vertices with only one child on the path to $w$. This is the leaf law from taking a uniform child at each vertex. Each unavailable alternative spends a distinct one-child vertex on this path. Discard at most $`2^{k-r/64}`$ words with $`u(w)\ge r/64`$. Call the remaining words passing the three counts good.

## A decreasing label on the whole cube

For a sign-one usable $`a\in A`$ at $w$, mark the point $`y=w-e_{i_a}`$ with label $a$. Hold all coordinates other than $`\{i_b:b\in B\}`$ fixed. If marked $`y\le y'`$ have labels $a,a'$, respectively, then $`a\ge a'`$. Indeed suppose $`a\lt a'`$. Take the earlier word $`y'+e_{i_{a'}}`$ and the alternative at $`j_a`$ for the word $`y+e_{i_a}`$. The first difference is a gain at $`i_a`$. Every additional background difference is a loss at a later start. Prior to $`j_a`$ there are no further gains. At $`j_a`$ the earlier word retains one, while the alternative has zero. This witnesses a prohibited pair. Disjointness ensures that no changed start is $`j_a`$. This argument permits $`j_a`$ anywhere after $`i_a`$.

In particular the label at a marked point is unique, and the word giving that label is recovered by setting its first endpoint. On each of the indicated subcubes let $F(z)$ be the largest label of any marked point above or equal to $z$, taking zero for an empty set. This is decreasing, agrees with every prescribed label and takes integer values from zero through $`|A|`$.

## Distinct labels at both ends

Take a good $w$ and make the three choices $a,b,c$. With $`y=w-e_{i_a}`$ define

```math
              z=y-e_{i_b},\qquad t=y+e_{i_c},\qquad
              x=z+e_{i_c}=t-e_{i_b}.
```

These are the two increasing paths $z,y,t$ and $z,x,t$ in one square, with middle points $y$ and $x$. We count one object per $(w,a,b,c)$. Only $y$ on the square must be marked. The other three points need not lie in $S$ or have prescribed labels.

**At a fixed lower end $z$**, among all possible original middle points $y$, their labels $F(y)$ are distinct. If two different points shared a label $a$, the two original words of $S$ would be $`z+e_{i_a}+e_{i_b}`$ and $`z+e_{i_a}+e_{i_{b'}}`$ for $`b\lt b'`$. Compare the second word to the alternative at $`j_b`$ for the first. There is a gain at $`i_b`$, no other prior gain and a drop at $`j_b`$. This is impossible. Here $`j_b`$ has bit one in the second word because the common base has bit one there.

**At a fixed upper end $t$**, the labels of possible original middle points are also distinct. Otherwise the two words are $`t+e_{i_a}-e_{i_c}`$ and $`t+e_{i_a}-e_{i_{c'}}`$ for $`c\lt c'`$. This time compare the alternative at $`j_c`$ for the **first** word to the second word itself. The alternative retains zero at $`i_c`$ and raises $`j_c`$ to one. The second word has one at $`i_c`$ and retains the common zero at $`j_c`$. Thus $`i_c`$ is the only prior gain and $`j_c`$ drops. This is the reason for using double zeros on the upward step.

These statements concern distinct middle points. A given $y$ at one end may participate in multiple squares with different other ends.

## Charging the other path

If $`F(y)\ge F(x)`$ charge the upward edge $`z\to x`$. Otherwise charge $`x\to t`$. For **any fixed** upward edge $`u\to v`$ of the subcubes write $`h=F(u)-F(v)\ge0`$.

1. In the first case $z=u,x=v$. The label of $y$ lies in $[F(v),F(u)]$. There are at most $h+1$ possibilities by lower-end distinctness. Each determines $y$ uniquely, then $a=F(y)$ and the original word. The direction $`u\to y`$ identifies $b$ and $`u\to v`$ identifies $c$.
2. In the second case $x=u,t=v$. The label of $y$ lies in $[F(v),F(u))$. There are at most $h$ possibilities by upper-end distinctness. Each determines $y$, then $a$ and the word. The direction $`y\to v`$ identifies $c$ and $`u\to v`$ identifies $b$.

Thus **at most $2h+1$ objects** are charged to this edge. A tie contributes only on the first side. In particular the multiplicity bound is linear in that very edge's difference. Bounding all differences by the range of $F$ would lose the result.

For uniform $z$ on the full cube, summing each upward edge just once and pairing its two ends gives

```math
\begin{aligned}
 2^{-k}\sum_{u\to v} (F(u)-F(v))
     &=\mathbb E\left[F(z)\sum_{b\in B}(1-2z_{i_b})\right]\\[0pt]
     &\le |A|\sqrt{|B|}.
\end{aligned}
```

This is Cauchy–Schwarz with mean-zero independent signs. The number of upward edges is $`2^{k-1}|B|`$. Therefore

```math
       (r/64)^3\left(|S|-C_1 2^k e^{-\eta r}\right)
                   \le 2^k\big(2|A|\sqrt{|B|}+|B|/2\big).            \qquad (10)
```

The left counts choices on the good words. The right counts all charges. Rearranging proves (9), including bounded $r$ by adjusting $C$. The only random laws in the proof are the uniform cube and the auxiliary prefix tree used for counting. There is no conditioning of the raw chain, and no assumption that its successive recorded words are adjacent.
