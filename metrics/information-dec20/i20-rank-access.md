# Learning from suffixes resampled only on original trajectories

RANK · `i20-rank-access` · 20 December 2026 · start `2f7b0149b` · [unrestricted positive-prefix compiler](i20-rank-robust.md)

## Two access guarantees

Let $P$ be any law of $N$ letters on known alphabets of sizes at most $q$ with symbols indexed from zero. Each training trajectory is an independent full draw from $P$. At **one predetermined internal cut per trajectory**, we may also draw independent fresh suffixes conditional on the prefix of that original draw. Conditional on the prefix these suffixes are independent of the original suffix. We never extend a resampled branch. All data can be collected before learning begins.

Given a rank bound $`r\ge1`$, rational accuracy $`0\lt\varepsilon\le1`$ and failure probability $`0\lt\zeta\lt1`$, there are two compilers. Write $D$ for total variation.

* **One fresh suffix per trajectory.** If every prefix-versus-suffix table has ordinary rank at most $r$, then the output generator $G$ has $`D(P,G)\le\varepsilon`$ with probability at least $`1-\zeta`$.
* **Polynomially many fresh suffixes per trajectory at the same cut.** At each internal cut let $`F_t`$ be an arbitrary nonnegative joint probability table of ordinary rank at most $r$ with $`D(P,F_t)=\alpha_t`$. The tables and errors need not be given or consistent. With probability at least $`1-\zeta`$, the output satisfies

```math
D(P,G)\le 80\sum_{t=1}^{N-1}\alpha_t+\varepsilon .
```

In each case all persistent labels are counted. The width is $`O_r((N/\varepsilon)^{r-1})`$, including width one for rank one. Training bit work and sample counts are polynomial in $`N,q,1/\varepsilon,\log(1/\zeta)`$ and the rational input lengths at fixed rank. At deployment the rational kernels depend on position and horizon. They use fresh local randomness, with no training oracle, stored path or access to previous outputs. One can include a clock for a further factor $`N+1`$ in labels.

## Common construction

Build deterministic suffix encoders backwards. Let $`S_N`$ be the one label for the empty suffix. At cut $t$ compress the next letter together with the following suffix label,

```math
C_t=(X_{t+1},S_{t+1}),\qquad S_t=h_t(C_t).
```

The symbol $`C_t`$ takes at most $`B=qW`$ values for label cap $W$. Each layer uses a disjoint batch of trajectories. Condition on the encoders learned from later layers, hence independent of this batch. A sample suffix at the designated cut immediately gives $`C_t`$ by reverse evaluation. Labels of a full suffix are used **only in training and analysis**.

For the prefix $`U=X_{1:t}`$ write $`p_u(c)=P(C_t=c\mid U=u)`$ and $`w_c=P(C_t=c)`$. At label $s$ the forward kernel $`A_s`$ emits a pair $c$ of letter and next label. The per-layer loss is

```math
\ell_t=\mathbb E_U D(p_U,p_U h_t A).
```

Here $`h_t`$ also denotes its deterministic stochastic matrix. Start with a separate empirical law of $`C_0=(X_1,S_1)`$ from fresh original trajectories. Compare successively with the true laws of $`(X_{1:t},S_t)`$. Applying a kernel to the discrepancy so far cannot increase TV. Applying it to the true law incurs exactly $`\ell_t`$ by the displayed definition. Thus the whole-word error is bounded by the initial error plus $`\sum_t\ell_t`$. The calculation compares joint laws at each cut, so the generated label need not encode the actual continuation.

### Error of a partition

For each positive column $c$, let $`z_c`$ be the posterior law of $U$ given $c$. For any partition $h$ use the ideal decoder

```math
A^*_s(c)=\frac{w_c\,{\bf1}_{h(c)=s}}{\sum_{d:h(d)=s}w_d}
```

with arbitrary distributions for zero masses. Then the loss equals $`\sum_c w_cD(z_c,\bar z_{h(c)})`$, where $`\bar z_s`$ is the weighted mean posterior in group $s$. This follows by expanding the joint law on $`(U,C_t)`$. By triangle inequality and convexity the loss is at most

```math
2\sum_c w_c D(z_c,v_{h(c)})
```

for any comparison distributions $`v_s`$. This remains true for an empirical joint table. If instead one normalizes estimated masses $`\widehat w`$ within each group, the additional loss is at most $`\sum_c|w_c-\widehat w_c|`$. Indeed insert the estimated joint masses between the true masses and the estimated group conditionals multiplied by the true group masses, and bound the group marginal discrepancy by the full discrepancy. This also covers groups absent from one table.

## Exact rank with a single sibling

