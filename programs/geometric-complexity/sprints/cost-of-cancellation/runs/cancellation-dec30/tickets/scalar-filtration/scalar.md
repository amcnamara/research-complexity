# How many bars can the scalar answer force?

**Candidate for the scale obligation.** Fix the following test before seeing any scores. A set of prices passes at loss $t$ if one point of the target polytope is within $t$ of optimal for every price in the set. The point may be fractional. Use ordinary homology over any one field, and count nonempty intervals with multiplicity, including the infinite one.

For a nonempty real polytope $P$ in $`\mathbb R^D`$, $`D\ge1`$, write $N(P)$ for its number of nonempty faces including itself. Let $B(P,W)$ count the bars over all degrees for a finite nonempty list $W$ of prices. Then

```math
\max_W B(P,W)=\frac{N(P)+1}{2}.
\qquad (1)
```

This holds even if every price must have unit norm in any one prescribed norm and must expose a unique vertex. The upper bound allows arbitrary ties, repetitions and zero prices. The [realization proof](orders.md) also lets the experimenter prescribe the order of the proper positive-dimensional faces, subject to strict increase under inclusion. The list can depend on $P$ and is fixed across competing descriptions. It can be very long.

The test is invariant under all exact scalar implementations and common additions. Its best possible bar **count** gives exactly a face count. It cannot by itself raise a logarithmic face bound. The [paired test](paired.md) fails even scalar invariance. The [simplex example](simplex.md) shows how the entire homology sequence at sampled levels can be encoded by the price list while the matching readout stays fixed.

## Why this is a scalar observation

Write $`W=(u_i)_{i=1}^m`$, $`h(u)=\max_{x\in P} u\cdot x`$ and $`s_i(x)=h(u_i)-u_i\cdot x`$. Put a nonempty subset $I$ in $`K_t`$ when $`r(I)\le t`$, where

```math
\begin{aligned}
r(I)&=\min_{x\in P}\max_{i\in I}s_i(x)\\[0pt]
&=\max_{\lambda\in\Delta_I}
 \left(\sum_{i\in I}\lambda_i h(u_i)-h\left(\sum_{i\in I}\lambda_i u_i\right)\right).
\end{aligned}
\qquad (2)
```

Here $`\Delta_I`$ is the probability simplex on $I$. To see the equality, average the slacks with any fixed $`\lambda`$ and minimize the result over $P$. This proves the second line is at most the first. Conversely the compact convex set of slack vectors on $I$ is disjoint from the open orthant where every entry is strictly less than $r(I)$. Separate them with the slack vectors on the high side. The separating normal has nonnegative coordinates because the orthant is unbounded downwards in each coordinate. Normalize its sum to one. Its supremum on the orthant is $r(I)$, proving the reverse inequality. Compactness gives attainment. At zero all tied maximizers are eligible. The complex is empty below zero.

Denote the parenthesis by $`J_h(\lambda)`$. At a **common** mixture it is linear in $h$. Thus if $P+Q=R$ then $`J_h=J_{h_R}-J_{h_Q}`$, unchanged on adding any other summand to both. No marked witnesses are needed. A projection to a different display just pulls back every price by the transpose, and a translation cancels in $J$. An arbitrary recoding need not preserve the unit sphere. If scalar answers are within $`\epsilon`$ on the convex hull of the list, the computed suprema differ by at most $`2\epsilon`$ by the triangle inequality, giving inclusions of the two filtrations in each other shifted by $`2\epsilon`$. Exact bar counts are not asserted stable under that change. Values on the list alone need not suffice. For example $`[0,1]^2`$ and the segment joining its two coordinate unit vectors have equal supports at the two positive coordinate prices and respective joint losses $0$ and $1/2$.

**Why subtraction has to come first.** Take a horizontal unit matching interval and a common vertical interval of length $`s\ge0`$, each starting at zero. Use the three prices $(1,1),(1,-1),(-1,0)$. For the whole list the two gaps are $`\min(\lambda_3,1-\lambda_3)`$ and $`s\min(\lambda_1,\lambda_2)`$. The true horizontal loss is $1/2$. Maximizing separately on the supplied sides gives

```math
r_R=\max\{s/2,1/2+s/4\},\qquad r_Q=s/2 .
```

Indeed at fixed $`\lambda_3`$ split the remaining mass equally and maximize the resulting two linear pieces. For $`s\ge2`$ the separate maxima subtract to zero. Deleting the printed interval restores the direct computation with one binary maximum. This tests the actual scalar values with a common factor across the entire list.

## Why exponentially many possible subsets still give a face bound

The complex $`K_t`$ is the nerve of the closed convex caps $`C_i(t)=P\cap\{s_i\le t\}`$ covering their union $`U_t`$. The natural homotopy equivalences of [Bauer, Kerber, Roll and Rolle, v6, Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23) identify their persistence modules. The cover is finite, indexed by the same list at every $`t\ge0`$, with the inclusion on each cap.

