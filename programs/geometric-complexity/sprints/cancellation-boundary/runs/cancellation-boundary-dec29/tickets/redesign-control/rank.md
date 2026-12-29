# What does a shared affine witness have to encode?

RED · Auxiliary lemma for [redesign](../../../../../../OBLIGATIONS.md) · Author proof, exact matrix step checked in [Lean](Shared.lean)

Take nonempty polytopes $P+A=B$ and a **specified** polytope $Y$ projecting by $\pi$ onto $B$. For each vertex $p$ of $P$, a translation by any $a\in A$ lands in $B$. How expensive is it to produce witnesses in **this** $Y$ by affine rules on common domains? Use [R2](../../../../../../SECOND-LOOK.md) with the following cost.

* Fix finitely many nonempty polyhedra $D_i$ with $f_i$ inequalities, free equations and affine maps $a_i$ whose images together equal $A$. The domains can lift $A$ in arbitrary dimensions, depend on the entire presentation and overlap.
* Each vertex $p$ gets separate affine rules $y_{p,i}$ into $Y$. Demand $\pi y_{p,i}(z)=p+a_i(z)$ on all of $D_i$. In variants with errors only this last equality is relaxed. Feasibility in $Y$ and coverage of $A$ remain exact.
* Minimize $K=\sum_i(f_i+1)$. This grants arbitrary real coefficients and unpriced choice of all rules. A small upper bound must still account separately for how those choices are described.

## A rank test including arbitrary common lifted features

Choose any rows $p_x$, columns $a_s$ and one affine observable on $Y$ per **row**. For each $s$ take just one preimage $z_s$ of $a_s$ in one domain $D_{i(s)}$, shared across the rows. Record the observable on $y_{p_x,i(s)}(z_s)$ as $T_{xs}$. The result satisfies

```math
\mathrm{rank}_{\mathbb R}(T)\le K.
```

Indeed, on the affine hull of $D_i$, use the $f_i$ inequality slacks as coordinates modulo lineality. Any two points with identical slacks differ by a direction along which the entire line through either point stays feasible. Every bounded affine output annihilates that direction. Thus each observable factors affinely through the slacks, extending the functional from their affine hull if necessary. Pad the slacks with a constant one and embed them in disjoint blocks by domain. Each column is now a vector of length $K$ and each row a linear functional. This also proves the test for any nonlinear common preprocessing that supplies $K$ real features including constants and admits linear readout. A single shared system of $f$ constraints of inequality type, with all remaining equations free, pays only $f+1$ even if all rows reuse the same constraints.

Let the rows and columns be all $h$-bit strings. Write $N=2^h$ and set

```math
H_{xs}=\prod_{j=1}^{h}(-1)^{x_j s_j}.
```

If feasibility forces $T=H$, then $K\ge N$. The product of the two-entry sums in each coordinate gives $HH^\top=N I$. More generally, if the mean squared entry error is at most $\delta^2$, then

```math
K\ge (1-\delta^2)N.
```

Project orthogonally onto the column space of $T$ by $L$. Then

```math
N^2\delta^2\ \ge\ \lVert T-H\rVert_F^2
\ \ge\ \lVert (I-L)H\rVert_F^2
\ =\ N(N-\mathrm{rank}(T)).
```

For example, suppose each witness is a convex combination of paths. A test objective with gap one to every path having the wrong sign limits their total mass to the score deficit $\eta$. For an observable valued in $`\{1,-1\}`$ on paths this gives entry error at most $2\eta$. The test may depend on both $x$ and $s$. The observable and column encoding still obey their respective row and column restrictions.

**Limits.** If a choice among $g$ common feature dictionaries depends only on the row, concatenate their features with zeros in unused row coefficients. The sum of their widths still pays the bound. A different column encoding for every row, evaluated by a short procedure taking the row as input, need not give a short common dictionary. Arbitrary redesigns of $Y$ need not preserve a forced table either. The rank test concerns witnesses, even if support values are all known exactly.

## Verification and comparison

[Shared.lean](Shared.lean) proves the product Gram identity, the real feature bound and the exact count for an arbitrary selector of common pieces with $f_i+1$ features. Its `boundedReadout` derives factorization through the inequality normals by testing lines in a nonempty polyhedron. The theorem `polyhedralCost` gives the count directly from nonempty systems of linear inequalities, one point per column and affine readouts bounded above by one on each system that attain the sign table at the selected points. It even allows those points outside the systems. The choice of affine-hull parameters, the forced path table and the approximation estimate are hand arguments. Lean 4.19.0 with matching Mathlib reported only `propext`, `Classical.choice` and `Quot.sound` for each theorem. Replay from the repository root with the sibling Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shared.lean")
```

[Theorem 1 of Sadraddini and Tedrake](https://arxiv.org/pdf/1903.05214v1#page=4) supplies a sufficient affine containment certificate. R2 bounds ordinary extension complexity given shared certificates. Here the receiving lift and a forced observable matter even for small ordinary extension complexity. The matrix argument uses classical real rank and orthogonal projection. Compare [Lee and Shraibman](https://arxiv.org/abs/0809.2093) for approximation rank in communication complexity. No new rank inequality or priority is claimed.