Call the one fresh suffix a sibling. Write $`f_c(u)=p_u(c)/w_c`$ for the posterior density on positive columns relative to the original prefix marginal. Work in the real $`L^2`$ space of that marginal. The $`f_c`$ lie in an affine space of dimension at most $`r-1`$, since grouping suffix columns and scaling rows and columns preserve the rank upper bound and the densities all have mean one.

Define $`s_c=1+\|f_c\|_2^2`$. We have

```math
\sum_c w_c s_c\le1+r .
```

Indeed conditional expectation sending a function of $`C_t`$ to a function of $U$ has rank at most $r$ and is a contraction by Jensen. Its squared singular values sum to at most $r$. Computing the same sum as squared image norms of the normalized column indicators gives $`\sum_c w_c\|f_c\|_2^2`$. Thus rare high-density columns need no uniform bound.

### Estimating the inner products

Use parameters

```math
L=\left\lceil16(r+1)N/\varepsilon\right\rceil,\quad
\tau=1/L,\quad W=
\begin{cases}
1 & r=1,\\[0pt]
2(8L)^{r-1} & r\ge2,
\end{cases}
\qquad \gamma=\tau/(4B),\quad b=\tau^2\gamma^4/64 .
```

For each trajectory use the original suffix and its sibling to observe $`c,d`$. Estimate $w$ by the first component and estimate the ordered pair probabilities and inner products

```math
H_{cd}=\mathbb E[p_U(c)p_U(d)],\qquad
g_{cd}=\langle f_c,f_d\rangle=H_{cd}/(w_c w_d)
```

by relative frequencies for $H$ and substitution for $g$. Use

```math
m\ge\log(8N(B+B^2)/\zeta)/(2b^2)
```

trajectories at this cut. Hoeffding and union bound give simultaneous absolute errors at most $b$ on $`w,H`$ except with probability $`\zeta/(4N)`$. Retain for testing only columns with $`\widehat w_c\ge2\gamma`$, hence $`w_c\ge\gamma`$. Their entrywise Gram errors are at most $`b/\gamma^2+2b/\gamma^4\le3b/\gamma^4`$, since the product of estimated marginals differs from the true one by at most $`2b`$. In particular

```math
\widehat s_c=1+\widehat g_{cc},\qquad
a_{cd}=\widehat g_{cc}+\widehat g_{dd}-\widehat g_{cd}-\widehat g_{dc}
```

estimate $`s_c`$ and $`\|f_c-f_d\|_2^2`$ to within $`\tau^2`$. No positivity of the empirical Gram matrix is needed.

### Greedy grouping with variable radii

Also set aside columns with $`\widehat s_c\gt L^2`$. Process the remaining columns in any order. Assign $c$ to a previous center $d$ if

```math
a_{cd}\le4\tau^2\widehat s_c^2,
```

using the first such center, and open a new center at $c$ if none qualifies. Send all set-aside or unseen columns to the first center. If there is no center, use one group. Use the estimated group decoder from $`\widehat w`$.

Since both scales are at least one, their ratio in either direction is at most $`1+\tau^2\le5/4`$. Accepted pairs have $`\|f_c-f_d\|_2\le4\tau s_c`$ and rejected pairs have $`\|f_c-f_d\|_2\gt\tau s_c`$ by the preceding absolute error bound. The set-aside true mass is at most

```math
3B\gamma+2\tau^2(1+r)
```

by the coordinate error and the mean scale bound, since a high estimated scale implies $`s_c\gt L^2/2`$. Thus a center exists on the good event. For accepted columns, $`2D(z_c,z_d)\le\|f_c-f_d\|_2`$ by Cauchy–Schwarz. Using the partition bound and charging twice the set-aside mass, we obtain

```math
\ell_t\le4\tau(1+r)+6B\gamma+4\tau^2(1+r)+Bb
\le 16(r+1)\tau .
```

**Counting centers.** At rank one all densities are identical. Otherwise in the shell $`4^j\le s_c\lt4^{j+1}`$, $j$ a nonnegative integer, center distances exceed $`\tau4^j`$ by testing the later center against the earlier one. The centers lie within $`2^{j+1}`$ of the constant function one. If this function is outside their affine hull, project it onto the hull, which only decreases distances. Disjoint balls of radius $`\tau4^j/2`$ in that hull give at most

```math
\left(1+\frac{4L}{2^j}\right)^{r-1}\le (8L/2^j)^{r-1}
```

centers, because each eligible scale is at most $`L^2+\tau^2`$. Summing the geometric series gives $W$. Return a fixed one-label generator if this cap is ever exceeded.

This proof uses the original path prefix only to get two independent continuations at that cut. It never estimates the probability of the sibling under a different history.