The complement of the union in $P$ is the intersection of $P$ with the **open convex** set $`\bigcap_i\{s_i\gt t\}`$ in ambient space. By [Altmann, Buczyński, Kastner and Winz, v1, Proposition II.2](https://arxiv.org/pdf/1808.09312v1#page=8), the subcomplex $`X_t`$ of all faces contained in $`U_t`$ is a strong deformation retract of $`U_t`$. The idea is to push each partly covered face outwards from a point in its relative interior in the open set, largest faces first. Convexity keeps each outward ray outside the open set once it has left. Crucially the inclusions $`X_t\hookrightarrow U_t`$ commute with all increases of $t$. No compatible choice of retractions is required. This gives one cellular filtration computing all the bars, with face grades

```math
a(F)=\max_{x\in F}\min_i s_i(x).
\qquad (3)
```

The order of the extrema has changed from (2). Formula (3) asks whether **every** point on a face is covered by *some* cap. This is why the argument can use just one cell for each face.

## Exact loss at ties

Let $`f_j`$ be the number of $j$-faces and $`R_j`$ the sum, over distinct grades $t$, of the ranks of the cellular boundary maps from $j$-cells to $(j-1)$-cells **both at grade** $t$. These are the relative boundaries for $`(X_t,X_{\lt t})`$. Use $`R_0=0`$ and zeros above the dimension. Count each positive-length interval with its multiplicity and include all infinite intervals. Write $`B_j`$ for the number of births in degree $j$ and $`D_j`$ for the number of deaths there.

The long exact sequence of each pair identifies the dimension of its relative homology in degree $j$ with the number of births at that step in degree $j$ plus deaths in degree $j-1$. Indeed the outer spaces of the corresponding short exact sequence are the cokernel and kernel of the inclusion maps. Sum over all steps. Cellular dimensions give

```math
B_j+D_{j-1}=f_j-R_j-R_{j+1}.
```

Set the death count in degree $-1$ to zero. The final polytope is contractible, so $`B_j-D_j`$ is one in degree zero and zero otherwise. Summing proves

```math
2B(P,W)-1=N(P)-2\sum_{j\ge1}R_j .
\qquad (4)
```

Equivalently $`D_j`$ is the rank of the full cellular boundary in degree $j+1$ minus $`R_{j+1}`$, by induction starting at degree zero. Every facet incidence of a convex cell has coefficient $1$ or $-1$ in oriented cellular chains. Thus equality in the upper bound holds exactly when the grade strictly increases along all proper nonempty face inclusions. Any nested tie includes a facet tie by monotonicity. Tied incomparable faces cause no such deficit. The [unit price construction](orders.md) realizes equality. For a point one price suffices.

## What this charges

For exact supports, let $b$ count inequalities of a polyhedron mapping affinely onto $R=P+Q$, with free equations and arbitrary $Q$. Separately let $G$ count physical binary maxima in an acyclic scalar graph with arbitrary signed real affine gates, biases, bypass wires and fan-out. The same list of probes gives

```math
2B(P,W)-1\le N(P)\le 2^b,\qquad
2B(P,W)-1\le N(P)\le 3^G .
```

* A face $`F_R(u)`$ determines $`F_P(u)`$ as the points $`x\in P`$ for which $`x+q\in F_R(u)`$ for some $`q\in Q`$. Maximizers of a sum are exactly sums of maximizers. Each exposed face pulls back to a distinct nonempty face of the lift. Its tight inequalities identify it even with unbounded fibers. At a relative interior point of that face, the line from any feasible point satisfying the same tight equalities extends a little past the interior point while remaining feasible. Faciality gives membership.
* In a ternary record of comparisons each gate is affine after earlier choices. Its price cell consists of linear equalities and strict inequalities. A segment between two members extends past both within the cell. Every linear form from a target optimizer at either endpoint lies below the affine output there and throughout the extension, so must agree along the segment. Thus the whole winning face is fixed. Each gate gets one record entry despite reuse. Even bounded absolute error on **all** real prices suffices for this bound. On scaling the input by $T$ and dividing the output by $T$, the limit as $T$ grows removes biases gate by gate and gives exact $h$ by homogeneity. This does not apply to a fixed box.

These resource implications use the existing [ordered-prefix report](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` as the comparison. We need only its elementary counts, rederived here. For binary vertices each face is identified by the average of at most $D+1$ affinely spanning vertices, a relative interior point. Padding to a list of length $D+1$ by repeating vertices keeps the average in the relative interior. The integer numerator vector gives $`N(P)\le(D+2)^D`$. Hence a logarithm of this bar count cannot clear order $`D\log D`$. No sharper activation bound, compilation theorem or hard-family lower bound is used.

Even for the unit cube of dimension $k$, the $`2^k`$ sign prices give exactly $`(3^k+1)/2`$ bars. Indeed the slack for each sign word is the $`\ell_1`$ distance to its corresponding vertex. On a $j$-face the largest nearest-vertex distance is $j/2$. All prices have unit infinity norm. This cube needs only $k$ binary maxima and $2k$ ordinary inequalities. Uniform rescaling of prices stretches every finite bar freely if normalization is dropped.

**Decision.** Keep (2) as the scalar test. Retire the total bar count as a route beyond faces. Equation (2) does not require a graph answering a single price to build the nerve or return joint witnesses. A stronger transfer would need to charge an operation on the *same* scalar graph using the numerical values at several mixtures, with a bound on reusing a single gate. The cube and the vertical interval test are necessary controls. See [verification and attribution](evidence.md).
