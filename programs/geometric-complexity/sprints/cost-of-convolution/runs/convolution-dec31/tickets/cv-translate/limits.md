# Which joint inclusion tests can force a row count?

**Decision.** Every system distinguishing the [clique facet exits](exits.md) contains many domains with individually necessary membership bits. Even the full inclusion order of their intersections can grow doubly exponentially on a linear list of rows. A separate inexpensive control also reproduces the local labels at the **same** parameter points in the original ambient space. This rules out paying for each forced sublist separately. A bound exploiting additional data of the target remains open.

Use the notation of [the row proof](exits.md). In particular $`T_I=C+Q+(-P_I)`$ for every feasible list $I$ of a correct pair. The following tests concern sets, with one system fixed across all parameters and directions. Coefficients can be real and equations are free.

## 1. From exits to the order of all intersections

Write $`T(\mathcal A)=\bigcap_{I\in\mathcal A}T_I`$, with the whole ambient space for an empty family. Choose any family of feasible labels distinguishing the tested exits $`\mathcal E`$ of (4). Keep deleting labels as long as every exit loses some remaining label. This is a minimality argument on a finite family. Let $`\mathcal L`$ be any inclusion-minimal such subfamily. By (5) and minimality,

```math
 \begin{aligned}
 |\mathcal L|&\ge\left\lceil\frac{|\mathcal E|}{M_b(n)}\right\rceil,\\[0pt]
 T(\mathcal A)\subseteq T(\mathcal B)&\iff\mathcal B\subseteq\mathcal A\quad(\mathcal A,\mathcal B\subseteq\mathcal L).
 \end{aligned}
```

Indeed each retained label has a private test where just that label disappears among the retained ones. If $`I\in\mathcal B\setminus\mathcal A`$, the corresponding outside point belongs to $`T(\mathcal A)`$ and misses $`T(\mathcal B)`$. The other implication is automatic. Thus for polynomial $b$ and all the clique exits, at least $`2^{2^{n-O(\log^2 n)}}`$ different intersections occur. The count applies even to sublists of any specified subsystem that still distinguishes all exits, after any redesign.

There is also a statement with **unrestricted antecedents**. Suppose $`P_H=F_Q(u)`$ for a facet normal $u$ of the target. Such a label exists by pulling back the entire supporting face. For every family of feasible labels,

```math
 T(\mathcal A)\subseteq T_H\quad\Longleftrightarrow\quad\exists I\in\mathcal A,\quad T_I\subseteq T_H. \qquad (6)
```

By (1) and (3), one small outward step from that facet misses precisely the domains contained in $`T_H`$, including $`T_H`$ itself. This one point defeats every antecedent family lacking a single sufficient member. No conclusion of this kind for arbitrary $H$ follows just from pairwise cancellation.

## 2. A linear price for maximal failure of further implications

In $p$ dimensions take the cube $`Q=[-1,1]^p`$ and the unit ball $L$ of the $`\ell_1`$ norm. Set $C=Q+L$ and add $Q$ to both sides of the point-negative presentation. Now $R=2Q+L$. The cube uses $2p$ inequalities, and $L$ is the image of the simplex on the $`2p`$ signed unit vectors. The positive lift uses $4p$ rows by scaling the cube, or $6p$ keeping both copies. Total cost is at most $8p$ even counting both copies. Full redesign can revert to $4p$ with a point negative factor.

Every proper nonempty cube face is exposed by a vector $`h\in\{-1,0,1\}^p\setminus\{0\}`$. On the $s$ nonzero coordinates $L$ contributes a signed simplex face of dimension $`s-1`$. On the other coordinates the cube contributes a face of dimension $`p-s`$. The directions are independent, so $h$ exposes a facet of $C$. Hence (6) holds for **every** proper nonempty cube-face consequent, including in an arbitrary lift of the same bodies using the pulled-back faces. For the direct cube these are all nonempty domains except the empty-list domain. The latter contains every domain. Any nonempty antecedent implies it.

For a direct check use $`z_h=(1+1/s+1/(2s^2))h`$. A cube face encoded by $i$ fixes coordinates with $`i_j\ne0`$ to $`i_j`$. Its domain is $L$ plus a box with those intervals $`[-2-i_j,2-i_j]`$ and the other intervals $`[-3,3]`$. The sum of coordinate excesses of $`z_h`$ beyond the box equals

