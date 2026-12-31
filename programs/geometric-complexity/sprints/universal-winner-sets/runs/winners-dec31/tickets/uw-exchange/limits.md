# What one-word exchanges determine at a larger tie

**EXCHANGE · Candidate for [faces](../../../../../../OBLIGATIONS.md).** The [cycle test](cycle.md) rules out forced optimizer transport. There is still a consistency condition at every common limit. With one extra winner the condition determines the entire positive face **if and only if** every slice of the negative face parallel to the winning simplex is a translate of a nonnegative multiple of it. Here “forced” means that, given one admissible pair, equality holds for all admissible pairs with the same negative face at the specified price. Both bodies can change elsewhere. In particular a point counts as a multiple of scale zero.

When this condition fails, a change of linear cost in the supplied positive lift can put a point outside the expected sum while respecting **all** eligible prices. It works throughout the same original positive normal cell. After one polynomial common addition, this freedom occurs at every tie with one extra winner. A single further redesign suffices at any prescribed polynomial number of such cells. The last quantifier does not cover all cells simultaneously.

## Setting and notation

Use the [published tagged vectors](../../../../TRANSFER.md) at `ef29954dbaffc8a15e5f32c394872f33c1d9a726`. Put $`U=U_n`$, $`n\ge2`$, $`k=2^{\lfloor\log_2 n\rfloor}`$. Write $`\Delta_S`$ for the hull of the vectors indexed by $S$. At one length fix nonempty polytopes $Q,R$ with real lifts of $a,b$ inequalities, respectively. There is no integrality, bounded-fiber, uniqueness or section assumption. Require

```math
R^w=U^w+Q^w\qquad\text{if exactly }k\text{ words win at }w. \qquad (1)
```

We will use lists of size $k+1$, including when $k=n$. The private-residue proof extends that far. Two distinct words collide for at most $n-1$ of the first $`n^2+1`$ primes, by the product bound on their difference. For a list of at most $n+1$ words an outsider collides with the list at at most $`(n+1)(n-1)=n^2-1`$ primes. Every member also has a private indicator against the others. Penalizing unused indicator buckets exposes exactly that list and the private indicators imply linear independence. All words are vertices, also by their binary singles. Thus within **any** larger tie every prescribed $k$-subset is itself exposable. These subsets are connected by single-word exchanges, by replacing differences one at a time.

Fix a price $p$ with winning set $T$ of size $`m\gt k`$. Use the notation

```math
P=U^p,\qquad B=Q^p,\qquad A=R^p,\qquad C=P+B,\qquad
E=\{v:P^v\text{ has exactly }k\text{ vertices}\}.
```

The symbols $A,C$ remain separate throughout. Write $`h_X`$ for the support of $X$, $`L_X`$ for the span of its point differences and $`\mathrm{aff}\,X`$ for its affine hull.

## 1. The nearby tests and their order

For fixed $v$ and sufficiently small $`t\gt0`$, each of the three bodies exposes at $p+tv$ exactly the face obtained by exposing first at $p$ and then at $v$. This follows by retaining all strict comparisons against losing vertices. Apply (1) only when $`v\in E`$. It gives

```math
A^v=C^v=P^v+B^v \qquad(v\in E). \qquad (2)
```

By continuity of support as $`t\downarrow0`$, $`h_R(p)=h_U(p)+h_Q(p)`$. This scalar equality holds at **every** price with at least $k$ winners. In addition, for each $`x\in T`$ some $`q_x\in B`$ has $`f(x)+q_x\in A`$, by choosing a $k$-subset containing $x$. The choices may differ with $x$.

Two consequences will be used.

**Affine hull.** Every nonempty polytope $K$ satisfying $`K^v=C^v`$ on $E$ has $`\mathrm{aff}\,K=\mathrm{aff}\,C`$. Indeed $`L_P\subseteq L_K`$ since any two winners in $T$ occur together in a tested subset and we can use one translate within that visit. This uses $`k\ge2`$. Projection along $`L_P`$ gives identical images of $K,C$. For every price annihilating $`L_P`$, add a small positive multiple of one element of $E$ and pass to the limit in the support equality. Equality of the projected supports gives equality of compact convex images by separation. As both direction spaces contain $`L_P`$, the affine hulls agree. This applies to $A$ too.

