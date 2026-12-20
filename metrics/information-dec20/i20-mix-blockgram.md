# The graph criterion at every fixed block order

MIX · i20-mix-blockgram · Hand proof extending [the unrestricted pair criterion](i20-mix-gram-full.md) and [its bounded terminal argument](i20-mix-gram.md), [independently checked for pairs](i20-check-completion.md). This extension is pending separate review.

## Claim and model

Let one visible block have alphabet $`\Omega=\prod_{j=1}^d\Omega_j`$ with fixed finite site alphabets and $`d\ge2`$. Write $`q=|\Omega|`$. Take $`P=p^{\otimes n}`$ with one fixed strictly positive table $p$. Its log has a nonzero full interaction, meaning that it is not a sum of functions of proper subsets of the sites. Equivalently at least one choice of two letters per site has nonzero alternating log contrast. Indeed differences of point masses span the zero-sum space at each site, and the products of these differences span the orthogonal complement of proper-subset functions.

On each prescribed block graph allow arbitrary factors on proper subsets within a block, and across each edge on the union of any proper subset at one end and any proper subset at the other. Many factors may be used simultaneously. No factor meets three blocks. A single hidden label selects a normalized product of such factors or a limit. The graph is prescribed across labels. No further latent variables are allowed, sampling randomness is free, and parameters may have arbitrary strengths.

The following conditions on a sequence of graphs are equivalent.

1. Global TV error bounded away from one with $`\exp(o(n))`$ labels.
2. A single component per size with affinity at least $`e^{-o(n)}`$ to $P$.
3. Real unit Gram matrices $G$ zero on distinct nonedges with $`\log\det(I+G)=o(n)`$.
4. Vanishing uniform relative error with $`\exp(o(n))`$ labels.

Thus the [bounded edge triangle obstruction](i20-mix-scopes.md) is one case of a graph criterion for all orders and all graph sequences. This includes graphs of growing clique size and the [bounded-clique construction beyond clique covers](i20-synth-gram.md). If the contrast is absent one component works on the empty graph, so this assumption matters. The theorem requires all the stated factor scopes for sufficiency. [Restricting physical directions](i20-mix-directed.md) can change the count even when all blocks are adjacent.

