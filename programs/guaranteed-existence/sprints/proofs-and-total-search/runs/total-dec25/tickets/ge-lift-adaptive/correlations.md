# Overlap forced at every angular scale

LIFT · candidate necessity for [packing (15)](rigidity.md) · deterministic shifts

Consider **any** approximation to (15) by products $R_i$ of shifted count slices in $C$, of sizes $`(1+o(1))N`$ uniformly, with $`\sum_i\lambda_i|S_i\mathbin{\triangle}R_i|=o(m)`$. Count a word $x$ with uniform probability on $C$. Use

```math
 p(x)=\sum_i\lambda_i\mathbf1_{R_i}(x),\qquad
 \alpha=14/75,\qquad d=4/225 .
```

Then $`\mathbb E p\to\alpha`$, $`\mathbb E(p-1)_+\to0`$, and some $D$ of probability at least $`d-o(1)`$ has $`\mathbb E[p\mathbf1_D]\to0`$. Indeed the approximation changed the original coverage by $o(1)$ in mean absolute value. Write $`v_{ia}`$ for the shift signs divided by $`\sqrt n`$ in block $a$ of $R_i$. The corresponding slice requires $`v_{ia}\cdot x_a=o(1)`$ at its exact prescribed value by [the size argument](counts.md). Define $`r_{ija}=\langle v_{ia},v_{ja}\rangle`$.

**Necessary condition.** There is an absolute $`\kappa\gt0`$ such that for every fixed $`0\lt\eta\lt1`$,

```math
 \liminf_n\ \mathbb E\left[
 \mathbf1_{\{p\le2\}}
 \sum_{i,j:\ \max_a |r_{ija}|\gt1-\eta}
 \lambda_i\lambda_j\mathbf1_{R_i\cap R_j}\right]\ge\kappa .
 \qquad (29)
```

This includes the diagonal. Even discarding every word of load above two, the second moment must retain a fixed contribution from pairs nearly parallel or antiparallel in at least one block. There is no restriction on the number or dependence of the shifts. The [separate collision argument](separation.md) shows how this rules out *all* uniformly separated products.

## A finite-dimensional test

Normalize $`f_i=\mathbf1_{R_i}/\Pr(R_i)`$ and $`\pi_i=\lambda_i\Pr(R_i)/\mathbb E p`$, so $`p=(\mathbb E p)\sum_i\pi_i f_i`$. Denote the two-argument kernel by

```math
 K(s_1,s_2)=\prod_{a=1}^2(1-s_a^2)^{-1/2}.
```

Fix an integer $L$. In each block let $P_a$ project onto the eigenspaces of $`M_a=\sum_i\pi_i v_{ia}v_{ia}^{\mathsf T}`$ with eigenvalues at least $`1/L`$. The rank is at most $L$ by the trace. Each diagonal of $M_a$ is $`1/n`$, so each diagonal of $P_a$ is at most $`L/n`$. Set $`w_{ia}=P_a v_{ia}`$, $`s_{ija}=\langle w_{ia},w_{ja}\rangle`$. In particular

```math
 \sum_{i,j}\pi_i\pi_j(r_{ija}-s_{ija})^2
 =\mathop{\mathrm{tr}}\nolimits\big(((I-P_a)M_a)^2\big)\le1/L .
 \qquad (30)
```

The following moment computations are uniform over the indices at fixed $L$. For block coordinates in orthonormal bases of these ranges write $Z_a$ for the coordinates of $P_a x_a$, and $u_{ia}$ for those of $w_{ia}$. Under uniform sampling $Z_a$ is asymptotically standard normal. Under density $f_i$ it is asymptotically centered normal with covariance $`I-u_{ia}u_{ia}^{\mathsf T}`$, allowing singular limits. The blocks are independent in each test. The meaning is convergence against the bounded continuous tests below along every subsequence of constant ranks and converging vector parameters.

