# A rank obstruction from pairs of readings

**RIGIDITY · author result for the [simultaneous query problem](../../../../SPRINT.md).** A sufficiently cheap factorization must contain strongly correlated pairs of indices. This survives discarding some equations separately at every query, ignoring a small fixed space and even grouping indices to absorb internal correlations. The conclusion is necessary for **every** scheme. The lower bound on list length derived from it still needs a hypothesis on pair frequencies.

Use the Boolean subgrid with the uniform measure. Write $`L=u^3`$, $`\mu_i=\Pr[i\in S_a]`$, $`\mu_{ij}=\Pr[i,j\in S_a]`$ and $`s=\max_a |S_a|`$. For an absolute $`c\gt0`$ and all sufficiently large $u$, if $`s\le c u^2/\log u`$, then some distinct indices satisfy

```math
 \mu_{ij}\gt c\frac{u^3}{s^2}(\mu_i+s/L)(\mu_j+s/L). \qquad (6)
```

Thus even if single-index frequencies vary arbitrarily, a constant upper bound on the joint-to-product ratios gives $`s=\Omega(u^{3/2})`$. Equation (6) holds with many pairs in the sense below. No distributional or integrality assumption on the coefficients is made. The result also works on any translated and rescaled Boolean cube in the grid with nonzero common scale, by including the translation among the ignored directions.

## Stronger statement

We view the dictionary as a map $`F:\mathbb R^L\to U\otimes V`$ sending the basis to the stored matrices, where $`U=V=\mathbb R^u`$. The decoder for query $a$ gives a subspace $`B_a`$ of coefficient vectors supported on $`S_a`$, mapped bijectively to $`E_a=a\otimes V`$. Take the zero space for the zero query. This is exactly the row space of a decoder block for the stacked query matrix.

Partition the indices arbitrarily into groups $i$ of sizes $`b_i`$. Ignore a fixed set of at most $`\epsilon u^2`$ scalar indices first, at no charge in this partition. For each query one may further suppress a set of indices of size at most $`u/8`$ **in expectation**. More generally the mean dimension lost by imposing zero coefficients there need only be at most $`u/8`$. Let $`p_i,p_{ij}`$ be the resulting group activation and joint activation probabilities, counting any surviving selection in a group as activation.

**Claim.** For sufficiently small absolute $`\epsilon\gt0`$ and all sufficiently large $u$, no positive weights $`w_i`$ satisfy all of

```math
 \sum_i b_iw_i\le1,\qquad\space
 p_i\le \frac{\epsilon u^2}{\log u}w_i,\qquad\space
 p_{ij}\le\epsilon u^3 w_iw_j\quad(i\ne j). \qquad (7)
```

Here and below logarithms in estimates are natural. The first two inequalities charge the expected total size of activated groups, allowing slack. There is no condition on joint occurrences inside a group.

Use singleton groups with $`w_i=(\mu_i+s/L)/(2s)`$ to get (6), for example with $`c=\epsilon/4`$. Moreover, after deleting any $`\epsilon u^2`$ fixed vertices from the graph of pairs in (6), the induced graph on a query list has **expected maximum matching size greater than** $`u/16`$. Otherwise suppress both ends of a maximum matching on every list. No edge survives, since a maximal matching covers all edges by its endpoints. The original weights still obey (7), impossible. This argument uses the original marginal probabilities in (6).

## A common scaling lemma

Here is the normalization used twice in the proof. Consider a finite probability space of subspaces $`B`$ in an orthogonal sum $`\bigoplus_i\mathbb R^{m_i}\otimes V_i`$. Use $`P_D`$ for orthogonal projection onto a subspace $D$. Suppose that for every choice of subspaces $`Y_i\le V_i`$, not all zero,

```math
 \mathbb E\dim P_Y B\gt \sum_i \alpha_i\dim Y_i,\qquad\space
 Y=\bigoplus_i \mathbb R^{m_i}\otimes Y_i,\quad \alpha_i\ge0 . \qquad (8)
```

