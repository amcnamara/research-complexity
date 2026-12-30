# What must happen over every outside edge

**COVER · necessary conditions on the negative polytope and any added guards.** Use [Components](components.md) at `9ad12e88382b12e530f2f103ed7931586eb3ae2a`. Take any one tested split $B$ of size $`s\ge2`$ with $`f=n-s\ge3`$ free labels. Suppose a common table satisfies (1) and (3) there. All the assertions apply to the final pair $`C_n+Q=R`$, with no restriction on its construction. Sections 4–5 also test a specific order of common additions.

## 1. A tied primary and its refinements

For each unordered pair of different outside words $`x,y`$, put $`\delta=p_B(x)-p_B(y)`$ in the outside display. Here $`p_B`$ records just the singles and pairs inside $B$. The segment between the words is exposed in $`C_s`$. Indeed minus the product of the Hamming distances to $x$ and to $y$ scores zero precisely on these two words. On binary inputs this is an affine function of singles and pairs. Hence in the primary price space on $`J_B`$ there is a relatively open patch of the hyperplane $`\delta^\perp`$ exposing just these two outside words.

Choose $a$ in that patch avoiding ties between any two projected vertices of $Q$ whose difference is not parallel to $`\delta`$. This removes only finitely many proper subspaces. Do this simultaneously for any specified finite list of additional polytopes when needed. Let

```math
 T=F_Q(a),\qquad T_+=F_T(\delta),\qquad T_-=F_T(-\delta),
 \qquad E=\pi_{J_B} T.
```

Extend prices by zero as necessary. The projection $E$ is a point or a segment parallel to $`\delta`$, and both endpoint faces are retained, even when they coincide. For small enough $`\eta\gt0`$ the primaries $`a\pm\eta\delta`$ expose these same subfaces on $Q$ and strictly select $`x,y`$ respectively on the target outside labels.

For either sign choose $v$ maximizing a price $z$ on $`T_\pm`$, where $z$ is supported only on singles and pairs entirely free. Take the **opposite** outside word in the target summand and all its free completions, always adding the same $v$. They are separated at the refined primary by distinct integer codes. They have identical outside totals and all maximize the **unrefined** primary $a$ on $R$. Their coordinate box lies in $R$ by Section 4 of Components for one split. Test its support at $L a+z$ for sufficiently large $L$ so that the actual maximizing face refines $a$. Cancelling the common primary value gives

```mathspace
       h_T(z)-h_{T_\pm}(z)\ \ge\
       h_{[0,1]^{f+q}}(z)-h_{C_f}(z),\qquad q=\binom f2 .                \qquad (1)
```

The free box uses coordinate extrema from possibly different completions. Only target words and actual negative winners were used to force it. In particular a tie on the negative side cannot be broken in advance.

## 2. How many independent directions are needed in the winning face

Let $P$ take the free display to $q$ coordinates by $`(Pu)_{ij}=u_{ij}-(u_i+u_j)/2`$. For any $`w\in\mathbb R^q`$ take $`z=P^\top w`$. Write $A$ for the sum of the positive weights of $w$ and $N$ for the sum of the absolute negative weights. For a binary assignment the score is minus half the sum of weights across its cut, so $`h_{C_f}(z)\le N/2`$. The single prices sum to $N-A$, and all prices sum to zero. Thus the box support is at least $`(A+N+|N-A|)/2=\max(A,N)`$. The defect is at least $`(A+N)/4`$. By (1) and separation,

```math
   \mathrm{conv}(P T_+\cup P T_-)+[-1/4,1/4]^q\ \subseteq\ P T.         \qquad (2)
```

In particular $E$ is a genuine exposed edge of $`\pi_{J_B}Q`$. For **every** nonzero $w$, all vertices maximizing $w$ on the projected free coordinates of $T$ must come from the relative interior of $E$ in the outside projection. Consequently the vertices of $T$ projecting to that relative interior have projected convex hull under $P$ equal to $PT$ by support equality. This hull has dimension $q$, so at least $q+1$ vertices of $Q$ are needed there.

Let $W$ be the linear span of the directions of the edges of $T$ whose outside projection is nonconstant. Then

```math
                         T\subseteq T_-+W.                              \qquad (3)
```