```math
 |\{j:i_j=h_j\ne0\}|\left(\frac1s+\frac1{2s^2}\right).
```

This exceeds one precisely when the face refines the one specified by $h$. In particular the $`2^p`$ vertex labels give $`2^{2^p}`$ distinct intersections. For any lift of these bodies the same intersections persist, using one preimage label for each vertex. This matches the doubly exponential scale in the number of physical rows. The trivial bound with $a$ rows is $`2^{2^a}`$.

**Why the facet hypothesis matters.** For a point target and the same cube, $R=Q$. In dimension two, making the first coordinate of the negative cube equal to one gives the domain $`[-2,0]\times[-2,2]`$. The second gives $`[-2,2]\times[-2,0]`$. Their intersection equals the joint domain $`[-2,0]^2`$, yet neither domain lies in it. The pairwise order is unchanged. This distinguishes (6) from an unconditional rule about intersections.

## 3. What survives adding a common body?

For every collection of feasible lists and any set of translations $Z$, support cancellation gives

```math
 C+Z\subseteq T(\mathcal A)
 \quad\Longleftrightarrow\quad
 Z\subseteq\bigcap_{I\in\mathcal A}(Q+(-P_I)).
 \qquad (7)
```

Apply the cancellation separately to each translate and each constraint. Equivalently every normalized support profile $`h_{T_I}-h_C`$ is $`h_{Q+(-P_I)}`$. The **entire** family of these translated inclusions has a realization for a point target using $Q$ on both sides at cost $2a$. Compare the [earlier Pontryagin difference observation](../../../../../../SECOND-LOOK.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6`. Equation (7) allows the same target translate in every domain. It does not cancel $C$ out of arbitrary intersections of sums as the last example demonstrates.

Now add any common polytope $K$ with a supplied lift of cost $f$ to a correct pair. On product lifts a negative list consists of an old list $I$ and a new one $J'$ with projected face $`K_{J'}`$. The new domain and cost are

```math
 T'_{I,J'}=T_I+K+(-K_{J'}),\qquad a+b+2f.
```

For an old list alone the extra term is $K+(-K)$. All old pairwise inclusions persist by cancellation. But positive width of $K$ at a facet normal makes **every** feasible old list survive a sufficiently small exit there. The support gap has increased by that width. The product lists that disappear now require both component gaps to vanish. For a forgotten cube factor in the negative lift only, the cost increases by two per interval, visible domains repeat on every feasible new label, and the auditor's sign correction absorbs the dimension change. These are different effects. Repeated inequalities do not increase the rank certified by the single-deletion witnesses in [the row proof](exits.md).

## 4. A control at the actual clique facets

Pairwise and translated inclusions omit locations. Even retaining neighborhoods of many specified points has the following limitation.

Let $H$ be the simplex on the empty, singleton and doubleton columns, and let $Z$ be the box $`[-1,0]`$ on singles and $`[0,1]`$ on pairs. The **different target** $`C_*=H+Z`$ has a supplied lift of $`3D+1`$ rows by simplex weights and the box. It contains a negative singleton and excludes every triple word since the sum of singles is at most two. Fix any negative lift $B$ and its map $W$. The control pair with positive body $`C_*+Q`$ has total cost $`3D+1+2a`$ by products. No lift of the correlation polytope is used in this control.

For every $S$ in (4), the support of $`C_*`$ at $`u_S`$ is one. The maximizing simplex vertices are precisely the singleton and doubleton columns meeting $S$. On the nonzero coordinates of $`u_S`$ their projection includes the full simplex of internal singletons and doubletons, a facet in that coordinate space. The maximizing box fixes those coordinates at zero and frees all others. Thus the resulting face is a facet.

**Shared centers.** Write $`s=|S|`$ and $`\eta=1/(8n)`$. On $S$ put half the mass uniformly on singletons and half uniformly on doubletons. Outside $S$ let every bit independently be one with probability $`\eta`$, independently of the inside choice. The vector $`c_S`$ of first and second moments gives positive weight to every tight word in (4), so lies in the relative interior of the original facet. These weights are only a convex combination for the proof.

For the control simplex face take the following weights.

| Column | Weight per column |
|---|---|
| Pair inside $S$ | $`1/(s(s-1))`$ |
| Pair with one end in $S$ | $`5\eta/(4s)`$ |
| Singleton in $S$ | $`1/(2s)-(n-s)5\eta/(4s)`$ |

All are positive and sum to one. Subtract the resulting point from $`c_S`$. The inside singles and inside pairs have residual zero. The outside singles have residual $`-\eta/4`$, mixed pairs $`\eta/(4s)`$ and outside pairs $`\eta^2`$. This lies in the relative interior of the maximizing box face. Adding the two relative interior points gives relative interior in the sum, by openness of the addition map on the affine hulls. This also covers $S=[n]$ with no outside variables.

**Same local sets.** For each tested $S$, there is a neighborhood of the very same $`c_S`$ on which **all** the control domains agree with their counterparts $`C_n+Q+(-P_I)`$. Indeed the support gaps at $`u_S`$ coincide for every feasible label. If positive, the point is interior to both domains by the argument of (3). At zero gap, both domains lie in the same supporting halfspace and contain a neighborhood of the center in that closed halfspace, since their respective targets do. Empty domains agree automatically. Take the finite intersection of the neighborhoods. Even one positive radius works across all these centers and lists once the presentations are fixed. There is no claim of a prescribed radius, equality on entire facets, or equality away from these neighborhoods. The same conclusion holds afresh after a common addition, with the new negative lift used on both sides of the comparison.

## 5. How often can the same row be needed?

On the **control** $`C_*`$ use the [displayed projected cube](../../../../../../CONTROL.md) at `992bb80a75c7a56a9dd0028b4c80212d6e4aaed1`. Its single-coordinate generators $`g_i=(n+1)e_i-\sum_j e_j`$ have strictly positive dot product with $`u_S`$ on $S$ and strictly negative off $S$. Its negative winning corner is exactly the bit pattern of $S$. All corners are distinct since the generating matrix is nonsingular.

For $n=gh$, group these cube bits into $g$ blocks of width $h$ and use the product of simplexes of all $`2^h`$ bit patterns per block as an alternative lift of the same cube. Its $`a=g2^h`$ rows are nonnegativity of the weights. Equations summing to one per block are free. The positive control lift can retain the ordinary $2n$ cube rows. Total cost is $`3D+1+2n+g2^h`$.

For a feasible sublist to disappear at exit $S$, every block must forbid **all but the prescribed weight** by tightness. Thus exactly one sublist disappears there, with $`g(2^h-1)`$ indices. Each omission allows a different corner. Distinct $S$ have distinct necessary sublists. For $`n\ge3`$ every physical index occurs on some such list by using the all-ones word or changing one of its bits. For $h=1$ this forces all $2n$ rows by the local tests, and each occurs on at least $`2^{n-1}-n-1`$ necessary lists.

For $`g,h\ge2`$ the maximum shattered size of this family of necessary labels is exactly $g$. Two rows of a single block cannot both be absent. Choose the all-ones row in each block to shatter one per block. Use the all-ones pattern there to omit the row and a fixed single-hit pattern to include it. With at least two blocks every test word is eligible. For example on $`n=h2^h`$ the cost remains polynomial and the shattered size is $`\Theta(n/\log n)`$. Thus even the scale of the forced independent patterns in (5) can occur at low total cost. Redesigning the **pair** for this control by using a point negative factor leaves $`3D+1`$ rows and no marked negative indices.

## Verification and stopping point

[Lean](ExitRows.lean) adds `irredundant` and `single_consequent` to the seven [previous checks](exits.md). The first checks the minimal subfamily size and the exact order on its test sets given coverage and the rectangle hypotheses. The second checks (6) given the witness property. Both use only `propext`, `Classical.choice` and `Quot.sound`. The geometry, exact row costs and asymptotics are hand proofs.

Run `python3 -B controls.py` here for [finite arithmetic tests](controls.py). They checked 219 shared centers and 12,991 positive tight-word weights for $`2\le n\le7`$, 358 ternary probes against 66,066 domain comparisons through $p=5$, and seven block cases through $n=12$. The four cases with at most twelve negative rows tested all feasible sublists. The larger cases checked the prescribed labels and traces only.

The joint tests force a large family of different intersections in every cheap-positive presentation. They do not force separate payment for these intersections. The local control omits the requirement to contain all the target columns in every feasible domain. The first missing implication is a bound on the reuse of the **same physical inequalities** across additional parameter locations that uses that global constraint and survives arbitrary redesign. Neither counterexample asserts a small pair for the correlation polytope or excludes a stronger obstruction using the full geometry.