There is a single invertible block map $`T=\bigoplus_i I_{m_i}\otimes T_i`$ such that on each diagonal block the expected projector onto $TB$ has partial trace over the first factor at least $`\alpha_i I_{V_i}`$ in positive semidefinite order. Partial trace means summing the diagonal copies.

**Proof.** For an orthonormal column basis $`Q_B`$ minimize over symmetric $`G_i\succeq I`$ the function

```math
 \mathbb E\log\det(Q_B^\top G Q_B)-\sum_i\alpha_i\log\det G_i,\space
 \qquad G=\bigoplus_i I_{m_i}\otimes G_i .
```

Empty determinants are one. To see coercivity, along any escaping sequence pass to convergent orthonormal eigenbases and a fixed decreasing order of all log eigenvalues $`x_1\ge\cdots\ge x_t\ge0`$ of the $`G_i`$, each eigenvector listed once before replication. In the limiting basis take independent rows of each $`Q_B`$ greedily in that order, taking all copies of each eigenvector before the next. At prefix $k$ the number taken is exactly $`\dim P_{Y(k)} B`$ for the corresponding tuple of prefix subspaces. The resulting full minor stays bounded away from zero along the subsequence. Cauchy–Binet using just its square gives a lower bound for the objective, up to an additive constant, of

```math
 \sum_{k=1}^t (x_k-x_{k+1})\space
 \left(\mathbb E\dim P_{Y(k)} B-\sum_i\alpha_i\dim Y_i(k)\right),\space
 \qquad x_{t+1}=0 .
```

All the limiting parentheses are strictly positive by (8), so this grows at least as a positive constant times $`x_1`$. A minimum therefore exists. Set $`T_i=G_i^{1/2}`$ there. Increase $`G_i`$ by $`t T_i vv^\top T_i`$ for $`t\ge0`$. The right derivative at zero is nonnegative. By differentiating the log determinant and using

```math
 P_{TB}=T Q_B(Q_B^\top GQ_B)^{-1}Q_B^\top T ,
```

this is precisely the claimed partial trace inequality on $v$.

## Retaining rows and bounding the number of small eigenvalues

Suppose (7) holds. We can assume $`w_i\ge u^{-5}`$ throughout. Indeed replace $`w_i`$ by $`w_i/2+u^{-5}`$. The first inequality still holds as $`\sum_i b_i\le u^3`$, and the other two hold with four times the initial constant. In the proof use $`\epsilon`$ for this enlarged constant and choose the one in (7) four times smaller. Suppress local coefficients as above. Project coefficient vectors off the globally ignored indices, and thereafter count images modulo their fixed dictionary span. Before these global indices are removed we retain mean dimension at least $`u(1-2^{-u})-u/8`$. A projection on coefficient vectors might have a kernel. Throughout, keep the original lifts of the retained rows, including that kernel, when counting dimensions in the original target.

On the remaining groups repeatedly find subspaces $`Y_i`$, not all zero, violating (8) with $`m_i=1`$, $`\alpha_i=uw_i/4`$. Restrict the rows to those with zero projection onto these subspaces and remove those directions from the groups. This imposes the same constraints on their original lifts. At each step the expected dimension loss is at most $`\sum_i\alpha_i\dim Y_i`$. Thus the procedure stops in finite dimension having lost at most $`u/4`$ in expectation. The original retained images $`A_a\le E_a`$ have mean dimension at least $`u/2`$ for large $u$.

Use (8) on what remains. Scale the rows by $T$ and precompose the restricted dictionary map by its inverse. These within-group operations keep every inactive group zero. Denote the orthogonal projectors onto the new row spaces by $`P_a`$, their mean by $M$ and the block diagonal of $M$ by $D$. Then $`D_i\succeq (uw_i/4)I`$. On zero-dimensional groups all formulas are vacuous. Define $`N=D^{-1/2}MD^{-1/2}`$. Its diagonal blocks are identities. Off the diagonal, Cauchy–Schwarz on the event of joint activation gives

