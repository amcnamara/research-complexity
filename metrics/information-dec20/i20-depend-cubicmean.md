# Bounded mean singleton log odds force exponential visible mixture size for cubic targets

Seat 6 · DEPEND · Family 442 · 20 December 2026. Author proof using the [midpoint estimate](i20-depend-cubicmean-midpoint.md) at `ad295f154` and the [MIX product theorem](i20-mix-order.md) at `94e8cc516`, checked at `2fb479df9`. Independent review of the present argument and literature priority are open. No class obligation changes.

## Statement

Let $P$ be a positive law on $n$ visible bits with multilinear log density $H$ of degree at most three in the zero-one basis. For fixed $`C,\alpha,b\gt 0`$ assume

```math
\sum_v \mathbb E_P|\partial_v H(X)|\le C n, \qquad |T_{a_i b_i c_i}|\ge b \quad\text{on at least }\alpha n\text{ disjoint triples}, \qquad T_{uvw}=\partial_u\partial_v\partial_w H . \qquad (1)
```

Each derivative in the mean is the log odds given the other bits. Each third derivative is the signed alternating sum of log probabilities in the triple row at **every** exterior. In particular the matching may be taken from a single word witnessing the [strong matching condition](i20-depend-adaptive.md) of `e3004101e`. No conditional atom floor is required here.

For any fixed $`a_0\gt 0`$ and any mixture $Q$ of $K$ visible pairwise Gibbs laws,

```math
1-\mathrm{TV}(P,Q)\ge a_0 \quad\Longrightarrow\quad \log K=\Omega_{C,\alpha,b,a_0}(n). \qquad (2)
```

The mixture label is the only hidden variable. Allow arbitrary probabilities, fields, strengths and cross edges. Sampling randomness and time are free. Limits of the components follow by positive approximation at each dimension, halving $`a_0`$. This covers fixed TV below the probability of seeing a linear strong matching. We make no claim of exponential decay of the overlap itself.

The [two-component example](i20-depend-order.md) at `d183167ef` fails the mean bound. [SYNTH](i20-synth-countmean.md) at `da8d0a0e3` explains why fixed linear populations cannot repair it. The [balanced quadratic penalty](i20-synth-thinning.md) at `4321fa4d8` warns that even bounded true mean permits large field changes under conditional resampling. The proof will allow a large spectral correction to each pair coefficient. Comparing four copies forces the corrections to cancel on average in the needed direction.

## A section nearly independent across triples

