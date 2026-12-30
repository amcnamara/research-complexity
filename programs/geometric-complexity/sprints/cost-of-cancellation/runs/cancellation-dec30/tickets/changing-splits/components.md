# How one table can pay equal-outside changes on all splits

**COVER · author candidate.** Compare [Absorption, (4)–(6)](../outside-switches/absorption.md) at `7a9cbc9d6caf8092e0927421b75843deb5023e85`. We test the numerical equality there for **signed mixtures within each split**, allowing a different rule on every split at the outset. For all sets of a fixed size the changes must in fact agree. There is a converse with an additive $2D$ budget. This result concerns a particular payment requirement. Ordinary nonnegative factorization imposes no such equality.

## 1. Setup

Let $`C_n`$ be the hull of binary words $`p(x)`$ recording singles and all distinct pair products, $`D=n(n+1)/2`$. Use any real nonempty polytopes $`C_n+Q=R`$, after any proposed redesign or common addition. A column is indexed by a **distinct point** $`S=p(x)+v`$ with $`v\in Q`$, across every real row price $w$. Use one exact table

```math
                 h_R(w)-w\cdot S=f_w Z(S),\qquad f_w,Z(S)\ge0           \qquad (1)
```

of width $b$. This is the usual positive lift model with free equations, arbitrary real affine outputs and possibly unbounded fibers. Optimal LP multipliers and one preimage per sum give (1). Conversely equate the facet slacks to the corresponding row factor times a nonnegative vector. Every vertex has a column and the equations keep the image inside $R$.

For an outside label set $B$ write $`J_B`$ for the coordinates supported entirely in $B$ and $`U_B`$ for the remaining coordinates, including free pairs. A primary price $a$ is supported on $`J_B`$. Write $`F_X(a)`$ for the entire winning face of $X$. Give each split its own binary integer code $`d_B`$ on its outside singles, using the first $`|B|`$ nonnegative powers of two in any order. A sum is **separated for $B$** if some decomposition $`S=p(x)+v`$ satisfies

```math
       v\in F_Q(a),\qquad
       \mathrm{dist}\big(d_B(p(x)),\, d_B(F_{C_n}(a))\big)\ge1.          \qquad (2)
```

Two separated sums with the same $`J_B`$ coordinates form a $B$-edge. No common witnessing price or decomposition is required. Join by all these edges over the tested splits and call the connected components $K$. Use singleton components too. Connectivity always means a finite path.

For one split at a time take arbitrary finite real linear combinations of its oriented edges. Let $`\delta`$ be the resulting combination of endpoint differences in the display, $u$ the same combination of column differences. The required equality is

```math
          \|\mathrm{diag}(f_w)u\|_1=\sum_{c\in U_B}|w_c|\,|\delta_c|
                              \quad\text{for every }w.                 \qquad (3)
```

This allows arbitrary widths, row choices and nonnegative columns. It does not prescribe any actual slot, copy or preimage.

## 2. What a single split and an overlapping pair force

Discard coordinates of the factorization that every row kills. For each split, if $`\delta=0`$ then (3) forces $u=0$. Thus the changes define a linear map on the span of the display differences. This span is all of $`\mathbb R^{U_B}`$ for $B$ nonempty with a free label. To see this, fix any outside binary word for the column and expose a **different** outside word strictly by a unary price. Any one negative winner can be used throughout that experiment. Vary one free bit $i$ with all other bits zero to get the coordinate vector of its single. Turning on one additional bit $j$ adds just the $ij$ coordinate to that difference. A fresh outside experiment is allowed if $j$ is outside. Taking the difference of the two differences gives $ij$ alone.

Write $`v_c^B`$ for the column change representing a unit change of coordinate $`c\in U_B`$. Then

```math
                    f_w v_c^B=-w_c,\qquad
             \|\mathrm{diag}(f_w)v_c^B\|_1=|w_c|.                       \qquad (4)
```

Within one split these vectors have **pairwise disjoint supports**. Indeed apply (3) to both the sum and the difference of two coordinate vectors. In a slot where both changes are nonzero and the row is positive one of the two triangle inequalities would be strict. Every remaining slot is read by some row. Each vector uses at least two slots of opposite signs, by the two signs in (4).

