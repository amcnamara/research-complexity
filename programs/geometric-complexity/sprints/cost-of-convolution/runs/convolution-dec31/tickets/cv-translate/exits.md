# How many original rows distinguish the facet exits?

**Author candidate for [transfer](../../../../../../OBLIGATIONS.md).** Pairwise inclusion among the domains loses the positive body completely. The joint test of which sublists disappear just outside a facet is stronger. For the correlation polytope it forces exponentially many distinct sublists when the positive lift is polynomial. It also forces a subsystem of independent physical rows. The resulting row bounds are below the [verified positive-side floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`.

## Which information survives?

Use [the audited model](audit.md). Fix **any** pair $`R=C+Q`$, represented by real affine images $`U(A),W(B)`$, with $b,a$ inequalities respectively. Both sides count. Allow equations for free. The domain argument works directly on the original polyhedra, even with unbounded fibers. All face images below are compact when nonempty, being polyhedral subsets of a bounded image and themselves polyhedra by linear projection. Only the Euler formula in the audit requires bounded lifts.

Remove always-tight indices from the marked list $J$ of $B$. Write $`P_I=W(B_I)`$ and $`T_I=R+(-P_I)`$ for every $`I\subseteq J`$, including the empty list. Call a list feasible when $`B_I\ne\varnothing`$. Even for incorrect pairs with nonempty images,

```math
 T_I\subseteq T_H \quad\Longleftrightarrow\quad P_I\subseteq P_H.
 \qquad (1)
```

Empty cases agree. For nonempty images subtract the same $`h_R`$ in all support inequalities and reflect. This is ordinary Minkowski order cancellation. It holds for all lists simultaneously. Even comparisons between convex hulls of unions of translated domains cancel the common term, since taking the maximum of their supports commutes with adding it. The same holds under weighted Minkowski sums on the two sides with the same total weight and nonempty inputs. This calculation does not commute with intersection.

For the rest assume correctness. Every feasible domain contains $C$. In fact

```math
 \bigcap_{I\ {\rm feasible}}T_I
 =\bigcap_{v\in Q}(R-v)= C. \qquad (2)
```

The middle equality to $C$ follows from $`x+Q\subseteq R`$ by support subtraction. For equality to the left it suffices to test all vertices of $Q$. Each vertex has a nonempty exposed preimage face of $B$ given by simultaneous tight rows, so its translate of $R$ occurs in the list. Conversely, membership in every translate suffices for every feasible list. Here and below any nonempty exposed preimage face is defined by its always-tight indices **on that face**. Average witnesses to find a point strict on every other index. Extend a segment from another feasible point satisfying those equalities slightly past the average. A strictly worse value would give an improvement. This proves the face description without lift vertices or general position.

In particular any $L$ feasible domains with intersection exactly $C$ imply $`\mathrm{xc}(C)\le Lb`$. Pick one point of each corresponding $`P_I`$. Intersect the $L$ associated translates of $R$. Each lies between $C$ and its own domain, so the intersection is still $C$. Separate copies of the positive lift with equalities on their common output give the inequality count. The negative cost remains part of the original budget. For $`C_n`$ this gives $`Lb\ge(3/2)^n`$ by [Kaibel–Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Below, a smaller test family forces more labels for polynomial $b$.

## What disappears at a facet

Let $C$ be full dimensional, $u$ an outward normal to a facet, $c$ in its relative interior and $`z=c+\epsilon u`$. Put $`G_u=\{y\in B:W(y)\in F_Q(u)\}`$, using the whole maximizing face. For **all** feasible lists at once, for sufficiently small $`\epsilon\gt0`$,

```math
 z\notin T_I
 \quad\Longleftrightarrow\quad h_{T_I}(u)=h_C(u)
 \quad\Longleftrightarrow\quad B_I\subseteq G_u. \qquad (3)
```

Indeed the difference in the support values is the maximum of $`h_Q(u)-u\cdot p`$ over $`p\in P_I`$. When this vanishes, $z$ violates the support inequality. Otherwise $c$ is interior to $`T_I`$. Any supporting hyperplane there would support the contained $C$ at $c$, with normal a positive multiple of $u$, which the strict gap precludes. Finiteness gives a common positive radius for any finite family of such probes **after** the presentation is fixed. No uniform numerical margin is assumed.

Thus for a collection of feasible lists to recover $C$ by intersection it is necessary and sufficient to lose at least one list at each facet. Sufficiency uses the facet halfspaces. Even an arbitrary function of the selected membership bits must lose a list at each exit if it distinguishes inside from outside, since all those bits are one on $C$. This argument uses no cohomology maps or comparison of labelings.

## A quantitative bound on actual indices

Take $`C=C_n`$, $`D=n(n+1)/2`$, $`n\ge2`$. The columns $p(X)$ record singles and unordered pairs for $`X\subseteq[n]`$. The empty, singleton and two-element columns span the ambient affine space. For each $`S\subseteq[n]`$ of size at least two take the facet

```math
 u_S\cdot p(X)=\sum_{i\in S}x_i-\sum_{\{i,j\}\subseteq S}x_ix_j\le1,
 \qquad 1-u_S\cdot p(X)=\frac{(t-1)(t-2)}2,\qquad t=|S\cap X|. \qquad (4)
```

These are [Padberg clique inequalities](https://doi.org/10.1007/BF01589101), parameter one in [Letchford, (4.10)](https://leeds-faculty.colorado.edu/glover/532-en_maevex_6020_panopto_datasheet_0.pdf#page=112). For a direct facet check consider any affine form vanishing on all tight columns. Write its constant as $c_0$. Singletons and pairs inside $S$ force internal single coefficients $`-c_0`$ and pair coefficients $`c_0`$. For each outside bit the coefficient of toggling it when no other outside bits are on is an affine form on the internal bits vanishing on all singletons and pairs. This forces its constant and linear parts to vanish, including when $`|S|=2`$. Toggling two outside bits kills all remaining coefficients. The vanishing space has dimension one.

Take any collection $`\mathcal E`$ of these exits. Keep $k$ actual negative indices $`K\subseteq J`$, with the rest of the feasible set unchanged. Let $`\mathcal L\subseteq 2^K`$ be **any** family witnessing every exit in $`\mathcal E`$ by (3). One arbitrarily chosen disappearing list per exit suffices. Define

```math
 M_b(n)=\sum_{\substack{0\le j\le n\\[0pt]3^j\le b\,2^j}}\binom nj.
```

The following estimates hold for every such choice. Here $r$ is the largest size of a set of physical indices on which $`\mathcal L`$ realizes every trace by intersection.

```math
 |\mathcal E|\ \le\ M_b(n)|\mathcal L|
 \ \le\ M_b(n)\sum_{i=0}^r\binom ki. \qquad (5)
```

**First count, on the input coordinates.** Fix any $`q\in Q`$. Consider all tests for which $q$ maximizes $`u_S`$. For every $X$ choose a fixed lift of $`p(X)+q`$ in $A$. Its support slack on those tests equals (4). Each of the $b$ positive inequalities gives one rectangle of tests and columns. Use the tests on which it is tight throughout the exposed positive preimage and the columns where it is slack. These rectangles cover all disjoint pairs by the face description in (2) and avoid all single hits. Double hits are also zeros, so one must not assume every nonsingle hit is covered.

If the test family for $q$ realizes all traces on $j$ input labels, restrict columns to those labels and take one test per trace. Of the $`3^j`$ disjoint pairs, each rectangle avoiding single hits contains at most $`2^j`$ by the [Kaibel–Weltge rectangle argument](https://arxiv.org/pdf/1307.3543v6#page=3). Thus $`3^j\le b\,2^j`$. The [Sauer–Shelah bound](https://doi.org/10.1016/0097-3165%2872%2990019-2) gives at most $`M_b(n)`$ tests for $q$. Compare the [earlier common-point argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/count.md) at `31e6f84c55f6f7cfd5fabf987014f16ff606865a`. The facet choice here matters for (3).

**Second count, on the lift inequalities.** For each feasible $I$ take any one point of $`P_I`$. By (3) the same point maximizes all tests for which that list disappears. The preceding bound applies to each list separately, allowing overlaps. Summing proves the first inequality of (5). Sauer–Shelah on $`\mathcal L`$ gives the second.

**Two ways to see independent rows.**

* Extend each chosen list to an inclusion-maximal feasible list in $K$. Every extension still disappears at that exit. Two distinct maximal lists cannot be tight at one point, and each is the exact pattern of tight indices in $K$ on its entire face. Hence (5) holds for a family of pairwise disjoint nonempty faces with actual tight patterns. If these patterns shatter a set of $r$ indices, there is a point tight on all $r$, and for each index a point slack on just that one among the $r$. Subtract the base point. The resulting diagonal evaluation proves linear independence of the $r$ row normals restricted to the direction space of $B$.
* Instead shrink each chosen list to a minimal one witnessing its exit. Each deletion keeps feasibility and loses the containment in (3). Thus a point exists that fails the support test and is slack on just the deleted index among those on the list. This proves independence for **every** minimal list. A shattered set lies inside some such list. In particular, if every exit could be witnessed with fewer than $d$ rows, (5) would hold with the sum truncated at $d-1$.

With all $`2^n-n-1`$ exits and polynomial $b$, we have $`M_b(n)=2^{O(\log^2 n)}`$. Consequently at least $`2^{n-O(\log^2 n)}`$ lists and at least $`k\ge n-O(\log^2 n)`$ physical indices are necessary. If $k$ is polynomial too, $`\sum_{i=0}^r\binom ki\le(k+1)^r`$ gives $`r=\Omega(n/\log n)`$. These conclusions apply to $K=J$ by (2), and to **every** smaller subsystem distinguishing all tested exits. They also hold for any fresh correct pair after common addition and complete redesign at its new budgets. They do not identify the same indices on different presentations.

## Scope of verification

[ExitRows.lean](ExitRows.lean) uses the pinned [rectangle proof](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/Buckets.lean) at `31e6f84c55f6f7cfd5fabf987014f16ff606865a`. Run `python3 -B replay.py` from this directory with the repository's Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [Replay](replay.py) compiles the pinned parent in a temporary directory.

* `trace_bound` and `thin` assume only disjoint coverage and singleton avoidance. `extend`, `price` and `physical_trace` take an arbitrary space of feasible points, the selected tight sets and the tests won at each point. They prove extension and the two counts in finite-set form, with the second stated as the threshold forcing a shattered subset.
* `release` proves the single-deletion witness. `independent` proves that a constant real combination of slacks with the stated release witnesses has zero coefficients on the selected list. The seven `#print axioms` checks used at most `propext`, `Classical.choice` and `Quot.sound` with `--trust=0`.
* The geometry, rectangle hypotheses from the positive lift, independence of the restricted row normals from the slack criterion, binomial counts and asymptotics are hand arguments. The result is an author deduction. It supplies no independent review or priority verdict.

The missing implication is an upper bound on **how often original rows can be reused** strong enough to force more than order $`D\log D`$ inequalities. Equation (5) alone permits exponentially many sublists on only linearly many rows. It gives no exclusion of every polynomial, no solver implication and no improvement of that floor.
