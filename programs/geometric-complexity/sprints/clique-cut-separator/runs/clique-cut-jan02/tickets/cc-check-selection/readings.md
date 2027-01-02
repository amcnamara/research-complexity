# Simultaneous affine readings from legal signed encodings

This checks the price argument in [the pinned sketch](https://github.com/amcnamara/research-complexity/blob/444d1c3faa4b2356e69dde18490cc2284ad648cb/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected/sketch.md). I use different probability proofs for both kinds of edges. The [finite product bounds](Price.lean) include nonuniform laws. All direction choices below are tests for convex hull membership. They give no power to change a block or the actual forbidden input after seeing a price.

## A single threshold for the whole field

Take an odd $`0\lt n\lt2^d`$ and a band with $d$ lower positions and one additional position. For unsigned codes $`P-N=n`$ with $`0\le N\lt2^d`$, write $`n_i`$ for digit $i$ starting at zero. Uniform $N$ gives lower bit means $`1/2`$ on both sides and top bit means $`n/2^d,0`$. Let $`r_i=(n\bmod 2^i)/2^i`$, $`r_0=0`$. Assume $`4a\le r_i\le1-4a`$ for $`1\le i\le d`$, with fixed $`0\lt a\le1/8`$.

For arbitrary $`|t_i|,|v_i|\le a`$ set $`p_i=r_i+t_i`$ with $`t_0=v_0=0`$. Use **one** uniform threshold $U$ on the unit interval for every carry, setting $`c_i=\mathbf1[U\lt p_i]`$. At a zero digit the next probability can only decrease and at a one it can only increase. Indeed $`r_{i+1}=(n_i+r_i)/2`$ gives a gap of at least $`2a`$ for $`i\ge1`$. The bottom digit is one. Thus $`b_i=n_i+c_i-2c_{i+1}`$ is always zero or a sign.

Set $`P_i-N_i=b_i`$. Opposite bits are forced when $`b_i\ne0`$. For a one digit equality occurs exactly on $`[0,p_i)`$, for a zero digit on $`[p_i,1)`$. Write $`f_i`$ for this interval's length, at least $a$ except at the bottom where it is zero. On its leftmost subinterval of length $`(f_i+v_i)/2`$ take both bits one. Elsewhere on it take both zero. Use $`P_d=c_d,N_d=0`$. Telescoping gives the exact signed integer at **every** threshold, and

```math
\mathbb E(P_i-N_i)=t_i-2t_{i+1},\qquad
\mathbb E(P_i+N_i)=1+v_i,\qquad
\mathbb E P_d=n/2^d+t_d.
```

The free coordinates are $`t_1,\ldots,t_d,v_1,\ldots,v_{d-1}`$. The $d$ carry thresholds and at most $`d-1`$ extra endpoints use at most $`2d`$ whole encodings. Conversely each actual code has this form with coordinates of magnitude at most one, by taking its carries minus $`r_i`$ and its bit sums minus one. The map from centered coordinates to bit deviations is independent of $n$. In particular the mean is affine in $n$ even if a raw reading is injective. [carry.py](carry.py) enumerated all corner perturbations at the largest allowed radius for each odd integer through six bits, verifying 74,898 laws by exact integer counts, including an injective scalar and the support bound.

## What has to hold in a block

Use $`l=\lfloor r^{\delta/27}\rfloor`$ and write $`k\le l^{1/4}`$ for the number of readings, padded to one if necessary. Keep the observed pattern fixed. Use one reference sample table, indexed by edge and possible signed-test value. It is shared across blocks. At each genuine comparison the required prediction is a vector in $`\mathbb R^k`$. Consider all averages of legal rigid inputs with that pattern and the desired **full** average measure. The available vectors are a compact convex set, being the image of a closed slice of a finite probability simplex. The measure determines the decoded pairs and common vector affinely. To prove membership it suffices in each direction $`\theta`$ to achieve a price no larger than the predicted one. The minimizing average may vary with $`\theta`$. Once membership holds, one average gives the entire prediction, including exact equations. Convexity permits averaging the corresponding private witnesses.

There are two disjoint sets to handle. On correlation edges $`\mathcal F`$, rigid realizations may vary around one fixed reference array. On moving edges $G$, the reference varies with the comparison and the rigid realizations keep that comparison value. In both sets the estimates below concern **unobserved edges only**. Observations are copied exactly. All residual fixed encodings outside these sets can be copied. The estimates add because legal fields on $G$ can be chosen independently of the rigid component chosen on $`\mathcal F`$.

## Correlation edges

Use $`W=32l^4`$ low bits. The uniform construction with $`d=W-1`$ gives an affine mean at each value in range, even or odd, independently of the carry box. Compress each reference mean to at most $`2W+1`$ encodings by removing affine dependencies. Sample independently **uniformly on the remaining support** at each edge. The original convex weights are used to define the mean.

For one direction let $`m_e`$ be the minimum price on that support and $`d_e`$ the mean price minus this minimum. In the family of allowed changing sets $`F_c`$, each misses the observations. Its size as a family is $`b'\ge l^6/2`$ and each edge belongs to at most three sets. Put

```math
d_*=\min_c \sum_{e\in F_c}d_e .
```

For the minimizing choice, use the affine means on its changing edges at their actual rigid values and minima on all the others. This achieves $`\sum m_e+d_*`$ because the average array is the reference. It works for every comparison. The sampled price is at least this amount if $`d_*=0`$.

Otherwise set $`u_e=\min(1,d_e/d_*)`$. Each allowed set has sum of these weights at least one, so $`\sum_e u_e\ge b'/3`$. Let $`Y_e`$ be $`u_e`$ if the sampled price reaches at least its original mean, and zero otherwise. Then $`\mathbb E Y_e\ge u_e/(2W+1)`$. If the price is insufficient then $`\sum Y_e\lt1`$. Independence gives

```math
\Pr\left[\sum Y_e\le1\right]
\le 2\mathbb E\prod_e(1-Y_e/2)
\le 2\exp\left(-\tfrac12\sum_e\mathbb E Y_e\right)
\le 2\exp\left(-\frac{b'}{6(2W+1)}\right).
```

The first inequality uses the product lower bound $`1-\sum Y_e/2`$. This is `SelectionPrice.correlation`. The bound decays as $`\exp(-\Omega(l^2))`$.

## Moving edges

For each unobserved moving edge $e$, let $`A_e`$ map its centered band coordinates to the readings, and $`M_e=\|A_e^\top\theta\|_1`$. Write $`z_e`$ for a sampled centered price at one of the signed-test values, now sampled **with** convex weights for the affine mean. Thus $`\mathbb E z_e=0`$ and $`|z_e|\le M_e`$. The box lets us lower the price from its affine mean by $`aM_e`$ at every comparison value.

Select $`H=\lfloor l^{3/4}/128\rfloor`$ disjoint batches. At each step maximize the absolute determinant of a basis of the remaining images of unit box corners, in coordinates on their span. Remove all edges supplying that basis. Stop on zero span. Each basis uses at most $k$ edges and an edge involves at most two old groups. Freezing them costs at most $`2Hk\le l/64`$ groups. The construction is independent of prices and samples. Let $P$ be these protected edges and $U$ the remaining ones. For $`T=\max_{e\in U} M_e`$, taken zero on the empty set, each completed batch contains an edge with $`M_e\ge T/k`$. In fact every remaining corner has basis coefficients of magnitude at most one by replacing a column in the determinant. Apply this to a corner attaining $T$. This is the maximum volume argument of [Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4).

Protected edges have the same reference in every comparison, so we can copy the sampled code or use the box. On the other edges the affine prediction differs from the appropriate sample plus the comparison mean by at most $`aM_e/2`$ for large $l$, as checked in the accompanying reduction. It suffices to show

```math
\sum_{e\in P}\max(0,z_e+aM_e)+\sum_{e\in U}(z_e+aM_e/2)\ge0.       \qquad (1)
```

If $`T=0`$ this holds. Otherwise let $`t_e=\min(1,T/M_e)`$ with value one when $`M_e=0`$, and put $`w_e=t_eM_e/T`$, $`X_e=t_ez_e/T`$. Each protected contribution divided by $T$ dominates $`X_e+aw_e/2`$, and there is equality on $U$. We have $`|X_e|\le w_e\le1`$ and $`\sum w_e\ge H/k`$. Thus clipping leaves enough total weight even if a few readings have arbitrarily large coefficients.

For independent centered samples the product $`\prod_e(1-aX_e/8)`$ has expectation one. On failure of (1), $`\sum X_e\le-(a/2)\sum w_e`$. Using $`\log(1-u)\ge-u-2u^2`$ for $`u\le1/2`$ and $`X_e^2\le w_e`$, the log product is at least $`(a^2/32)\sum w_e`$. Hence failure has probability at most

```math
\exp\left(-\frac{a^2 H}{32k}\right)=\exp(-\Omega_a(\sqrt l)).
```

This single estimate handles both protected and unprotected edges. `SelectionPrice.clip`, `certificate`, `unit_mean` and `failure` prove the clipping inequality, product certificate, factorization of the expectation and the finite probability bound. The batch construction and its application to the weights are hand arguments.

## Directions and timing

The union bound must test the original price comparisons, before clipping. For $`\mathcal F`$ subdivide directions by pairwise costs within each reduced support and then by the comparisons of total excesses for the allowed changing sets. For $G$ first use all signs of $`A_e^\top\theta`$ and then signs of $`z_e+aM_e`$ over all possible protected samples. Use supports of size at most $`2W+1`$ per edge and value, for instance by the threshold construction. With coordinate planes included, each stage uses polynomially many hyperplanes on each incoming cone. This is fixed before sampling. In dimension $k$ an arrangement of $n$ planes has at most $`\sum_{j=0}^k\binom nj`$ regions by induction on adding the last plane. Each resulting full-dimensional cone is pointed and has rays determined by $`k-1`$ independent bounding planes, with both signs available in dimension one. Therefore $`r^{O(k)}`$ rays suffice in total. The original inequalities are linear on each cone and continuous at its boundary. No quantitative angular precision is needed.

Fix a row for the probability estimate. On $G$ use one sampled value per edge per test, independently across edges. Test the given row and its modification setting every free index to zero. No independence between the two tests is needed. Since $`k\log r=o(\sqrt l)`$ for fixed $`\delta\gt0`$, these tests and all rays preserve a failure bound $`\exp(-\Omega_a(\sqrt l))`$ per block. Take a union over the proposed small number of blocks, then average the failed fraction over disjoint pairs. This fixes one table good in **every** block on a fraction $`1-o(1)`$ of the pairs. There was no union bound over all rows. One good pair in a frozen pattern gives existence of all the column lifts at predictions independent of the free row. Those lifts can therefore be fixed for the entire pattern.