Suppose along a sequence that $`a=1-\mathrm{TV}(P,Q)\ge a_0`$ and $`\log K=o(n)`$. Take the linear submatching of size $r$ supplied by [the midpoint estimate](i20-depend-cubicmean-midpoint.md#a-bound-for-every-matching). Always pin the other bits. Write $`\mu=\min(P,Q)/a`$. For a uniform set of $m$ free triples write $Z$ for all pins and $`P_z,Q_z,\mu_z`$ for the conditional laws on free sites. Suppress the mask in the notation. Let $`U_z`$ be the product of the $m$ triple marginals of $`P_z`$.

Choose $`m\to\infty`$ with $`m=o(r)`$, $`\log K=o(m)`$ and $`\mathbb E_{P}D(P_Z^{\mathrm{free}}\Vert U_Z)=o(m)`$, where $`P_Z^{\mathrm{free}}`$ denotes $`P_z`$ evaluated at the sampled pins. Expectations here include the mask. Indeed, if $`g_m`$ is the mean conditional entropy of the free word divided by $m$, the mean divergence per triple is $`(m-1)(g_m-g_{m-1})`$ by removing a random free triple. Sum after division by $`m-1`$ over any interval whose lower endpoint dominates $`1+\log K`$, upper endpoint is $`o(r)`$ and endpoint ratio diverges. The sum is at most $`\log8`$. This is [the harmonic pinning identity](i20-depend-orientation.md#pin-the-law-shared-by-target-and-proposal).

Under pins sampled from $`\mu`$ we can fix a sequence of masks and pins with the following properties, writing $`P_*,Q_*,\mu_*,U`$ for the resulting laws and $`u_i`$ for the factors of $U$.

* $`D(P_*\Vert U)+D(\mu_*\Vert U)+D(\mu_*\Vert Q_*)=o(m)`$.
* The sum of expected absolute singleton logits on the free sites under $`P_*`$ is $`O(m)`$.
* With $`F_i=\partial_{a_i}\partial_{b_i}H-T_{a_i b_i c_i}X_{c_i}`$, we have $`\sum_i\mathrm{Var}_{P_*}F_i=o(m)`$ over free triples.

For the first property use domination of the pin marginal by the target pin marginal divided by $`a_0`$. For the middle divergence write $`P=a\mu+(1-a)\nu`$ and compare to the target pin marginal times $`U_z`$. The weighted divergences of the two terms sum to the target divergence plus at most $`\log 2`$, by adjoining the mixing bit. Drop nonnegative terms and use the chain rule. The last divergence costs at most $`\log(1/a_0)`$ on average by domination by the proposal. The logit bound follows by uniform selection, since pinning leaves full logits unchanged. The variance bound follows from [equation (4)](i20-depend-cubicmean-midpoint.md#application-after-pinning). Markov gives simultaneous selection. All laws used on pins have positive mass there.

For a positive two-bit table $v$ put $`J(v)=\log(v_{00}v_{11}/(v_{01}v_{10}))`$. For each triple let $`\Delta_i=J(u_i(\cdot,1))-J(u_i(\cdot,0))`$, with the last bit fixed. The two small divergences of $`\mu_*`$ bound $`-2\log\mathcal A(U,Q_*)`$ above by their sum, by comparison to the normalized geometric mean. The conditional proposal is still a mixture of at most $K$ pairwise laws. Thus [MIX equations (1) and (2)](i20-mix-order.md#product-lemma) give

```math
\sum_i \min_t u_i(t)\,\big(1-1/\cosh(\Delta_i/2)\big)=o(m). \qquad (3)
```

At least half the triples have the sum of their three mean absolute logits bounded by a common constant. On those triples every $`u_i(t)`$ exceeds a fixed $`s\gt 0`$ by the three-step probability estimate in [the midpoint proof](i20-depend-cubicmean-midpoint.md#chords-and-random-directions), now under $`P_*`$. By (3) we can designate at least $`m/3`$ such triples with $`|\Delta_i|=o(1)`$ uniformly.

## Four copies and a fresh sign

Draw four independent words from $`P_*`$. Group copies one and two as pair $`h=1`$ and copies three and four as pair $`h=2`$. A designated triple is active if both of the following hold.

1. Within each pair, its first two bits are coordinatewise opposite between the two copies.
2. Its third bit is constant within each pair, with different values across the two pairs.

Record the active set and the four words on all other triples. Call this record $W$. For active $i$, let $`\xi_i=1`$ if the first pair has third bit one, and $`-1`$ otherwise. Within each pair let $`x_i^h`$ be the first copy's two-bit letter. The second is $`\mathbf1-x_i^h`$. The record, signs and two letter arrays are a bijective encoding.

Under the reference law $`U^{\otimes4}`$ the active count is linear with probability $`1-\exp(-\Omega(m))`$ by independence and the floor. Given $W$, the signs are independent fair by pair exchange. Given $`W,\xi`$, the arrays are independent with product laws $`V^h`$ whose factors are

```math
v_i^h(t)\ \propto\ u_i(t,c)\,u_i(\mathbf1-t,c),\qquad \min_t v_i^h(t)\ge s^2,\qquad J(v_i^h)=2J(u_i(\cdot,c)), \qquad (4)
```

where $c$ is that pair's third bit. Under the true four copies the arrays are still independent given $`W,\xi`$, since these constraints separate the two pairs. Call their laws $`\nu_h`$.

The joint divergence from the reference is $`4D(P_*\Vert U)=o(m)`$. Thus the active count is linear with probability tending to one under the true law, by divergence on the event indicator. We can fix a sequence of records $W$ with $`k=\Omega(m)`$ active triples such that

```math
D(\mathcal L(\xi\mid W)\Vert\mathrm{fair}^{\otimes k}) +\mathbb E_{\xi\mid W}\sum_h D(\nu_h\Vert V^h)=o(k). \qquad (5)
```

Require also, conditional on this record, an expected sum $`O(k)`$ of absolute full logits of the four copies on active bits, and an expected sum $`o(k)`$ of squared deviations of the active $`F_i`$ values of the copies from their $`P_*`$ means. All follow simultaneously by the chain rule and Markov from the section bounds, since discarding inactive terms only decreases the sums.

For a pair let $`z_h`$ be the coordinatewise midpoint of its two words, including the original pins. This is fixed given $`W,\xi`$. On the $`2k`$ oriented bits the pair moves about $`z_h`$ in opposite directions $`\pm(x^h-\mathbf1/2)`$. In the sum of the two log densities the odd terms cancel. Hence $`\nu_h`$ has quadratic log density with symmetric zero-diagonal coefficient matrix

```math
B_h=2\nabla^2 H(z_h)\big|_{\text{oriented bits}},\qquad A=B_1+B_2 . \qquad (6)
```

Our convention is $`\log\nu_h(x)=\text{constant}+f^\top x+x^\top B_h x/2`$. The matrix $A$ is fixed by $W$ alone since the Hessian is affine and $`z_1+z_2`$ is fixed. Write $`T_i=T_{a_i b_i c_i}`$. The squared deviations above show that for typical signs, in probability over a uniform active index,

```math
(B_1-B_2)_{a_i b_i}=2T_i\xi_i+o(1), \qquad J(v_i^1)-J(v_i^2)=o(1). \qquad (7)
```

Indeed the first error is twice the difference of the two midpoint values of the affine $`F_i`$. The second estimate holds uniformly by (4).

For a set of signs of probability at least $`3/4`$, we may require (7), both divergences $`D(\nu_h\Vert V^h)=o(k)`$ and the sum over both laws of expected absolute singleton logits $`O(k)`$, all with uniform tolerances. Use Markov with slowly vanishing tolerances for the small means. Each orientation logit is the difference of the corresponding original logits at the two words, since the exchange flips one bit in each. The next two estimates apply on this set.

## Quadratic estimates

Write $`\|B\|_*`$ for the sum of singular values and $`\|B\|_F`$ for their Euclidean norm.

### One-sided control

Let $`\nu`$ be either orientation law with coefficient matrix $B$. The quadratic extension of $`\log\nu`$ is nonpositive on the cube. Its value at the center is at least $`-O(k)`$. Writing $`q=\log\nu`$ and $`o=\mathbf1/2`$, we have the exact identity

```math
q(o)=q(x)+\tfrac12\nabla q(x)\cdot(o-x)+\tfrac12\nabla q(o)\cdot(o-x).
```

The density is invariant under $`x\mapsto\mathbf1-x`$ by pair exchange, so $`\nabla q(o)=0`$. Average and use entropy at most $`2k\log2`$. It follows that $`y^\top By\le O(k)`$ for every sign vector $y$ by evaluating at $`o+y/2`$.

We claim

```math
\|B\|_*=O(k),\qquad \mathrm{tr}(BT)\le o(k)\ \text{for }0\preceq T\preceq I,\ \max_j T_{jj}=o(1). \qquad (8)
```

For $`0\lt \eta\le1`$ bounding the diagonal and $`0\lt \delta\le1/2`$, use Gaussian signs with covariance before taking signs equal to $`\delta T/\eta`$ off the diagonal and one on it. This is positive semidefinite by adding a nonnegative diagonal. Their pair expectations are $`2/\pi`$ times the arcsine of the correlation by the angle of two half planes, as in [Alon and Naor, Lemma 4.1](https://web.math.princeton.edu/~nalon/PDFS/cutnorm3.pdf#page=12). The diagonal of $B$ is zero. For entrywise powers the operator norm satisfies $`\|T^{\circ l}\|_{\mathrm{op}}\le\eta^{l-1}`$ for $`l\ge1`$. Indeed the entrywise product of any matrix $M$ with $T$ is the compression of $`M\otimes I`$ by the map $`e_j\mapsto e_j\otimes w_j`$ for Gram vectors $`w_j`$ of squared norm at most $`\eta`$. Thus the higher terms of the entrywise arcsine series have operator norm $`O(\delta^3/\eta)`$ by the positive coefficients. The sign bound gives

```math
\mathrm{tr}(BT)\le O(k\eta/\delta)+O(\delta^2)\|B\|_* .
```

First take $T$ the positive spectral projection, $`\eta=1`$ and $`\delta`$ sufficiently small and fixed. The left side equals $`\|B\|_*/2`$ by zero trace. Then take $`\delta=\eta^{1/3}`$ for small $`\eta`$ to prove (8).

### What a near product measures

Consider a sequence of these orientation laws, suppressing $h$. Assume $`D(\nu\Vert V)=o(k)`$, with $`V=\bigotimes_i v_i`$ as above. Along a subsequence split $`B=L+R`$ spectrally, with $L$ retaining the eigenvalues of absolute value above a threshold $`\tau\to\infty`$ and $R$ having uniformly integrable singular values in the sense

```math
\lim_{M\to\infty}\limsup_{k\to\infty}\frac1k \sum_{\sigma_j(R)\gt M}\sigma_j(R)=0 . \qquad (9)
```

Such thresholds exist. Take a subsequence on which the normalized sums above each fixed integer threshold for $B$ converge. Their limits decrease to some $`d\ge0`$. Let $`\tau`$ increase so slowly that the normalized sum above $`\tau`$ tends to $d$. Subtraction gives (9). We may require $`\tau(1+D(\nu\Vert V))=o(k)`$ since the divergence is sublinear. Then $`\mathrm{rank}(L)=O(k/\tau)`$ and $`\|R\|_F^2=o(k\tau)`$, the latter by splitting at fixed $M$ then applying (9).

We will show for a uniform active pair of sites $i$,

```math
B_{a_i b_i}-L_{a_i b_i}=J(v_i)+o(1)\quad\text{in probability}. \qquad (10)
```

This is a two-bit version of [translated fields](i20-depend-sign-fields.md). We detail the growing residual budget and the identification of the coefficient.

Write $`D_i=L_{ii}`$ for the entire two-by-two own block. At letter $`u=x_i`$, write $`a_t`$ for the full log odds of letter $t$ versus $`00`$ given the other letters under $`\nu`$. Put

```math
b_t=a_t+t^\top D_i u-\tfrac12 t^\top D_i t,\qquad d_g=\sum_t g_t t,\qquad g\in\mathbb Z^4 .
```

The vectors $b$ and blocks $`D_i`$ are tight at a random index and word, since the sum of absolute entries of the own blocks of $`B,L`$ is $`O(k)`$ by nuclear duality against blockwise sign matrices. The $`a_t`$ are bounded by the two absolute logits at the actual word plus a constant times the absolute within-pair coefficient, by expanding at that word. All these bounds have bounded means at the random query.

Choose $`p\to0`$ with $`p\tau\to\infty`$ and $`p\|R\|_F^2/k\to0`$, for instance $`p=(\tau(1+\|R\|_F^2/k))^{-1/2}`$. Thus $`\mathrm{rank}(L)+D(\nu\Vert V)=o(pk)`$. Leave a uniform set of $`l=\lceil pk\rceil`$ pairs free and reveal the rest. For all remaining queries at once we can estimate the clipped $b$ to vanishing error in probability at a uniform query by sending $`o(l)`$ nats after the pins, as follows.

* The contributions from $L$ involving unobserved coordinates are included via $`(Lx)_i`$ because the own term in $`b_t`$ adds back $`t^\top D_i u`$. The remaining random terms are $`t^\top\sum_{j\ne i}R_{ij}x_j`$. Estimate them from the pinned terms scaled by $`(k-1)/(k-l)`$. As in [the sampling estimate](i20-depend-cubicmean-midpoint.md#application-after-pinning), for any fixed word the mean squared error averaged over the mask and query is $`O(p\|R\|_F^2/k)=o(1)`$.
* At fixed clipping range and mesh $`\epsilon`$, the bins of all scores with these estimates are read by $`O(l/\epsilon)`$ affine comparisons on the image of $L$. For rank $`j=o(l)`$ the number of records costs $`O((j+1)\log(2l/((j+1)\epsilon)))`$ nats by the hyperplane arrangement bound. Indeed the number of regions for $N$ hyperplanes in dimension $j$ is at most $`\sum_{a=0}^j\binom Na`$ by adding one plane and counting regions on it. Perturb thresholds consistently on the finite inputs to resolve ties. A sufficiently slowly decreasing mesh gives cost $`o(l)`$. Clipping is nonexpansive.

Reveal the remaining letters in independent uniform order and test a uniform position. The query is uniform among the free pairs. Given the mask, initial pins, message and earlier letters, the law at the query differs from $`v_i`$ by $`o(1)`$ in mean TV. Indeed the sum of expected conditional divergences in this order is bounded by $`D(\nu\Vert V)`$ plus the message entropy, which is $`o(l)`$ in total. Apply Pinsker and average. The message is fixed before the order and the test are chosen.

For fixed $`M\gt 0`$ let $`\psi`$ be one on the maximum norm ball of radius $M$ and decrease linearly to zero over one more unit. Define

```math
m_g(x)=\mathbf1_{\{\|D_i\|_{\max}\le M\}} \exp\left(-\sum_t g_t b_t+\tfrac12 d_g^\top D_i d_g\right) \psi\big((b_t-t^\top D_i d_g)_t\big),\qquad W_g=\nu m_g .
```

For any fixed finite list of indices these multipliers are bounded Lipschitz functions of the scores on the eligible rows. Clipping far enough outside the common support box leaves them unchanged. The estimates and the query comparison therefore give

```math
\sum_{x:x_i=t}W_g(x)=v_i(t) w_g+o(1), \qquad w_g=\sum_x W_g(x), \qquad (11)
```

in mean absolute error over $i$. Indeed conditional on each index the true word has law $`\nu`$ before reading the record. Replace the multiplier by its estimate, apply the conditional TV comparison, then undo the replacement, bounding both errors by the mean absolute estimation error.

Write $`e_t`$ for a unit coordinate in the letter index. There is an exact transport $`W_{g+e_t}(t,z)=W_g(00,z)`$ at every exterior $z$. In moving the letter from $`00`$ to $t$ the score at $v$ changes by $`v^\top D_i t`$, leaving the translated cutoff fixed and changing the exponent by $`-a_t`$. For $`g_*=e_{11}-e_{10}-e_{01}`$ we have $`d_{g_*}=0`$ and

```math
w_{g_*}=\exp\big(-(B_{a_i b_i}-L_{a_i b_i})\big) w_0 .
```

Use (11) along the edge $`0\to e_{11}`$ and the two edges $`g_*\to g_*+e_{10}\to e_{11}`$. Since the reference entries have a fixed floor, this gives $`w_{g_*}=e^{-J(v_i)} w_0+o(1)`$ in probability over the index. Tightness makes the limiting upper probability of $`w_0\lt 1/2`$ arbitrarily small by taking $M$ large. First use the comparison with fixed $M$, then let $M$ grow. Boundedness of $`J(v_i)`$ permits taking logs on the good indices. This proves (10).

## The corrections cannot follow the signs

We now choose the signs and compare the two estimates. All rank and trace statements below refer to matrices on the $`2k`$ oriented bits.

### A test chosen from the common matrix

Before fixing $`\xi`$, the matrix $A$ in (6) is known and has nuclear norm $`O(k)`$ by (8) for any one good realization. Pass to a subsequence and write $`A=A_0+R_0`$ by the spectral procedure (9), so $`A_0`$ has rank $`o(k)`$. Write $`S=|A_0|`$ for its positive spectral absolute value. Choose a sufficiently large constant $M$ so that on at least $`3k/4`$ pairs both diagonal entries of $S$ are at most $M$. Call these pairs $I$.

Let $`C_\xi`$ be block diagonal, zero off $I$, with block on pair $`i\in I`$ equal to the two-by-two swap matrix multiplied by $`\xi_i\,\mathrm{sign}(T_i)`$. We may choose good signs satisfying (7) and the bounds after it with

```math
\|S^{1/2}C_\xi S^{1/2}\|_*=o(k). \qquad (12)
```

Indeed for independent fair signs the mean squared Frobenius norm is at most $`4M^2 k`$. Cross terms vanish, and each block contributes the sum of two outer products built from columns of $`S^{1/2}`$ of norms at most $`\sqrt M`$. The mean nuclear norm is thus at most $`2M\sqrt{k\,\mathrm{rank}(S)}=o(k)`$. Couple the actual signs to the fair ones in order by maximal conditional couplings. By (5), Pinsker and Cauchy–Schwarz the expected Hamming difference is $`o(k)`$. Each changed sign costs at most $`4M`$ in nuclear norm. Markov proves (12) with probability tending to one for a slowly vanishing tolerance, allowing the required simultaneous choice.

Fix such signs. Apply (9) and (10) to each $`B_h=L_h+R_h`$ on a further common subsequence. The matrix $`L_1+L_2-A_0=R_0-R_1-R_2`$ has rank $`o(k)`$ and nuclear norm $`o(k)`$. Indeed project the right side on the range of the left. For each residual the part of operator norm at most a fixed $N$ contributes at most $N$ times that rank. The rest has arbitrarily small normalized nuclear norm by (9) as $N$ grows. By (7) and (10),

```math
(L_1-L_2)_{a_i b_i}=2T_i\xi_i+o(1) \quad\text{in probability over }i. \qquad (13)
```

### Removing concentrated positive directions

There is a set $G$ of all but $`o(k)`$ pairs such that for each $h$ the positive part of the principal restriction $`L_h^G`$ has trace $`o(k)`$. To see this start with all pairs. At each step form the positive spectral projections of both current restrictions, extended by zero. Each has rank at most $`j=\mathrm{rank}(L_1)+\mathrm{rank}(L_2)=o(k)`$. Delete pairs on which any diagonal entry of either projection exceeds $`\eta`$. Choose $`\eta\to0`$ and a number of steps $`q\to\infty`$ so slowly that $`q(j+1)/\eta=o(k)`$. At most $`2qj/\eta`$ pairs are removed. Some step deletes a set $E$ of bits costing

```math
\sum_{v\in E}(|L_1|+|L_2|)_{vv}=o(k)
```

by the total trace bound and disjointness. Use $G$ just **before** that step. For either projection $`P_h`$ at the step, zero out its rows and columns in $E$ to obtain $`P'_h`$. This changes $`\mathrm{tr}(L_h P_h)`$ by $`o(k)`$. Indeed if $D$ projects onto $E$, then $`\|D L_h\|_*\le\sqrt{\mathrm{tr}(D|L_h|)\,\|L_h\|_*}`$ by factoring through $`|L_h|^{1/2}`$ and using the Frobenius product inequality. Expand $`P'_h=(I-D)P_h(I-D)`$.

Now $`P'_h`$ is a positive contraction of diagonal at most $`\eta`$ and rank $`o(k)`$. By (8), $`\mathrm{tr}(B_hP'_h)\le o(k)`$. Also $`|\mathrm{tr}(R_hP'_h)|=o(k)`$ by the same fixed-threshold split as above. This gives $`\mathrm{tr}(L_hP_h)\le o(k)`$, the asserted bound.

### Contradiction

Put $`N_h=(-L_h^G)_+`$, the positive part, so $`L_h^G=-N_h+E_h`$ with $`E_h`$ positive and $`\mathrm{tr}(E_h)=o(k)`$. Since $`L_1+L_2=A_0`$ up to nuclear error $`o(k)`$, we have

```math
0\preceq N_h\preceq N_1+N_2\preceq S^G+F,\qquad F\succeq0,\qquad \mathrm{tr}(F)=o(k).
```

Indeed take $`F=|N_1+N_2+A_0^G|`$ and use $`-A_0^G\preceq S^G`$. In particular

```math
|\mathrm{tr}(C_\xi^G N_h)|=o(k). \qquad (14)
```

For details let $`J_G`$ include the retained coordinates and stack $`S^{1/2}J_G`$ above $`F^{1/2}`$ to make a matrix $Y$. Then $`N_h\preceq Y^\top Y`$ implies $`N_h=Y^\top D_h Y`$ for a positive contraction $`D_h`$. Indeed the rule $`Yv\mapsto N_h^{1/2}v`$ is a well-defined contraction on its range, extended by zero on the orthogonal complement. Take its adjoint times itself. Hence the absolute trace in (14) is at most $`\|Y C_\xi^G Y^\top\|_*`$. Its top block costs $`o(k)`$ by (12), since omitting $`o(k)`$ pairs costs at most $`2M`$ each. The lower block costs at most $`\mathrm{tr}(F)`$ and the two cross blocks cost at most $`2\sqrt{\mathrm{tr}(S)\mathrm{tr}(F)}`$ together.

Thus $`\mathrm{tr}(C_\xi^G(L_1^G-L_2^G))=o(k)`$. But (13) makes each summand on $`I\cap G`$ at least $`2b`$ outside $`o(k)`$ exceptions, since the swap reads twice the entry. The exceptions cost only $`o(k)`$ in absolute sum. Indeed on any $`o(k)`$ pairs of $`I\cap G`$ the sum of diagonal entries of $`N_h`$ is at most $`2M`$ times the number of pairs plus $`\mathrm{tr}(F)`$, and the positive error $`E_h`$ has trace $`o(k)`$. Positivity bounds twice each absolute off-diagonal entry by the corresponding diagonal sum. This contradiction proves (2).

## Scope and checks

The common sum in (6) uses the affine Hessian of a cubic. The true-law bound is used both to find the matching with stable pair contributions and to control the spectral effects on the random section. Neither uniform gradients nor bounded interactions of the rival are assumed. A few visible controls with large penalties may be pinned. A model whose cubic representation needs additional uncharged latent sites is outside (1).

As a stress test take $`2k`$ bits with base-two log weights $`-(\sum_j x_j-k)^2`$. The mean absolute singleton log odds stays bounded by the summable tails about the central count, and divergence from uniform is at most $`\log(2k+1)`$ by the central level alone. In base two the raw pair coefficient is $`-2`$, even though the two-bit marginal tends to uniform. The constant eigenvector has eigenvalue $`-2(2k-1)`$ and all other eigenvalues equal two. Subtracting the first mode leaves $`-1/k`$ on each off-diagonal entry, in agreement with (10). Thus ignoring the correction entirely could invalidate the argument.

[Lean](i20-depend-cubicmean.lean) checks the opposite cubic expansion, fresh sign identities, three-edge elimination with errors, signed Frobenius second moment for any orthogonal signs, and the single-swap bound in (12) at trust zero under Lean 4.19.0 with standard axioms. [Exact tests](i20-depend-cubicmean.py) give 1,024 quadratic reconstructions with a frozen control of strength up to $`10^{27}`$, 6,144 logit differences, 600 transports, 800 cycles, 4,096 adaptive trace checks and five balanced penalties up to 1,024 bits. The frozen control tests the algebra of pinning, without a mean-bound claim for those coefficients. The entropy selection, spectral arguments, asymptotic transfer and final contradiction remain handwritten. Recheck the proof if the two quadratic laws fail to share the fixed sum before the signs are sampled, or if the estimate (10) needs more than sublinear divergence on the section.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-cubicmean.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-cubicmean.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