Here is the overlap test. Suppose $`B,B'`$ share an outside label $h$ and a free label $i$. Take primary $a$ pricing just $h$ positively and any one maximizer in $Q$. Every column word with outside bits all zero on both sets is separated for both, even though the primary leaves all other labels tied. Toggling $i$ from the zero word gives

```math
                               v_i^B=v_i^{B'}.
```

With an additional common free bit $j$ on, subtraction gives $`v_{ij}^B=v_{ij}^{B'}`$. In the opposite experiment price $h$ negatively and toggle $i$ with **all** other bits one. Every outside code is maximal and separated from all words with $h$ zero. Thus the sum of the vectors over the full star of $i$, meaning its single and every incident pair, agrees as well. These comparisons use identical point columns for the two splits.

In particular fresh independent nonzero change slots for the two splits are impossible even just for $i$. If $h$ is the leading bit of both codes, one may keep $h$ zero and vary every other bit under the first experiment. This identifies the vectors on all pairs incident to $i$ except possibly $ih$, which then follows from the star sum. The argument does not identify a traded coordinate just by calling it free in the other split.

## 3. All fixed-size sets

Use **all** $s$-subsets with $`2\le s\le n-3`$. Every coordinate now has one vector $`v_c`$ valid in **every** split where $`c\in U_B`$. All these vectors have mutually disjoint supports.

**Proof.** Fix $i$. The $s$-sets avoiding $i$ are connected by one-element exchanges, each retaining at least one label. The single vector and full star sum are therefore fixed. For each $`j\ne i`$ the sets avoiding both $`i,j`$ are also connected, giving a common both-free vector $`v_{ij}`$. Any two distinct such vectors in the star are disjoint since at least three labels can be free simultaneously.

Suppose $i$ is free, $j$ outside and $j$ is **not** the leading bit of $B$. Keep its leading bit $h$ in a split $`B'`$ avoiding both $`i,j`$. Price $h$ positively and choose one negative winner. Toggle $i$ with only $j$ on among the other bits. The code on $B$ is strictly below the weight of $h$ and on $`B'`$ is zero, so both differences use identical separated columns. Removing the common single gives $`v_{ij}^B=v_{ij}`$.

It remains to check the leading bit. For any $B$ avoiding $i$ with leader $j$, write $`v_{ij}^B=v_{ij}+d`$. The vector $d$ is independent of $B$ because the full star sum is fixed and every other entry has already been identified. At least two different leaders occur, since all $s$-sets avoiding $i$ are used and no label belongs to every one. Take a split with a different leader $k$. In it the vector $`v_{ik}+d`$ is disjoint from $`v_{ij}`$. Also $`v_{ik}`$ is disjoint from $`v_{ij}`$ by the both-free comparison. Hence $d$ vanishes on the support of $`v_{ij}`$. Now (4) for $`v_{ij}+d`$ and $`v_{ij}`$ gives

```math
     |w_{ij}|=|w_{ij}|+\|\mathrm{diag}(f_w)d\|_1 .
```

Every slot is read somewhere, so $d=0$. This applies also with the other endpoint free. Finally any two coordinates can simultaneously lie in $`U_B`$ by leaving at most two chosen labels free and filling up to the prescribed free size. Their vectors are disjoint by Section 2.

Thus (3) automatically extends to **mixed paths and signed mixtures across different splits**. In particular a mixture with total display change zero has total change zero even before multiplication by a row. The changed slots alone cost at least $2D$. This is linear in $D$ and cannot be added once per split.

## 4. Exact reduction to the slack of component boxes

Use the same family as in Section 3. For each component $K$ let $`P_K`$ be its closed coordinate box, using the infimum and supremum in each coordinate. Define the residual table, with one column per component,

```math
                         A(w,K)=h_R(w)-h_{P_K}(w).                     \qquad (5)
```

If any entry is negative, (3) is impossible at **any** cost. Otherwise let $r$ be the least width of a nonnegative factorization of (5), possibly infinite. The least width $`b_{\rm pay}`$ of (1) satisfying (3) obeys

```math
             \max(2D,r)\ \le\ b_{\rm pay}\ \le\ r+2D.                  \qquad (6)
```

