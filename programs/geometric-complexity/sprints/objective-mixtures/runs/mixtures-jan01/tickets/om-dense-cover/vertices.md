# What one vertex of each tight face must pay

DENSE · [faces](../../../../../../OBLIGATIONS.md). Author result on the [direct contact count](order.md#1-prices-and-contacts). Let $`N=2sm`$, $`m\ge3`$. Use **any** placement of $s$ copies of each sign of $m$ bits. If the instance is larger, choose any such subset, projecting to its physical edges and giving all other labels zero probability. All assertions concern this projection.

Take a generic positive law on all tight triples for the placement. Generic means avoiding the finitely many vertex ties that do not vanish identically there. Let $F$ be the maximizing face of the given edge body. For $`v\in F`$ let $`K(v)`$ count the physical edges $`ij`$ with

```math
                          v_{ij}\gt\min_{w\in F}w_{ij}.
```

Use **one** face throughout, including in these coordinate minima. Choose $v$ minimizing any one opposite entry on $F$. It may be a vertex. Let $B$ be the number of signed patterns having usable laws maximizing at $v$ for this labeling.

**Theorem.** At every such law and every such $v$,

```math
       K(v)\ \ge 2s^2\left(\binom m2-m-\frac{6B}{m-1}\right).                 \qquad (1)
```

If the opposite entry is fixed on $F$, this applies to **all** points of $F$. For constant $s$ the desired $`H=O(N^2\log N)`$ forces at least $`N^2/4-O(N\log N)`$ entries at the specified point to exceed their minima on that very face. Even one point with a constant fractional shortfall in (1)'s leading term gives cubic contacts. The leading coefficient is best possible for a single labeling. This condition is independent of the number of projected directions and of the dimension of the lift.

There is also a simultaneous obstruction to [the fixed split construction](split.md). Convex hulls over arbitrarily many splits, including all splits, and arbitrary finite sums of such hulls, still have $`H=\Theta(N^3)`$. The certificate uses the support of the individual vertices before summing. It permits signed entries and a different exceptional set of labels at every vertex.

## 1. Charge all changes to the same point

For $`w\in F`$ write $`E=w-v`$. By genericity, $E$ vanishes on each tight triple. The [opposite-copy identity](erasure.md#3-a-small-space-of-invisible-changes) gives one value $g$ on **every** opposite edge. On distinct bits $a,b$,

```math
                 E_{ij}=s_i s_j T_{ab}-g/2,                          \qquad (2)
```

where $`s_i,s_j\in\{1,-1\}`$ are the physical signs. This follows by comparing two disjoint opposite pairs against one another, then using the sums from either pair to each third label. It also holds for $`s=1`$. In particular $`g\ge0`$ by the choice of $v$.

If $`g\gt0`$ for even one competitor, at least one of the two values in (2) is strictly negative on every bit pair. This charges $`2s^2\binom m2`$ distinct entries at $v$, sufficient for (1). Hence assume $`g=0`$ throughout the face. For each unordered bit pair consider the range of $`T_{ab}`$ as $w$ varies. It contains zero. Mark the pair

* fixed if the range is just zero,
* interior if the range has both strict signs,
* one-sided otherwise.

Write $f$ and $b$ for the numbers of fixed and interior pairs. An interior pair charges all $`4s^2`$ physical edges and a one-sided pair charges $`2s^2`$ at $v$. The witnesses for individual minima may all differ. Thus

```math
                  K(v)\ge 2s^2\left(\binom m2-f+b\right).             \qquad (3)
```

On each one-sided pair one sign product makes (2) nonpositive for every competitor. Take any bit triangle with a fixed edge and **no** interior edge. Its at most two imposed products extend to three signs because their edges contain no cycle. On the corresponding physical triple, $v$ maximizes over $F$ by summing (2). Each of these triangles gives a different pattern at $v$. In fact one may use the [four-atom change](order.md#5-two-copies-suffice-to-restore-a-cubic-count) at the original law, choosing opposite copies as mates. The other three atoms are tight and leave the comparison on $F$ unchanged. Outside $F$ finitely many vertices have strict deficits at the original law, so a common sufficiently small positive step works. All changes preserve the singletons.

## 2. Count the triangles

Write $`f_i,b_i`$ for fixed and interior degrees at **bit** $i$. At a fixed edge $`ij`$ at least $`m-2-b_i-b_j`$ third bits give the preceding type of triangle. Summing over fixed edges counts any triangle at most three times. Consequently

```math
 \begin{aligned}
  3B &\ge (m-2)f-\sum_i f_i b_i\\[0pt]
     &\ge (m-2)f-\frac{m-1}{2}(f+b)\\[0pt]
     &=\frac{m-1}{2}(f-b)-f .
 \end{aligned}
```

The middle line uses $`4 f_i b_i\le (f_i+b_i)^2\le (m-1)(f_i+b_i)`$. Using $`f\le\binom m2`$ and (3) proves (1).

**Sharpness for the chosen labeling.** Let $m$ be even. Split the bits into two equal parts. Use only pairs **within** a part. On these pairs let $T$ range over the unit ball for the sum of absolute values. On physical edges use (2) with $`g=0`$, zero elsewhere. This body costs $`O(m^2)`$ inequalities by bounding absolute values. Every tight law exposes the entire body. For this labeling the pattern part of any usable law has at least one within-part pair. On each such pair its coefficient is the fixed sign product times the positive pattern mass, even across copies and reversals. A maximizer spends the full budget on these pairs with the matching signs. Any common point therefore specifies at least one shared pair and its sign product, giving at most $`2(m-2)`$ patterns.

At a vertex exactly one pair takes one of its two extremes, and all other within-part pairs are interior relative to the vertex. Thus $`K=4s^2\cdot 2\binom{m/2}{2}-2s^2=N^2/4-O(s^2m)`$. This sharpness example is chosen for one labeling only. It does not prove an upper bound for the maximum over different labelings.

## 3. A test that permits a different sparse support at every vertex

A separate sufficient condition for a common optimum uses the **absolute support after a common translation**. Suppose each vertex of a body, after that translation, is supported on the union of at most $k$ forests of physical edges. Each vertex may use entirely different forests. Choose $`s\ge4k`$ copies per sign, with $`k\ge1`$. A difference of two vertices is supported on at most $`2k`$ forests. On disjoint sets of $s$ labels each, these forests can cover at most $`2k(2s-1)\lt s^2`$ edges between the sets.

At a generic tight law any two winning vertices must agree. Indeed a nonzero $g$ would fill every edge from one sign of a bit to its opposite sign. A nonzero $`T_{ab}`$ after $`g=0`$ would fill every edge between two specified sign classes. Both violate the forest bound. All remaining entries, including those between copies of the same sign, vanish in the difference by the opposite-copy identity. Hence the projected winner is unique. All $`4\binom m3`$ patterns work at it by sufficiently small four-atom changes.

The argument applies to every member of a finite list at once, using one generic tight law. Their sum therefore also has a common winner for the entire list of patterns. Convex hulls of unions of vertex sets with this support condition still satisfy it if they share the translation. The same reasoning works on any subset of labels because forests restrict to forests. The next application slightly improves the repetition count by separating stars from forests.

## 4. All splits at once

Consider the [capacity lift](split.md#1-a-capacity-matrix-and-its-actual-prices) at any split. Work with the polytope in $`(z,X)`$ itself, retaining the two absolute-value budgets. Every projected vertex has a vertex preimage there.

* The positive entries of $X$ form a forest. On a cycle, alternating positive and negative small changes preserve all loads and nonnegativity in both directions, contradicting extremality.
* At most four labels have nonzero $z$. For the proof, vary only these $t$ coordinates, retaining their signs. Preserve both budget sums to first order, imposing at most two equations. In each tree component in which every capacity is tight, require the sums of changes on the two sides to agree. Such a component has equal numbers of labels on its two sides, since both sums of capacities agree and the two adjustments in total have magnitude at most $`4c\lt1`$. Hence within this component the original sums of $z$ agree too. If the component uses a nonzero $z$, at least two are nonzero. This gives at most $`t/2`$ additional equations.
* All proposed changes of saturated loads can actually be realized. In a component with a slack vertex use that vertex to balance the requested changes on the two sides, leaving other slack vertices unchanged. In the fully saturated case the additional equation gave balance. Now meet the changes on the tree by satisfying each leaf and removing its edge successively. The final load agrees by balance. In an isolated component the single capacity is slack since $`1+2z_i\gt0`$. A sufficiently small step of either sign preserves positivity on used edges, slack capacities and the chosen signs. For $`t\gt4`$ fewer than $t$ equations would therefore contradict extremality.

By (1) of [the construction](split.md#1-a-capacity-matrix-and-its-actual-prices), each vertex is supported on one forest and at most four stars. There is no translation. Every vertex of the convex hull of any finite collection of these bodies is one of their vertices, even when the two endpoints under comparison come from different splits.

In fact $`s=6`$ suffices for this family, with $`m\ge9`$. From any two vertices remove the centers of the at most eight stars. An entire bit remains intact. Its two sign classes would contain a complete bipartite graph on six plus six labels for $`g\ne0`$, impossible for two forests. For $`T_{ab}\ne0`$ when $`g=0`$, the remaining labels on bits $a,b$ must form a complete bipartite graph. Each bit retains at least four labels. A complete bipartite graph on sides of sizes $`x,y\ge4`$ has $`xy\gt 2(x+y-1)`$, again impossible. This proves uniqueness for every hull at the same generic law.

For general sufficiently large $N$, take $`m=\lfloor N/12\rfloor`$ and ignore spare labels. One common winner on every summand gives the same conclusion for an arbitrary finite sum of the hulls, even with positive rescalings. No cost bound on these operations was used. Thus selecting more splits in these ways cannot extend the positive result to unrestricted labelings. This obstruction leaves open a coupled lift with a different set of projected vertices.