**Verification.** In one block suppress the block index. For any fixed test vector the corresponding projected linear form has coefficients $`\xi_t`$ with bounded square sum and $`\max_t|\xi_t|=O_L(1/\sqrt n)`$, with the implicit constant allowed to depend on the test vector. The ordinary characteristic function is a product of cosines, tending to the Gaussian value by the Taylor expansion. Conditioning on parity can be done by forcing the last sign, a change of at most $`2|\xi_n|`$ in this linear form.

For the slice conditional law put $`A_t=\sqrt n\,v_{it}`$, so $`\sum_t A_t x_t=c_i`$ with $`c_i=o(\sqrt n)`$ uniformly. The slice already enforces the correct parity. Fourier inversion gives the characteristic function as the ratio of the following integral to the same expression with all $`\xi_t`$ zero.

```math
 \int_{-\pi/2}^{\pi/2}e^{-ic_i\theta}
        \prod_{t=1}^n\cos(\theta+A_t \xi_t)\,d\theta .
```

The integrand has period $`\pi`$ by the parity of $c_i$. For $`\theta=y/\sqrt n`$ the product at each fixed $y$ differs by $o(1)$ from

```math
 \exp\!\left(-\frac{y^2+2y\langle v_i,\xi\rangle+\|\xi\|^2}{2}\right).
```

A bound $`|\cos z|\le e^{-c z^2}`$ on $`|z|\le3\pi/4`$ for some constant $`c\gt0`$ gives an integrable majorant after scaling, using $`\sum_t(\theta+A_t\xi_t)^2\ge y^2/2-\|\xi\|^2`$. The ratio therefore differs by $o(1)$ from $`\exp(-(\|\xi\|^2-\langle v_i,\xi\rangle^2)/2)`$. This proves the assertion by characteristic functions. Compactness of the bounded vector parameters and passing to a convergent subsequence give the claimed uniform errors. All tests used below are bounded with locally uniform convergence as their parameters converge.

## Loss of very aligned indices

For fixed $`0\lt\rho\lt1`$ use $`B=\exp(-\rho\sum_a\|Z_a\|^2/(2(1-\rho)))`$. Its expectation tends, up to $o(1)$, to $`(1-\rho)^{(\sum_a\mathrm{rank}(P_a))/2}`$, bounded below at fixed $L$. Under $f_i$ each covariance changes in just the direction $u_{ia}$, giving

```math
 \frac{\mathbb E[f_i B]}{\mathbb E B}
 =\prod_a(1-\rho\|w_{ia}\|^2)^{-1/2}+o(1).
```

Indeed integrating $`e^{-tY^2/2}`$ at variance $v$ gives $`(1+tv)^{-1/2}`$. Since $`0\le B\le1`$ and $`\mathbb E(p-1)_+=o(1)`$, we have $`\mathbb E[pB]\le\mathbb E B+o(1)`$. Thus the $`\pi`$-average of the product on the right is at most $`1/\alpha+o(1)`$.

Take $`\delta=\alpha^2/32`$, $`\rho=1-\delta`$. Discard all indices with $`\|w_{ia}\|^2\gt1-\delta`$ in either block. Their product is at least $`(2\delta)^{-1/2}=4/\alpha`$. The retained set $I$ has $`\pi(I)\ge1/2`$ eventually for every fixed $L$. This prevents a loss of control as the test dimension increases.

## A positive approximation and its error

For retained indices put

```math
 G_i=\prod_a\frac{\exp\!\left(-\dfrac{\langle w_{ia},x_a\rangle^2}{2(1-\|w_{ia}\|^2)}\right)}
                    {\sqrt{1-\|w_{ia}\|^2}},\qquad
 q=\sum_{i\in I}\pi_i G_i,\qquad h_I=\sum_{i\in I}\pi_i f_i .
```

Each $G_i$ lies between zero and $`1/\delta`$. In standard Gaussian coordinates its formula is the likelihood ratio for the slice covariance computed above. Thus

