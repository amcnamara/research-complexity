# One common set of actual rows

**Admissibility holds for every $f$.** This check of [condition (33)](../cc-adversary-canonical/criterion.md#one-set-of-actual-rows) uses all deletions from an augmented set. It also gives the slightly smaller squared bound $`t/(m+1-t)`$ when rows are omitted. The sharper estimate is established prior work, see [Mikhalev and Oseledets, v4, Theorem 4.2, pp. 5–6](https://arxiv.org/pdf/1502.07838v4#page=5). I obtained the deletion check before looking up that source. There is no priority claim.

## Reduction and construction

For each $`x\in X`$ let $`b_x=(1,x,f(x))`$ and let $t$ be their span dimension. The constant coordinate and nonempty $X$ imply $`t\ge1`$. Use $`m=\min(|X|,(1+2k^2)t)`$. If $`m=|X|`$, take $D=X$. The outside condition is then empty. Otherwise choose a basis of $t$ actual vectors and express all $`b_x`$ in this basis as columns $`u_x\in\mathbb R^t`$. This preserves every signed linear identity with its coefficients unchanged. Redundant coordinates of $f$ cause no problem.

For a set $S$ write $`G_S=\sum_{i\in S}u_i u_i^\top`$. Among the finitely many $m$-subsets of $X$ choose $D$ maximizing $`\det G_D`$. The basis gives the identity Gram matrix, and adding columns preserves positive definiteness. Thus $`G=G_D`$ is invertible with positive determinant. Fix any $`z\in X\setminus D`$. Set

```math
w=G^{-1}u_z,\qquad \mu_i=u_i^\top w,\qquad
q=u_z^\top G^{-1}u_z.
```

Then $`\sum_{i\in D}\mu_i u_i=Gw=u_z`$ and $`\sum_{i\in D}\mu_i^2=w^\top Gw=q`$. In particular $`q\ge0`$.

## Add once and delete every possible row

Put $`S=D\cup\{z\}`$ and $`P=G_S`$. The matrix determinant lemma gives $`\det P=(1+q)\det G`$. Since $P$ is invertible the same identity for each deletion gives

```math
\det G_{S\setminus\{i\}}=\det P\, (1-u_i^\top P^{-1}u_i).
```

Only $P$ needs to be inverted here. A singular deletion contributes zero. Sum over *all* $i$ in $S$. The quadratic terms sum to the trace of $`P^{-1}P`$, namely $t$. Each deleted set is a possible competitor for $D$, including $D$ itself. Hence

```math
(m+1-t)(1+q)\det G
=\sum_{i\in S}\det G_{S\setminus\{i\}}
\le (m+1)\det G .
```

After division, $`q\le t/(m+1-t)=t/(2k^2t+1)\lt 1/(2k^2)`$. This proves the norm requirement. Returning to the original coordinates also gives $`\sum_i\mu_i=1`$, the correct binary projection and the original nonnegative value $`f(z)`$. The set $D$ was chosen before $z$ or any column. Nothing here demands a small norm for the selected rows themselves.

For comparison, the pinned proof uses just one deletion with leverage at most $t/m$. The ratio for replacing that row $i$ by $z$ is $`(1-d_i)(1+q)+(u_i^\top G^{-1}u_z)^2`$, with $`d_i=u_i^\top G^{-1}u_i`$. Its upper bound one also gives the requested result because $`d_i\le t/m\lt1`$. It yields $`q\le t/(m-t)=1/(2k^2)`$.

## Coverage

[Selection.lean](Selection.lean) verifies the coefficient and energy identities, rank-one update and deletion calculations, sum over all deletions, maximizing-set choice, truncated case and squared radius. The theorem `selection` assumes coordinates where a supplied set of $t$ rows has identity Gram matrix and $`t\gt0`$. Selecting the original basis and transporting the linear identities are the manual reduction above. `outside` proves the stronger estimate after clearing its positive denominator. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for all four printed theorems.

[selection.py](selection.py) computes integer determinants on all 1,329 candidate subsets of five small instances. It includes $s=0$, duplicated and scaled nonnegative features, and a feature supported at a single required word. The 25 singular subsets remain in the comparison. For each omitted word the test sums the deletion determinants, recovers the coefficients using Cramer's rule and checks every original observation, including the redundant ones.

| $n$ | $k$ | $s$ | $t$ | $m$ | Largest omitted squared norm |
|---|---|---|---|---|---|
| 5 | 1 | 0 | 6 | 18 | $155/504$ |
| 5 | 1 | 4 | 7 | 21 | $50/147$ |
| 7 | 2 | 4 | 9 | 81 | $549/5467$ |
| 8 | 3 | 4 | 10 | 190 | $107/2173$ |
| 10 | 5 | 4 | 12 | 612 | $1198681/68912039$ |

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-rows
python3 -B "$D/selection.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Selection.lean")
```
