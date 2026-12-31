# Directions missed by every allowed change at once

**SPAN · strongest form of the adverse test.** A large sum of pairwise overlaps might be concentrated on a few redundant vectors. For the [cubic dictionaries](addresses.md) the obstruction can instead be witnessed by a large subspace nearly perpendicular to **every** allowed reading in a given span. It persists if a redesign is allowed to use a redundant frame and adjust all its weights.

## Statement

In [the sparse theorem](obstruction.md) or its [dense formula extension](shared.md), fix any accuracy $`0\lt\eta\lt1`$ at each size before taking $`\epsilon`$ sufficiently small. There is no lower restriction on $`\eta`$. All other choices are as in those statements. In particular $T$ may depend on the dictionary and have arbitrary conditioning. In the sparse case set $`g=0`$ in the formulas below. In the dense case fix the finite menu before the masks, but choose the $g$ paid numbers afterwards.

On each query fix the available blocks and the correction space $`F_a`$. Let $`\mathcal U_a`$ consist of **all** admissible readings with nonzero image under $T$, mapped by $T$ and normalized to unit length. This set need not be finite. For an arbitrary subspace $V$ of the codomain put

```math
 \begin{aligned}\space
 d_a(V)&=\dim\{z:T(az^\top)\in V\},\\[0pt]\space
 j_a(V)&=\max\{\dim J:J\le V,\ \|P_J v\|\le\eta\space
                        \ \text{for every }v\in\mathcal U_a\cap V\}.\space
 \end{aligned}
```

As usual $`P_J`$ is the orthogonal projector. With the notation in (2) and (23),

```math
 \begin{aligned}\space
 \mathbb E_a\max_V\big(d_a(V)-j_a(V)\big)_+\space
 \ \le\ &\dim\ker T/u+r+20D\pi+18L+4uL/r+u^2/K\\[0pt]\space
        &+16\pi g\big(1/r+1/(3h)\big).                            \qquad (27)\space
 \end{aligned}
```

For the displayed lists at the cubic cap this is $`o(u)`$ when $`\dim\ker T=o(D)`$, $`L=o(u)`$ and $`g=o(u^2 h\log u)`$, taking $`r=\max(2h,\lceil\sqrt{u(L+1)}\rceil)`$. For instance take $`\eta=u^{-6}`$. For most queries, simultaneously for every $V$, at least $`d_a(V)-o(u)`$ independent orthonormal directions in $V$ have projection on each allowed line of $V$ at most $`u^{-6}`$. The subspace may depend on $V$ and the query. There is no assertion that these directions themselves are demands. Intersecting the family of lines with $V$ is essential to the statement.

## Proof

It suffices to take $`V=\mathrm{span}(\mathcal U_a\cap V)`$. Indeed, replacing $V$ by that span loses at most the codimension in $`d_a`$, by projection to the quotient. When extending back to $V$, include the orthogonal complement of that span inside $V$ in the witness for $`j_a`$. This increases $`j_a`$ by at least the codimension. The maxima exist because the values are bounded integers.

Suppose the claimed bound fails for $`\epsilon`$ tending to zero at a fixed size. Choose a maximizing such $V$ on every query. Write $`m=\dim V`$. Among ordered bases in $`\mathcal U_a\cap V`$ choose one of volume at least half the supremum, which is positive and at most one if $`m\gt0`$. Any unit vector in the same family has every coefficient of magnitude at most two in this basis. Indeed replacing a column by it multiplies the volume by the absolute value of the corresponding coefficient. The assertion is vacuous for the empty basis.

Use these particular bases as the columns of $Y$ in the [limiting proof of (2)](obstruction.md#3-uniform-control-of-unbounded-coefficients). It only used that they were independent unit images. Pass to the indicated common subsequence and let $`b_a`$ count the diverging singular values of the corresponding coefficient matrix. In the menu case apply [the finite-limit field argument](shared.md#why-sharing-does-not-multiply-the-parameter-charge) to those bases. Exactly the same estimates apply. In particular for each query the proof constructs a projector $P$ with

```math
 \mathrm{rank}(P)\le m-d_a(V)+\tau_a+\delta_a+2\ell_a+b_a+r,\qquad\space
                 \|(I-P)Y\|_F=o(1).
```

Now set $`J=V\cap\ker P`$. For every $`v\in\mathcal U_a\cap V`$ at once the coefficient bound gives

```math
                  \|P_J v\|\le 2\sqrt m\,\|(I-P)Y\|_F .
```

This is at most $`\eta`$ eventually, since the size and grid are fixed. Also $`\dim J\ge m-\mathrm{rank}(P)`$. Thus the positive part in (27) is bounded by $`\tau_a+\delta_a+2\ell_a+b_a+r`$ on queries with $`\ell_a\le r/4`$. On the others use $u$. Averaging by (5), (7) and (23) gives (27), a contradiction. Unlike the trace proof, this argument needs no additive error once the prescribed tolerance is reached.

## Positive weights and arbitrary repetition

For any positive sum $`G=\sum_i w_i v_i v_i^\top`$ with $`v_i\in\mathcal U_a\cap V`$, a witnessing $J$ satisfies $`\mathrm{tr}(P_J G)\le\eta^2\mathrm{tr}(G)`$. Therefore

```math
           \|P_V-G\|_F^2\ge j_a(V)-2\eta^2\mathrm{tr}(G).          \qquad (28)
```

Expand the squared Frobenius norm of $`P_V-G-P_J`$. With $`\eta=u^{-6}`$, if the left side is at most $u$, then $`\mathrm{tr}(G)\le D+\sqrt{Du}`$, so the final term is negligible. For larger errors use $`d_a(V)\le u`$ directly. Equations (27) and (28) exclude even mean squared frame error $`o(u)`$ for positive mean output fraction in the stated regime. In particular they exclude exact orthonormal or redundant Parseval representations. Choosing the same directions with unbounded multiplicity or rescaling very short differences cannot improve the conclusion.

[Escape.lean](Escape.lean) verifies (28) from the trace bound and projector identities. The axiom report contains only `propext`, `Classical.choice` and `Quot.sound`. The volume comparison and uniform limiting argument are hand proofs building on the previously stated checks.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-redesign
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Escape.lean")
node graph/github_math.cjs "$d/escape.md"
```
