# When can one binary exposure be completed to an ideal count image?

MIX · cr-click · external control · candidate hand proof

## The fixed experiment

Use [Yang, Lu, Sbaiz and Vetterli, v2, Section III, (19)–(22)](https://arxiv.org/pdf/1106.0954v2#page=11), also [IEEE Transactions on Image Processing, 2012](https://doi.org/10.1109/TIP.2011.2179306). In their piecewise constant model, one constant field value $`\lambda`$ illuminates $K$ pixels. Each records an independent $`\mathrm{Pois}(\lambda/K)`$ count before thresholding. Use threshold one. The ideal exposure records every count. The observed exposure records every positivity bit. The oversampling factor $K$ divides the flux. There are no new masks, extra exposures, dark counts or adaptive stops.

Their [Proposition 3, (25)](https://arxiv.org/pdf/1106.0954v2#page=12) and likelihood analysis compare estimation precision with that of ideal observations. Here the target is a **distributional conversion**. Given the original bits $X$, draw counts $`\widehat Y`$ with these very positivity bits. Seek the joint law of $`(X,\widehat Y)`$ close to the law of $`(X,Y)`$ for the true, unobserved counts $Y$. This measures whether the observed image can be retained while simulating the ideal experiment. It does not require guessing the counts realized in nature.

Allow any number of blocks with unknown intensities in the box $`0\le\lambda_i\le\Lambda_i`$, with known ceilings. A randomized rule can use the entire bit array jointly. Let $R$ be its best worst-case squared Hellinger error in this joint-law comparison, using $`h^2(P,Q)=\sum(\sqrt P-\sqrt Q)^2`$. I get the following uniform order for integers $`K\ge1`$,

```math
 R\asymp\min\left\{1,\ \frac1K\sum_i\min\{\Lambda_i^2,\Lambda_i\}\right\}. \qquad (14)
```

This also characterizes vanishing uniform TV error since $`h^2/2\le\mathrm{TV}\le h`$. For one block, even dispensing with preservation of the original bits, the ideal **total count** can be simulated in vanishing uniform TV as $`K\to\infty`$ exactly when $`\Lambda=o(K)`$. That weaker task is considered separately below.

## One clicked pixel

At per-pixel mean $`z=\lambda/K`$, given a click, the number of additional photons has distribution

```math
 V_z(j)=\frac{z^j}{(j+1)!\,\psi(z)},\quad j\ge0,\qquad
 \psi(z)=\int_0^1 e^{uz}\,du .
```

At zero use the point mass at zero. For $`0\le z,w\le1`$ let $`f=\log\psi`$. Direct summation gives affinity

```math
 \sum_{j\ge0}\sqrt{V_z(j)V_w(j)}
 =\exp\left(f(\sqrt{zw})-\frac{f(z)+f(w)}2\right).
```

The derivative $`f'`$ is the mean on the unit interval with density proportional to $`e^{uz}`$, and $`f''`$ its variance. Thus $`1/2\le f'\le1`$ and $`0\le f''\le1/4`$. Insert $`f((z+w)/2)`$ in the exponent. The gap between arithmetic and geometric means is $`(\sqrt z-\sqrt w)^2/2`$ and the convexity remainder is at most $`(z-w)^2/32`$. Therefore the negative log affinity is comparable to $`(\sqrt z-\sqrt w)^2`$. Products multiply affinities, so with $k$ observed clicks the conditional ideal laws satisfy

```math
 h^2(V_z^{\otimes k},V_w^{\otimes k})
 \asymp \min\{1,k(\sqrt z-\sqrt w)^2\}. \qquad (15)
```

## Constructive upper bound

For each block with $`\Lambda\le1`$ return one photon per click. The probability of any missed excess in that block is at most $`\lambda^2/(2K)`$ by counting pairs of photons. This bounds TV under the true coupling and hence half the squared Hellinger error.

For $`1\lt\Lambda\le K`$ let $`p=1-e^{-z}`$ and $`k\sim\mathrm{Bin}(K,p)`$ be the observed number of clicks. Use the clipped inverse
$`\hat z=-\log(1-\min\{k/K,1-e^{-1}\})`$.
At each clicked pixel independently add a draw from $`V_{\hat z}`$ to one. Set all others to zero. Given the pixels, the desired excesses are independent with law $`V_z`$. Since the marginal bit law is unchanged, joint squared Hellinger error is exactly the expected conditional error. At $`z\gt0`$ it is at most

```math
 C\,\mathbb E[k(\hat z-z)^2]/z
 \le C'\,\mathbb E[k(k/K-p)^2]/z
 \le C''(p^2+p/K)/z
 \le C'''(\lambda+1)/K .
```

Use (15), Lipschitz constant $e$ for the inverse and the binomial second and third centered moments. In fact the last numerator before bounding is $`p^2(1-p)+p(1-p)(1-2p)/K`$. At zero there are no clicks. This proves the block cost $`O(\Lambda/K)`$. For $`\Lambda\gt K`$ the trivial bound two suffices. Independent completion across blocks and subadditivity of squared Hellinger distance give the upper half of (14).

## Why a joint decoder cannot eliminate the sum

Use a product prior with two equiprobable intensities per block. Conditional on the image, the posterior on these choices is still a product. Let $`G`$ denote the square root of the ideal conditional count probability vector for the true parameter, at fixed observed bits. It is a random unit vector under this posterior. For **any** output probability vector given the bits, the posterior expected squared distance from its square root to $G$ is at least $`1-\|\mathbb E[G\mid X]\|_2^2`$ by the mean-square identity. The conditional mean factors as a tensor product. After averaging $X$ the lower bound becomes

```math
 1-\prod_i(1-r_i),\qquad
 r_i=\mathbb E\left[\pi_i(1-\pi_i)
   h^2(V_{z_i}^{\otimes k_i},V_{w_i}^{\otimes k_i})\right],
```

where $`\pi_i`$ is the posterior probability of the first choice and $`z_i,w_i`$ are the two per-pixel means. For two image likelihoods $`a,b`$ in one block, the mixture probability times the posterior variance equals $`ab/(2(a+b))\ge\min(a,b)/4`$ on their union of supports. Thus we may restrict the estimate to events with overlapping bit probabilities.

* For $`0\lt\Lambda\le1`$ use total intensities $`\Lambda,\Lambda/2`$. Under each, exactly one click has probability at least a constant times $`\Lambda`$ by the event of exactly one photon. The position conditional on one click is uniform. At one click (15) costs order $`\Lambda/K`$. Hence $`r_i\gtrsim\Lambda^2/K`$. A zero ceiling contributes zero.
* For $`\Lambda\gt1`$ put $`t=\min(\Lambda,K)`$ and use $`t,t-\sqrt t/64`$. For the larger intensity the mean number of clicks is at least $`t/2`$. Its second moment is at most the squared mean plus the mean. Paley–Zygmund gives probability at least $`1/12`$ of $`k\ge t/4`$. TV of the two bit laws is at most $`1/64`$ by thresholding the ideal arrays, whose Hellinger distance is bounded by $`\sqrt t-\sqrt{t-\sqrt t/64}\le1/64`$. Thus the overlap on this event has probability bounded below. The two per-pixel square roots differ by at least $`1/(128\sqrt K)`$, so (15) gives $`r_i\gtrsim t/K`$.

Now $`1-\prod(1-r_i)\ge1-\exp(-\sum r_i)`$, proving (14). For instance if every ceiling is one, retaining the clicks while completing a growing image in vanishing TV requires and suffices that the number of independent blocks be $`o(K)`$. Good single-block performance does not automatically give one consistent whole image.

## One block without a consistency requirement

Sufficiency for $`\Lambda=o(K)`$ follows by summing the simulated counts. If the condition fails, on a subsequence choose fixed $`a\gt0`$ so the possible per-pixel intensities include $a$ and $`a+1/\sqrt K`$. The ideal **total** count laws have limiting affinity $`\exp(-1/(8a))`$ by the Poisson formula. The input bit arrays have limiting affinity

```math
 \lim_{K\to\infty}\left(e^{-a-1/(2\sqrt K)}+
 \sqrt{(1-e^{-a})(1-e^{-a-1/\sqrt K})}\right)^K
 =\exp\left(-\frac1{8(e^a-1)}\right).
```

Indeed the single-pixel affinity as a function of the increment has first derivative zero at zero and second derivative $`-1/(4(e^a-1))`$. The bit affinity is strictly larger. Processing the bits cannot decrease affinity, whereas vanishing TV simulation at both parameters would force the Hellinger distances to converge to the ideal distance by the triangle inequality. This excludes even an output kernel allowed to change the clicked pixels. No such relaxation is claimed for the growing-image lower bound.

**Removing threshold one.** With a fixed threshold at least two, total intensities zero and one lead to all-zero data with probabilities tending to one, since expected within-pixel photon pairs at unit intensity equal $`1/(2K)`$. The two ideal total laws have TV $`1-e^{-1}`$. Even one bounded block then fails the simulation test. This comparison uses one fixed total exposure. The [adaptive count simulator](conversion.md) is allowed to spend additional exposures.