Indeed from each vertex outside $`T_-`$ an edge descends strictly in $`\delta`$ score. To see this, slice off the vertex by a hyperplane of a strictly exposing functional between the highest and second highest vertex values. A segment to a lower-score point in $`T_-`$ crosses that slice below the vertex in $`\delta`$ score. Some slice vertex does too, and every slice vertex lies on an incident edge since a point interior to a face of dimension at least two could move both ways in the slice. Iterate to reach $`T_-`$ and use convexity. Every edge traversed has nonconstant outside projection.

If $PW$ is proper, some nonzero $w$ annihilates it, contradicting strict gain over $`T_-`$ in (2) by (3). If $`\dim W=q`$, the map $P$ on $W$ is an isomorphism. Write the $`\delta`$ score on $W$ as $`w\cdot P`$ for some $`w\ne0`$. For each $`v\in T`$ choose $`u\in T_-`$ with $`v-u\in W`$. Then $`w\cdot P(v-u)=\delta\cdot(v-u)\ge0`$, contradicting strict gain in direction $-w$. Hence $`\dim W\ge q+1`$. The spanning edges are edges of $Q$ since $T$ is a face.

## 3. Size of two explicit presentations

The directions $`\delta`$ for the unordered pairs are distinct even up to scaling. Nonzero single entries determine the scale up to sign and recover the two ordered bits on each changed label up to simultaneous reversal. Pair entries with any changed label then recover every unchanged bit. Thus the edges $E$ above are distinct with disjoint relative interiors. No edge direction of $Q$ counted in Section 2 for one of these edges can count for another, as its outside projection is nonzero. For just this split **each** of the vertex count and the number of nonparallel edge directions of $Q$ is therefore at least

```math
                            (q+1)\binom{2^s}{2}.                         \qquad (4)
```

At $`s=\lfloor n/2\rfloor`$ this is $`\Omega(D2^n)`$ with $`D=n(n+1)/2`$. For the control $Q=0$ before addition and the supplied simplex cost $`b=2^n`$ for $`R=C_n`$, this rules out both a convex hull of $`O(b+D)`$ points and a zonotope with $`O(b+D)`$ generators as the addition. Indeed a zonotope edge is parallel to a generating segment by taking the maximizing face in each summand. It leaves arbitrary projected lifts open. The [one-split construction](../outside-switches/absorption.md) at `7a9cbc9d6caf8092e0927421b75843deb5023e85` already achieves $`O(b+D)`$ inequalities for that one split. The many required vertices and edges are compatible with that budget.

## 4. Force a contribution from a new addition, on all splits

Start instead with **any** old pair $`C_n+Q_0=R_0`$. Add the same simplex

```math
             H=M\,\mathrm{conv}(\{0\}\cup\{-e_c:c\ \text{a pair}\})
```

to both sides, using at most $`\binom n2+1`$ additional inequalities on either side. Choose $`M\gt d=\mathrm{diam}_1 Q_0`$. Allow any further common addition $A$ and put $`Q=Q_0+H+A`$. Charge each supplied budget for both additions. The same $H$ works before knowing $A$, all the tests or any factor choices.

Use $x$ all ones and $y$ all zeros on $B$. The primary with target score $`-\sum_{i\lt j\in B}(x_i-x_j)^2`$ exposes precisely that edge. The single prices are negative and the pair prices positive on $B$. Keep these signs in the generic choice of Section 1 and in both refinements. For a summand $X$ write

```math
             D_X^\pm(z)=h_{F_X(a)}(z)-h_{F_{F_X(a)}(\pm\delta)}(z).
```

These quantities are nonnegative and add over Minkowski sums. Price two distinct free pairs at minus one, zero elsewhere, to get $z$. For $H$ the zero point and both corresponding negative axes maximize all three primaries. For a chosen sign take a $z$-maximizer on each refined face of $`Q_0,A`$, the opposite target word with free bits zero, and the three displayed choices of simplex point. The three separated sums have the same outside total. At $L a+z$ with sufficiently large $L$ the base slack and the two endpoint slacks are respectively

```math
    M+D_{Q_0}^\pm(z)+D_A^\pm(z),\qquad
    D_{Q_0}^\pm(z)+D_A^\pm(z),\qquad D_{Q_0}^\pm(z)+D_A^\pm(z).
```

Here the target score at the free choice is optimal. The variation required by (3) of Components between the two endpoints is $2M$. Thus even that individual equality requires

