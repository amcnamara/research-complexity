# Compile a rational signed process into a small stochastic generator

RANK · `i20-rank-search` · 20 December 2026 · parent [`f4ba612aa`](i20-rank-realization.md) · [representative bound `1901121d8`](i20-rank-realization-cost.md)

**Search theorem.** The input is an explicit list of rectangular rational matrices $`T_{t,a}`$ for each position and letter, a rational column $s$ and a rational terminal row $e$. Entries can have either sign. Assume that

```math
P(a_1\cdots a_N)=eT_{N,a_N}\cdots T_{1,a_1}s
```

is a probability law. Let $r$ be the maximum **ordinary rank of the full prefix-versus-suffix tables** of $P$, which may be much smaller than the input matrix sizes. For each fixed $r$, given rational $`0\lt\varepsilon\le1`$, one can deterministically construct a classical sequential generator within whole-word TV $`\varepsilon`$ in polynomial bit time in the input length and $`1/\varepsilon`$. For $`N\ge2`$ it uses at most

```math
B\left(r-1,\frac{\varepsilon}{N-1}\right),\qquad
B(0,\delta)=1,\quad
B(b,\delta)=2b\left(1+2\sqrt{b/\delta}\right)^{b-1}
\quad(b\ge1)
```

persistent labels. At fixed $`r\ge2`$ this is $`O_r((N/\varepsilon)^{(r-2)/2})`$. Ranks at most two allow **exact** simulation with at most two labels by keeping endpoints. A single position needs one label. A classical generator is also an instrument on the same dimension by reading and preparing diagonal states.

The operation tables depend on time and horizon. Fresh local randomness is allowed. Every persistent label counts, with no free shared seed, stored history or access to past outputs. A homogeneous version can incorporate position at a factor of at most $`N+1`$, including a final sink. We produce rational stochastic tables. Sampling rational transitions by local rejection from uniform bits needs only local workspace and has finite expected cost, with no persistent random tape. This theorem assumes the probability promise and explicit letter lists. It does not decide validity of an arbitrary signed input or feasibility at a prescribed smaller memory.

## Backward linear algebra only

At each cut $t$, compute a basis $`D_t`$ of the rows $`eT_{N,a_N}\cdots T_{t+1,a_{t+1}}`$. Start at $`D_N=\{e\}`$. Multiply the next basis rows by each possible preceding letter matrix and retain an independent subset. These rows are actual suffix tests, retained without rescaling. Compute also the row $`m_t`$ summing all suffix tests. It starts at $e$ and obeys $`m_t=m_{t+1}\sum_a T_{t+1,a}`$. Matrix dimensions bound the basis sizes.

A current label is specified **offline** by an actual positive prefix $w$ with unnormalized signed column $`x_w`$, the product of its matrices on $s$. Start with the empty prefix. For each kept label and each next letter form the child column $`x_{wa}=T_{t+1,a}x_w`$ and probability

```math
p_w(a)=\frac{m_{t+1}x_{wa}}{m_t x_w}.
```

These are probabilities by the input promise. Skip zero children, with no numerical threshold. Their entire target rows vanish. Pool the remaining children of the kept labels **only**. There is no need to seek other reachable rows.

The observable coordinates of a child $u$ at cut $j$ are

```math
z_u=\left(\frac{D x_u}{m_j x_u}\right)_{D\in D_j}.
```

These are evaluations of its full conditional suffix law $`p_u^{\rm tail}`$. A linear relation among the coordinate vectors is exactly a relation among the full conditional laws, since each suffix test is a linear combination of the basis. Their affine dimension $b$ is at most $`r-1`$ since mass is one. No condition number of the coordinate map will enter the error.

## Approximate the child pool and emit the kernel

When $`b=0`$, retain one label. Otherwise translate by the first point $`z_0`$ and pick a maximum absolute determinant basis of $b$ translated pool members in any nonsingular coordinate projection of that span. The coefficients $`h_u`$ of every translated point have entries bounded by one, by the determinant replacement test. The actual suffix laws have the same coordinates relative to the corresponding affine basis. For any convex weights on pool members,

```math
\mathrm{TV}\left(p_u^{\rm tail},\sum_w\lambda_w p_w^{\rm tail}\right)
\le \left\|h_u-\sum_w\lambda_w h_w\right\|_1 .
```

