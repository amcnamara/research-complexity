# Diagonal overlap after summing the signed terms

The matrix estimate for the endpoint comparison is known. Here is a formal check with a finite determinant proof. Every norm in this note sums absolute values of entries. In the application we apply the estimate to **one matrix of the final law** on each stratum. Its norm is just the probability of that stratum.

## Estimate

Take a real square matrix $B$ of rank $r$. Choose $`u\ge0`$ and any credits $`0\le t_i\le\min(u,|B_{ii}|)`$. Then

```math
 \left(\sum_i t_i\right)^2\le \|B\|_1\,u r.
 \qquad (1)
```

Write $`s_i=\sum_j |B_{ji}|`$. Divide each column by its mass, leaving a zero column at zero, and call the new matrix $A$. This is a right diagonal multiplication so its rank is at most $r$. We need the column form of the [Fan–Hoffman bound, Theorem 1.3, equation (1.5), 1953](https://doi.org/10.6028/NBS.RPT.2246),

```math
 \sum_{i:s_i\gt0}\frac{|B_{ii}|}{s_i}=\sum_i |A_{ii}|\le r .
 \qquad (2)
```

Choose a basis from the columns of $A$ maximizing the absolute determinant in coordinates of their span. All coefficients expressing any column in this basis have magnitude at most one. Replacing a basis vector by that column multiplies the determinant by its corresponding coefficient. Thus each $`|A_{ii}|`$ is at most the sum of absolute values on row $i$ in the basis columns. Summing over $i$ costs at most one per basis column. This also works in dimension zero. The determinant exchange is standard, compare [Awerbuch and Kleinberg, Proposition 2.2, 2004](https://www.cs.jhu.edu/~baruch/RESEARCH/Research_areas/Collaboration%2BLearning/STOC%202004/p20-awerbuch.pdf#page=4).

Apply Cauchy–Schwarz with factors $`\sqrt{s_i}`$ and $`t_i/\sqrt{s_i}`$ on positive columns. The sum of squares of the latter is at most $`u\sum_{i:s_i\gt0}|B_{ii}|/s_i`$. This proves (1), since a zero column gets zero credit.

This is the same estimate used for one permutation block in [Blaschke's working preprint, version 2, 4 November 2026](https://github.com/chrisblaschke/expander-spanning-trees/blob/08916fc5a2b2c9023f6488edfa0b5a036e4793bd/paper/sec-signed.tex#L91-L120). Permuting columns turns a permutation into a diagonal. Taking absolute values **on the diagonal for credit** also allows arbitrary signs there. The identity with all credits one attains equality at $`u=1`$.

For nonnegative masses $`m_y`$ and prices $`f_y`$, bounds $`t_y^2\le m_y f_y`$ imply

```math
 \left(\sum_y t_y\right)^2\le
 \left(\sum_y m_y\right)\left(\sum_y f_y\right).
 \qquad (3)
```

Again use Cauchy–Schwarz, with zero credit required when the mass vanishes. In particular, if $`m_y`$ is the entry sum of a nonnegative matrix $`B_y`$ and the target has mass $`u_y`$ on each diagonal cell, one can take the diagonal overlap for $`t_y`$ and $`u_y\,\mathrm{rank}(B_y)`$ for $`f_y`$. Matrices can have different orders and arise from different restrictions. No rescaling by a possibly vanishing output probability is needed.

## Formal coverage

[Overlap.lean](Overlap.lean) proves the finite determinant exchange, the absolute diagonal bound, (2), (1) and (3), respectively `Overlap.maxBasis`, `diagonalBound`, `normalized`, `overlap` and `combine`. All five `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`. Replay from the repository root with pinned Lean 4.19.0 and the existing Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-approximate-cuts
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -j2 -DwarningAsError=true "../$base/Overlap.lean")
```

These checks cover the matrix and summation inequalities. The choice of a common comparison across two cuts, the interpretation of credits and the selector estimates require separate arguments.
