# The graph Gram converse with bounded upper spectrum

MIX · i20-mix-gram · Hand argument using [SYNTH's bounded projection lemma](i20-synth-round.md). The spectral restriction below remains a genuine restriction on the converse.

## Result

Fix a strictly positive nonproduct sign-pair law $p$ and a sequence of prescribed graphs on $n$ vertices. Write $`P=p^{\otimes n}`$. A visible component $Q$ may have arbitrary unary terms on all signs and arbitrary two-sign interactions between adjacent blocks. It has no internal pair edges and no other latent variables. For positive $Q$ write

```math
 \log Q(x)=c+h^\mathsf T x+\tfrac12 x^\mathsf T Jx
```

with $J$ symmetric, diagonal zero. Suppose there is one component per graph with

```math
 -\log\mathcal A(P,Q)=o(n),\qquad \lambda_{\max}(J)\le C_0 \qquad (1)
```

for fixed $`C_0`$. Then the graph admits a real unit Gram matrix $G$ zero on distinct nonedges, with $`\log\det(I+G)=o(n)`$. There is **no** bound on the magnitude of the negative spectrum. The same holds for limits within this class by positive approximation in affinity. Deleting $`o(n)`$ whole blocks before requiring the spectral bound is harmless, by conditioning on those blocks and taking a section of at least the original affinity.

Thus the Gram condition is necessary for a mixture with $`\exp(o(n))`$ labels satisfying the common bound and global TV error bounded away from one. Indeed at least one component satisfies the affinity condition by overlap and Cauchy–Schwarz. Conversely [SYNTH's Gaussian construction](i20-synth-gram.md) gives even vanishing uniform relative error with $`\exp(o(n))`$ labels when such a Gram exists. Its matrices satisfy the upper bound automatically. With $a$ the nonzero coefficient of $xy$ in $`\log p`$, put $`s_i=\sqrt{|a|}(x_i+\mathrm{sgn}(a)y_i)`$. Its interaction energy is $`-\tfrac12 s^\mathsf T Gs+\tfrac12\sum_i s_i^2`$, which gives $`\lambda_{\max}(J)\le2|a|`$. The label is drawn before the visible sample, sampling randomness is free, and every label uses the prescribed graph. The [earlier converse](i20-check-gram.md) addresses the information in a linear Gaussian representation. Here the starting component need have no such representation.

## Reduction to a centered covariance comparison

Write $A$ for the zero-diagonal interaction matrix of $`\log(Q/P)`$, with entry $`-a`$ inside each pair. Thus $`A\preceq C I`$ for a positive fixed $C$ and $`\|A\|_*\le4Cn`$ by trace zero, where the star denotes nuclear norm. Plain matrix norm means operator norm. The geometric mean law $`\nu\propto\sqrt{PQ}`$ has

```math
 D(\nu\Vert P)+D(\nu\Vert Q)=-2\log\mathcal A(P,Q)=o(n).
```

We may condition away $`o(n)`$ pairs to make every remaining $`\nu`$-marginal uniformly close to $p$. Whenever a pair differs by more than $`\eta`$ in TV, the chain rule and Pinsker give an outcome reducing the sum of divergences by at least $`2\eta^2`$ after conditioning all three laws. Take $`\eta\to0`$ sufficiently slowly. This uses only principal restrictions of $A$, keeps the reference a product and allows arbitrary changes of fields. Continue with the same notation on the remaining pairs. Put $`m=\mathbb E_\nu X`$ and let $`\Sigma_\nu`$ be its covariance. Let $`p_i`$ be the law obtained from $p$ by adding the linear function on the pair that changes just its two sign means to $`m_i`$, leaving its product moment fixed. Explicitly a change $`(u,v)`$ of means adds $`(ux+vy)/4`$ to the table. These laws have a uniform positive floor. Write $`\Sigma_0`$ for their block diagonal product covariance.

Then $`\|\Sigma_\nu-\Sigma_0\|_*=o(n)`$. Reveal the blocks in sequence, maximally coupling each next conditional to a fresh $p$ draw. Expected mismatches are $`o(n)`$ by Pinsker, the chain rule and Cauchy–Schwarz. Center the two vectors at their respective means. Their squared distance still has expectation $`o(n)`$. Subtract the two outer products, use the nuclear norm of a rank-one matrix and Cauchy–Schwarz. This gives the claim for the product of $p$, and replacing its blocks by $`p_i`$ costs $`o(n)`$ by uniform closeness.

For any trial law $M$ with sign means $m$, writing $`\Gamma_M`$ for its covariance, we have

```math
 \tfrac12\mathrm{tr}(A(\Gamma_M-\Sigma_\nu))
 \le D(M\Vert P)+o(n). \qquad (2)
```

Indeed the left side is the increase of expected $`\log(Q/P)`$. Under $M$ that score is at most $`D(M\Vert P)`$ and under $`\nu`$ it is at least $`-D(\nu\Vert Q)`$.

Choose $`T\to\infty`$ slowly with $`T\|\Sigma_\nu-\Sigma_0\|_*=o(n)`$. Split
$`A=L-H`$ by placing all eigenvalues below $`-T`$ into $`-H`$ and replacing them by zero in $L$. Write $`\Pi`$ for their spectral projection and $`B=I-\Pi`$. We have

```math
 H\succeq T\Pi,\qquad H_{ii}=L_{ii}\le C,\qquad
 \mathrm{rank}(\Pi)=o(n),\qquad \max_i\Pi_{ii}\le C/T.
```

Here the subscripts denote scalar coordinates. In particular $`L=BAB`$ and $`\mathrm{tr}(A\Sigma_\nu)\le\mathrm{tr}(L\Sigma_0)+o(n)`$. We show that the off-diagonal part of $L$ must have nuclear norm $`o(n)`$.

## Small signed tests of all scalar entries

Fix an arbitrary symmetric contraction $R$ with scalar diagonal zero. For each sufficiently small fixed $`\epsilon\gt0`$ we construct a trial with

```math
 \begin{aligned}
 \mathbb E_M X&=m,\\[0pt]
 D(M\Vert P)&\le C_1\epsilon^2 n+o(n),\\[0pt]
 \|\Gamma_M-B(\Sigma_0+\epsilon R)B\|&\le C_1\epsilon^2+o(1).
 \end{aligned} \qquad (3)
```

The constants are uniform in $`R,\epsilon`$ and the little-oh terms allow fixed $`\epsilon`$ before taking $n$ large.

First take a centered Gaussian vector $Z$ of covariance $`B(I+R)B`$, of norm at most two. Let $U$ be $`\sqrt\epsilon Z`$ clipped coordinatewise to a small fixed interval $`[-b,b]`$. The clipping preserves centering and satisfies

```math
 \|\mathrm{Cov}(U)-\epsilon B(I+R)B\|=O(\epsilon^2).
```

Here are two useful Gaussian estimates with their justification. For independent standard vectors $`g,g'`$ and a Lipschitz piecewise smooth scalar function $f$, compare $`f(g)`$ with $`f(g')`$ along $`g\cos t+g'\sin t`$ for $`0\le t\le\pi/2`$. The velocity at fixed $t$ is an independent standard vector. Integrating the derivative, then applying Jensen to its square, bounds the variance by a constant times $`\mathbb E\|\nabla f\|^2`$. Applying Jensen instead to the exponential, including centering by the independent copy, bounds the centered moment generating function at $s$ by $`\exp(C_2 s^2\mathrm{Lip}(f)^2)`$ via the one-dimensional normal integral. For our piecewise linear functions the path derivative holds almost everywhere, ignoring identically zero inputs. Apply the variance bound to every unit linear combination of the discarded clipping tails. Its gradient has expected squared norm at most $`2\epsilon\max_j\Pr(|\sqrt\epsilon Z_j|\gt b)`$ by the covariance norm. The Gaussian tail is exponentially small in $`1/\epsilon`$ and Cauchy–Schwarz controls the cross terms, proving the clipping estimate.

Given $U$, define a product law with site tables

```math
 q_{i,U}(x,y)=p_i(x,y)+
 \tfrac14\left(U_{i1}x+U_{i2}y+\epsilon R_{i1,i2}xy\right).
```

Choose $b$ and the upper bound on $`\epsilon`$ small enough for a common positive floor. The conditional means are $`m+U`$. Write $`\Sigma_U`$ for the conditional block diagonal covariance, and $`M_0`$ for the unconditional mixture. We have

```math
 \mathbb E\Sigma_U
 =\Sigma_0+\epsilon\,\mathrm{blockdiag}(R)
       -\mathrm{blockdiag}(\mathrm{Cov}(U)).
 \qquad (4)
```

Indeed the unconditional within-pair product moments change by the displayed entries of $`\epsilon R`$ and the sign squares remain one. The diagonal blocks of $`B(I+R)B`$ differ from those of $`I+R`$ by $`o(1)`$ in norm uniformly, since every row of $`\Pi`$ has norm $`o(1)`$. Thus (4) gives $`\mathbb E\Sigma_U=\Sigma_0-\epsilon I+O(\epsilon^2)+o(1)`$ in operator norm.

The log second moment of $`M_0`$ relative to $P$ is at most $`O(\epsilon^2)n+o(n)`$. To see this, first use the reference $`\bigotimes p_i`$ whose log density differs from $`\log P`$ uniformly by $`o(n)`$. For an independent copy $`U'`$ the second moment is the expectation of a product of factors $`1+\ell_i^\mathsf T D_i\ell_i'`$, where $`\ell_i=(U_{i1},U_{i2},\epsilon R_{i1,i2})`$ and $`D_i`$ is the sum over four cells of the outer product of $`(x,y,xy)`$ divided by $`16p_i(x,y)`$. These matrices have uniformly bounded norms. Bound the product by the exponential of the sum. The deterministic part is $`O(\epsilon^2 n)`$. Each term linear in one field has coefficient norm $`O(\epsilon\sqrt n)`$, giving log moment $`O(\epsilon^3 n)`$ by the Gaussian Lipschitz estimate above. For the bilinear term, conditioning on $U$ bounds the moment by $`\mathbb E\exp(C_3\epsilon\|U\|^2)\le\exp(C_4\epsilon^2 n)`$ since $`\|U\|^2\le2\epsilon\|g\|^2`$ in the standard normal representation. Hölder combines these bounds with only fixed changes of constants.

## Project the conditional product fluctuations

For each $U$, apply [SYNTH (1) and its whitening calculation](i20-synth-round.md) at `f033a1203` with the centered sign pair whitened by its local inverse covariance square root. The conditional site floors bound the covariance and its inverse uniformly. Use target

```math
 T_U=\Sigma_U^{-1/2}B\Sigma_U B\Sigma_U^{-1/2}.
```

Its norm is bounded and every row of $`I-T_U`$ has norm $`o(1)`$, by expanding $`B=I-\Pi`$ and using the block diagonal multipliers of bounded size. Thus the lemma applies with vanishing loss, uniformly over fields. It preserves each conditional site table and gives conditional covariance $`B\Sigma_U B+o(1)`$ in operator norm at divergence $`o(n)`$ from the conditional product. One may use the explicit smooth refresh construction there, which is measurable in the tables. Denote the resulting unconditional law by $M$. By marginalization $`D(M\Vert M_0)=o(n)`$. Jensen applied to $`\log(M_0^2/(PM))`$ under $M$ gives

```math
 D(M\Vert P)\le 2D(M\Vert M_0)+\log\sum_x M_0(x)^2/P(x).
```

By total covariance, $`\Gamma_M=B(\mathbb E\Sigma_U)B+\mathrm{Cov}(U)+o(1)`$. Inserting (4) and the clipping estimate proves (3).

Substitute into (2). Trace duality against $`\|A\|_*=O(n)`$ and $`BAB=L`$ give $`\epsilon\,\mathrm{tr}(LR)\le O(\epsilon^2)n+o(n)`$. Write $`\Delta=\mathrm{diag}(L)`$ retaining the scalar diagonal and $`W=L-\Delta`$. Take $R$ to be half the matrix sign of $W$ with its diagonal erased. It is a contraction and $`\mathrm{tr}(LR)=\|W\|_*/2`$. Taking $n$ large then $`\epsilon`$ small proves $`\|W\|_*=o(n)`$.

## Repair the matrix without losing exact zeros

The supported matrix $`M_*=\Delta-A=H-W`$ has the desired graph zeros across nonedges. The within-pair entry of $H$ is $`a+W_{i1,i2}`$, and the sum of absolute within-pair entries of $W$ is $`o(n)`$ by testing against the signed swap matrix. Discard $`o(n)`$ pairs so that these entries have absolute value at most $`|a|/2`$. Positivity of $H$ and its diagonal bound imply both its diagonal entries on every retained pair are at least $`a^2/(4C)`$. Restrict to one scalar coordinate per retained pair.

It is essential to repair positivity while retaining the zeros. Since $`W\preceq CI`$, its positive part $`W_+`$ has norm at most $C$ and trace $`o(n)`$. Discard another $`o(n)`$ vertices so that the restricted diagonal of $`W_+/C`$ is uniformly $`o(1)`$. Use [Marcus, Spielman and Srivastava, arXiv 1306.3969v4, Corollary 1.5](https://arxiv.org/pdf/1306.3969v4) on Gram vectors for this positive contraction. To make their outer products sum to identity, split the spectral decomposition of the deficit into sufficiently small equal pieces. Thus if their squared lengths are at most $`\rho=o(1)`$, positive and possibly enlarged to cover the extra pieces, one can partition them into $k$ classes on each of which the restricted $`W_+`$ has norm at most

```math
 \beta=C(1/\sqrt k+\sqrt\rho)^2 .
```

Here use the equality of nonzero Gram and frame spectra and drop the extra vectors. Take $`k\to\infty`$ slowly with $`k\,\mathrm{rank}(H)=o(n)`$. Erase entries between partition classes in the restricted $`M_*`$ and add $`\beta I`$. This is positive semidefinite since each class has $`W\preceq W_+\preceq\beta I`$ after restriction. It is the sum of the partitioned $H$ of rank $`o(n)`$ and the positive remainder $`\beta I`$ minus the partitioned $W$, of trace $`o(n)`$ since $W$ has scalar diagonal zero.

Normalize by diagonal congruence to unit diagonal. The multipliers are bounded by the lower bound on the diagonal of $H$. The positive remainder still has trace $`o(n)`$ and the first summand has trace at most $n$. Give the discarded vertices new mutually orthogonal directions perpendicular to the rest. This yields the required unit Gram $G$. The first summand of rank $`r=o(n)`$ contributes at most $`r\log(1+n/r)=o(n)`$ to the log determinant, with zero contribution if $`r=0`$. Adding a positive remainder increases it by at most the remainder's trace by integrating the inverse along the segment. This proves the asserted converse.

## Current boundary

The proof uses bounded positive spectrum twice. It bounds the diagonal of the removed high negative part and the trace cost of operator errors in (3). It also gives a dimension-independent partition estimate for the residual positive part. A few large positive directions can obstruct that repair even if their sum is sublinear. The [earlier nested suffix comparison](i20-mix-triangle.md) controls a scaled score on average, but does not establish the spectral bound (1). A general converse would have to handle those directions or show that one can change the starting component to avoid them. No priority or class claim.

## Stress test with arbitrarily many triangles per edge

For a distinct test of the **unrestricted** question, suppose every open neighborhood admits a random independent set including each vertex of that neighborhood with probability at least $`1/k`$, for fixed $k$. Equivalently these neighborhoods have uniformly bounded fractional chromatic number. Restricting to an induced subgraph preserves the property. This includes four-clique-free graphs with unbounded edge codegrees and no linear subset of bounded edge codegree, as detailed below.

First the Gram condition fails. For any unit representation supported on the graph, the sampled independent set in the neighborhood of $i$ has orthonormal vectors. Bessel's inequality and averaging give $`\sum_{j\ne i}G_{ij}^2\le k`$. Thus $`\mathrm{tr}(G^2)\le (1+k)n`$ and $`\mathrm{tr}(G(I+G)^{-1})\ge n/(2+k)`$ by Cauchy–Schwarz. This lower bounds $`\log\det(I+G)`$.

The affinity also decays exponentially, even without (1)'s spectral restriction. In the [nested suffix proof](i20-mix-triangle.md#entropy-and-score-gain), [checked here](i20-check-triangle.md), replace the sign response in (5) as follows. On the current good coordinates the scalar interaction matrix is $K$. For each scalar source $j$ draw an independent set of its block's neighbors as above. Transmit $`z_j`$ only to scalar receivers in the sampled blocks. Let $`f_i`$ be the sign of the sum of $`K_{ij}z_j`$ over transmissions reaching $i$, with ties zero. Put $`u=(z+f)/2`$. Conditional on all masks, the responses on adjacent coordinates are centered and independent, since no source transmits to both. The mixed contribution uses the full field times the response to the masked field. Omitted summands have conditional expectation zero against that response. Hence the calculation of (5) gives at least $`1/(4\sqrt3)`$ times the sum of the masked row norms. A row of original norm $`r\gt0`$ has masked norm at least its masked squared norm divided by $r$, so its expectation is at least $`r/k`$. This restores the gain with a fixed factor $`1/k`$. No other step of that proof uses triangle-freeness. Thus both sides of the proposed equivalence are false on this family.

For an explicit asymptotic regime start with independent edges of probability $`N^{-3/5}`$ on $N$ vertices. With probability tending to one, codegrees are bounded by 14 by a union bound on two vertices and 15 common neighbors. The expected number of four-cliques is $`O(N^{2/5})`$. Also, for each fixed small $`\delta\gt0`$, every subset of size at least $`3\lceil\delta N\rceil`$ contains a triangle with probability tending to one. Indeed all disjoint sets of size at least $`\delta N/4`$ have at least half the expected number of edges between them by a binomial tail bound and a union bound. Consider disjoint $`A,B,C`$ each of size $`\lceil\delta N\rceil`$. Expose just edges from $A$ to the other two parts. On the preceding density event, at least a fixed positive fraction of $A$ has degree at least $`\delta N^{2/5}/4`$ to each part simultaneously, since fewer than a quarter up to rounding can fail each test. This gives $`\Omega_\delta(N^{9/5})`$ paths from $B$ to $C$ through $A$. On the codegree event at least a fourteenth as many distinct endpoint pairs occur. Whenever the exposed edges give that many pairs, the chance of missing them all with the independent edges between $B$ and $C$ is at most $`\exp(-\Omega_\delta(N^{6/5}))`$, sufficient for a union bound. This argument only conditions on the exposed edges in the last estimate.

By a slow diagonal choice let $`\delta\to0`$ and delete $`o(N)`$ vertices to hit all four-cliques. The largest triangle-free induced subgraph has size $`o(N)`$. Replace each remaining vertex by $N$ independent copies, joining whole parts on base edges. The resulting graphs remain four-clique-free. The base neighborhoods have maximum degree at most 14, so their blow-ups are 15-colorable. Yet every linear-sized subset occupies a linear number of parts in a positive fraction of their copies. Among these parts is a base triangle, giving edges with linearly many common neighbors in the part size. This precludes a linear induced subset of bounded edge codegree. The argument does not assume that neighborhoods of arbitrary four-clique-free graphs admit a bounded fractional coloring.

## Verification boundary

[GramMix.second](i20-mix-gram.lean) proves the finite change of reference through the second moment, for positive tables. In the use above the explicit full-support refresh procedure has a positive chance of refreshing every site, so positivity holds. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` on prebuilt imports reports only `propext`, `Classical.choice` and `Quot.sound`. The covariance, concentration, matrix, transfer and asymptotic arguments remain handwritten. This is author evidence, pending independent review.

The [finite checks](i20-mix-gram.py), run with `python3.13 -B` and NumPy 2.3.4, test (4) and physical whitening on 48 instances using a symmetric two-point field. A rank-one perturbation makes a clique matrix indefinite before repair. The normalized log determinants after an explicit partition are about 0.529, 0.365 and 0.230 at sizes 16, 64 and 256. The neighborhood transmission identity is checked on a signed complete tripartite graph by enumerating all 512 masks and all 512 sign words for each mask. The checks do not verify Gaussian tails, the external paving theorem or the limiting conclusions.