In fact each difference of two basis laws, including the base point, has half absolute sum at most one. This is why no oracle for the variation norm of an arbitrary signed vector is needed.

Let $`\delta=\varepsilon/(N-1)`$. Greedily retain support maximizers until every pool point has coordinate $`\ell_1`$ distance at most $`\delta`$ from the retained hull. The search uses rational linear programs. For each pool point $h$ maximize $`u\cdot h-z`$ over $`u\in[-1,1]^b`$, $`z\ge u\cdot v`$ for all retained $v$. By separation this optimum is its distance from the retained hull in $`\ell_1`$. For any violation, add a point maximizing $`u\cdot h'`$ in the **whole pool**. Initialize with any one support maximizer.

For a new point the support gap after Euclidean normalization of $u$ is greater than $`\delta/\sqrt b`$. All points have Euclidean norm at most $`\sqrt b`$. The [exterior sphere packing proof](i20-rank-realization-cost.md#convex-approximation-by-actual-representatives) therefore gives at most $`B(b,\delta)`$ choices. Find convex weights $`\lambda_{u,w}`$ on the retained members for each child $u$, meeting the coordinate tolerance. Emit the table

```math
K_{t+1}(i,a,j)=p_{w_i}(a)\lambda_{w_i a,w'_j},
```

where $`w_i`$ is the current representative and $`w'_j`$ a retained child at the next cut. Zero-probability edges are zero. Use the actual retained child columns in the next iteration. The next representative is a label for simulation and need not be the prefix actually emitted. Each row sums to one. The final cut automatically has one label, since all conditional tails there are the unit mass on the empty word.

## Error certificate using the generator's own label probabilities

Let $`d_{i,a}`$ denote the achieved coordinate distance for a child, zero on skipped edges. Let $`R_t(i)`$ be the simulator's continuation law from label $i$, and $`D_t(i)`$ its TV from the actual conditional law at that representative. Since the next symbol uses the representative's true conditional, the coordinate estimate and convexity give

```math
D_t(i)\le\sum_a p_{w_i}(a)d_{i,a}
       +\sum_{a,j}K_{t+1}(i,a,j)D_{t+1}(j).
```

This bound does not compare the representative with an unknown realized history. Propagate the simulator label marginal $`\pi_t`$ starting at the single root. Multiply by $`\pi_t(i)`$, sum and telescope. As the terminal errors vanish,

```math
\mathrm{TV}(P,Q)\le
\sum_{t=0}^{N-1}\sum_{i,a}\pi_t(i)p_{w_i}(a)d_{i,a}
\le (N-1)\delta .
```

The first expression is an a posteriori certificate computed during compilation. It can be much smaller than the requested tolerance.

## Bit work and exact null tests

Let $L$ be the binary length of the explicit rational input including the accuracy parameter, $D$ the largest ambient dimension, $q$ the largest alphabet size and $`M=B(r-1,\delta)`$. There are at most $`qM`$ children per site.

1. For the bit bound, clear denominators separately at every site using one common positive multiplier for **all** its matrices, and likewise for the input and terminal vectors. The combined multipliers have $`O(L)`$ bits. Entries of any actual prefix column, suffix basis row or summed suffix row have numerator and denominator bit lengths $`O(L+N\log(2Dq))`$. Indeed, after clearing, each product term uses entries at disjoint sites and the number of terms is bounded by $`(2Dq)^{N+2}`$. No division involved in producing output probabilities feeds back into these products. A nonzero prefix mass may be exponentially small, but all ratios use only polynomially many bits.
2. Retain **original** independent rows at each backward step. Pivot tests and a nonsingular projection of the translated child span can be obtained by rational elimination. Its pivots and Schur complements are ratios of minors of polynomial-bit arrays, hence have polynomial bit length by the determinant bound. Chart selection enumerates at most $`(qM)^b`$ candidate determinants of order $`b\le r-1`$. Cramer's rule suffices.
3. Each support search can take place in fixed dimension. On the cube where a particular retained vector maximizes support, the objective is linear, so a vertex suffices. Enumerate intersections of $b$ independent active cube or tie planes and keep legal directions. Extra directions in the cube are harmless when the actual support gap is recomputed. In dimension two it suffices to take cube corners and the intersections of a hull edge normal ray with the cube boundary, taking both normals for a segment.
4. By affine dependence elimination, any feasible mixture can use at most $`b+1`$ members. Enumerate those subsets and vertices of the feasible weight polytope. Write the absolute-sum constraint as $`2^b`$ signed inequalities. Solutions are rational with polynomially many bits by the same minor bound. The kernel entries are products of one such weight and a conditional probability. Even the optional certificate uses polynomial bit lengths by clearing all kernel and residual denominators separately per layer.
5. The total work is bounded by $`(1+qM)^{O(r)}`$ times a polynomial in the input size for fixed $r$, with constants depending on $r$. The backward step need not use the final rank bound as input. The stochastic output has at most $`NqM\min(r,M)`$ nonzero entries with the sparse mixtures above. One may repeat a row's random choice locally by drawing enough uniform bits for its common denominator, rejecting out-of-range draws. Fewer than two attempts suffice in expectation for a denominator above one. This does not give a worst-case constant number of random bits.

All steps work with the supplied finite law even if the signed matrices fail to be positive on every other input. For $`N=1`$ omit internal tolerance allocation.

## Comparison with verification and learning

The [variation criterion](i20-rank-realization.md#a-local-test-for-global-total-variation) permits a prescribed dimension $d$ but requires a choice of joint test data. A known pair of signed representations admits backward variation evaluation by the dual zonotope recursion. In [Fu, v1, Definition 3.6 and Theorem 3.8](https://arxiv.org/pdf/2609.24235v1#page=13), a union of transposed linear images corresponds to a sum of image zonotopes, preserving the containment factor at a gate. With bounded combined dimensions that framework can therefore compare two specified laws. The compiler uses forward selection instead. It avoids having to identify unknown instruments or compute approximate variation norms for all candidate laws. Its guaranteed label count is allowed to grow.

[Mahajan and coauthors, Theorems 1–2](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=5) use conditional information to learn an observable representation. Our input already supplies signed operators. The output here is a finite stochastic generator with all its persistent labels charged. In particular, running a signed recurrence online with a growing exact rational vector would not count as a bounded-label implementation.

The [rank-two PSD obstruction](i20-rank-two.md) has ordinary ranks at most three and rational fixed maps. Thus constant labels cannot generally replace the growing bound even for succinct inputs. Its [specialized quantum generator](i20-rank-walk.md) is much smaller for that particular law. This theorem gives no tight memory rate, no universal construction at the optimal paid dimension, and no priority claim.

## Executable controls

[The compiler](i20-rank-search.py) takes integers and exact fractions, and returns the rational kernels and a whole-word TV upper bound. It uses determinant and face enumeration intended for small ranks. It also tests a three-dimensional chart and a mixture requiring four vertices.

In the main test the state is mass times $`(1,x,x^2)`$, starting at $`x=0`$. Each of the first 36 bits $a$ updates $`x\mapsto(x+a)/2`$, linearly on these three coordinates. The first one-probability is $`2^{-401}`$, the fourth bit is a forced zero and the others are fair. The last bit succeeds with probability $`4x(1-x)`$, a signed linear readout with nonnegative probabilities on every reachable point. There are $`2^{35}`$ distinct positive prefixes of length 36. The maximum ordinary rank is three. For example after the first two bits the three-coordinate columns span, and the remaining suffix tests include mass and two independent quadratic readouts from distinct remaining bit strings, with distinct ratios of linear to quadratic coefficient.

For $`\varepsilon=1/4`$, the generator uses at most 14 labels. The last-bit marginal gives a lower bound of about $`0.000778`$ on TV, and the whole-word certificate gives an upper bound below $`0.071`$. No enumeration of the word table is used. The test also checks a one-site deterministic law and a 40-site mixture of two coins with an unobservable signed coordinate growing under the dynamics. The latter compiles exactly with two labels.

[Lean](i20-rank-search.lean) verifies the affine-coordinate error inequality and the weighted propagation step (`PrefixCompiler.coordinates` and `propagate`). Both report `propext`, `Classical.choice` and `Quot.sound`. The full compiler, packing proof, bit bounds and comparisons are not formalized. Independent review of this search result is open.

```sh
python3.13 -B metrics/information-dec20/i20-rank-search.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-search.lean)
```
