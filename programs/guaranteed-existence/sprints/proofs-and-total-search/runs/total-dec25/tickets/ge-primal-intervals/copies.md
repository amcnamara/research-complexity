# Mixed inputs alone recover the unrestricted leading exponent

The [split list](exceptions.md) has a family of failures on which improving the leading exponent would already improve it for **all** tournaments. This holds even if one specifies the partition into blocks, how each block splits into groups and the entire ordering outside the groups' mutual comparisons. Only a single tournament on fewer labels needs to vary.

Use the [static ordering model](coherent.md), over the integers, rationals or reals, with no degree cutoff unless indicated. Write $`C_m`$ for the optimal cost of an identity on all $m$-label tournaments and $`R_m`$ for that on **winnerless** tournaments only. Use either absolute coefficient mass or support throughout. For $`R_m`$ discard all star terms since they vanish. All costs below refer to merged lists.

## The mixed family

Fix $`m\ge3`$, $`t\ge2`$, $`q\ge2`$ and $`n\ge tmq`$. Specify $t$ ordered blocks of size $`mq`$ followed by a transitive tail of the remaining size. All edges between parts point forward. Split each block into $m$ fixed transitive groups of $q$ labels each. Across the groups of a block use the orientations of a winnerless tournament $X$ on $m$ labels, with all comparisons between two groups agreeing. Use the **same** $X$ for every block. Call this family $`\mathcal D`$. Every label has at least $q$ losses. Each block contains a cycle and there are at least $t$ distinct cyclic strongly connected components.

In fact a nontrivial component of $X$ lifts to a single component. Within one group its vertices can reach each other via a whole directed cycle of groups, and all other required paths lift directly. No path can return after exiting a component of $X$. Singleton components lift to transitive groups. Thus every nontrivial component of the resulting tournament has size at least $`3q`$ and minimum **internal** indegree at least $q$. None is regular because the first and last vertices of any one group in it have different scores.

For the split $`V=A\sqcup B`$ in [equation (15)](exceptions.md) take all blocks within $A$, then any unused labels of $A$, then $B$. Use the specified center in $B$ for the regular extension. Take $`q\ge\max(2,K-1,h+1)`$. Every vertex of $A$ has at least $q$ internal losses. Both integer lists vanish, as do the earlier rational lift and all stars on their respective sets. Every triple through the center is transitive, so [equation (11)](joint.md) vanishes as well. No vertex passes the low-loss test. Thus the full simultaneous list has value **zero on the entire family**, while one is required. This also holds without the rational addition.

## Exact projection

Let $U$ be a specified set of one representative per group in the first block. For **any** domain $`\mathcal H`$ between $`\mathcal D`$ and the family of all tournaments where $U$ has no internal winner, the optimum cost is exactly

```math
\mathrm{cost}(\mathcal H)=R_m . \qquad (20)
```

This equality holds even at any common degree cap, with infinity for infeasibility. The lower bound applies to a correction required to have value one on $`\mathcal D`$ alone, regardless of its value elsewhere. The upper bound uses a list on the representatives alone. For example the $t$ block tournaments may all vary independently among winnerless tournaments.

For the lower bound discard global stars. Substitute the construction of $`\mathcal D`$ into each remaining term on the large tournament. Every literal becomes a constant or one literal on an unordered pair in $X$. Remove conflicts and repeated literals. Every surviving directed triangle lies within a block and uses three distinct groups, since two labels from the same group behave identically toward an outsider. Its three literals still form a directed triangle in $X$. Hence even a term fixing many comparisons **across** copies projects to at most one legal triangle term. No sign, denominator or degree increase is needed. Merging cannot increase mass or support. The projected list gives one for each winnerless $X$, proving (20).

By [equation (12)](loss.md) at one required loss, the exact minimum maximum degree in (20) is $m$ for $`m\ge5`$. In particular a correction to the simultaneous list must reach degree $m$ on these inputs alone. This concerns the added terms before any cancellation with the earlier list.

## Passing between the two objectives

One has

```math
m+R_m\le C_m\le m+(m+1)R_m . \qquad (21)
```

For the left inequality each of the $m$ possible winners needs star terms of its own of absolute mass at least one and support at least one, by evaluation on a transitive order with that winner. The remaining triangles solve the winnerless problem. A column can force both a triangle and a star. Assign every such column to its star, which is unique. For the other inequality let $Q$ be any winnerless identity of triangle terms and put $`S_U=\sum_{i\in U}s_i(U)`$. The full identity on $U$ is

```math
S_U+(1-S_U)Q .
```