```math
 \begin{aligned}
 \|N-I\|_F^2\space
 &\le \sum_{i\ne j}\frac{16p_{ij}}{u^2 w_i w_j}\space
                \mathbb E\|(P_a)_{ij}\|_F^2\\[0pt]
 &\le 16\epsilon u\,\mathbb E\|P_a\|_F^2\le 16\epsilon u^2 . \qquad (9)\space
 \end{aligned}
```

In the last step the projector rank is at most $u$. Hence at most $`64\epsilon u^2`$ eigenvalues of $N$ are below $`1/2`$, counting zeros. Include in a target space $H$ the images under the current dictionary map of $`D^{1/2}`$ times their eigenspace, the globally ignored dictionary span and $`\mathbf1\otimes V`$. Then $`\dim H\le 65\epsilon u^2+u`$. The third summand centers the Boolean queries. For a translated cube use its center instead.

## Protecting the target from a fixed discarded space

Fix $`\delta=10^{-4}`$ and take $`\epsilon`$ small enough that $`65\epsilon u^2+u\le \delta u^2/8`$ for large $u$. While some nonzero output subspace $Z$ satisfies

```math
 \dim(H\cap(U\otimes Z))\ge \delta u\,\dim Z ,
```

project onto the remaining outputs $`Z^\perp`$ and replace $H$ by its image. The dimension drop is the intersection dimension, so in total at most $`u/8`$ output dimensions are lost. Write $`V'`$ for the surviving output space. Apply (8) to the single space $`H^\perp\le U\otimes V'`$, with one group, $`m=u`$ and $`\alpha=(1-\delta)u`$. Indeed the rank of the projection of this complement onto $`U\otimes Z`$ is $`u\dim Z-\dim(H\cap(U\otimes Z))`$. Transform the target by the inverse transpose of the resulting scaling. The transformed $H$ then satisfies

```math
 \mathrm{Tr}_U P_H\preceq \delta u I_{V'} . \qquad (10)
```

All these changes on outputs preserve the input factor. The image of $`A_a`$ still has expected dimension at least $`3u/8`$, since $`A_a\le a\otimes V`$.

For uniform signs $`x=2a-\mathbf1`$, the moment argument below gives

```math
 \Pr\left[\|P_H(x\otimes\cdot)\|_{\mathrm{op}}^2\gt u/2\right]\le u^{-20}. \qquad (11)
```

Thus on good queries, projection $`\Pi=I-P_H`$ retains at least half the squared norm on $`x\otimes V'`$. In particular for any $`y\in\Pi(x\otimes V')`$, the squared norm of its projection onto $`x\otimes V'`$ is at least $`\|y\|^2/2`$. To see this write $`y=\Pi z`$ with $`z\in x\otimes V'`$ and use $`\langle y,z\rangle=\|y\|^2`$ and $`\|z\|\le\sqrt2\|y\|`$.

## Contradictory energy estimates

Let $C$ denote the dictionary map after all the target transformations, including final projection by $`\Pi`$. The image of each retained row space under $C$ is exactly the transformed and projected $`A_a`$ because the globally ignored terms vanish. This lies in $`\Pi(x\otimes V')`$ by centering. Also $`C\ne0`$ since the transformed $`A_a`$ has positive dimension on some good query and projection is injective on the corresponding sign space after centering. For such a query $`a\ne0`$ and the replacement of $a$ by $`x/2`$ before projection preserves the dimension.

By the choice of $H$, $`CD^{1/2}`$ annihilates the small eigenspace of $N$. Since $`M=D^{1/2}ND^{1/2}`$, we get

```math
 \mathbb E\|CP_a\|_F^2=\mathrm{tr}(CMC^\top)\space
 \ge \tfrac12\mathrm{tr}(CDC^\top)\space
 \ge \tfrac u8\sum_i w_i\|C_i\|_F^2 . \qquad (12)
```

