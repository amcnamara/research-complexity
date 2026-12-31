# What one signed test can charge to disappearing products

**CERT · author theorem for [slack](../../../../../../OBLIGATIONS.md).** A restriction to a common face sometimes leaves a smaller correlation problem. To reach the [cubic decision](../../../../SPRINT.md) by the [record argument](../../reports/2026-12-31-063034-startup.md), losing $d$ labels would have to force a cost of order $`dn^2`$ somewhere. I compute the strongest single linear test for products disappearing under restriction.

* On one face the exact value is the self-scaled bound of the **positive tangent cone**. This holds with arbitrary signs on the entire matrix, even when both blocks are present.
* If the positive body is simple, **any probability law on the faces** gives exactly the mean positive codimension. For restrictions retaining $n-d$ labels this is at most $dn$. Thus even a weighted collection of all such restrictions fails as a universal test of this kind.
* For a single face this obstruction survives **any linear allowance for width** at the actual separate cost after sufficiently large standard padding. This part uses the numerical slacks. It has a distinct width hypothesis.

The existence of simple positive bodies here says nothing about their minimum cost. The cubic decision remains open.

## 1. Which loss would prove the lower bound?

Use the conventions and [joint matrix](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a`. Put $`C=C_n`$, the hull of the singles and distinct unordered products of binary words, $`D=n(n+1)/2`$, $Q$ any nonempty real polytope in the same space and $R=C+Q$. Let $a,b$ be their respective minimum inequality counts for $Q,R$ in real lifts fixed before all prices, with arbitrary affine outputs, free equations and possibly unbounded fibers. All sharing and replacements are allowed. On the facet rows of $R$, the two blocks of $M$ are the support slacks of all generating points of $Q$ and of all translated words in $R$. Write $`\tau`$ for the [signed unit test](pullback.md) on nonnegative products dominated entrywise by its argument.

At a price defining a common restriction $f$, take the maximizing faces $`C_f,Q_f`$ and $`R_f=C_f+Q_f`$. Retain the column set $`J_f`$ consisting of **all** generators on $`Q_f`$ in the first block and all translated words on $`R_f`$ in the second. A product $X$ disappears if $`X_{*,J_f}=0`$. Let $`g_f(X)`$ be the indicator of this event and $`N_f`$ the number of such products in the given factorization, each counted once. For a law $`\mu`$ on restrictions, allow a signed linear test $L$ and any $`\beta\ge 0`$ satisfying

```math
 L(X)\le\beta+\mathbb E_\mu g_f(X)
 \quad (0\le X=uv^\top\le M,\quad u,v\ge0).
 \qquad (9)
```

In particular zero is allowed. For any exact factorization of width $r$ or less,

```math
 L(M)-\beta r\le \mathbb E_\mu N_f .
 \qquad (10)
```

Taking every product as a challenge allows arbitrary weights across both blocks. It also allows separate factors by zero extension. All choices can depend on the bodies and the law can be a point mass. The test must use one common law across its challenges.

Here is the budget at which this answers a live question. Let $`k(n)`$ be the minimum joint nonnegative rank over $Q$. The matrix equivalence gives $`V(n)/2\le k(n)\le V(n)`$ for the minimum separate cost $V(n)$. On a failure of the cubic bound, use record lows of $`k(n)/n^3`$ tending to zero. Take any minimizing body and a width $`k(n)`$ factorization. If a common linear projection takes $`C_f`$ onto a translate of $`C_{n-d}`$, with $`1\le d\lt n`$, then

```math
 N_f\le k(n)-k(n-d)\le 3d\,k(n)/n=o(dn^2).
 \qquad (11)
```

Indeed every price downstairs pulls back to a price on the faces. Add a sufficiently large positive multiple of the exposing price to make it a price on the original bodies with exactly those face maximizers. This works simultaneously on both bodies by finiteness of their vertex lists, also on ties. On the retained columns the added price contributes zero slack. The row is a nonnegative combination of the original rows. The projected generating sets contain preimages of all required vertices, and the two lists in each translated word vary independently within the faces. Thus only surviving factors are needed for the smaller table. The last estimate follows from the record inequality. This is the joint version of the [supervisor's separate-cost argument](../../reports/2026-12-31-063034-startup.md) at `0d59c9391e62a2940e636c7e09af15873fcf95e4`.

Consequently a lower bound $`c n^2\mathbb E_\mu d`$ in (10) for some law on these restrictions at every such record would contradict (11), even with different losses $d$ in one law. One could take $r=k(n)$ or use the weaker score at $r=a+b$. The statements below identify obstructions to making this inference uniformly in the geometry.

## 2. The exact contribution of one face

Write $`I_f`$ for the rows of $M$ vanishing throughout $`J_f`$. For a single restriction and $`\beta=0`$, the supremum of $L(M)$ in (9) is

```math
 \boxed{\displaystyle \tau(M_{I_f,*}).} \qquad (12)
```

This algebra holds for any nonnegative finite matrix and any retained column set. On a surviving product, some retained column factor is positive. Its zero entries on $`I_f`$ force every corresponding row factor to vanish. So every unit test on the tight block extends by zero to a test in (9). In the other direction, challenge $L$ by the product consisting of **one entire row** of $M$ and zeros elsewhere, for each row outside $`I_f`$. Each survives, so their total score is nonpositive. On the remaining block $L$ is an ordinary unit test by zero extension of products. This proves (12), including for signed scores on discarded columns.

For the two slack blocks $`I_f`$ consists precisely of the facets containing $`R_f`$. Such a facet normal also maximizes at every point of $`Q_f`$ and $`C_f`$, by decomposing the maximizing sum. Fix one target word on $`C_f`$. Every first-block column then agrees on these rows with the column obtained by adding this word. All translated columns are convex combinations of the vertex slacks of $R$, all of which occur. Hence (12) only needs the slacks of $R$ on these incident facets.

Equivalently, at a relative interior point $y$ of $`R_f`$, use the cone generated by all $r'-y$ for vertices $r'$ of $R$. Its defining inequalities are the homogeneous versions of the tight facets. Indeed any direction satisfying them permits a sufficiently short step from $y$ by strictness on all other facets. Its generator slacks are exactly the incident slacks just obtained. Quotienting the directions parallel to the face changes no reading. This explains the tangent cone description, including a zero value for the whole face.

**Full price lists.** Extra prices are nonnegative combinations of facet rows tight at one common maximizer in $R$. All summand readings use the same coefficients. Extra generators use convex combinations separately within the two blocks. On expanding a canonical product by these maps, survival on $`J_f`$ is preserved because the original facet rows and vertex columns are still present, up to positive row scaling. Conversely every extra column retained on a face is a mixture of columns on that face. Tests therefore pull back with the same score and allowance. This applies simultaneously to every restriction in a law, even if the extra prices or lists change along a sequence. See [the pullback argument](pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`.

## 3. Many restrictions at once

Let $`P_\mu`$ denote the supremum in (9) at $`\beta=0`$. Without any simplicity assumption,

```math
 \mathbb E_\mu \tau(M_{I_f,*})\ \le\ P_\mu
 \le\ \mathbb E_\mu |I_f|.
 \qquad (13)
```

The lower bound averages the single-face tests. There are only finitely many face pairs, so approximations to the suprema suffice. For the upper bound the whole-row challenge on row $i$ is now allowed at most $`\Pr_\mu(i\in I_f)`$. Sum over the canonical rows. This controls signs and numerical weights across different faces without summing the costs of repeated physical factors.

If $R$ is simple, each incident block has value $`|I_f|`$. Choose a vertex of $`R_f`$. Its $D$ incident normals are independent. For each $`i\in I_f`$ a short feasible step can leave just facet $i$ while staying on all other incident facets, by solving the independent equations and using strict slack elsewhere. Continuing to the other endpoint of this edge gives a column positive at $i$ and zero at all other rows of $`I_f`$. Weight each such diagonal entry by its reciprocal. Nonnegativity and the cross zeros permit a dominated product to score on at most one entry. This gives the required lower bound, and single rows give the reverse. The active normals have rank $`D-\dim R_f`$ since their common equalities give the affine hull of the face. Hence

```math
 \boxed{\displaystyle P_\mu=\mathbb E_\mu(D-\dim R_f)
 \le \mathbb E_\mu\left[D-\frac{(n-d)(n-d+1)}2\right]
 \le n\,\mathbb E_\mu d.} \qquad (14)
```

The dimension estimate uses only $`\dim R_f\ge\dim C_f`$ and the required image. The same proof works if the charge $`g_f(X)`$ is replaced by any number in $[0,1]$ equal to one on disappearing products and zero when one retained positive entry is saturated. For example one may subtract the largest fraction of a positive retained entry paid by $X$ from one, taking the empty maximum as zero. That variant bounds a **fractional** loss. Equation (11) counts only products which actually disappear.

This rules out an unconditional geometric proof of the desired loss by **any** one signed test of (9) without a width allowance, even over all choices of weights and restrictions. Simple positive bodies do occur, by the [simple refinement observation](contacts.md) at `6a1705c37dde58562a2cfc0702eb9bfea9b8d10c`. The obstruction still allows the possibility that the minimum cost excludes those cases.

## 4. Allowing the test to use the width

Return to the exact vanishing indicator. Suppose there is a column $j$ retained in every restriction in the law. In particular, this holds for any single face. Let $E$ be the set of all canonical rows zero at $j$. Then (9) implies

```math
 L(M)-\beta r\le \mathbb E_\mu |I_f|
   +\beta\big(\tau(M)+|E|-r\big).
 \qquad (15)
```

For each row in $E$, the whole-row challenge costs $`\beta+\Pr_\mu(i\in I_f)`$. All $`I_f`$ lie in $E$. On the complementary rows take **any** dominated product, zero elsewhere. If nonzero and already positive somewhere at $j$, its charge is at most $`\beta`$. Otherwise keep its row factor fixed and give its column factor at $j$ an arbitrarily small positive value. Every active row has positive cap there, so finiteness ensures validity for every sufficiently small value. The resulting product survives every restriction. Pass to the limit in the linear functional. The zero product already scores zero. This gives an allowance of $`\beta`$ on the whole complementary block. Its score is at most $`\beta\tau(M)`$ by restricting arbitrary products on $M$ to those rows when $`\beta\gt0`$. For $`\beta=0`$ use the whole-row challenges. Adding the exceptional rows proves (15).

**Exact separate cost under padding.** For a fixed pair with simple $R$, take the [standard padding](pullback.md) $`Q_t=Q+tR`$, $`R_t=(1+t)R`$ with $t$ positive and $`1+t\ge a`$. Denote the full padded table by $`M^{(t)}`$ and the actual minimum separate cost of those bodies by $`r_t`$. By the paired-vertex estimate in (2) of the pullback proof,

```math
 \tau(M^{(t)})\le b+\frac a{1+t}\le b+1,
 \qquad b+D+1\le r_t\le a+2b .
```

The lower inequality for $`r_t`$ holds because $`Q_t`$ is full-dimensional. A full-dimensional bounded polytope has slack rank $D+1$ by affine spanning of the vertices and full column rank of the homogenized facet description. Indeed a kernel vector with homogenizing coordinate zero gives a line direction, and one with nonzero homogenizing coordinate gives a point on all facets, making the polytope a translated cone. Both are impossible here. The positive cost remains $b$ by scaling.

Select a retained **positive** column in common, for instance any maximizing translated word for a single restriction. Its point in $`R_t`$ lies on at most $D$ facets by simplicity. Equation (15) now implies

```math
 \boxed{\displaystyle
 \sup_{\beta\ge0,\ L\ \mathrm{satisfying}\ (9)}
 \big(L(M^{(t)})-\beta r_t\big)=\mathbb E_\mu(D-\dim (R_t)_f).}
 \qquad (16)
```

The reverse inequality takes $`\beta=0`$ in (14). The bodies and the scale are fixed before the test, the face and the law. The estimate is valid for every replacement lift of the padded bodies at its separate cost as well. The upper cost comparison shows that padding would preserve an assumed subcubic sequence.

**Boundary of the result.** Equation (16) uses the **sum of separate costs** as the width allowance in a joint test. It does not cover a smaller prescribed joint width, different multipliers on separate classes of factors, or laws lacking a common retained positive column. The unconditioned result (14) needs no common column. Padding does not preserve an exact minimizer in (11). The unresolved implication is to force large tangent tests or other numerical charges at the actual records, or exclude the obstructing geometries there. This is independent of the [cheap restricted price table](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-entropy/translations.md) at `4508d253cdbcad025c179c64da823afbc0fe6a4b`. No bound on off-target entries and no conversion from a small certificate value to a small lift has been used.

## 5. The same obstruction for certifying rank savings

The [joint record argument](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6` gives (11) and a stronger comparison with the rank of **every subset of the right coefficients**. The record step is shared. Here is the consequence for additive tests, including the freedom to choose preimages in that argument.

Allow any sequence of common face restrictions and linear images preserving a translated $`C_{n-d}`$. For each $f$ choose original preimages for the final generating points on both sides. Let $`B_f`$ be the nonnegative column map giving these preimages by mixtures of the original columns. The blocks are kept separate. Write $`J_f`$ for the union of the supports of the columns of $`B_f`$. Then $`XB_f=0`$ exactly when $`X_{*,J_f}=0`$. For any list of dominated products $`X_k=u_kv_k^\top`$ indexed by a finite set $K$, let $`Z_f`$ have rows $`v_k^\top B_f`$. Consider

```math
 \sum_{k\in K} L(X_k)
 \le \beta |K|+\mathbb E_\mu\big[|K|-\mathrm{rank}_+(Z_f)\big].
 \qquad (17)
```

**Equivalence.** Requiring (17) on all subcollections, including every dominated singleton, gives exactly (9) on these $`J_f`$. For a nonzero singleton the right row vanishes just when the product disappears, and otherwise has nonnegative rank one. The zero product scores zero. Conversely summing (9) over the nonzero products suffices since each disappearing nonzero product gives a zero row of $`Z_f`$, and its rank is at most the number of nonzero rows. This works also if the lists must extend to decompositions of $M$, with no width restriction on the completion. Each single challenge can be so extended since the nonnegative remainder is a sum of its individual rows. A restriction to subcollections actually available at minimum width changes the hypothesis.

The face identity (12) and the bounds (13) apply directly to these column sets. If $R$ is simple, $`I_f`$ is a subset of the incident facets at some one vertex, since every row in $`I_f`$ vanishes on all selected positive points. The diagonal argument therefore gives $`P_\mu=\mathbb E_\mu|I_f|`$. The affine dimension of these points is at least $`(n-d)(n-d+1)/2`$ by their image. Thus the same $`n\,\mathbb E_\mu d`$ ceiling holds even with arbitrary choices of original preimages. Equation (15) continues to apply with a common retained column, in particular to any one restriction. The same numerical ceiling for a simple $R$ holds if a test merely charges disappearance on the positive list, even though that event alone need not save a joint coordinate.

This does not bound the actual saving when several surviving rows of $`Z_f`$ must interact. Reoptimizing the final **left** coefficients also changes the test. A singleton can vanish there without its right row vanishing. [The two-map argument](survival.md) handles that change under explicit coverage and width inequalities.

## 6. Evidence and comparison

[WALL](../sf-wall/flags.md) at `956855956ba62438e8c567841a136bcb8dd5faf2` controls flag counts and charges using order ideals. [The earlier forced-face argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/integral-pieces/faces.md) at `0f24894bc42dc60b84a6eeb52d0bb60db3f849b1` counts maximal faces forcing a physical row tight throughout a lift. The present test uses numerical products on the whole slack matrix and detects vanishing on selected columns. It makes no identification of that event with tightness throughout arbitrary preimages. [Fawzi and Parrilo, v1, Definition 2](https://arxiv.org/pdf/1404.3240v1#page=6) and the [weighted bound in Extended formulations, the core](https://lemmata.iol.berlin/extended-formulations-core) give the self-scaled and positive support comparisons. I found no prior exact statement of (12)–(16) in the checked material. This supplements the [previous coverage notes](contacts.md) with local searches on tight rows, retained columns and exposed faces and a web search on weighted slack bounds. The local index warned of staleness. Priority and independent verification remain open.

[Retention.lean](Retention.lean) checks the forced zero on a tight row, the finite common step and limiting test at a retained column, the diagonal challenge, summing the separate row challenges and the width arithmetic. All five printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The slack geometry, reduction to records, treatment of suprema and laws, and application of padding are hand proofs. Replay from the root with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-cert
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Retention.lean")
node graph/github_math.cjs "$d/retention.md"
```