Overlap, Cauchy–Schwarz on weights and marginalization give 1 to 2 and 4 to 1 as for pairs. In 2 one can approximate by positive factors losing at most a factor two in affinity. For extracting a certificate we use $`e(G)=\mathrm{tr}(G(I+G)^{-1})`$. As in [the spectral test](i20-synth-gram.md#exact-limitation-of-the-gaussian-information-test), sublinear $e$ is equivalent to condition 3 for unit Gram matrices.

## Construction on every supported Gram

Take real orthonormal single-site bases for uniform measure, including the constant one, and their products. Write the full part of $`\log p`$ in that basis as $`\sum_\ell a_\ell f_\ell g_\ell`$, where $`f_\ell`$ uses the first site and $`g_\ell`$ the other sites. Use nonzero coefficients only. Define a fixed vector of dimension $h$ with entries

```math
 S_\ell(x)=\sqrt{|a_\ell|}\left(f_\ell(x)+\mathrm{sgn}(a_\ell)g_\ell(x)\right).
```

Then $`\log p-\|S\|^2/2`$ is a sum of proper-subset functions, as the two squares in each entry are proper too. If $`G=V^\mathsf T V`$, use a standard Gaussian field with mean $`(V\otimes I_h)S^{(n)}`$ given the word, concatenating the block vectors. For fixed field the conditional log law subtracts the squared norm of that mean divided by two and adds a linear form in the block vectors. The diagonal cancels the full interaction. Cross terms are supported on graph edges and split into allowed products of proper functions.

For completeness the [Gaussian envelope](i20-synth-gram.md#a-pointwise-finite-mixture) uses a centered proposal of covariance $`(I+cVV^\mathsf T)\otimes I_h`$. Completing squares gives a uniform log ratio bound

```math
 \frac h2\log\det(I+cG)+\frac{n\max_x\|S(x)\|^2}{2c}.
```

Taking $`c=\sqrt{n/\log\det(I+G)}`$ makes this $`o(n)`$ by $`\log(1+ct)\le c\log(1+t)`$ for $`c\ge1,t\ge0`$. The mean ratio for each word is one. The [checked discretization](i20-check-gram.md) applies with $`q^n`$ words. Multiplicative Chernoff and the union bound use at most an absolute constant times the ratio bound times $`n^2(n\log q+1)`$ nodes to reach relative error $`1/n`$ simultaneously before normalization. Weight the component at each node by the marginal field density divided by the proposal density and normalize. This proves 3 to 4.

## Score coordinates and the large scales

Let $`Y(x)`$ be the column of all $`m=q-1`$ nonconstant product basis functions. Its entries include the full interactions. Only for this part of the proof use the whole basis. It identifies a law $u$ on a block with its mean vector $`y(u)`$. The feasible set is a simplex. In particular,

```math
 \|y(u)-y(v)\|^2=q\|u-v\|^2,\qquad
 \mathbb E_{\mathrm{unif}}Y=0,\qquad
 \mathbb E_{\mathrm{unif}}YY^\mathsf T=I_m .
```

These follow by orthogonality of the square evaluation matrix including the constant column, after division by $`\sqrt q`$. In block coordinates the score is $`c_0+h^\mathsf T Y^{(n)}+(Y^{(n)})^\mathsf T J Y^{(n)}/2`$. Here $J$ is symmetric with zero diagonal **blocks**, supported across edges. Every full-interaction row of $J$ is zero. Taking independent local laws extends the score to the product of simplices. This extension is nonpositive since it averages log probabilities.

As in [the uniform sections argument](i20-mix-gram-full.md#uniform-sections), (2) in the list of conditions gives a set of $P$ probability $`e^{-o(n)}`$ with log score at least $`-Cn`$, taking $`C\gt\log q`$. Split $p$ as a uniform block of mass $`q\min p`$ plus the residual. Fixing inactive words leaves a constant fraction of active blocks with uniform conditional event probability $`e^{-o(n)}`$. Write $`\nu`$ for this conditioned uniform law. Its divergence from the active uniform product is $`o(n)`$.

Apply the [nested scales procedure](i20-mix-gram-full.md#nested-scales-and-the-common-budget) on those blocks with the following replacements. Start at a scale $`\tau`$ with $`J\preceq\tau I`$ on remaining blocks. Preliminary removals reveal whole blocks whenever their current marginal has TV distance more than $`\eta`$ from uniform. Take $`\eta\lt1/(2q)`$. As before their expected total count is $`o(n)`$. Put

```math
 H=(-J-K\tau I)_+,\qquad L=J+H,\qquad
 D=\mathrm{blockdiag}(H),\qquad a_i=\mathrm{tr}(D_i),\qquad
 r=\mathrm{rank}(H),\qquad \phi=\mathrm{tr}(H).
```

Each block $`D_i=H_{ii}=L_{ii}`$ is positive semidefinite and at most $`\tau I_m`$. Let $b$ be the minimum number of **blocks** whose removal gives $`J\preceq D+\delta\tau I`$ on the remaining principal restriction, keeping $D$ fixed, with $`0\lt\delta\lt1/4`$. Let $`V_0`$ be the conditional expected centered quadratic form of $J$ on the remaining features. For fixed $`A\gt0`$ and $`0\lt\zeta\lt1/q`$ we claim

```math
 V_0+2Cn\ge
 (1-C_q(\eta+\zeta+e^{-A/q}))\phi
 +\frac{\delta\tau b}{4q}
 - C_q(1+A)\tau r . \qquad (1)
```

Here $`C_q`$ can change between bounds and depends only on $q$. A comparison point in the feasible product with expectation equal to the current block means gives a lower bound on the left by its expected centered quadratic score, exactly as in the pair proof. The following martingale constructs the point.

### A walk in the product of simplices

While $`J-D`$ has an eigenvalue above $`\delta\tau`$ on the free blocks, move along the corresponding direction to the two endpoints of its chord in the product of simplices. Choose probabilities for mean displacement zero. Freeze any block reaching a face. Starting coordinates in probability space are at least $`1/(2q)`$, so each such block travels squared feature distance at least $`1/(4q)`$ from its starting point. As at least $b$ blocks freeze, the expected quadratic gain of $J$ is at least the gain of $D$ plus $`\delta\tau b/(4q)`$ by martingale orthogonality.

We must complete this walk almost to vertices while avoiding the large negative modes. For example in a binary triple the six proper characters include $`x,y,xy`$. A cube point with means $`1,1,-1`$ for these is impossible. The following update works regardless of the current skew and without ever moving to such points.

For each block with at least two cell masses $`\ge\zeta`$, take a unit feature direction corresponding to transferring mass between two such cells. In probability space that unit vector has two entries $`\pm1/\sqrt{2q}`$. The directions on different blocks are orthogonal. Let $`P_0`$ project onto their span and $`P_1`$ onto its intersection with $`\ker H`$. Then $`P_0-P_1`$ has rank at most $r$. Use a fresh uniform sign vector $z$ in feature coordinates and increment the current means by $`\sqrt u P_1z`$. Repeat for $N$ steps with $`u=A/N\le1`$, recalculating directions each time. Take $N$ large enough that $`\sqrt{umn}\le\zeta`$. This preserves every simplex. The gain beyond the $D$ quadratic form per step is at least $`-2u\tau r`$. Indeed

```math
 \mathrm{tr}((J-D)P_1)
 =\mathrm{tr}((L-D)P_0)-\mathrm{tr}((L-D)(P_0-P_1))
 \ge -2\tau r .
```

The first trace vanishes since $`P_0`$ is block diagonal. The weaker constant two suffices since $`L-D\preceq\tau I`$.

For the current block laws $`u_i`$ put $`Z=\sum_i a_i(1-\|u_i\|^2)`$. Where no direction exists, $`1-\|u_i\|^2\le2q\zeta`$ because one cell has mass $`\ge1-(q-1)\zeta`$. In probability space the expected decrease of $Z$ at a step equals

```math
 \frac u q\,\mathrm{tr}\!\left(\mathrm{diag}(a_i I_m)P_1\right)
 \ge\frac u q\left(Z-2q\zeta\phi-m\tau r\right).
```

Thus its final expectation is at most $`(e^{-A/q}+2q\zeta)\phi+m\tau r`$. To translate this to price recovery, the covariance of the features at a local law $`u_i`$ has trace $`q(1-\|u_i\|^2)`$ by the distance identity. Its trace against $`D_i`$ is at most $`qa_i(1-\|u_i\|^2)`$. The affine second moment of the local word averages back to that of the initial marginal. The latter has covariance at least $`(1-C_q\eta)I_m`$ by boundedness and TV proximity to uniform. Hence the expected increase of the $D$ quadratic form from start to finish is at least $`(1-C_q\eta)\phi-q\mathbb E Z_{\rm final}`$. Combining the two walks proves (1).

### Summing and extracting groups

After the comparison, reveal a minimizing set of $b$ blocks, then group and reveal all remaining blocks with $`\lambda_{\max}(D_i)\ge\tau/4`$. This leaves upper spectrum at most $`\tau/2`$. Continue down the same dyadic scales to a fixed bottom $B$.

Here are the changes to [the weighted potential proof](i20-mix-gram-full.md#a-weighted-spectral-potential). Use $`F_j=\mathrm{tr}((J_j)_+)`$ at successive scales $`\tau_j`$. The interlacing budget is now $`\sum_j F_j/\tau_j\le2mn`$, since each block deletion costs at most $m$ scalar deletions. Thus $`\sum_j r_j\le2mn/K`$. In the reveal process for the original words, the martingale jump of the feature means before a block's own reveal has summed squared energy $`o(n)`$ over all future-block coordinates, by the same stopped-martingale argument and Pinsker with bounded features. The next-block jump covariance differs from $`I_m`$ by $`O_q(\mathrm{TV})`$ for that next marginal, so the total expected error is $`o(n)`$. The sum of squared energies of all jumps is at most $mn$. The upper comparison (4) in the parent therefore holds with remainder $`2m\,2^{-M}n+o(n)`$ using exactly its potential. Deletion of a whole block reduces that potential by at least the trace on the deleted coordinates, by the same positive-part compression inequality.

Multiplying (1) by the parent's weights $`w_0=1/\tau_0`$, $`w_j=1/(2\tau_j)`$ for $`j\ge1`$, and using $`\sum_j w_j=1/B`$, gives

```math
 \frac\delta{8q}\mathbb E\sum_j b_j
 \le C_q n\left(\eta+\zeta+e^{-A/q}+(1+A)/K+2^{-M}+C/B\right)+o(n).
```

In each price group choose a unit eigenvector in the local block of price at least $`\tau/4`$. Compress $`D+\delta\tau I-J`$ to these orthogonal vectors, one per block. This gives a positive matrix with diagonal at least $`\tau/4`$ and zeros on nonedges. The part from $H$ has rank at most $r$, and the remainder has trace $`\delta\tau`$ times the group size and lower bound $`-\tau I`$ because $`D-L\succeq-\tau I`$. Exactly as in [the certificate extraction](i20-mix-gram-full.md#extracting-the-certificate), unit normalization gives cost $e$ at most $5r$ plus $`4\delta`$ times the group size. No simultaneous diagonalization across blocks is required.

Take $`\delta`$ small, then $`\eta,\zeta`$ small and $A$ large, then $`K,M,B`$ large. Choosing a path with total discarded count at most its expectation and assigning new orthogonal directions to discarded blocks gives arbitrarily small fixed normalized cost, plus $`o(1)`$, apart from the terminal group. It remains to settle the latter under the original product law.

## Bounded upper spectrum on a terminal group

We prove this part with the original strictly positive $p$. For this section suppose $`\lambda_{\max}(J)\le B`$ on all $n$ blocks and affinity is $`e^{-o(n)}`$. Retain only the vector $W$ of nonconstant **proper** basis functions, with dimension $l$. Deleting the zero rows and columns of full interactions does not change the score matrix on the used features. Denote it again by $J$. The score of $Q$ depends only linearly and through cross-block products on $W$. The log target also has a nonconstant contribution outside these features.

As in [the centered covariance comparison](i20-mix-gram.md#reduction-to-a-centered-covariance-comparison), take $`\nu\propto\sqrt{PQ}`$ and condition away $`o(n)`$ blocks until all marginals $`p_i`$ of $`\nu`$ are uniformly close to $p$, keeping the divergence sum $`o(n)`$. Indeed a marginal at distance above $`\eta_n`$ allows a conditioning outcome decreasing that sum by at least $`2\eta_n^2`$. Take $`\eta_n\to0`$ sufficiently slowly. Here we use the **whole** current marginals for $`p_i`$. Their $W$ covariances are uniformly positive definite by the uniform floor and independence of the basis functions modulo constants. Let $`\Sigma_0`$ be the covariance under their product. Coupling $`\nu`$ sequentially to a fresh product of $p$ as in the parent gives $`\|\Sigma_\nu-\Sigma_0\|_*=o(n)`$ for the covariance of the stacked $W$, using bounded features. The star is nuclear norm. For any trial $M$ matching the local $W$ means, with covariance $`\Gamma`$,

```math
 \tfrac12\mathrm{tr}(J(\Gamma-\Sigma_\nu))
 -\sum_i(\mathbb E_M-\mathbb E_\nu)\log p(X_i)
 \le D(M\Vert P)+o(n). \qquad (2)
```

This is the comparison of expected log likelihood ratios. The linear term from the component cancels. The displayed target term must be retained.

Choose $`T\to\infty`$ slowly with $`T\|\Sigma_\nu-\Sigma_0\|_*=o(n)`$. Split $`J=L-H`$ by placing the full eigenvalues below $`-T`$ in $`-H`$ and replacing them by zero in $L$. This differs from capping at the large scales. Then $`H\succeq0`$ has rank $`o(n)`$, $`D=\mathrm{blockdiag}(H)=\mathrm{blockdiag}(L)\preceq BI`$, and the projection $`\Pi`$ on the removed modes has maximum scalar diagonal at most $`B/T`$. Also $`\|J\|_*\le2Bln`$ by trace zero, and

```math
 \mathrm{tr}(J\Sigma_\nu)\le\mathrm{tr}(L\Sigma_0)+o(n).
```

Write $`F=I-\Pi`$.

### Off-block tests

Take a symmetric contraction $R$ with zero diagonal blocks. For fixed sufficiently small $`\epsilon\gt0`$ take the clipped Gaussian vector $U$ of [the signed tests](i20-mix-gram.md#small-signed-tests-of-all-scalar-entries) with pre-clipping covariance $`\epsilon F(I+R)F`$. Use conditional product tables

```math
 p_{i,U}(x)=p_i(x)+q^{-1} U_i^\mathsf T W(x).
```

Clip at a fixed small bound so all tables have a common positive floor. They have feature means increased by $`U_i`$, and average back to the exact $`p_i`$. The clipping bound, from the entrywise Gaussian tail and the Gaussian variance inequality in the parent, gives covariance $`\epsilon F(I+R)F+O(\epsilon^2)`$ in operator norm. The log second moment of the conditional-product mixture relative to $P$ is $`O(\epsilon^2)n+o(n)`$. In detail the local second moment factor against an independent copy $`U'`$ relative to $`p_i`$ is $`1+U_i^\mathsf T B_i U_i'`$ with

```math
 B_i=\sum_x W(x)W(x)^\mathsf T/(q^2p_i(x)).
```

These norms are bounded. Majorize the product by the exponential of the bilinear sum. Conditioning on $U$ bounds its expectation by $`\mathbb E\exp(C'\epsilon\|U\|^2)`$ by the parent's Gaussian Lipschitz estimate. The unclipped normal has squared norm at most $`2\epsilon`$ times that of its standard Gaussian input, proving the estimate. Switching back from $`\bigotimes p_i`$ to $P$ adds $`o(n)`$ to the logarithm.

Let $`\Sigma_U`$ be the conditional product covariance. Apply [SYNTH's projected rounding (1)](i20-synth-round.md) conditionally, with whitened features and target $`\Sigma_U^{-1/2}F\Sigma_U F\Sigma_U^{-1/2}`$. Both local covariance factors and their inverses are bounded, the row norms of the discrepancy from identity are uniformly $`o(1)`$ by expansion in $`\Pi`$, and the feature dimensions are fixed. As in [the conditional projection calculation](i20-mix-gram.md#project-the-conditional-product-fluctuations), the resulting trial preserves each conditional table and has covariance $`F\Sigma_U F+o(1)`$ conditionally at divergence $`o(n)`$ from that conditional product. Here and below covariance errors are in operator norm. After mixing it has the prescribed full marginals $`p_i`$ and $`D(M\Vert P)\le O(\epsilon^2)n+o(n)`$ by the same second moment inequality. Total covariance for the unrounded mixture gives

```math
 \mathbb E\Sigma_U
 =\Sigma_0-\mathrm{blockdiag}(\mathrm{Cov}(U))
 =\Sigma_0-\epsilon I+O(\epsilon^2)+o(1)
```

since the rows of $`\Pi`$ have norm $`o(1)`$ and $R$ has zero diagonal blocks. Total covariance after rounding now gives $`\Gamma=F(\Sigma_0+\epsilon R)F+O(\epsilon^2)+o(1)`$. Insert into (2), where the target term vanishes, to get $`\epsilon\,\mathrm{tr}(LR)\le O(\epsilon^2)n+o(n)`$. Taking half the matrix sign of $`L-D`$ with its diagonal blocks erased gives an admissible contraction and pairs to $`\|L-D\|_*/2`$. Taking $n$ large then $`\epsilon`$ small proves $`\|L-D\|_*=o(n)`$.

### The missing direction forces local price

Unlike the pair calculation, there need not be a specified within-block matrix entry to normalize. Choose a real vector $v$ on the cells orthogonal to constants and all entries of $W$, with

```math
 -\sum_x v(x)\log p(x)=a\gt0 .
```

For example take a signed alternating face witnessing the contrast. The covariance change per unit shift $v$ is $`Z=\sum_x v(x)W(x)W(x)^\mathsf T`$, because the proper means do not move. For any subset $S$ use the shifted marginals $`p_i+t v`$ on $S$ and the old $`p_i`$ elsewhere, for small fixed $`t\gt0`$. Their product covariance $`\Sigma_t`$ differs by $tZ$ on those blocks. The marginals are uniformly positive. Apply the same whitened rounding to this product alone, obtaining exact shifted tables, covariance $`F\Sigma_t F+o(1)`$ and divergence at most $`O(t^2)|S|+o(n)`$ from $P$. The divergence follows by the chain rule against the product of the new marginals and Taylor expansion around $p$ with its positive floor.

Equation (2) therefore implies

```math
 ta|S|+\tfrac t2\sum_{i\in S}\mathrm{tr}(D_i Z)
 \le C''t^2|S|+o(n).
```

Choose $S$ to consist of blocks with $`\mathrm{tr}(D_i)\le a/(1+\|Z\|)`$. Positivity of $`D_i`$ makes the left side at least $`ta|S|/2`$. Choosing $t$ small proves $`|S|=o(n)`$. Thus outside an exceptional set there is a scalar diagonal of $H$ in each block at least $`a/(l(1+\|Z\|))`$.

Restrict $`D-J=H-(L-D)`$ to one such coordinate per block. It has graph zeros, the indicated diagonal lower bound and $`L-D\preceq BI`$ with nuclear norm $`o(n)`$. The [positive repair](i20-mix-gram.md#repair-the-matrix-without-losing-exact-zeros) applies directly. Partition after discarding negligible vertices so the positive part of the residual has vanishing norm on each part. The number of parts can grow sufficiently slowly that its product with $`\mathrm{rank}(H)`$ is $`o(n)`$. Adding a vanishing diagonal and normalizing gives a supported Gram of cost $`o(n)`$. See also [the resolvent alternative](i20-check-completion.md). Discarded blocks cost one each.

## Finishing the transfer

On a terminal group of linear size, condition the original component on the exterior to retain at least its original affinity to the restricted target. Only lower-order linear terms change, since every frozen edge leaves a proper subset on the remaining side. The bounded upper spectrum proof just given applies. A sublinear group costs $`o(n)`$ even with an identity matrix. Thus as in [the final extraction for pairs](i20-mix-gram-full.md#extracting-the-certificate), the minimum terminal cost is $`o(n)`$ by subsequences. We have arbitrarily small fixed normalized cost on the active group plus $`o(1)`$. Repeating on remaining blocks by conditioning the original component, a fixed number of rounds covers all but any desired fixed fraction. Use orthogonal directions for that remainder. This proves condition 3 from condition 2.

The proof only concerns fixed finite alphabets and block order, with a positive table and a common prescribed graph. It gives a subexponential criterion, without an algorithm for finding the representation or a sharp rate. Different scope restrictions, zeros on the target or factors meeting three blocks would need further evidence.

## Verification boundary

[Montúfar and Rauh, arXiv 1508.03606v2, Corollary 14](https://arxiv.org/pdf/1508.03606v2) give a hidden-binary-variable approximation upper bound for binary interaction models with visible pair terms. The present question asks for a graph criterion at fixed error for a specified product law with unrestricted strengths on the stated proper scopes. The conditional Gaussian construction, projection lemma, and spectral accounting are used in the precise forms linked above. No priority or class claim.

[BlockGram.dispersion](i20-mix-blockgram.lean) verifies the finite pair-distance identity for twice the vertex covariance trace given simplex edge lengths. `recover` and `charge` check the price and signed-shift inequalities after the respective estimates. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` on prebuilt imports reports only `propext`, `Classical.choice` and `Quot.sound`. Feasibility, the random walks, the covariance transfer, spectral analysis and limits are handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-blockgram.py` with NumPy 2.3.4. The [checks](i20-mix-blockgram.py) cover 64 skew tables on binary triples, binary by ternary pairs, ternary triples and four sites of sizes $`2,2,2,3`$. They test the simplex distance and dispersion, signed face changes, full-term cancellation and projected updates in seven blocks against a non-coordinate two-dimensional subspace. These floating-point checks do not prove the limiting argument.
