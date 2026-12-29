# Letting all three controls vary

**Concentration at one large task.** In the [same residual installation](bypass.md#the-exact-changing-tops-and-controls), allow the entire Cartesian cube of permissions, including arbitrary permissions on all three large controls and arbitrary compatible padding. Take the upward and downward closures of the two signs of **that whole cube**, denoted by $`U_*,V_*`$. They are subsets of the full physical $U,V$. They need not stay in $Z$. Keep the reviewed [actual word and model](cuts.md), threshold $`P^8`$, $`w=\lfloor c\ell/G\rfloor`$ and $`O(\ell J^\gamma)`$ trial sizes from there. Use fixed direct pieces, each with more sockets than the constant group size bound $b$, true eventually. Use $`C_R,C_L,Q`$ for the large tasks and $`D_i`$ for the small trials.

Here is a consequence for the adversarial choice of **different tops after seeing every gate**. For a given task $B$ define two sets.

* $`A_B`$ consists of supersets of installed positives with a physical assignment using demand one at $B$.
* $`N_B`$ consists of subsets of installed negatives on which $B$ fails at demand one.

A positive can have more than one witnessing branch. A negative can have many failed tasks. The two statements below use one fixed order on the physical ports even on these enlarged sets.

1. Every short bin $[l,h]$, $`h-l+1\le w`$, hard at $`P^8`$ for $`(U_*,V_*)`$ is hard at $`P^8/4`$ on $`(A_B,N_B)`$ for **one** $`B\in\{C_R,C_L,Q\}`$, with exactly the same two tails. Thus, writing $`D_B`$ for the maximum packing on this latter pair at the reduced price,

```math
   D_*\ \le\ (2^k-1)/w+D_{C_R}+D_{C_L}+D_Q.                         \qquad (7)
```

2. Such a hard short bin also implies a positive gate price $`\Omega(P^7)`$ for a band of at most $7w$ ranks on **one isolated projected task**, defined below. No order, restriction to a decoder, or input representing any other task is used for this latter comparison. All other ranks and both core branches disappear from its input.

The two consequences need not identify the same task. At $J=1$, a gain of any unbounded factor over $`P/\ell`$ via (7) would persist on one of those large pairs up to a constant factor and the price change. A gain in the packing need not produce the same number of different isolated bands. The exterior can move a single band many times.

## Observing a unit even when its wire is internal

In a direct task let $`g_0`$ be the group of the demand edge's task endpoint. Ignore all core constraints, viewing demand as a free input bit at that endpoint. Use the **all-permitted** homogeneous equations of the piece in $`g_0`$, including local matches and fixed unused zeros. Restrict to the coordinates of the piece on edges between groups with both endpoints in the piece. Write $z$ for its part of this boundary at $`g_0`$.

On the local solution space, demand is a **fixed linear functional** $`\delta_B(z)`$. Indeed if two local assignments have equal $z$ and different demand, subtract. The difference has incoming one and zero internal-piece boundary. It extends by zeros throughout the rest of the piece. In a global direct solution the common symbol sums at the two ends of each socket edge have equal totals. Thus the unit sum propagates to every socket. At least one tuple vertex per socket must have coefficient one, impossible inside a group of at most $b$ vertices. This proves determination. Linearity on the image follows by addition, and one extends to all boundary vectors by basis extension. The argument also works when the demand edge itself crosses. Nonempty subsets of the allowed masks obey the same identity.

For every group $g$ meeting the task, project $`S_g`$ to just those incident crossing coordinates **internal to the piece**. Call the result $`I_{B,g}`$. The predicate $`f_B`$ asks for matching values on those edges with local vectors in $`I_{B,g}`$ and $`\delta_B(z)=1`$. Only the fixed functional uses a particular group. No internal wire or absent activation is an input to this predicate. It is increasing in each space, and has ordinary polynomial gate cost in the number of groups by the constant local descriptions and binary elimination.

* On $`A_B`$ a coherent witness gives the required values, retained on enlargement.
* On $`N_B`$ assume first every list is nonempty. For the installed negative, project a group to the local task including **only** that task's constraints, with demand free. This is a linear relation before imposing any other constraints. The projected hull lies in it, also for every smaller word. More explicitly each actual extendible boundary point belongs to that relation, so its affine hull does too. Matching values would extend group by group to a solution of the original failed task. Demand at its endpoint would be one by the functional identity, impossible. Missing lists can be handled by a global positive nonemptiness guard.

These statements do not need the projected lists to factor over tasks. In particular the composition

```math
              f_{C_R}\lor
             (f_{C_L}\land f_Q\land\bigwedge_i f_{D_i})             \qquad (8)
```

with nonemptiness is correct on $`(U_*,V_*)`$. A positive installation has one whole successful term witnessed at once. At a negative installation every term has a failed factor. This also proves correctness if, on a given bin, each factor is replaced by **any** positive separator on its pair restricted to that bin. The circuit need never output the factors individually. The assertion is an upper construction or its contrapositive.

## Pricing two ways of replacing a factor

For every small trial use [the original rank calculation](cuts.md#proof-of-the-price) on $`f_{D_i}`$ composed with the projections. Its group support is $`O(\ell J^\gamma)`$, so all small factors together cost $`O(P^3)`$ across all short bins. For a given bin, if the three large pair tests each cost at most $`P^8/4`$ on their tails, combine them in (8). After gating by nonemptiness and the two original rank thresholds, the price is at most $`3P^8/4+O(P^3)\lt P^8`$ eventually. Above the bin force one, below it zero, as in (4). This proves statement 1. In any disjoint packing, intervals with $`h-l+1\gt w`$ have at least $w$ integer points. Assign each other interval to a witnessing large task. This proves (7) since the assigned subfamilies remain disjoint. These pairs and the same thresholds can also be used after intersecting the starting restricted comparison with $Z$.

For statement 2 use as isolated input **point flags of independent nonempty affine spaces** $`I_g`$ on the specified task coordinates, and require $`f_B`$ on these inputs. This version may include extra inputs outside the actual projections. In fact one can impose just acceptance on projections from $`A_B`$ and rejection on projections from $`N_B`$ with every list nonempty. These are now promises on the projected arrays alone. Either version gives the bound. Let

```math
                     r_B=\sum_g\dim I_{B,g},\qquad
                     d_B=R-r_B .
```

Use zero-dimensional projections at groups outside the task. Both quantities have positive unary thresholds on nonempty inputs. Indeed for each group let $`L_g`$ denote the direction space of $`S_g`$. If $`\pi`$ is the projection at that group, the rank difference is $`\dim(L_g\cap\ker\pi)`$. This is increasing. Point flags of $`L_g`$ are ORs over pairs in $`S_g`$ of the given difference. The dimensions use constant-size local tables, and both totals use $`O(P^2)`$ gates. This is an exact treatment of variable projection loss, even when a new direction changes both the visible and the discarded coordinates. Subtracting two arbitrary increasing counts need not have this property.

Let $`a=7l,\ z=7(h+1)-1`$. For each integer $`0\le i\le z`$ buy a positive test $`B_i`$ on the isolated ranks in $[a-i,z-i]$ intersected with their range, taking arbitrary constants for empty bands. Use

```math
            \bigvee_{i=0}^z
           \big([d_B\ge i]\land[r_B\ge a-i]\land B_i\big).          \qquad (9)
```

On $`a\le R\le z`$ the choice $`i=d_B`$ is available. Every passing guard has $`a-i\le r_B\le z-i`$, since $`i\le d_B`$. Hence the expression is correct on the required in-bin words. It does not branch on a signed equality test. Let $`K=2^k=O(P)`$ and $B'$ bound one such isolated test. The total for one global bin, using this for all large terms, is at most $`21KB'+O(P^3)`$. If all needed tests were at most $`P^8/(42K)`$, this would fit. This proves statement 2. One may share across bins by tabulating each isolated start and width once, $O(Pw)$ tests per large factor for all sliding bins or $O(P)$ per factor for a common width with the last interval extended past the rank range. Individual $`o(P^7)`$ prices suffice for that latter joint use. The small trials require no assumption.

## What this leaves open

The inequalities hold at every sufficiently large order and separately along subsequences. A hard interval of a full physical task need not come from these generated closures. At a larger fixed threshold $`P^a`$ with $`a\ge8`$ the same price argument gives $`P^a/4`$ on one large pair and $`\Omega(P^{a-1})`$ for one isolated band. The transfer changes no host or circuit label. Using the cheap decisions to select a coarser rank, in contrast, would change the actual NOT word.

No narrow-band upper bound on arbitrary projected **large** tasks was assumed. Restricting the controls to fixed witnesses as in [the two full-side tests](bypass.md) avoids this issue. The stronger quantifier admitting all their raw words retains it. The linear functional observes demand, without computing which settings meet it.
