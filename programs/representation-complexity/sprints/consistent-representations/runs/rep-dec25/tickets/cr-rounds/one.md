# A matching one-batch control at the test point

The [one-batch lower bound](lower.md) holds even with the partition given before the list is fixed. We can attain its order at the assigned parameters using only singleton masks independent of the partition. This also checks that the contrast is due to acting on one record of outcomes.

Use the [preset random-level estimate](moments.md#localization-from-the-counts-themselves) in the parent range. This construction costs at most

```math
 C\left(\frac{dn^3}{T^2\varepsilon^3}
       +\frac{dn}{\varepsilon^2}(1+\ln n)^2\right). \qquad (14)
```

For $`T=n`$, $`d=10`$, $`\varepsilon=n^{-1/4}`$ the second term is little-oh of the first, giving order $`n^{7/4}`$. We make no tightness claim for the second term elsewhere.

## Windows that reconstruct a mass

Fix $`a\gt0`$ with $`4a\le c_0`$, where $`c_0p\le q\le C_0p`$ for $`q=q_1`$. Take a smooth increasing cutoff $`\phi`$ zero for $`x\le a`$ and one for $`x\ge2a`$. Put $`\psi(x)=\phi(x)-\phi(x/2)`$. Take a power of two $`m_0\asymp\sqrt n`$ small enough that $`m_0 C_0/\sqrt n\le a`$, and let $`m_*`$ be the least power of two at least $`P n/\varepsilon`$ for a large constant $P$. Use all powers of two $`m_0\lt m\le m_*`$.

At each $m$ put $`t=\min(m,T)`$. This tends to infinity uniformly. In the construction (2) use

```math
 f(x,y,z)=\psi(x)P_t(y/x,z/x)
```

extended by zero near $`x=0`$. If $`\psi(m q)\ne0`$, then $`t p\le m p\le4a/c_0\le1`$. By the exact small-argument inverse in (1), the estimate $Y$ at a site has

```math
 \mathbb E Y=\psi(mq)\,t p,\qquad
 \mathbb E Y^2\le C\min(1,m p).
```

All three shot lists and the chosen level are determined before any observation. Put $`nY/t`$ at a uniformly sampled label. Its expected site vector has entries $`p_i\psi(mq_i)`$. After adding scales the expectation has entries $`p_i\phi(m_*q_i)`$, since $`\phi(m_0q_i)=0`$. The missing mass is at most $`2a n/(c_0m_*)=O(\varepsilon/P)`$. Zero sites produce zero.

## Sample counts and accuracy

One replica occupies at most one cell. In the coordinates of any fixed partition its expected squared norm is at most

```math
 C(n/t)^2\min(1,m/n)
 \le \begin{cases}
 C n/m & m\lt T,\\[0pt]
 C(n/T)^2 & m\ge T .
 \end{cases}
```

Use $J$ equal to one plus the number of scales below $T$. Average independent replicas at each scale, independently across scales, with numbers

```math
 N_m=\begin{cases}
 \lceil Kd\varepsilon^{-2}J(n/m)\rceil & m\lt T,\\[0pt]
 \lceil Kd\varepsilon^{-2}(n/T)^2\sqrt{m_*/m}\rceil & m\ge T .
 \end{cases}
```

The sum of cell variances across the entire estimate is at most $`C\varepsilon^2/(Kd)`$ since the lower group has fewer than $J$ terms and $`\sum_{m\ge T}\sqrt{m/m_*}\le C`$ over our scales. Each replica costs $`O(m)`$ in expectation. The lower group costs $`O(KdnJ^2/\varepsilon^2)`$ with $`J=O(1+\ln n)`$, and the upper group costs $`O(Kd(n/T)^2m_*/\varepsilon^2)`$. This proves (14) including ceilings.

Cauchy–Schwarz and Markov with large $P,K$ give the same joint guarantee and [pre-batch cap option](two.md#one-report-and-hard-caps). All measurements were chosen without the cell labels. Store the full signed site vector or the capped record until disclosure. Only then aggregate into cells, clip and normalize. Clipping at sites before aggregation could introduce a larger error. The guarantee is for each fixed input and partition, with no requirement of simultaneous accuracy for multiple partitions.