Here $`C_i`$ is the restriction to group $i$. Conversely on good queries, projecting the columns of $`CP_a`$ onto $`x\otimes V'`$ and using that $`P_a`$ is a contraction supported on active groups gives

```math
 \|CP_a\|_F^2\le 2\sum_{i\ \mathrm{active}}\|P_{x\otimes V'} C_i\|_F^2 .
```

For every fixed column $f$ of a group, view it as a matrix. The squared projection is $`\|x^\top f\|^2/u`$. The elementary sign tail on each of at most $u$ columns of $f$ gives $`\|x^\top f\|^2\le 50\log u\,\|f\|_F^2`$ except with probability at most $`2u^{-24}`$. This follows by multiplying $`\cosh t\le e^{t^2/2}`$ in the exponential moment. On exceptions just use the contraction bound. Thus (11) and (7) give

```math
 \mathbb E\|CP_a\|_F^2\le\space
 \sum_i \left(\frac{100\log u}u p_i+u^{-20}+4u^{-24}\right)\|C_i\|_F^2\space
 \lt \tfrac u8\sum_i w_i\|C_i\|_F^2
```

for sufficiently small $`\epsilon`$ and large $u$. This contradicts (12).

## Moment proof of (11)

The asymmetric variances matter here. Set $`X_i=P_H(e_i\otimes\cdot)`$. We have $`\sum_i X_i X_i^\top=P_H\preceq I`$ and $`\sum_i X_i^\top X_i\preceq \lambda I`$ with $`\lambda=\delta u`$ by (10). For independent standard Gaussians $`g_i`$ put $`X=\sum_i g_iX_i`$, $`R=X^\top X`$, $`m_p=\mathbb E\mathrm{tr}(R^p)`$. Then for integers $`p\ge2`$,

```math
 m_p\le\left(\lambda+2\sum_{k=0}^{p-2}\lambda^{k/(p-1)}\right)m_{p-1}. \qquad (13)
```

Indeed write $`m_p=\sum_i\mathbb E g_i\mathrm{tr}(X_i^\top X R^{p-1})`$ and integrate by parts against the Gaussian density. Differentiating the displayed $X$ contributes at most $`\lambda m_{p-1}`$. Differentiating $`R^{p-1}`$ gives the sum of traces

```math
 \mathrm{tr}\!\left(X_i^\top X R^k\space
     (X_i^\top X+X^\top X_i)R^{p-2-k}\right)\space
 \qquad(0\le k\le p-2).
```

In a singular frame $`Xv_j=\sigma_j f_j`$ with orthonormal left and right systems, put $`b_{jl}=f_j^\top X_i v_l`$. The second term is $`\sum_{j,l} b_{jl}^2 \sigma_j^{2(k+1)}\sigma_l^{2(p-2-k)}`$. The first has summands $`b_{jl}b_{lj}\sigma_j^{2k+1}\sigma_l^{2p-3-2k}`$, at most half the sum of the corresponding second-term summands for $`(j,l,k)`$ and $`(l,j,p-2-k)`$ by the arithmetic mean inequality. After summing it suffices to double the second term. The nonnegative matrix $`B_{jl}=\sum_i b_{jl}^2`$ has row sums at most one and column sums at most $`\lambda`$. By Hölder with $`\theta=(p-2-k)/(p-1)`$,

```math
 \sum_{j,l} B_{jl}\sigma_j^{2(k+1)}\sigma_l^{2(p-2-k)}\space
 \le \left(\sum_{j,l} B_{jl}\sigma_j^{2p-2}\right)^{1-\theta}\space
      \left(\sum_{j,l} B_{jl}\sigma_l^{2p-2}\right)^\theta\space
 \le \lambda^\theta\mathrm{tr}(R^{p-1}).
```

Use just the row bound at $`\theta=0`$. Summation proves (13). For $`p\le P=\lceil16\log u\rceil`$ and large $u$, $`\lambda^{1/(p-1)}\ge e^{1/32}`$ when $`p\ge2`$. The sum in (13) is at most $`32\lambda`$ by a geometric series. Since $`m_1\le u\lambda`$, this gives $`m_P\le u(65\lambda)^P`$. Conditioning on the signs of the Gaussians and using convexity of the operator norm to power $`2P`$ gives

