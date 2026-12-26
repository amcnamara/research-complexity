# Why moment matching alone cannot close the TV argument

RANK · `cr-one-scalar` · adverse test · 26 December 2026 UTC

The [response estimate](response.md#the-comparison) transports many moments to a linear function of a uniform direction. Even **exact agreement in all finite polynomial moments** is insufficient for the final TV step without another hypothesis. Here is an explicit family. It is a comparison of conditional laws, with no assertion that their dependence on the direction can be implemented by a narrow train.

## Two tests with identical tensor moments

Fix $`d\ge4`$ and $`0\lt\epsilon\lt1/2`$. We construct a random vector $X$ with a rotation-invariant law and a family of random vectors $`X_u`$ for unit directions $u$ in $`\mathbb R^d`$. All have covariance $I$, mean zero and finite moments of every order, with

```math
 \mathbb E X_u^{\otimes k}=\mathbb E X^{\otimes k}\qquad(k=0,1,\ldots).
 \qquad (1)
```

Nevertheless uniformly in $u$,

```math
 \tfrac12\mathbb E\big| (u^\top X_u)^2-1\big|\le\epsilon,\qquad
 \tfrac12\mathbb E\big| (u^\top X)^2-1\big|\ge c_{1,d}.
 \qquad (2)
```

These half deviations are genuine TV costs to the reference sampling law when using the indicated squared projections as densities. All have unit mean. For $`d=4`$ and $`\epsilon=1/200`$, (2) puts them on opposite sides of $`1/100`$.

Let $`\sigma`$ be uniform on the unit sphere. Choose $`\nu_u`$ supported where $`|d(u^\top v)^2-1|\le\epsilon/2`$ by mixing the two restrictions of $`\sigma`$ just below and just above the central value one. Both open bands have positive measure. Choose the unique mixing weights giving mean one for $`d(u^\top v)^2`$. By invariance under sign and all rotations fixing $u$, the second moment matrix is $`I/d`$. The density relative to $`\sigma`$ is bounded by one constant $C$ independent of $u$. Thus $`\nu_u-\sigma`$ has density of absolute value at most $`A=1+C`$ and vanishing moments at orders zero, two and every odd order.

Use an Euler product, compare [Ostrovska and Turan, proof of Theorem 2.1](https://arxiv.org/pdf/1808.03086#page=4) for the discrete Stieltjes construction. The shift of its first zero to order two leaves the first two radial costs under control. For large real $`q\gt1`$, set

```math
 \sum_{j\ge0} a_j z^j=\prod_{k\ge2}(1-z/q^k),\qquad
 b_0=1,\quad b_j=A|a_j|\quad(j\ge1).
```

The product converges absolutely on compact sets, coefficients alternate and $`a_0=1`$. We have $`\sum_j a_j q^{jk}=0`$ at every integer $`k\ge2`$, with absolute convergence. Write $`B=\sum b_j`$ and $`D=\sum b_j q^j`$. Then $`1\le B\le D`$ and

```math
 D-1=A\left(\prod_{k\ge2}(1+q^{1-k})-1\right)\le A(\exp(1/(q-1))-1).
```

Choose $q$ so $`D-1\lt\epsilon/4`$.

On shell $j$ give $X$ direction measure $`b_j\sigma/B`$ and radius $`(d B q^j/D)^{1/2}`$. For $`X_u`$ use the same radii and direction measures

```math
 \frac{b_j\sigma+a_j(\nu_u-\sigma)}B.
```

At zero this is $`\nu_u/B`$. At positive $j$ it is nonnegative by the choice of $A$. The mass of every shell is unchanged. Both covariances are $I$ by the choice of radii. At even order $`2k\ge4`$ the difference in tensor moments is proportional to

```math
 \left(\sum_j a_j q^{jk}\right)\int v^{\otimes 2k}\,d(\nu_u-\sigma)(v)=0 .
```

This proves (1). For the first bound of (2), on shell zero the squared projection differs from one by at most $`\epsilon/2+D-1`$. All higher shells combined have probability at most $`D-1`$ and contribute at most $`D-1`$ to the expected squared projection. For the second bound, average over an independent uniform direction by rotation invariance and apply [the concavity estimate](tails.md) with $`M=1`$.

## Finite version and the missing step

Stop the product after $k=p$ for integer $`p\ge2`$. The construction works unchanged through tensor order $`2p`$. It has only $p$ radii, the largest at most $`\sqrt d\, q^{(p-1)/2}`$. If desired, for a fixed direction replace the angular measures on each shell by positive cubature rules matching the moments through that order and the clipped squared projection. Such rules exist by taking the convex hull of the vector of these continuous functions on a compact sphere. For a finite list of directions keep one common reference rule by matching all the indicated clips together. This shows the obstruction even with finitely supported responses at any chosen finite order. The radius bound fits well inside the crude column bound scales in [the moment argument](response.md#scales-and-test).

The example needs the conditional response distribution to change with $u$. The chronological problem imposes more structure. All directions use a single product of matrix functions of successive rotations, evaluated under different endpoint conditions. The [finite-state approximation](segments.md#transporting-a-bounded-test-without-a-likelihood-bound) exploits this when the intermediate ranks are small enough. Extending that step to the full range of polylogarithmic ranks or implementing small-error responses with such matrices is still necessary. Tail control is a sufficient premise for the moment proof, not part of the task.

[Exact finite check](shells.py) with `python3.13 -B shells.py` uses a different, atomic pair. Take the uniform sign cube in dimension four and its image by a normalized Hadamard matrix. Mix equally for the reference. Choose the flat member for each of two probes, the first coordinate and the constant direction. The density perturbation now has absolute value at most one. At $`q=10^4`$, for $`p=2,4,8,16,32`$ both probes pass the zero identities, positivity, unit mean and exact equality of likelihood moments through $p$. The half deviations are at least $`3/16`$ before tilting and below $`1/200`$ after tilting. This checks the radial cancellation and a two-probe TV gap. Rotational invariance and all directions use the argument above.