**Order on faces.** Whenever $`A\subseteq R^u`$, one has $`P\subseteq U^u`$ and $`B\subseteq Q^u`$. First $u$ is constant on $P$ since $`L_P\subseteq L_A`$. Along $p+tu$ for finite $`t\ge0`$ the positive face remains $A$. If any outsider ever caught up with $T$, at first contact there would be at least $k$ winners and the outsider would supply a point $`f(x)+q_x\in A`$ as above. Its two nonnegative losses at $p$ would sum to zero despite strict word loss. This is impossible. Taking $t$ to infinity gives the first inclusion. On the ray the scalar support identities at $p$, $u$ and $p+tu$ now imply $`h_Q(p+tu)=h_Q(p)+t h_Q(u)`$, so every point of $B$ also wins at $u$. In particular the cell $`\{u:R^u=A\}`$ determines both $P$ and $B$, by reversing the argument there. The same order proof starts at an eligible price as well, using (1) directly to supply the initial translates.

Thus if a face of $R$ contains several visited faces, its associated winning list contains their union and its associated negative face contains all their negative faces. It may carry more. This is a necessary relation for the **join** (smallest containing face) even when no pair of visits shares a preimage.

## 2. Why (2) is the full local requirement under redesign

For every nonempty polytope $K$ passing (2) in place of $A$, one can change the bodies so that the negative face stays $B$ and the positive face becomes $K$ at **every** price of the original cell. At every eligible price both original faces undergo just the same Minkowski addition. This statement tests the logical strength of (1) given an existing pair.

If $A=R$, (1) gives $`P^w=U^w`$ and $`B^w=Q^w`$ at eligible $w$. Indeed every sum of winning points there lies in $A$, hence both losses at $p$ vanish. Just use $K,Q$. In the remaining case fix $`r\in\mathrm{relint}\,A`$. Cut $R$ by

```math
D=\{z\in R:p\cdot z\le h_R(p)-\epsilon\},
```

with $`\epsilon\gt0`$ small enough to retain every vertex outside $A$. Because the affine hulls agree, $`K\subseteq r+M(A-r)`$ for a sufficiently large real $`M\ge1`$. This follows from a small relative ball in $A$ about $r$ and boundedness of $K$. Set

```math
V=M(D-r),\quad H=\mathrm{conv}(\{0\}\cup V),\quad
Q'=Q+H,\quad R'=\mathrm{conv}(K\cup(R+V)).
```

For $`R^u=A`$ one has $`h_V(u)\lt0`$ and $`h_K(u)=h_R(u)`$, so $`(R')^u=K`$ and $`(Q')^u=B`$. Now take **any** eligible $w$. There are two cases.

* If $`R^w\subseteq A`$, the loss argument at $p$ gives $`U^w\subseteq P`$ and $`Q^w\subseteq B`$. Thus $`w\in E`$ and $`K^w=R^w`$. In the defining convex hull for $R'$, the first term has precisely the same support and winning face as $R$ at $w$. Replacing it by $R$ leaves the whole winning face unchanged, including the convex hull of both winning faces when $`h_V(w)=0`$.
* Otherwise a winning vertex outside $A$ survives the cut. Write $`g=h_R(w)-w\cdot r`$. Here $`g\gt0`$ because equality would put all of $A$ in $`R^w`$ and force the $m$ words of $T$ to win, by Section 1. Then $`h_V(w)=Mg`$, whereas $`h_K(w)\le w\cdot r+Mg\lt h_R(w)+h_V(w)`$. Only $R+V$ wins. Again replacing $K$ by $R$ leaves the winning face unchanged.

Since $`\mathrm{conv}(R\cup(R+V))=R+H`$, both inclusions in (1) follow. Nothing was assumed about how fast the gap $g$ tends to zero.

**Charge.** Let $`\kappa=\mathrm{xc}(K)`$. The cut costs one inequality, $V$ at most $b+1$ and $H$ at most $b+3$. The new total is at most $`a+3b+\kappa+6`$. We count a product by its physical inequalities, a face by a free equation and a two-term convex hull by the two lifts plus two inequalities. For the last assertion scale each lifted system's right sides and affine translation by its nonnegative weight, with weights summing to one. A zero-weight block ranges over the recession cone and has zero linear output because the original image is bounded. Zero itself is feasible for that block. This proves exactness even with unbounded fibers.

## 3. One extra winner

Now $m=k+1$ and $P$ is a simplex. Use coordinates along $`L_P`$ and on a complementary space. Concretely translate $U,R$ by minus the centroid of $P$ and leave $Q$ alone. Identify $`L_P`$ with the zero-sum hyperplane in $`\mathbb R^T`$ by sending differences of vertices to differences of coordinate vectors. Write $z$ for the complementary coordinate. Add the uniform vector of mass one to the simplex coordinates on $U,R$ only. This affine convention makes sums literal and gives

```math
P=\{0\}\times\Delta,\quad
\Delta=\{u\ge0:\sum_i u_i=1\},\qquad
\sum_i a_i=1\text{ on }A,\quad\sum_i q_i=0\text{ on }B.
```