## Approximate fits with repeated samples on the same path

Now take

```math
L=\lceil108N/\varepsilon\rceil,\quad \tau=1/L,\quad
W=(1+2L)^{r-1},\quad B=qW .
```

For $m$ original trajectories let $`u_i`$ be their prefixes at this cut. Estimate $`p_{u_i}`$ by frequencies $`\widehat p_i`$ from $R$ fresh continuations each, always from that original prefix. Form the joint table $`T_{ic}=\widehat p_i(c)/m`$. For analysis form $Q$ the same way with row distributions obtained by normalizing the $`F_t`$ rows at $`u_i`$ and grouping suffixes by $`C_t`$. Replace a zero fitted row by any normalized nonzero fitted row before grouping. This preserves rank at most $r$. The mean true conditional TV to these fitted rows before grouping is at most $`2\alpha_t`$ by inserting the original fitted joint rows and bounding the marginal error, as in [the unrestricted proof](i20-rank-robust.md#what-to-estimate).

### Group the measured posterior columns

Use column masses $w$ and posterior vectors $z$ **of $T$** here, ignoring zero columns and assigning them arbitrarily later. Let $`\Delta=D(T,Q)`$. The posteriors $`z'_c`$ of $Q$ lie in affine dimension at most $`r-1`$. Substitute any normalized positive column there for a zero one. The same joint-to-conditional bound gives

```math
\sum_c w_c D(z_c,z'_c)\le2\Delta .
```

The fitted posteriors have TV diameter at most one. A maximal $\tau$-separated net has at most $W$ points by packing balls of radius $`\tau/2`$ inside radius $`1+\tau/2`$ in the difference space with half absolute sum norm. Grouping by this net gives mean distance from measured posteriors to ideal centers at most $`2\Delta+\tau`$. In each nonempty group use the measured member nearest its ideal center instead. Its distance to the ideal center is at most the group mean, hence total cost at most $`4\Delta+2\tau`$. All this is existential.

Compute centers on the measured posteriors by weighted $k$-median with $`k=\min(W,|\{c:w_c\gt0\}|)`$. Start with any $k$ columns and repeatedly swap one center for one outside column if the nearest-center cost decreases by more than $`\tau/k`$. Use nearest assignments with center columns assigned to themselves in ties. There are at most $`k/\tau`$ improving steps. The final cost is bounded by five times optimum plus $\tau$.

Here is the [Arya et al. single-swap argument](https://scholars.duke.edu/publication/789854) with weights and additive tolerance. Match every optimal center to its nearest current center, matching shared centers to themselves. For each missing optimal center propose opening it and closing its match if the latter has degree one. For other openings close degree-zero centers, each at most twice. This is possible since a match of degree $`d\ge2`$ requires at most $`d\le2(d-1)`$ such uses, and total excess degrees equal the number of zeros. For each proposal send clients of the opened optimum to it. Other clients losing a center can go to the match of their own optimum, which was not closed. If their current and optimal distances are $`a,b`$, the new distance is at most $`a+2b`$ by the triangle inequality and nearest matching. Summed over proposals, each client gets the term $`b-a`$ once for a missing optimum, plus at most $`4b`$ in rerouting. For shared optima we may insert $`b-a\ge0`$ too. Weighting and summing bounds the sum of proposed cost changes from above by five times optimum minus current cost. It is at least $`-\tau`$ by the stopping test. This proof permits distinct columns with identical posteriors.

Normalize measured masses inside each group for the forward decoder. The empirical loss on the rows of $T$ is consequently at most

```math
2\big(5(4\Delta+2\tau)+\tau\big)=40\Delta+22\tau .
```

### Generalization

Use the budgets

```math
J=W^B(BL+1)^{BW},\qquad
m\ge \tfrac12 L^2\log(8NJ/\zeta),\qquad
R\ge \tfrac18 B^2L^2\log(8NmB/\zeta).
```

The following three events each cost at most $`\zeta/(4N)`$ in failure probability.

1. Every empirical row is within $\tau$ of its true compressed distribution by coordinate Hoeffding at $`2\tau/B`$ and a union bound.
2. The sampled mean true error against the normalized fitted rows is at most $`2\alpha_t+\tau`$ by Hoeffding. Consequently $`\Delta\le2\alpha_t+2\tau`$ on these two events.
3. Uniformly over all partitions and decoders, population loss is at most sampled mean loss on the **true** compressed rows plus $`3\tau`$. Indeed there are at most $`W^B`$ assignments. Round each decoder row to denominator $`BL`$ by flooring probabilities on that grid and allocating leftover units. This costs at most $\tau$ in TV per row and changes each loss by at most $\tau$. The number of assignment and rounded decoder choices is at most $J$. Use Hoeffding with tolerance $\tau$ and a union bound on that grid, then pay the two rounding errors. The grid is only for analysis.

Replacing measured rows by true rows at the sampled prefixes costs at most $`2\tau`$ in mean loss by TV contraction, for any partition and decoder. Thus even the learned choices obey

```math
\ell_t\le40\Delta+27\tau\le80\alpha_t+107\tau .
```

This argument allows arbitrary behavior inside rare high-rank continuations and does not require that they be seen. It uses repeated samples to control absolute row error. The single-sibling argument above relies on the exact-rank second-moment bound.

For example take a uniform column among $k$ alternatives and give prefix zero conditional probability $`1-h`$ and the column's own index conditional probability $h$. The joint law differs from the product of its marginals by $`h(1-1/k)`$. Yet every posterior density has squared norm $`1+h(k-1)`$, and two different densities have squared distance $`2hk`$. Thus the second moment need not be bounded by approximate rank. This example limits the proof, and leaves the one-sibling approximate case open.

## Final estimates and costs

In either compiler, use a disjoint batch of

```math
m_0\ge B^2L^2\log(8NB/\zeta)/8
```

original trajectories for the empirical initial law of $`C_0`$. This costs at most $\tau$ in TV except with probability $`\zeta/(4N)`$, again by coordinate Hoeffding. Union over all layers conditional on the work at later cuts gives total failure probability at most $\zeta$. Adding the initial and layer errors proves both guarantees, including $`N=1`$ with no resampling.

Round sample counts upward, using the bit length of the ceiling of a log argument as an upper bound on its natural log. The number of original paths is $`m_0+(N-1)m`$. The number of fresh continuations is $`(N-1)m`$ or $`(N-1)mR`$. The integer $J$ uses polynomially many bits. Computing a compressed symbol takes at most $N$ table lookups, and unseen symbols can be assigned to group zero. Pair estimates and comparisons are rational with bit lengths polynomial in the count and parameter bit lengths. In the repeated-sample algorithm the table entries have denominator $`mR`$ and each posterior has denominator at most $`mR`$. The product of all positive column counts, multiplied by $`2mR`$, suffices as a common denominator for weighted assignment costs for distinct pairs, with coincident indices contributing zero. Each swap search tests at most $`B^2`$ changes by recomputing assignments using at most $`B^2`$ distances each. The forward kernels normalize integer counts and can be sampled locally by uniform integer rejection in finite expected time.

[Liu and Moitra v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) give polynomial dependence even on rank under queries at learner-specified histories for exact-rank learning. [The earlier paid compiler](i20-rank-robust.md) uses queries on new branches to estimate cross likelihoods, with the smaller approximate-fit label exponent $`(r-1)/2`$. Here the restriction is on which paths may be queried, and the exponent is $`r-1`$. No lower bound on probabilities or singular values is assumed. There is no claim of optimality, priority, polynomial dependence on variable rank, or a guarantee using original trajectories alone.

## Checks

[Python](i20-rank-access.py) implements both methods and precollects all data. A test with seed 198 draws five bits. The first four are independent fair bits and the fifth repeats the first with probability $`3/4`$, otherwise flips it. Every cut has rank at most two, all suffixes overlap, and the sibling interface checks both the designated cut and call budget. Reduced diagnostic counts give the following exact forward evaluations, rounded here.

| Method | Original paths | Fresh suffixes | Widths | Word TV |
|---|---:|---:|---|---:|
| One sibling | 110,000 | 100,000 | 1, 2, 2, 2, 2 | 0.007021 |
| Repeated | 10,400 | 64,000 | 1, 2, 2, 2, 2 | 0.012568 |

These runs use $`L=16`$, caps eight and two, and 10,000 root samples. The repeated run uses 160 siblings per internal path. They do not estimate theorem confidence. Additional controls test rare, excluded and missing columns, compare weighted swaps on eight line points with exact optima for all eight budgets, and measure one-label loss $`3/3200`$ on a uniform mixture of sixteen rows each giving mass $`1/1000`$ to its own rare letter and the rest to zero. The posterior dispersion example above is checked at $`k=1024,h=1/64`$.

[Lean](i20-rank-access.lean) checks the group mean comparison per prefix coordinate and the true separation and acceptance implications from approximate squared distances (`PathAccess.grouping`, `near`, `far`). All report `propext`, `Classical.choice` and `Quot.sound`. The statistical, spectral, packing, swap and whole-law proofs are handwritten. Independent review remains open.

```sh
python3.13 -B metrics/information-dec20/i20-rank-access.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-access.lean)
```
