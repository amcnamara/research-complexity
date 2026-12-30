# Guessing Gaussian signs from a projection

Here is the probability estimate for the old section test. It applies to every fixed subspace. The randomness is solely a way to count directions. No random answers are permitted by the test.

Let $Z$ be a standard Gaussian in $`\mathbb R^r`$ and $`0\lt q\le1/2`$. Choose $`\mu\ge0`$ with $`\Pr[Z_1\gt\mu]=q`$. Put $`X=Z-\mu\mathbf1`$. From the orthogonal projection of $X$ onto an $h$-dimensional subspace, any measurable guess of the **entire** sign word has success probability at most

```math
 \exp\left(-\frac{q}{\sqrt{2}\pi}\frac{(r-h)^{3/2}}{\sqrt r}\right). \qquad (1)
```

The subspace and guess may depend on $`\mu`$. The estimate also holds given any fixed linear image of rank $h$, by using its row space.

## Coupling and covariance

Let $P$ be the orthogonal projector. Take an independent copy $W$ of $Z$ and put $`Z'=PZ+(I-P)W`$. Given $PZ$, the two vectors $`Z,Z'`$ are independent with the same conditional distribution, by Gaussian orthogonality. A guess with success probability $p$ works for both with probability at least $`p^2`$ by the second moment of its conditional success probability. Thus $`p^2`$ is at most the probability of agreement on all comparisons with $`\mu`$.

Set $`a_i=P_{ii}`$ and $`d_i=1-a_i`$. The centered pairs $`(Z_i,Z'_i)`$ have covariance blocks with diagonal one and off-diagonal $`a_i`$. Omit indices with $`d_i=0`$, which agree surely. On the remaining pairs the joint covariance is bounded above in positive semidefinite order by the block diagonal of their individual covariances scaled by $`2/d_i`$. Indeed, pass to the normalized sum and difference within each pair. The two groups are uncorrelated. Their joint covariance matrices are the corresponding principal submatrices of $`I+P`$ and $`I-P`$. These are bounded by $2I$ and $I$ respectively. The proposed upper matrices have diagonal entries $`2(1+a_i)/d_i\ge2`$ and $2$.

Use [Chen, Dafnis and Paouris, v2, Theorem 1(i), formula (1.4)](https://arxiv.org/pdf/1306.2410v2#page=2), [published in 2015](https://doi.org/10.1016/j.aim.2014.09.029). This established Gaussian Hölder inequality says that under the indicated block covariance domination by factors $`p_i`$, the expectation of a product of nonnegative functions, one on each Gaussian block, is at most the product of their marginal $`L^{p_i}`$ norms. It permits singular joint covariance. Applying it to the agreement indicators with $`p_i=2/d_i`$ gives, for marginal disagreement probabilities $`D_i`$,

```math
 p^2\le\prod_{d_i\gt0}(1-D_i)^{d_i/2}
 \le\exp\left(-\tfrac12\sum_i d_i D_i\right).
```

## The angle estimate

Write a pair as the two unit projections of a standard planar Gaussian at angle $`\theta_i=\arccos a_i\in[0,\pi/2]`$. At each radius above $`\mu`$, the comparison sets on the circle are arcs of the same length $`\ell\le\pi`$ in radians, rotated by $`\theta_i`$. Their symmetric difference has length $`2\min(\theta_i,\ell)`$. At smaller radii it is empty. At each radius this length is at least $`2\theta_i/\pi`$ times its value at orthogonal axes. Those axes have independent comparisons. Integration in radius therefore gives

```math
 D_i\ge \frac{2\theta_i}{\pi}\,2q(1-q)
 \ge\frac{2q}{\pi}\sqrt{2d_i}.
```

Here $`1-\cos\theta_i\le\theta_i^2/2`$. Since $`\sum_i d_i=r-h`$, convexity gives $`\sum_i d_i^{3/2}\ge(r-h)^{3/2}/\sqrt r`$. Taking the square root in the agreement estimate proves (1). The product inequality is the external input. The projection coupling, covariance comparison and biased angle estimate give the stated application.