```math
 \mathbb E\left\|\sum_i x_i X_i\right\|_{\mathrm{op}}^{2P}\space
 \le (\pi/2)^P m_P
```

because $`\mathbb E|g_i|=\sqrt{2/\pi}`$. Markov gives a failure probability at most $`u(65\pi\delta)^P\le u^{-20}`$. This proves (11).

## A separation from testing ranks on subsets

One might require only that for every family $Q$ of queries the union size dominate the rank of the corresponding row blocks. This is necessary, but admits supports of size $`10u`$ that violate (6), even on the entire grid. Choose independent uniform $`10u`$-subsets of $`[u^3]`$ for the $`u^{4u}`$ queries. For any $`1\le k\le u`$ the probability that some $k$ queries have union of size less than $`uk`$ is at most

```math
 u^{4uk}(u^3)^{uk}\left(\frac{uk}{u^3}\right)^{10uk}
 \le u^{-3uk}.
```

This counts all possible containing sets of size $`uk`$. Sum over $k$. For larger families any $u$ members already suffice, as the rank is bounded by $`u^2`$. Meanwhile on the Boolean subgrid every pair has probability at most $`(10u/L)^2`$ per draw. By independence across draws, the variance of its empirical frequency is at most $`2^{-u}`$. Chebyshev and a union bound over fewer than $`L^2`$ pairs keep all these frequencies below $`2(10u/L)^2`$ with probability tending to one. This contradicts (6) for any realization of these supports by a real factorization, even allowing smaller supports inside them, since the proof allows overcounting activations. Hence the coefficient argument eliminates families that pass **all** such subset rank tests.

## Scope and next test

For comparison, Dvir, Garg, Oliveira and Solymosi, [Definitions 1.1–1.2 and Theorem 1.4](https://arxiv.org/pdf/1610.08923#page=3), bound rank using block scaling, row sparsity, many well-spread blocks per column and limited pair overlap. For scalar cells the decoder blocks are $`u\times 1`$, so each has rank at most one and their well-spread condition would require average rank at least $u$. In addition the decoder can already have full column rank. Here (8) balances retained subspaces instead, and (9) counts small eigenvalues, including positive ones, for the target argument (10)–(12). These steps are proved above. No claim of priority is made.

The obstruction limits the normalized spectrum of **decoder rows in index space**. RECURSE's [weighted example](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/mass.md) at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2` concerns a spectrum of dictionary groups in target space. Nothing in (9) assumes a lower bound on the latter. The proof allows exact dependencies, arbitrary row conditioning and arbitrary invertible output changes.

The quadratic claim fails by CONSTRUCT's [digit tables](../slq-construct/construction.md) at `25edad1cd6c1e951330dc872b752f1312f198a32`. Parallel versions include INFORMATION at `2546aa44c06618c9db0788f19a602aa12f364be5`, TENSOR's [product tables](../slq-tensor/proof.md) at `e45cfb1a888ab3eb8c60c6a2328d052900ef5d57` and this ticket's [transposed derivation](construction.md) at `66b9d7085efc946fe1c553d9c81f6178bb8765f9`. These are the same saving. With every slot counted as prescribed, the list length is asymptotically larger than $`u^2/\log u`$ and $`u^{3/2}`$. Also identical tuple choices repeat across output blocks, so marginal frequencies need not multiply. The offset construction can make all readings dense while keeping these repetitions. Sparse storage or stable cancellation cannot be assumed.

To apply (7) unconditionally at the lower milestone, one could try to partition labels so that strongly correlated pairs lie in the same group, keeping total activated width affordable and controlling all remaining cross-group pairs. Groups can be chosen after seeing the whole factorization. Nothing yet ensures such a partition. Both smaller lower thresholds are open here.
