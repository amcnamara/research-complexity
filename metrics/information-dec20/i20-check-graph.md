# Bounded common neighborhoods force exponential mixture size

**CHECK · i20-check-graph · 20 December 2026.** Independent review of [MIX](i20-mix-graph.md) at `70568442c`, checks `37eeaa7d0`. I confirm the uniform affinity obstruction for each fixed positive nonproduct binary pair table $p$ and fixed bound $b$ on the number of common neighbors of distinct vertices. Before reading the argument I recorded four risks, covering cumulative influence of hubs, lattice resonances, conditioning on exceptional vertices and near-degenerate target parameters. I had checked the [strip method](i20-check-order.md) and [Gaussian construction](i20-check-gram.md).

## Conclusion and scope

Put $`P=p^{\otimes n}`$ on pairs of signs, one pair per vertex. An allowed component $Q$ uses arbitrary unary factors and two-sign factors across edges, with no within-pair interaction or additional latent variables. For some $`c(p,b)\gt0`$ and all sufficiently large $n$,

```math
\mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}\le\exp(-cn).
```

The constant is uniform in all field strengths, graphs and vertex degrees for these fixed parameters. Positive factors suffice to prove the statement, as nonnegative factors giving a nonzero table can be perturbed before normalization, and affinity is continuous. A four-cycle is equivalent to two vertices having two distinct common neighbors, whether or not the cycle has chords. Thus $`b=1`$ gives the four-cycle-free case. Larger fixed bounds allow four-cycles.