One must pay for the negative products. The extra degree is at most $`m-1`$ beyond that of $Q$. Without the guard a source can coexist with a cycle elsewhere.

There is a useful extension of (21). Suppose a full list $P$ of cost $H$ works on a family $`\mathcal P`$ of $n$-label tournaments, and $`\mathcal D`$ is placed as above. For the **union** of $`\mathcal P`$ with all inputs on which the fixed $U$ has no winner, the optimum lies in

```math
\left[R_m,\ mH+(m+1)R_m\right] . \qquad (22)
```

The upper list is $`S_U P+(1-S_U)Q`$. Local stars occur only as multipliers. The first product retains the original global violation, the second uses the triangle in $Q$. A local winner need not win globally. If a direct triangle list for $`F(U)=1-S_U`$ is used for the second summand, its cost alone suffices there. In particular use $`H_m`$ from the [direct insertion recursion](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937`.

With $P,Q$ of degrees $`d_P,d_Q`$, the degree charge is at most $`m-1+\max(d_P,d_Q)`$, capped by the total number of pairs. For direct insertion it is $`\max(d_P+m-1,m)`$. Each occurrence uses its old coefficient up to sign. Rational denominators divide the least common multiple of the supplied denominators, unchanged if the second list is integral. The peak coefficient magnitude is bounded by the mass charge and the numerator by that bound times the common denominator. The transformations are deterministic, polynomial per occurrence in the label count and coefficient representation lengths, and permit merging by sorting conjunctions. No evaluation oracle is being used.

## Two scales of the same test

Take the concrete odd sizes and fixed split from [the simultaneous list](exceptions.md), where $`L=\log_2 n`$, $`K=3`$, $`h=\lfloor L^{1/3}\rfloor`$ and $`b=|B|`$ is the greatest even integer at most $`\sqrt n`$. Let $`t=2`$.

* For $`m=\lfloor\sqrt n\rfloor`$, take $`q=\lfloor(n-b)/(2m)\rfloor`$. With direct insertion in (22) we retain $`\log_2`$ support and $`\log_2`$ mass at most $`(1/8+o(1))L^2`$ on the enlarged union. In particular we can add **every** input with a winnerless prescribed set of that size. For uniform independent edges the probability left outside is at most $`m2^{1-m}`$ by disjointness of winner events. The charge for the extra comparisons is as above. This probability is only a description of the domain. Equality is exact everywhere on it.
* For $`q=\lceil L\rceil`$, take $`m=\lfloor(n-b)/(2q)\rfloor`$. Even just $`\mathcal D`$ has the same optimal leading log-squared exponent as unrestricted ordering. More precisely, for any constant $`c\ge0`$, a $`2^{(c+o(1))L^2}`$ upper bound for all these odd sizes holds if and only if the corresponding upper bound holds for $`C_m`$ at all sizes. Indeed $`\log_2 m=L-O(\log L)`$ and (20)–(21) suffice in one direction. In the other, to address any size $s$ take $`n=4s\lceil\log_2 s\rceil+1`$ so $`m\ge s`$ for large $s$. Restrict the projected list to the $s$ labels above a fixed transitive tail. A winnerless input stays winnerless and a triangle can only survive inside the first $s$ labels. Now apply (21) at $s$. This reduction also preserves simultaneous support and mass bounds up to the displayed polynomial factors.

For the second scale, [the reviewed real mass bound](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c` and (21) give $`\log_2 R_m\ge(1/4-o(1))L^2`$ for mass, even over the reals. In particular the old charge $H$ is negligible for (22) in this regime. For support the same comparison uses the separate [hour-one support candidate](../../reports/2026-12-26-052058-hour-one.md) at `2f928da38e59c1289fb452411836b2be567077dc`. Thus the second union costs at most a polynomial factor above the mixed family alone under the respective lower estimates. For integer upper statements omit the rational regular extension and use the integer promise in its place. The reductions (20)–(22) themselves are independent of these external estimates and of any particular proof of the unrestricted bound.

[Exact checks](copies.py) substitute all 64 tournaments on four labels into two blocks with groups of size two on 21 labels. They test every oriented triangle and every global star with one extra ordered literal, covering 1,117,200 and 8,820 choices respectively. All 32 winnerless inputs miss the earlier simultaneous list, checked at its factors. An example uses rational weights in both blocks, a contradictory cross-copy refinement and one spurious source event. The pullback merges 18 terms to nine, and the guard removes the error. Both forms of the union construction were also expanded on six labels with four representatives. Each fixes 12,008 errors of the small leading-component list and agrees with the stated formula on all 32,768 inputs.