**Necessity.** On one component, telescoping gives $`Z(S)=z_K+\sum_c S_c v_c`$ with a single intercept $`z_K`$. Take the infimum of each column entry separately over that component to form a nonnegative vector $`m_K`$. Each entry uses at most one coordinate. By (4), if a slot for $c$ is read positively at $w$, its signed unit change has the sign of $`-w_c`$ and is zero in weighted value when $`w_c=0`$. Consequently the sum of the coordinatewise minima after weighting is exactly

```math
                  f_w m_K=f_w z_K-h_{P_K}(w)=h_R(w)-h_{P_K}(w).
```

There is no demand that all minima be attained at a common point. This proves that each box lies inside $R$ by separation and gives the width bound on (5).

**Sufficiency.** Given a factorization of (5), use the same component column throughout $K$. For $`P_K=\prod_c[l_c,u_c]`$ append the two entries $`u_c-S_c,S_c-l_c`$ per coordinate, with row coefficients $`[w_c]_+,[-w_c]_+`$. This adds exactly $`h_{P_K}(w)-w\cdot S`$. Every edge stays in one component, so the two-slot rule realizes (3), even jointly across splits. It uses one column per point regardless of how many decompositions witness membership.

For a single split or for a component of its edges alone, the same argument works on the varying coordinates with the others fixed. A useful test for one outside total is therefore containment of the box of **all** its separated sums, regardless of the prices witnessing them. Separate boxes on a preselected list of decompositions do not suffice.

## 5. What remains to be paid

The reduction is uniform under redesign. Apply it to the new $`Q,R`$ and their own full edge graph after any common addition. In particular an addition costing $`O(b+D)`$ with that order of simultaneous table width exists exactly when an addition at that cost makes (5) nonnegative of width $`O(b+D)`$. The residual width is a genuine extra condition. Containment alone supplies no bound of that order. Conversely finite containment gives some finite width for a polytope, directly. Subdivide the price space by a common refinement of the normal fan of $R$ and the coordinate orthants. On each cone (5) is linear in $w$ for every $K$, and conic combinations of its finitely many generating rays yield a finite factorization. This can be very large.

An obstruction to (3) does not lower bound the least unrestricted positive lift after cancellation. Such a lift could use changes whose weighted sum norms are larger than the minimum in (3), or depend on the chosen pair even at equal display difference.

## 6. Adverse case, scale and checks

A product of separate copies of (1) with the changes routed into disjoint slots by split fails already on two intersecting splits with a common free bit. The same signed vector cannot use two disjoint supports and have nonzero reading on the single price. This rejects that assignment of preimages and payments. It says nothing yet about a different assignment in a product lift.

Even a target copy plus an arbitrary coordinate box on both sides need not work. Take $`Q=C_n+H`$ with $H$ an axis-aligned box. Choose two free bits $`i,j`$, a strict outside primary and two distinct outside words, the second winning. In a sum of two words plus a member of $H$, use the first word as target and the second as the negative word. Fix their outside bits and take the same maximizing outside coordinates of $H$. All free completions and remaining box coordinates are allowed. At $w$ giving score $`x_i x_j-x_i`$ the support of $`R=2C_n+H`$ equals $`h_H(w)`$. Yet the coordinate box of this separated family reaches $`2+h_H(w)`$ by taking the two products high and the two singles low. This contradicts Section 4. The test still applies with $H=0$ and with either orientation witnessed via a different primary. Thus unbounded padding in independent coordinates alone is insufficient. For the target alone a single split also fails in this way with excess one.

At $`b=O(D\log D)`$, once a proposed addition has passed the box containment test, the first missing bound is $`r=O(b+D)`$ for the **one** residual table, or a proof that such containment or width is impossible uniformly over cheap additions. The $2D$ slot count is below the counting scale. Even failure with unlimited width on a particular pair does not imply $`\omega(D\log D)`$ on arbitrary positive lifts.

[Exact replay](components.py) checks all 1,024 code orderings on the ten two-label splits of five labels, with 30,720 leader checks and 729 scalar correction tests on three slots. On $`Q=C_5`$ it checks 528 distinct sums, 496 with swapped witnesses, and 60 nonempty equal-outside groups whose boxes violate a correlation inequality by two. [Lean](Components.lean) checks six steps on equality, disjointness, the possible leading-bit correction, endpoint minimization and interval payment. Reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The path, lift and general rank arguments are hand proofs.

```sh
t=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/changing-splits
python3 -B "$t/components.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$t/Components.lean")
```
