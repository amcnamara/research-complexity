# A saturation test with the prescribed Bernoulli sensing matrix

MIX · cr-poisson · separate structural control · candidate hand proof

The [Poisson linear observation model (1.1)](https://arxiv.org/pdf/1509.08892v2#page=2) with the [Bernoulli sensing matrix of Section 4](https://arxiv.org/pdf/1509.08892v2#page=9) has independent coordinates of $`Y\mid A\sim\mathrm{Pois}(Ax)`$. Consider its equal-amplitude family $`x=\theta\mathbf 1_S`$ on $p$ sites. This section uses $p$ for the ambient dimension. The matrix has independent $`\mathrm{Ber}(\alpha)`$ entries for fixed $`0\lt\alpha\lt1`$ and is observed by the decoder. There is one count per row. Prescribe the number of rows in advance and use no adaptation. Take $`1\le k=|S|\le p/2`$ and $`0\lt\theta\le1`$, both known. Success means exact support with probability at least two thirds over the matrix and noise for each support.

Compare the full count with its positive indicator on exactly the same random matrix. The latter is equivalently a diluted Boolean test with independent detection probability $`1-e^{-\theta}`$ per positive in the row. Set

```math
 r=1-\alpha(1-e^{-\theta}),\qquad z=r^k .
```

Then the necessary and sufficient numbers of rows satisfy, uniformly as $p$ grows,

```math
 m_{\rm count}=\Theta_\alpha\left(\frac{k}{\theta}\log p\right),\qquad
 m_{\rm bit}=\Theta_\alpha\left(\frac{1-z}{\theta^2 z}\log p\right). \qquad (11)
```

Hence one-bit observations retain the row order exactly for bounded total intensity $`k\theta`$. For $`k\theta\to\infty`$ the ratio grows as $`\Theta_\alpha(r^{-k}/(k\theta))`$, exponential in $`k\theta`$. This follows because $`-\log r\asymp_\alpha\theta`$ and $`1-z\asymp_\alpha\min(1,k\theta)`$. For example, at $`\theta=1/k`$ both cost order $`k^2\log p`$. At fixed $`\theta`$ and $`p=2k`$, full counts cost order $`k\log k`$ while positive indicators on these same dense masks cost order $`r^{-k}\log k`$.

## Achievability by centered correlations

Write $`A_i`$ for the membership bit of site $i$ in one row. For a row statistic $Z$ use $`(A_i-\alpha)(Z-\mathbb E Z)`$. All required centers are known. This is a centered variant of [the correlation decoder in Li et al., Section 2.4.1](https://arxiv.org/pdf/2601.11797v2#page=5). We use medians of independent block averages. With a mean gap $g$ between the two statuses and variance bound $V$ for a single score, groups of $`\lceil16V/g^2\rceil`$ rows make a midpoint-threshold error with probability at most $`1/4`$ by Chebyshev. Use an odd number of order $`\log p`$ of groups so Hoeffding and a union bound give simultaneous recovery. One may rank the median scores using the appropriate sign. This takes polynomial arithmetic and requires no expansion over supports.

* For $`Z=Y`$, $`\mathbb E Z=\alpha k\theta`$, $`\mathrm{Var}(Z)=\alpha k\theta+\alpha(1-\alpha)k\theta^2`$. This bounds score variance since $`|A_i-\alpha|\le1`$. The expected score is zero off support and $`\alpha(1-\alpha)\theta`$ on support by conditioning on the row.
* For $`Z=\mathbf1_{\{Y=0\}}`$, $`\mathbb E Z=z`$ and the score variance is at most $`z(1-z)`$. The expected score is zero off support and $`-\alpha(1-\alpha)(1-e^{-\theta})r^{k-1}`$ on support by independence of the other $`k-1`$ mask entries. The gap is comparable to $`\theta z`$.

These give both upper bounds in (11), including the small-intensity range. In each case the rows needed per group are bounded below in order by one.

## The same disclosed core in both lower bounds

Fix and reveal a common core of $`k-1`$ active sites and hide the last index $J$ uniformly among the other $`p-k+1`$ positions. This is the one-unknown-item method of [Atia and Saligrama, the genie argument around (28)](https://arxiv.org/pdf/0907.1061#page=15). Even with this help, Fano requires $`\Omega(\log p)`$ nats of information about $J$. The matrix is independent of $J$. Given the matrix the row laws are independent **conditional on** $J$. Bound their total information by summing the mean KL divergences against a product reference pretending the last item participates in every row. Product comparison avoids an assumption of unconditional row independence.

In a row the known occupancy $s$ has law $`\mathrm{Bin}(k-1,\alpha)`$. If the last item participates, the comparison costs zero. Otherwise the count KL is at most $`\theta/(1+s)`$ by [restoration](menu.md#transfer-of-the-row-and-message-tradeoff). For any $`0\lt u\lt1`$,

```math
 \mathbb E_{s\sim\mathrm{Bin}(k-1,u)}\frac1{1+s}
 =\int_0^1(1-u+ut)^{k-1}\,dt
 =\frac{1-(1-u)^k}{ku}.
```

So each count costs at most $`\theta/(k\alpha)`$ in information.

For the bit the probabilities of zero are $`e^{-\theta s}`$ and $`e^{-\theta(s+1)}`$. The KL in this direction is at most the binary chi-square divergence, equal to

```math
 \frac{(1-e^{-\theta})^2 e^{-\theta s+\theta}}{1-e^{-\theta(s+1)}}
 \le C\theta^2 e^{-\theta s}
      \left(1+\frac1{\theta(s+1)}\right).
```

This remains finite at $`s=0`$. Weighting the binomial law by $`e^{-\theta s}`$ yields $`r^{k-1}`$ times the binomial law with parameter $`\beta=\alpha e^{-\theta}/r\ge\alpha/e`$. Apply the reciprocal identity again. Per-row information is at most

```math
 C_\alpha\theta^2 z\left(1+\frac1{k\theta}\right)
 \le C'_\alpha\theta^2 z/(1-z).
```

Combining with Fano proves both lower bounds uniformly. This use of the same physical contrast in each experiment keeps the exact decision fixed while changing only the readout.

## What distinguishes this control

* The [menu comparison (9)](menu.md) allows choosing the rows. At fixed $`\theta`$ its positive-indicator construction uses singletons and sparse residual masks. With $`p=2k`$ the full-count preset cost matches the order in (11), while replacing the chosen masks by independent fixed-density ones destroys the positivity-only saving.
* The single-photon event is the threshold-one readout in [Yang et al., Proposition 3 and surrounding discussion](https://arxiv.org/pdf/1106.0954#page=12). Their oversampling and estimation criterion differ from (11). The diluted-test comparison [Arpino, Grometto and Bandeira, Theorem 1](https://arxiv.org/pdf/2102.01200v2#page=4) also uses independent detections, with its own design density and sparsity scaling. We keep the inclusion probability fixed while changing the photon rate.
* This is a specialization of the **observation and design** in the [weighted LASSO study](https://doi.org/10.1109/TIT.2018.2869578). We use an equal-intensity support class and a different decoder and loss. There is no claim about performance of weighted LASSO. Normalizing the flux across all rows, as in [the physically constrained Poisson inverse problem](https://arxiv.org/pdf/1403.6532#page=3), would change the per-row means with the row count. Nor are independent Bernoulli matrices guaranteed for the two complementary pools and adaptive times of the oscillator. The common Poisson law alone does not identify these acquisition costs.