Use $`A_z,B_z`$ for slices at fixed $z$, suppressing $z$ inside each slice. Their domains coincide by Section 1, and $`C_z=\Delta+B_z`$. These compact slices are in output space. They are distinct from preimages in either lift.

For $`i\in T`$ write $`F_i=\{u\in\Delta:u_i=0\}`$ and $`M_i(X)=\{x\in X:x_i=\min_{y\in X}y_i\}`$. Exactly the neighboring lists omit a single $i$. Their local directions, up to positive scaling and additive constants on each body, are all scores $`\eta(z)-x_i`$ for a linear functional $`\eta`$. Consequently (2) implies

```math
M_i(A_z)=F_i+M_i(B_z) \qquad (i\in T), \qquad (3)
```

where $z$ ranges over the common domain. Indeed each minimizer on a slice of a polytope is exposed, possibly with ties, by some such score on the whole polytope. To see this, impose the slice by equations in a half-space description. The vector of the objective $`-x_i`$ lies in the cone of active normals plus the span of the equation normals. Otherwise separation gives a direction preserving the slice, weakly respecting active inequalities and strictly increasing the objective. A sufficiently short step stays feasible, a contradiction. Here the cone is closed because it is finitely generated. Moving the slice normals to the objective gives $`\eta`$. Apply (2) to an exposing score of a given minimizer on $`A_z`$ for one inclusion, and to one on $`B_z`$ for the other. Boundary slices are included. Conversely (3) with the same domain suffices for (2), by maximizing the resulting scores over $z$.

**Corners decide rigidity.** For a fixed slice put $`\alpha_i=\min_{q\in B_z}q_i`$. By (3) this is also the minimum on $`A_z`$. Subtract the vector $`\alpha`$ on both slices and set $`\rho=-\sum_i\alpha_i\ge0`$. Write the shifted slices as $`A_*,B_*`$. Then

```math
B_*\subseteq\rho\Delta,\qquad A_*,\ \Delta+B_*\subseteq(1+\rho)\Delta.
```

On each coordinate-zero plane, $`A_*`$ and $`\Delta+B_*`$ agree by (3). In particular every corner $`(1+\rho)e_j`$ belongs to $`A_*`$ exactly when $`\rho e_j\in B_*`$. Indeed take any zero coordinate other than $j$, then use nonnegativity in a decomposition of the corner. All mass of both terms must lie at $j$. The converse uses $`e_j`$ itself.

If $`B_*=\rho\Delta`$, convexity forces $`A_*=\Delta+B_*`$. This proves sufficiency when every $`B_z`$ is a translate of a nonnegative multiple of $`\Delta`$. To prove necessity suppose $`B_*`$ is proper in its bounding simplex. Pick a missing corner $`\rho e_j`$. The corresponding corner is absent from both larger sets. By compactness their coordinate-$j$ maxima are strictly less than $`1+\rho`$. Choose $`y_*`$ in the larger simplex with all coordinates strictly positive and coordinate $j$ above both maxima, by moving slightly from that corner toward the barycenter. Undo the shift and restore $z$ to obtain $y$. It is in neither $A$ nor $C$. At each score $`\eta(z)-x_i`$ it loses strictly to every coordinate minimizer of the same slice. Thus $`K=\mathrm{conv}(A\cup\{y\})`$ passes (2). Section 2 extends this change globally at $`\kappa\le b+2`$. The new positive face strictly contains the old one and has a point outside the expected sum.

This proves the opening equivalence. In a nonrigid case a particular pair can still have equality, even globally. The missing corner proves freedom under redesign, without inferring failure for the supplied pair.

## 4. All exchanges and many selected limits