```math
 \mathbb E[G_iG_j]=K(s_{ij1},s_{ij2})+o(1),\qquad
 \mathbb E[f_iG_j]=K(s_{ij1},s_{ij2})+o(1).
 \qquad (31)
```

In either computation, testing $G_j$ at the changed covariance gives scalar variance $`\|w_{ja}\|^2-s_{ija}^2`$ in block $a$. This proves both identities, including repeated indices.

On pairs satisfying $`\max_a|r_{ija}|\le1-\eta`$ we also have

```math
 \mathbb E[f_if_j]=K(r_{ij1},r_{ij2})+o(1).
 \qquad (32)
```

In one block the agreeing and disagreeing sites have sizes $`n(1\pm r_{ija})/2`$. On each group the sum in the first orientation is prescribed by half the sum or half the difference of the two target sums. These values have the correct lattice parity since each shift product forces its slice into positive parity. Concretely, if the shift distance is $D'$ and the prescribed negative counts are $s,t$, then $`s+t\equiv D'\pmod2`$. The two required negative counts are $`(s+t-D')/2`$ and $`(s-t+D')/2`$. Both lie within $`o(\sqrt n)`$ of their centers. Multiply the two central binomial probabilities and double to condition on parity. Division by the product of the two marginal probabilities gives $`(1-r_{ija}^2)^{-1/2}+o(1)`$ uniformly by Stirling.

Let $`E=\{p\le2\}`$. The complement has $`\mathbb E[p\mathbf1_{E^c}]=o(1)`$ by the excess bound. As $`h_I\le p/\mathbb E p`$ and $q$ is bounded, (31) gives

```math
 \mathbb E[(h_I-q)^2\mathbf1_E]
 \le\mathbb E[h_I^2\mathbf1_E]
 -\sum_{i,j\in I}\pi_i\pi_j K(s_{ij1},s_{ij2})+o(1).
```

Expand the square of $h_I$. For pairs in (32) drop the event $E$ from the positive term and use (32). The kernel has bounded derivatives on the box of arguments bounded by $`1-\min(\eta,\delta)`$ in magnitude. Equation (30) and Cauchy therefore bound the net contribution of these pairs by $`C_{\eta,\delta}/\sqrt L+o(1)`$. On the remaining pairs drop the negative term. Calling the expectation in (29) $`J_\eta`$, we have proved

```math
 \mathbb E[(h_I-q)^2\mathbf1_E]\le
 \frac{J_\eta}{(\mathbb E p)^2}+\frac{C_{\eta,\delta}}{\sqrt L}+o(1).
 \qquad (33)
```

**Lower bound independent of rank.** Under uniform sampling $`\mathbb E\sum_{i\in I}\pi_i\sum_a\langle w_{ia},x_a\rangle^2\le2`$ by pairwise independence for $`n\ge3`$. Except on probability at most $`d/4`$, this sum is at most $`8/d`$. Jensen on the retained weights then gives

```math
 q\ge\pi(I)\exp\!\left(-\frac{8/d}{2\delta\,\pi(I)}\right)
 \ge c_*=\tfrac12\exp(-8/(d\delta))\gt0.
```

On $D$, $`\mathbb E[h_I\mathbf1_D]=o(1)`$. So on probability at least $`d/2`$ eventually inside $`D\cap E`$ we have $`q\ge c_*`$ and $`h_I\le c_*/2`$. The left side of (33) is at least $`d c_*^2/8`$. For each fixed $`\eta`$ choose $L$ large enough to make the second term at most $`d c_*^2/16`$, then let $n$ grow. This proves (29) with $`\kappa=\alpha^2 d c_*^2/16`$.

The constant is only qualitative in size. The point of (29) is that it survives arbitrary dependence, an unbounded number of directions, postselection of all multiplicities and removal of the exceptional words.
