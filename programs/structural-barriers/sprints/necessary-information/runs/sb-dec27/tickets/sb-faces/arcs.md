# The nine-label projection cannot use the cyclic double cover

**Candidate exclusion with finite enumeration.** Work at $\lambda\lt15/31$ with 32 labels in four coordinates. Let $C$ be a tied group of nine tight labels on a binding axis $X$. Number the 23 remaining labels by residues modulo 23. Say that another axis uses arcs of step $s$ if for each positive type its outside labels are

```math
A_{s,j}=\{i:(si-j)\bmod23\in\{0,\ldots,10\}\}
```

for some start $j$ and a fixed nonzero multiplier $s$. The nine inside bits are free. Allow arbitrary real weights, splitting a start across types. The numbering must be common to the axes concerned. Assume only feasible loads at most $\lambda$ in these axes.

* **Three arc axes are impossible**, for all choices of the three multipliers.
* If $\lambda\le34/71$, **even two arc axes are impossible**, leaving the third arbitrary. This includes equality at the projection bound $11/23$.
* For two steps differing by a factor of two up to sign, the exclusion with arbitrary third axis holds for $\lambda\lt14/29$.

The steps $1,2,4$ do attain the minima of five outside labels per pair and two per triple. Each outside label has load $11/23$ under uniform weights. So these slice requirements alone admit a simultaneous double cover at the lower endpoint. The obstruction to extension uses the actual interactions with a minimum type on $X$.

## Removing the group together

In fact for any tied group of size $c\ge6$ and $\lambda\lt15/31$, the following count applies to all allowed types in the other axes, including exceptional ones. Each triple of them must meet at least two outside labels. Otherwise those labels cannot cover the set of $X$-mass $1-\lambda\gt\lambda$ where the group is absent. Averaging over one axis at a time gives outside minima of five per pair, eleven per type, and $(32-c)\lambda\ge11$. Thus $c\le9$. At $c=9$ and $\lambda=11/23$, every positive projection has size eleven and every outside label has load $\lambda$ in each remaining axis. This follows by equality in the last average.

By [ordinary slicing](../sb-exchange/prices.md#counting-excess-above-the-slice-bound) on the full labels, types have size at least 15, pairs have at least seven and triples have at least three. On $X$ the total mass of types of size above 15 is at most $32\lambda-15\lt\lambda$. Hence some positive minimum type contains the whole group, and another positive minimum type avoids it. In fact each tight label occurs in a minimum type by the same count.

Take $c=9$ and write the first minimum as $C\cup R$, where $R$ is a six-set outside. If $x,y$ denote the outside parts of two types on distinct remaining axes, their inside parts have intersection size at least

```math
D_R(x,y)=\max(0,7-|x\cap y|,3-|R\cap x\cap y|) .
\qquad (1)
```

For an outside part $x$ of size 11 the individual inside count is at least $`\max(4,7-|R\cap x|)`$. The key step below rounds an average of (1) **at each individual type** before averaging again.

## The cost of weighted arcs

Give an axis total mass $H$ and upper bound $k$ per label, where $\lambda\le k/H\lt1/2$. Use the strict version when $\lambda\lt k/H$. Write $b=H-2k$ and $E=23k-11H$. Here $b\gt0$ and $E\ge0$. In step coordinates let $p_j$ be the mass of start $j$ and $q_i$ the slack from $k$ in the load at position $i$. Then

```math
\sum_i q_i=E,\qquad p_j=b+q_{j-1}+q_{j+11}.
```

The starts covering the two indicated positions partition all starts except $j$. Thus all starts occur. For any lower bounds $d_j$ on demands at these starts, put

```math
S=\sum_j d_j,\quad m=\min_j(d_j+d_{j+11}),\quad P(d)=bS+Em .
```

The total demand is at least $P(d)$ since each slack occurs paired with two entries at cyclic distance eleven. At $H=23$, $k=11$ this simply sums all demands. Use any pure arc axis of step $s$ against a type of another axis having outside part $x$ of size eleven. Put $d_j=D_R(x,A_{s,j})$. If the type has $a$ inside labels, its summed inside intersection against that axis is at most $ka$. In the strict case it is less than $ka$ since $a\ge4$. Hence a lower bound on $a$ is

```math
\left\lceil P(d)/k\right\rceil
\quad\text{or in the strict case}\quad 1+\left\lfloor P(d)/k\right\rfloor .
```

Take the maximum over the other pure arc axes and the individual bound above, obtaining $L(x)$. For each pure axis use $P$ again on its vector of $L$ values. The result must be at most $9k$, strictly less in the strict case.

## Reducing the step choices

Multiply the common numbering by a unit and interchange axes to make the first step one. A sign change preserves each family of arcs. Testing pair intersections of all starts, the only possible second steps up to sign are $2,4,6,11$. Interchanging the axes replaces a ratio by its inverse, leaving only cases $2,4$. The only possible normalized triples up to sign and order are $(1,2,4),(1,2,11),(1,6,11)$. These are equivalent by scaling and sign. Repeated steps are impossible since two disjoint arcs would occur.

When two steps are $1,4$, the size-eleven projections of the third axis must be arcs of step two. Indeed translate a candidate projection to contain zero. Of the $\binom{22}{10}=646646$ candidates, exactly the eleven step-two arcs containing zero meet every step-one and step-four arc in at least five and every pair from those two families in at least two. [The replay](arcs.py) checks these finite set assertions.

The third axis here can still use arbitrary larger projections. Let $t$ be their total mass. Its outside excess gives $t\le E$. The arcs alone have mass $H-t$ and total slack $E+11t$ from the original outside capacities. Hence on the size-eleven part the same calculation gives a lower bound $(b-t)S+(E+11t)m$ using its vector of $L$ values. The larger projections need inside mass at least $4t-E$ since each type has size at least 15. Adding gives the lower bound

```math
P(d)-E\bigl(1+\max(0,S-11m-4)\bigr)
\qquad (2)
```

on inside mass on this axis. Here $d$ lists the 23 lower bounds for step two. In particular we need no assumption that larger projections contain arcs.

## Finite certificates

Translations preserve all families, so only $4389=\binom{23}{6}/23$ choices of $R$ need testing. Each has full orbit since 23 is prime. First discard each $R$ for which the individual bound already violates the budget on a pure axis. For the others take the largest of the lower bounds on inside mass, using (2) only for the mixed axis. Each row reports the **least** such maximum among the remaining choices.

| Pure steps | Other axis | $H$ | $k$ | Refined choices | Least maximum | Required |
|---|---|---:|---:|---:|---:|---|
| $1,2,4$ | — | 31 | 15 | 494 | 136 | $\lt135$ |
| $1,2$ | arbitrary | 29 | 14 | 770 | 126 | $\lt126$ |
| $1,4$ | arbitrary | 71 | 34 | 224 | 307 | $\le306$ |

All cases fail. In particular, the nine-label projection cannot extend the natural cyclic double cover using any assignments on the inside labels. These exclusions concern a class of continuous profiles. They do not classify arbitrary outside families, even at $11/23$.

Run `python3 -B arcs.py`. The calculation uses integer arithmetic and bit sets. [Arcs.lean](Arcs.lean) verifies the weighted paired minimum and the last inequality in (2). The slice arguments and slack identity are hand deductions. The steps, third-axis classification and six-set comparisons rely on the Python enumeration.
