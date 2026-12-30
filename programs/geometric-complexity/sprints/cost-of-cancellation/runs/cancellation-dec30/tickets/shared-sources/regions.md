# Sharing a minimum restriction inside an all-price scalar graph

A symmetry of the required scalar can identify the full computation on separated open regions. Simply sorting indices and carrying their pair coordinates at ties would give a discontinuous map. The argument here confines relabelling to regions where there is a strict margin and keeps the exact scalar everywhere else. This is a conditional statement about representations. It presupposes realizations of the scalar and supplies no way of obtaining them.

## A locality lemma

Let $`f`$ be any positively homogeneous real scalar on $`\mathbb R^D`$ with a finite signed affine and binary maximum realization. Use homogeneous graphs. This does not change the minimum, even for finite uniform error on every input, since the limit of the output divided by the scale on each ray removes all biases. The same argument works on a union of positive rays. Write $`g`$ for the all-input minimum. Suppose $`f(Pw)=f(w)`$ for each of a family of coordinate permutations $`P`$. Consider open cones $`K_r`$, nested by inclusion in a real interval of radii. Write $`h(r)`$ for the minimum to agree with $`f`$ throughout $`K_r`$. Since $`h`$ is integer valued, nondecreasing and bounded by $`g`$, there are $`r_- \lt r_+`$ with $`h(r_-)=h(r_+)=h`$, even within any prescribed open subinterval. Fix any minimum graph $`B`$ for the larger cone.

Assume homogeneous signed preprocessing provides a vector $`U(w)`$ and nonnegative scalar $`T(w)`$ with these properties.

* Where $`T(w)\gt0`$, $`U(w)`$ is a symmetry applied to $`w`$ and belongs to $`K_{r_+}`$.
* Throughout each copy $`P K_{r_-}`$, $`U(w)=P^{-1}w`$, every preprocessing comparison is strict with fixed choice there, $`T(w)\gt0`$, and $`\lVert w\rVert_\infty\lt M T(w)`$ for one constant $`M`$.
* The preprocessing uses $`b`$ physical maxima **in total** over the family. In particular it is not separately instantiated for each $`P`$.

Let $`A`$ be a minimum homogeneous graph of size $`g_0`$ on $`\{T=0\}`$. Have it defined by the same graph on the entire space, with unrestricted values elsewhere. Put $`[v]_t=\max(-t,\min(v,t))`$ for $`t\ge0`$. For fixed sufficiently large $`N`$ there is the identity

```math
 \begin{aligned}
 V_i(w)&=w_i-[w_i]_{M T(w)},\\[0pt]
 f(w)&= A(V(w))
       + [B(U(w))-A(V(w))]_{N T(w)} .
 \end{aligned}                                                          \qquad (6)
```

Its cost is at most

```math
                   g_0+h+b+2D+2\ \le\ 2g+b+2D+2.                         \qquad (7)
```

All appearances of $`A(V)`$ are one shared scalar. On $`T=0`$ the last term vanishes and $`V=w`$. Elsewhere $`B(U)=f(w)`$, so it suffices to have $`|f(w)-A(V(w))|\lt N T(w)`$ there.

For this last comparison take the common finite polyhedral subdivision into closed cones where the difference and $`T`$ are linear, using their finite homogeneous graphs. The difference vanishes wherever $`T=0`$. In each cone take a finite generating list. On its generators with $`T\gt0`$ take the absolute difference divided by $`T`$. A strict positive upper bound for all these finitely many ratios works everywhere by linearity and the triangle inequality. To see finite generation directly, start with the two signs of each coordinate vector for all of space and intersect successively with homogeneous halfspaces. For one halfspace $`l\ge0`$ keep the nonnegative generators and add the zero combinations $`v/l(v)+u/(-l(u))`$ for $`l(v)\gt0\gt l(u)`$. In any conic sum in the halfspace, the positive $`l`$ mass covers the negative mass. Pair these masses, consuming at least one term each time, to get the stated decomposition. This also handles lineality. No bound on the coefficient $`N`$ or its bit length is used.

## What is indispensable

Throughout each smaller copy the input clips are strict and $`V=0`$ identically. All gaps in $`A`$ vanish identically there. The two output clip comparisons are strict and the output reduces to $`B(P^{-1}w)`$ on an **ambient open** cone. Every actual incident word of $`B`$ occurs here with exactly its original labels. Projection back to the cone changes raw coefficients by a permutation. The inactive graph receives the zero map on this open set and contributes no ambient gradient. Its tied comparisons have zero raw rows after the input substitutions.

There is a necessity statement stronger than the existence of a surviving path. Keep the interfaces and outer arithmetic of (6). On **any one** of the smaller copies the target lies strictly between the output clipping bounds relative to $`A(0)`$. The clip can return this target only when its argument already gives it. Thus any replacement for $`B`$ correct even on this one copy must use at least $`h`$ maxima. This still holds if the replacement can read all raw skips, guard values and the inactive graph's values, since those readings are linear there. Pull them back by $`P`$ to obtain a graph on $`K_{r_-}`$. In particular **each physical maximum of the same $`B`$ is necessary on each copy** against deletion, fixing either slot, or replacement by an affine combination of earlier readings, even if the rest of $`B`$ can be redesigned at the reduced cost. Similarly replacing $`A`$ while keeping the interfaces requires at least $`g_0`$ gates because on $`T=0`$ its value is the answer. If $`g_0=0`$ the second assertion is empty.

This is minimality of the two restrictions, each tested at its own interface. It says nothing about whether a completely different all-input graph can combine the restrictions more economically. In particular (7) is an upper estimate on the size of a representation with the asserted sharing. Nor is a gate which is necessary somewhere on every open region necessarily active at a prescribed point of that region.

## A limitation of the one-copy shortcut

For the permutation action on singles and unordered pairs, $`n\ge3`$, a nonidentity permutation moves at least two independent coordinate differences. A single transposition interchanges two singles and also two pairs meeting a third label. A permutation with at least two independent single differences needs no pair argument. Thus each fixed subspace has codimension at least two. Their finite union has path-connected complement. Indeed join any two points of the complement by two segments through a point outside all spans of either endpoint with each fixed subspace. Each such span is proper.

Consequently any continuous $`U`$ required to satisfy $`U(w)\in\{Pw:P\text{ a label permutation}\}`$ **everywhere** uses one fixed permutation on this complement. The chosen permutation is locally constant there by freeness, finiteness and continuity, hence constant and determined everywhere by density. Such a map cannot undo two different label permutations on two open regions. This is the connected free-locus argument of [Dym, Lawrence and Siegel, Theorem 2.8](https://arxiv.org/pdf/2402.16077#page=6) applied to a continuous orbit choice. Their theorem concerns frames which preserve continuity. The elementary argument here needs no equivariance of $`U`$. Equation (6) avoids the premise precisely where $`T=0`$. It makes no claim that two evaluated subgraphs are necessary for an arbitrary invariant scalar.

[Regions.lean](Regions.lean) checks the selector identity in `guarded`, recovery of the interior value in `essential`, and the generator bound under nonnegative combinations in `coneBound`. Existence of the cones, finite generation, the reduction of local cost and the topological obstruction are hand arguments.