Apply the [common additions](cycle.md#what-if-the-cycle-is-chosen-after-both-lifts) once. They retain (1), separate optimizing faces of $Q$ across all distinct eligible lists, and allow nonunique decompositions. They preserve a full sum if present. Denote these bodies again by $Q,R$ and their lift costs by $a,b$.

In **every** slice at **every** tie of size $k+1$, the minima $`M_i(B_z)`$ and $`M_j(B_z)`$ are disjoint for $`i\ne j`$. Otherwise expose a common point by the two transverse multipliers in Section 3, one per index. The small perturbations of $p$ give distinct eligible lists sharing a negative optimizer, contradicting separation. A translated nonnegative multiple of the simplex has intersecting minima since $`k+1\ge3`$. Thus no such slice is rigid.

Choose any $`s\ge1`$ such original cells. For cell $`\ell`$ take $`H_\ell,y_\ell`$ as above and put $`G_\ell=\mathrm{conv}((R+H_\ell)\cup\{y_\ell\})`$. If $A=R$ use $`H_\ell=\{0\}`$. At every eligible price the added point loses strictly, by the two cases of Section 2 and strict loss in its own slice. Throughout the selected cell $`H_\ell`$ exposes only zero. Use one fixed pair

```math
\widehat R=\sum_{\ell=1}^s G_\ell,\qquad
\widehat Q=Q+(s-1)R+\sum_{\ell=1}^s H_\ell .
```

On eligible faces summing gives exactly (1). Disjointness survives since a common optimizer would give one in the original summand, and existing ambiguous decompositions persist by adding the same winning point to both sides. At a price $p$ in cell $`\ell`$, the new positive face contains $`y_\ell+J`$, where

```math
J=(s-1)R^p+\sum_{j\ne\ell}H_j^p.
```

The expected sum is $`C+J`$. A price strictly separating $`y_\ell`$ from $C$ still gives a larger support on $`y_\ell+J`$ than on $`C+J`$. Thus (1) fails there if extended to that ineligible price, regardless of interactions among the other changes. The charge is at most $`a+b+s(3b+8)`$ by Section 2, with only one scaled copy for $`(s-1)R`$. The freedom to target polynomially many cells is conditional on the cost of the starting pair. No bound on the number of cells is assumed.

## 5. Larger common ties

For any $`m\gt k`$, the following intrinsic criterion also follows from (2). Work relative to $`\mathrm{aff}\,C`$ and identify prices there with their restrictions to $`L_C`$. Equality of the positive face with $C$ is forced at fixed $B$ exactly when both conditions hold.

1. Every vertex of $C$ lies on some $`C^v`$ with $`v\in E`$.
2. At each relative facet normal of $C$, at least $k$ vertices win on $P$.

The first condition forces $`C\subseteq A`$ by convexity. For the second, the closure of $E$ consists exactly of directions where at least $k$ vertices of $P$ win. Preserve a $k$-subset by a small perturbation toward a price exposing it, or take a subsequence of constant winner lists for the reverse inclusion. Thus the facet inequalities of $C$ hold on $A$ by continuity. Their common affine hull was proved in Section 1.

For necessity we need only treat $A=C$, since otherwise equality already fails. If a vertex is missed, cut it off with one inequality retaining all other vertices. Every tested face survives intact. If a facet normal is missed even by the closure, take a relative interior point of the facet. Its slack has strictly positive minimum over the closed set of unit directions in that closure in $`L_C`$, by compactness and uniqueness of the unit outward normal there. Moving a little outward gives a point outside $C$ still losing strictly at all tests. Take its convex hull with $C$. The tested directions are nonzero on $`L_C`$ because $`m\gt k`$. In either case the modified polytope passes (2) and costs at most $b+2$. Section 2 applies. This also covers $p=0$ with $A=R$.

## 6. Verification and scope

* [Exchange.lean](Exchange.lean) checks both directions of (3) from the neighboring face tests and existence of exposing multipliers, corner equivalence, convex rigidity and a strictly positive missing point given attained maxima. For the normalized slices its boundary hypothesis is (3) after translation, since the zero-coordinate part of the expected sum is exactly the sum of the two minimum faces. The polyhedral multiplier argument, normal cells, changes of lifts, support calculations and larger-tie criterion are hand proofs. On Lean 4.19.0 the four printed results use only `propext`, `Classical.choice`, `Quot.sound`.
* [patch.py](patch.py) uses the exact coordinates from [cycle.py](cycle.py), starting instead at a full sum with negative face $`\Delta_T+(-\Delta_T)`$. It checks the cut, the replacement and whole winning generator sets in 180 eligible grid tests. Among 90 tests whose winners stay inside the old face, 27 give negative cut support, three give zero and 60 positive. The other 90 give strict domination. This is a finite replay.
* These are structural tests on arbitrary real pairs, including any hypothetical polynomial family. There is no assumption about the bit size of the prices or of the changed lifts, and no uniformity conclusion. The displayed coordinate count $`D_n=O(n^5\log(n+1))`$ differs from word length $n$ and from any input bit count. In particular polynomial overhead in $a+b,n$ preserves polynomial size without preserving a fixed budget. The common additions preserve the full identity $R=U+Q$ if supplied. The changes at a larger tie deliberately test the weaker requirement (1).

From the checkout root run

```sh
d=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-exchange
python3 -B "$d/cycle.py"
python3 -B "$d/patch.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exchange.lean")
node graph/github_math.cjs "$d/cycle.md" "$d/limits.md"
```

**First missing implication.** To derive a lower bound from exchange consistency, one would still have to charge the *same physical inequalities* across many cells after all these changes, or extract a better representative at controlled cost. Neither the join inclusions nor the slice conditions supply that step. No superpolynomial bound on $W(n)$, full-sum bound or class conclusion follows.
