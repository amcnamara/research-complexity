# Rank with capped charges on pairs of entries

A real matrix can place an arbitrarily large value in one off-diagonal cell. The usual trace bound can then lose all force. Here we charge the two directions of each pair together and cap the charge at a product of diagonal weights. This allows a later application to use only a limited amount of each diagonal entry.

## Lemma

Let $A$ be any finite square real matrix, possibly nonsymmetric and signed. Choose $`0\le t_i\le |A_{ii}|`$ independently and write $`T=\sum_i t_i`$. Then

```math
 K_{ij}=\min\left\{t_it_j,\frac{A_{ij}^2+A_{ji}^2}{2}\right\},
 \qquad T^2\le \mathrm{rank}(A)\sum_{i,j}K_{ij}.
 \qquad (1)
```

The sum counts ordered pairs, including $`K_{ii}=t_i^2`$. The rank is always that of the **original** matrix.

**Proof.** Start with $`x_i=[t_i\gt 0]`$. Keep $`x\ge 0`$, preserve $`x^\top t=T`$, and never increase $`x^\top Kx`$, initially at most $`\sum_{i,j}K_{ij}`$. If distinct positive coordinates satisfy $`K_{ij}=t_it_j`$, put $`d=t_je_i-t_ie_j`$. The principal two by two submatrix there is an outer product, so $`d^\top Kd=0`$. Thus the cost on $`x+\theta d`$ is affine. Both weights $`t_i,t_j`$ are positive. Of the two endpoints $`-x_i/t_j`$ and $`x_j/t_i`$, choose one with cost at most the current cost. This removes at least one positive coordinate and introduces none. Repeat to obtain $y$ with no such pair.

Set $`z_i=t_i/A_{ii}`$ when the denominator is nonzero, and zero otherwise. Then $`z_i A_{ii}=t_i`$ and $`|z_i|\le1`$. Form

```math
 B=\mathrm{diag}(\sqrt{y_i}\,z_i)\, A\, \mathrm{diag}(\sqrt{y_i}).
```

Its rank is at most that of $A$ and its trace is $T$. Each diagonal square is $`y_i^2 K_{ii}`$. For distinct indices the mean of $`B_{ij}^2,B_{ji}^2`$ is at most $`y_i y_j K_{ij}`$, since it vanishes if either weight vanishes and the cap is inactive otherwise. Sum to get $`\|B\|_F^2\le y^\top K y`$. Finally, for the orthogonal projection $P$ onto the column space of $B$,

```math
 T^2=\langle P,B\rangle_F^2\le \|P\|_F^2\|B\|_F^2
     =\mathrm{rank}(B)\|B\|_F^2 .
```

This proves (1), including the case of zero diagonal weights.

## A charge on individual off-diagonal cells

When also $`t_i\le 1`$, define $`\phi(v)=\min(1,|v|^2)`$. Then

```math
 T^2\le\mathrm{rank}(A)\left(T+2\sum_{i\ne j}\phi(A_{ij})\right).
 \qquad (2)
```

Indeed, $`t_i^2\le t_i`$. For each unordered off-diagonal pair, if either magnitude is at least one its two charges together are at most two. Otherwise the sum of squares itself suffices. The same estimate holds with $`\min(1,|v|)`$ in place of $`\phi(v)`$.

The coefficient two in (2) cannot be decreased uniformly, even with this linear charge. Take $`t_1=t_2=1`$ and the rank-one matrix

```math
 \begin{pmatrix}1&M\\[0pt] 1/M&1\end{pmatrix},
 \qquad M\to+\infty .
```

Then $`T^2=4`$, while the sum of individual off-diagonal charges tends to one.

## Comparison and verification

The trace step is standard. Compare [Alon, Lemma 2.2](https://web.stanford.edu/class/cs114/readings/JL-Alon.pdf#page=2) for symmetric matrices with bounded entries off a unit diagonal, and the [earlier Lean trace bound](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/Matrix/ApproximateRankBounds.lean#L426). [Golovnev, Regev and Weinstein, Lemma 8](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2017.46) counts nonzero entries for a matrix with nonzero diagonal over a field. Tiny entries still count in that test. The two-coordinate step is in the spirit of [Motzkin and Straus, proof of Theorem 1](https://doi.org/10.4153/CJM-1965-053-6). Here the objective is a weighted quadratic cost, with a flat second derivative on each saturated pair. The combination in (1) is the candidate lemma. Priority remains open.

[Cap.lean](Cap.lean) proves the real trace bound, the support reduction and (1) as `CappedRank.traceBound`, `CappedRank.thin` and `CappedRank.capped`. Replay from the repository root with the pinned Lean 4.19.0 toolchain and the local package build for Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true "../$base/Cap.lean")
```

[Transfer.lean](Transfer.lean) adds `CappedRank.individual` for (2) and `CappedRank.aggregate` for combining sampled matrices. In the latter take any finite family $`A_s`$ of such matrices of possibly different orders, admissible weights of sum $`T_s`$ bounded individually by one, ranks bounded by $`r_s`$, off-diagonal sums $`B_s=\sum_{i\ne j}\phi((A_s)_{ij})`$ and any nonnegative multipliers $`p_s`$. The conclusion is

```math
 \left(\sum_s p_s T_s\right)^2\le
 \left(\sum_s p_s r_s\right)
 \left(\sum_s p_s T_s+2\sum_s p_s B_s\right).
```

To replay both files, set `base` as above and run from the repository root.

```sh
(
  cd lean || exit 1
  dir="../$base"
  build=$(mktemp -d) || exit 1
  trap 'unlink "$build/Cap.olean" && rmdir "$build"' EXIT
  export LEAN_PATH="$build:$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  ~/.elan/bin/lean --root="$dir" --trust=0 -j2 -DwarningAsError=true \
    -o "$build/Cap.olean" "$dir/Cap.lean" &&
  ~/.elan/bin/lean --root="$dir" --trust=0 -j2 -DwarningAsError=true "$dir/Transfer.lean"
)
```

Each of the five `#print axioms` commands reports only `propext`, `Classical.choice` and `Quot.sound`. Sharpness and the application to labelled distributions, including identification of all sampling weights and sums, are mathematical arguments outside those formal checks.