The [product inequalities](i20-mix-order.md#product-lemma) at `aa92d4144` then give at least $`(1-\epsilon)^2\exp(2cn)`$ labels at TV tolerance $`\epsilon\lt1`$, or $`\exp(2cn)/C`$ at reverse second moment at most $C$. Indeed the mixture affinity is at most the square root of the label count times the uniform component bound, and dominates both overlap and inverse square root of the reverse second moment. The old color cancellation cannot itself discard arbitrary edges joining the first sign of one pair to the second sign of another. The [Gram converse](i20-synth-gram.md) at `3230bd9e5` addresses exact linear Gaussian observations. Here the components need no such representation.

## Independent replacement of the matrix coupling estimate

Use natural logs. Let $X$ be distributed on a product space of $`O(n)`$ bounded blocks of fixed dimension. Write $\nu$ for the unconditioned independent law, $\mu$ for its mean, and $D$ for the mean divergence of the current conditional laws from $\nu$ given any initial records. Assume $`D=o(n)`$. Let $B$ be deterministic with $`\sum_j\sigma_j^4=O(n)`$ for its singular values. As in MIX (3), a further record can specify a vector $h$ such that a coupling to a fresh $`X'\sim\nu`$ independent of all records satisfies

```math
\mathbb E\|X-X'\|^2=o(n),\qquad \mathbb E\|BX-h-BX'\|^2=o(n).
```

Here is a proof with explicit cutoffs and no choice of a slow subsequence.

**Rounding singular coordinates.** For any matrix with $`\sum_j\sigma_j^2=O(n)`$ acting on an input of norm $`O(\sqrt n)`$, round $r$ selected output singular coordinates to nearest integers. The squared error in these directions is at most $`r/4`$. Their entropy is $`O(r\log(2+n/r))`$, zero for the empty selection. To see this, write the input coefficients as $`c_j`$. Compare the discrete record to independent integer laws proportional to $`(1+|k|)^{-2}`$. The resulting cross entropy is bounded by a constant per direction plus a constant times the sum of

```math
\log(1+\sigma_j^2)+\log(1+c_j^2)
```

in expectation, since each integer lies within one of $`\sigma_j c_j`$. Apply concavity to both sums. This bound holds even for records correlated with the choice of input.

Set $`u=(D+1)/n`$, $`T=u^{-1/8}`$ and $`S=u^{-1/3}`$. For large $n$ these satisfy $`1\lt T\lt S`$. Use the preceding rounding on $`B(X-\mu)`$ only above $S$ and reconstruct the record in the left singular basis as $h$. The fourth moment gives $`r=O(n/S^4)`$ and the second moment is $`O(n)`$. Consequently the record costs $`O(nu^{4/3}\log(2/u))=o(D+1)`$ entropy. Revealing it increases mean conditional divergence by at most its entropy. On these directions the fresh centered product has expected squared output norm $`O(n/S^2)`$ by bounded covariance. Together with rounding this pays $`o(n)`$.

**Low directions.** Given the combined records, maximally couple each successive block of the conditional law to the corresponding fresh marginal given both pasts. The fresh next law is constant, giving the required independence. Chain rule, Pinsker and Cauchy–Schwarz bound expected squared input discrepancy by $`O(\sqrt{n(D+1)})`$. On directions at most $T$ the squared output discrepancy is at most $`O(T^2 n\sqrt u)=O(nu^{1/4})`$.

**Middle directions.** Write $M$ for the restriction to $`T\lt\sigma_j\le S`$. Then $`\|M\|_F^2=O(n/T^2)`$. Under $\nu$ the centered blocks have a uniform linear exponential moment bound by independence and boundedness,

```math
\mathbb E_\nu\exp(v^\mathsf T(X-\mu))\le\exp(C\|v\|^2).
```

For a standard independent Gaussian vector $g$, substitute $`v=\sqrt{2\lambda}M^\mathsf T g`$ and average. For $`\lambda=1/(8CS^2)`$ this yields

```math
\log\mathbb E_\nu\exp(\lambda\|M(X-\mu)\|^2)
\le -\tfrac12\sum_{T\lt\sigma_j\le S}\log(1-4C\lambda\sigma_j^2)
\le 4C\lambda\|M\|_F^2.
```

The divergence of the marginal of $X$ from $\nu$ is at most $D$ by convexity, regardless of subsequent records. Applying nonnegative divergence to the normalized exponential tilt gives

```math
\mathbb E\|M(X-\mu)\|^2\le D/\lambda+4C\|M\|_F^2=O(nu^{1/3}+nu^{1/4}).
```

The fresh marginal has the same bound with zero divergence. This finishes the coupling proof. The parent's dyadic choice also works because the weighted tail counts are summable by a geometric sum, and the harmonic sum between the square root of the cutoff and the cutoff diverges.

## Bounded interactions and arbitrary unary fields

For rows of a matrix $B$ let $`K=BB^\mathsf T`$. If rows are in groups of at most two and rows in different groups share at most $s$ possible nonzero columns, with maximum squared row and column norms $`R,C`$, then

```math
(K^2)_{ii}\le K_{ii}(2R+sC),\qquad K_{ii}^2\le\ell_i(B)(K_{ii}+(K^2)_{ii}),\quad \ell_i(B)=[K(I+K)^{-1}]_{ii}.
```

Use Cauchy on the same group, then Cauchy on the common support and sum over remaining rows. The second inequality follows by spectral Cauchy using the factors $`\sqrt{a/(1+a)}`$ and $`\sqrt{a+a^2}`$ at eigenvalue $a$. Thus bounded row and column norms imply the required fourth moment.

Assume first a fixed bound on the interaction row norms of the symmetric sign matrix. Write $a$ for the nonzero coefficient of $xy$ in $`\log p`$. Take a compact interval $I$ of positive length on which the distance of $`2ta`$ from $`\pi\mathbb Z`$ is at least some $`\gamma\gt0`$. Consider $`A(z)=\sum P^{1-z}Q^z`$. If the left boundary modulus on this interval has no uniform exponential bound, there is a sequence with $`|A(it)|=\exp(-o(n))`$.

Independently activate each pair as uniform with probability $`4\min p`$ and freeze a residual word elsewhere, keeping the original log likelihood in the phase. The chance of fewer than half the mean number of activations is exponentially small. By the triangle inequality some conditional instance on linearly many active pairs has modulus $`\exp(-o(n))`$. It averages

```math
f(x)g(y)\exp(it x^\mathsf T M y)
```

over independent uniform signs, with unimodular factors, diagonal $`-a`$ in $M$, and bounded row and column norms. Distinct rows share at most $`b+2`$ possible columns, including both diagonal positions. Apply the matrix estimate above. Squaring by Cauchy in $x$ and doubling $y$ bounds the squared modulus by $`\mathbb E\prod_i|\cos(t(MZ)_i)|`$, with $`Z=y-y'`$ an independent product of differences.

Retaining products at least half the expectation costs $`o(n)`$ divergence. On this event the sum of squared distances of the arguments to $`\pi\mathbb Z`$ is $`o(n)`$ since $`|\cos v|\le\exp(-\mathrm{dist}(v,\pi\mathbb Z)^2/2)`$. The coupling and the Lipschitz distance function transfer the same bound in expectation to $`t(MZ'+h)`$. Given the record and other fresh entries, changing $`Z'_i`$ from zero to two shifts the argument by $`-2ta`$. These two possibilities have probabilities one half and one quarter. Their distances sum to at least $\gamma$, giving expected squared distance at least $`\gamma^2/8`$ per row, a contradiction. This prevents cancellation by tuning cross phases to a lattice.

For the midpoint use the disk map

```math
z(w)=\tfrac12+\frac{\mathrm i}{\pi}\log\left(\frac{1+w}{1-w}\right).
```

It sends zero to the midpoint and an arc of positive normalized length $m$ to $`\mathrm i I`$. The subharmonic mean inequality for $`|A(z(w))|^{1/n}`$ on circles with radii increasing to one and the bound one by Hölder imply

```math
\mathcal A(P,Q)^{1/n}\le1-m+m\exp(-c_0)\lt1
```

when the boundary bound is $`\exp(-c_0 n)`$. Radial limits exist except possibly at two endpoints, so bounded convergence applies. This gives uniformity at each fixed row-norm bound.

## No bound on pair strengths

Suppose a failing sequence with affinity $`\exp(-o(n))`$ exists. Write the component log density as $`c+h^\mathsf T x+x^\mathsf T Jx/2`$ on $`N=2n`$ signs, with $J$ symmetric and zero on every within-block submatrix. Distinct row groups share at most $`s=2b`$ possible columns. Set $`\delta=10^{-3}/(1+s)`$.

**Scaling.** At scale $L$ choose a diagonal $D$ with entries in $`(0,1]`$, putting $`A=DJ/L`$. Minimize $`\log\det(I+AA^\mathsf T)-2\delta\log\det D`$. The zero boundary is excluded by divergence of the objective. Differentiating in each log entry gives $`2(\ell_i(A)-\delta)`$, hence $`\ell_i(A)\le\delta`$ with equality on scaled rows. This is a one-sided derivative condition at the upper boundary.

Clip columns of $A$ to norm one, giving $B$. Both $B$ and $`W=AD`$ have leverage bounded by $\delta$ since their row Gram matrices decrease in PSD order and inversion reverses order. At the maximizing squared row norm $R$ the two matrix inequalities give

```math
R_B\le\frac{(1+s)\delta}{1-2\delta},\qquad R_W\le\frac{\delta}{1-(2+s)\delta}.
```

For $W$ use symmetry to bound column norms by the same row bound. The zero case is immediate. Each clipped column costs one in squared Frobenius norm of $B$. Therefore the union $H$ of whole blocks containing such columns occupies at most $`2R_B N\lt N/100`$ signs.

If at some fixed scale at most $`N/4`$ rows are scaled infinitely often, freeze all blocks meeting those rows and all of $H$. A positive fraction remains, with interactions restricted from $`L B`$ since surviving rows are unscaled and their columns unclipped. Conditional affinities are uniformly exponentially small by the bounded case. The joint affinity is their sum weighted by the geometric means of the outside probabilities, of total weight at most one. Hence one may take integer $`L\to\infty`$ along a diagonal sequence with at least $`N/5`$ scaled rows outside $H$. Call their deterministic set $T$.

**Near-maximal scores.** On some event of product probability $`\exp(-o(n))`$ the component log density is at least $`-Cn`$. Indeed the complement contributes at most $`2^n\exp(-Cn/2)`$, and the event contributes at most the square root of its product probability. Condition on this event. For $`v\in[-1,1]^N`$, the interpolation $`x+D(v-x)`$ stays in the cube, on which the diagonal-free quadratic log score is nonpositive by independent random rounding. Subtract the score at $x$ and divide by $L$. Replacing $W$ by minus its positive semidefinite negative part $U$ only decreases the difference. Thus with $`g=Dh/L+Ax`$,

```math
\max_v\left[g^\mathsf T(v-x)-\tfrac12(v-x)^\mathsf T U(v-x)\right]\le Cn/L.
```

At a maximizer $`v_*`$ let $`z=-U(v_*-x)`$. First-order optimality on the cube says the same point maximizes the linear functional $`g+z`$. The value is exactly

```math
\sum_i (|g_i+z_i|-x_i(g_i+z_i))+\tfrac12(v_*-x)^\mathsf T U(v_*-x).
```

The plus sign on the last term is necessary. Both terms are nonnegative. The output $z$ from eigenvalues at most $`\sqrt L`$ has squared norm at most $`2Cn/\sqrt L`$. Since $`\mathrm{tr}(U^2)\le\|W\|_F^2=O(n)`$, at most $`O(n/L)`$ directions remain. Integer rounding there as above yields $`z_0`$ at entropy $`o(n)`$ and squared error $`o(n)`$. Thus the linear losses at $`F=Dh/L+AX+z_0`$ sum to $`o(n)`$ by Cauchy–Schwarz, where $X$ has the conditioned input law.

**First coupling.** Reveal $`z_0`$ and the heavy blocks. Even though the latter can have linear entropy, the chain rule against the product law **drops** their marginal divergence when restricting to the remaining coordinates. The remaining conditional divergence is on average $`o(n)`$. The remaining columns of $A$ are those of $B$ and satisfy the fourth moment bound. Apply the coupling above to replace the remaining signs by their fresh product and add its recorded output correction. This changes the expected sum of clipped losses by $`o(n)`$ because each loss capped at one is bounded, is two-Lipschitz in the field, and the expected number of changed signs is $`o(n)`$. Given the records and the heavy blocks, the new field in each remaining row is independent of the corresponding fresh block. The within-block coefficients are zero and the fresh product law is unchanged by this conditioning. The probability of a disagreeing sign is uniformly bounded below for every nonzero field. It follows, transferring back by Lipschitz continuity, that

```math
\sum_{i\notin H}\mathbb E\min(1,|F_i|)=o(n).
```

**Second coupling.** Delete from $T$ rows with $`|F_i|\gt\xi`$, for $`\xi\downarrow0`$ slowly enough that the expected count deleted is $`o(n)`$. The surviving index set $I$ has entropy $`o(n)`$ by binary entropy concavity. Retain just $I$ and $`z_0`$ from the conditioned law. The heavy values and the additional coupling record are discarded. Thus the **full** conditional input still has mean divergence $`o(n)`$. Couple it afresh to a full product $Y$ independent of these retained records, at expected squared input error $`o(n)`$.

Write $`A_I`$ for the selected rows and $`R_I=(\mathrm{Id}+A_I A_I^\mathsf T)^{-1/2}`$. Both $`R_I`$ and $`R_I A_I`$ are contractions. By the threshold and the new coupling,

```math
\mathbb E\|R_I((Dh/L+z_0)_I+A_IY)\|^2=o(n).
```

But conditional variance gives the lower bound $`\lambda_{\min}(\mathrm{Cov}_p)\mathbb E\|R_I A_I\|_F^2`$ with a strictly positive fixed covariance minimum by full support. For every retained row $`a_i`$, removing other rows decreases $`A_I^\mathsf T A_I`$ relative to $`A^\mathsf T A`$. Hence

```math
\|R_I A_I\|_F^2=\sum_{i\in I}a_i(\mathrm{Id}+A_I^\mathsf T A_I)^{-1}a_i^\mathsf T\ge\delta|I|.
```

The expected size is at least $`N/5-o(n)`$, a contradiction. Keeping heavy values fixed in this last comparison could lose precisely the variance from the large columns.

## Stress tests and limitations

* For a fixed graph bound the rate need not be uniform across changing pair tables. For $`p_\rho(x,y)=(1+\rho xy)/4`$ the uniform component has affinity $`[(\sqrt{1+\rho}+\sqrt{1-\rho})/2]^n`$, tending to one for $`\rho=1/n`$. At the boundary one can instead give $`(+,+)`$ probability $`1-3/n^2`$ and every other cell $`1/n^2`$. The point-mass component then has affinity tending to one. Both are positive nonproduct tables for all sufficiently large $n$.
* [Python](i20-check-graph.py) uses incidence graphs of projective planes on 14 through 614 vertices. Distinct vertices on the same side share exactly one neighbor. With equal entries on all four cross couplings, square magnitude $u$, one side's row Gram matrix is $`2u(q\mathrm{Id}+\mathbf1\mathbf1^\mathsf T)`$ tensored with the two-by-two all-ones matrix, where $q$ is the plane order. The script checks the exact leverage formula and all 1,964 tested subset sizes and scales after retaining one sign on a subset of that side, including squared magnitudes $`2^{\pm160}`$ and a rational bracket at the scaling threshold.
* A star, a square and a square with one diagonal and a pendant edge test both graph bounds one and two. Across 45 tests using square-root pair weights with diagonal $a$ and off-diagonal $c$, the squared affinity is at most $`((a+c)^2/(2(a^2+c^2)))^k`$ for an independent set of size $k$. This finite check follows by freezing the exterior and taking the largest singular value per independent pair. Integer sums cover nearly equal and highly unequal weights and fields with large exponents. It checks the metric and conditioning. The uniform asymptotic argument above handles graphs with small independent sets.
* The parent's sparse examples also pass. In an independent-edge graph at probability $`n^{-4/5}`$, expected triangles and four-cycles together are $`O(n^{4/5})`$. For $`\lceil n^{9/10}\rceil`$ vertices the log subset count is $`o(n)`$ while requiring no edges costs order $n$ in negative log probability. With positive probability no such independent set exists and at most $`n^{9/10}`$ short cycles need breaking. Deleting one edge per surviving short cycle raises independence by at most one per deletion. This gives sublinear independence and the exponential obstruction together. Bounded clique size alone does not imply bounded common neighborhoods.

[Lean](i20-check-graph.lean) checks the row cap, lattice separation and dual certificate arithmetic using `propext`, `Classical.choice` and `Quot.sound`. The author's 40 scaling trials, 320 score comparisons, hub control and Lean inequalities replayed. Coupling, strip, spectral and asymptotic arguments are handwritten. No claim for growing common-neighbor bounds or priority.

```sh
python3.13 -B metrics/information-dec20/i20-check-graph.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-graph.lean)
```