```math
                   D_A^\pm(z)\ \ge\ M-D_{Q_0}^\pm(z)\ \ge\ M-d\gt0.     \qquad (5)
```

With zero contribution from $A$ the variation is at most $2d$ for **every** table and the two decreases must overlap by at least $M-d$ in the common base payments. This follows by adding the endpoint slacks and bounding the maximum of the two decreases by the base as in [Stack, Section 1](stack.md). Signs of the individual coordinate increments have no effect here as each net drop is $M$.

## 5. Covering the tested sets by projected guards

Allow $A$ to be a sum of any finite number of the following blocks with independently chosen data. One block has a label set $`T'`$ of any size, any polytope of pairs $`(y,l)`$ with $y$ on $`J_{T'}`$ and $`l\ge0`$, and outputs $y$ on $`J_{T'}`$ together with an independent box

```math
                      |u_c-b_c|\le r_c l\quad(c\in U_{T'}),\qquad r_c\gt0
```

on the remaining coordinates. Centers and scales are fixed per coordinate within a block. This includes the projected additions (3) of [Stack](stack.md), even with different starting projections, codes and magnitudes. Independent fixed coordinate boxes may also be added.

For **each** tested $B$ at least one block must have $`B\subseteq T'`$. Choose the generic primary of Section 4 also avoiding all unwanted projected vertex ties of the blocks. Suppose $`j\in B\setminus T'`$ and take $`i\in B`$ different from $j$. Both $j$ and $ij$ are in the box. At every optimizer $`u_j=b_j-r_j l`$ and $`u_{ij}=b_{ij}+r_{ij}l`$. Differences on these two outputs have opposite weak signs. A nonzero projected difference would have to be a multiple of the all-ones $`\delta`$, which is impossible. Thus the entire winning face projects to a point on $`J_B`$, and both refinements retain it in full. The block contributes zero to (5). A fixed box also contributes zero. Summing proves the necessity. On the unpadded control $`Q_0=0`$ this same covering conclusion follows directly from (1)–(2).

If the blocks use at most $s$ labels this forces a distinct contributing block per tested split, starting with two splits trading one coordinate. With all size-$s$ sets tested and $`s\le |T'|_{\max}\le t`$, the block count is at least

```math
                     \frac{\binom ns}{\binom ts}\ \ge\ (n/t)^s.          \qquad (6)
```

In particular it is exponential at balance when $`t\le(1-\epsilon)n`$ for any fixed $`\epsilon\gt0`$. Under **separate** block accounting, a contributing block in this case needs a positive radius somewhere to change the free support if $`T'=B`$. For the specific $`T'=B`$ blocks of [Stack](stack.md) the displayed construction spends $`2|U_B|=\Theta(D)`$ inequalities just on the box, and any separate formulation of a block with positive radius has at least $`|U_B|`$ inequalities by dimension. Indeed a bounded image admitting a lift with $k$ inequalities has dimension at most $k$ since the linear output kills the kernel of their linear parts on the equation space.

At $`s=\lfloor n/2\rfloor`$, for blocks of size at most $s$, this costs $`\Omega(D|\mathcal B|)`$ in separate lifts on a family $`\mathcal B`$. It exceeds $`D\log D`$ for $`\omega(\log D)`$ tested splits. On all splits it even exceeds $`O(2^n+D)`$ by a growing factor since $`\binom ns\ge2^n/(n+1)`$. Thus one cannot get the desired bound this way even starting with the supplied simplex formulation on the control. A separate lift on each summand is a restriction. Neither (4) nor (6) counts inequalities in a joint formulation or in a redesign outside this class. A single block with $`T'`$ the entire label set evades this covering test.

## 6. Checks

[Exact tests](walls.py) recover all $`6,28,120,496`$ distinct directions for sizes two through five and verify both strict refinements by the quadratic formula. Of 15,625 free weight vectors on four labels, 15 nonzero ones attain the quarter bound. The script also checks 210 choices of split and sign and 4,830 ordered pairs of unequal size-four splits on eight labels for the missing-label test.

[Lean](Walls.lean) checks the cut identity, support estimate, scalar descent argument, mixed signs and repair inequality. Axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The generic choices, face, dimension and counting arguments are by hand.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/walls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Walls.lean")
```
