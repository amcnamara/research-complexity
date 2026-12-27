# One support obstructing every reweighting over a range of degrees

**Candidate counterexample for every fixed $`0\lt\delta\lt1`$.** Set $`K=\lfloor\delta N\rfloor`$ and let $u$ be the uniform law on $N$ signs. There are constants $`a,b\gt0`$ depending only on $`\delta`$ such that for every sufficiently large $N$ there is a set $E$ with the following properties.

1. Its size is between $`2^K`$ and $`2^K N^{O(1)}`$. Its **uniform** law assigns at most $`(1+o(1))2^{-j}`$ to each pattern on any $`j\le K`$ positions. Thus any prescribed fixed $`C\gt1`$ works eventually.
2. Simultaneously for every integer $`a\log_2 N\le d\le N`$ there is a sum $`Q_d=\sum_l P_{d,l}^2`$ of squares of real multilinear polynomials of degree at most $d$ with

```math
        \mathbb E_u Q_d=1,\qquad
        Q_d(x)\ge 2^{bd}\quad\text{for every }x\in E .\qquad (1)
```

Consequently for **every** probability law $`\mu`$ supported on any subset of $E$ some polynomial of degree at most $d$ has $`\mathbb E_\mu P^2\ge2^{bd}\mathbb E_uP^2\gt0`$. Average (1) under $`\mu`$ and take one nonzero summand with at least the average ratio. The polynomial may depend on $`\mu`$. The normalized sum in (1) is fixed before $`\mu`$. By the [degree conversion](degrees.md) one can even require homogeneous degree exactly $d$ for $`a\log_2N\le d\le N/2`$, with a smaller positive $b$.

This disproves the proposed guarantee for the natural degree range $`0\lt\tau\le1`$ by taking $`0\lt\epsilon\lt b`$. There is a literal exception if $`\tau`$ is unrestricted. For $`\tau\gt1/\epsilon`$ eventually $`2^{\epsilon\lfloor\tau N\rfloor}\ge2^N`$, an upper bound on the squared norm ratio for **every** law and every function by comparison of atoms. That choice uses a larger exponent allowance than the cube dimension warrants.

## Strategy and comparison with the prior example

In the [previous obstruction](../lift-comparison/barrier.md) at `2cae18dc100fa240dd64a5212165c7b6a0f8dcab` the different block measures were mixed with one another. A background subset on its own supplied a good new row law. Here we **multiply** the densities for the different scales. At each scale a short random list chooses the signs of smooth biases on disjoint blocks. Spending fewer than one bit per block on the list is crucial. A low-degree squared score identifies a typical word of the chosen component with a gain approaching one bit per block.

Two facts allow the scales to coexist. Conditional on a small pattern, earlier and coarser densities vary slowly on the free bits in a current block. This allows concentration for every pattern. In a different calculation, later random densities have expectation one at each word. Thus a word atypical for one of its chosen scores has small expected mass even after multiplication. After discarding these words, **every** remaining word is covered at **every** scale, possibly by different list entries. No symmetry is imposed on the small projections of the final set.

## A block with a bounded change per bit

We first record a construction with adjustable constants. For any fixed $`0\lt \xi\lt 1/10`$ and $`0\lt \lambda\lt 1`$ there exist an integer degree $r$, a minimum width $W$ and $`H\lt \infty`$ such that for all $`w\ge W`$ there is an odd function $g$ of $w$ signs satisfying the following. Expectations in this paragraph are uniform.

* The two densities $`f_\sigma=1+\sigma g`$, $`\sigma=\pm1`$, have mean one and are bounded above by two and below by a fixed positive number. Flipping a bit changes $`\ln f_\sigma`$ by at most $`H/\sqrt w`$.
* Under any prescription leaving at least $`\lambda w`$ free signs, $`|\mathbb E g|\le\xi`$.
* The orthogonal projection $p$ of $g$ onto characters of degree at most $r$ has $`V=\mathbb E p^2\ge1-\xi`$.

For details take $`g(x)=F(T\sum_i x_i/\sqrt w)`$ with a real odd trigonometric polynomial $F$ bounded strictly below one in absolute value and with circle mean square at least $`1-\xi/3`$. Such a polynomial exists. On $`[-1,1]`$ take the integral from zero to $s$ of $`(1-t^2)^m`$ divided by its integral from zero to one, and substitute $`s=\sin z`$. As $m$ increases this tends to the sign of $`\sin z`$ away from its zeros because the integral concentrates at zero. Indeed for fixed $`0\lt s\lt 1`$ compare the tail above $s$ to the interval $`[0,s/2]`$. The ratio is at most $`(2/s)((1-s^2)/(1-s^2/4))^m`$. Use bounded convergence and then a constant rescaling slightly below one.

Every nonconstant frequency $j$ of $F$ or $`F^2`$ in the conditional expectation incurs the factor $`|\cos(jT/\sqrt w)|^{w'}`$ with $`w'`$ free signs. For $`w'\ge\lambda w`$ this is at most $`e^{-\lambda j^2T^2/2}`$ when $w$ is sufficiently large, using $`|\cos t|\le e^{-t^2/2}`$ for $`|t|\le1`$. Choose $T$ large enough to make the total contribution of these finitely many frequencies at most $`\xi/3`$ for each polynomial and then choose $W$. Oddness gives the exact unconditional mean of $g$. The positive floor and derivative bound give the asserted logarithmic change.

For sign characters $`x_S=\prod_{i\in S}x_i`$ write $`\widehat g(S)=\mathbb E_u[g x_S]`$ on this block. For $`x^{(i)}`$ obtained by flipping bit $i$, Parseval gives

```math
 \sum_S |S|\widehat g(S)^2
 = \frac14\sum_i \mathbb E(g(x)-g(x^{(i)}))^2
 \le T^2 \|F'\|_\infty^2.
```

Choose $r$ so the mass above $r$ is at most $`\xi/3`$, then increase $W$ if necessary. This proves all three properties with constants independent of $w$.

## A positive score

Use base-two logs for scores. For a desired loss $`0\lt \zeta\lt 1/4`$, choose $`0\lt \gamma\lt 1`$ small and then $`\xi`$ small in terms of $`\gamma,\zeta`$. On one block use

```math
 Q_\sigma(x)=\frac{(1+\sigma p(x))^2+\gamma}{1+V+\gamma}.
```

This has uniform mean one. It is a sum of two squares up to the positive normalizing constant. For samples from $`f_\sigma`$,

```math
 \mathbb E_{f_\sigma}(\sigma p-1)^2=1-V\le\xi.
```

Indeed $`\mathbb E_{f_\sigma}\sigma p=V`$ by projection and $`\mathbb E_{f_\sigma}p^2=V`$ by oddness of $g$ and $p$. Put $`Z_\sigma=\min(1,\log_2 Q_\sigma)`$. This is bounded below by $`\log_2(\gamma/(2+\gamma))`$. As a function of $`\sigma p`$ it is Lipschitz with constant $`1/(\sqrt\gamma\ln2)`$ since $`2|t|/(t^2+\gamma)\le1/\sqrt\gamma`$. Its value at one is at least $`\log_2((4+\gamma)/(2+\gamma))`$. Consequently

```math
 \mathbb E_{f_\sigma}Z_\sigma
 \ge \log_2\frac{4+\gamma}{2+\gamma}
      -\frac{\sqrt\xi}{\sqrt\gamma\ln2}\ge 1-\zeta .
 \qquad (2)
```

For any sign vector of length $B$ on disjoint blocks, independent sampling from its product law gives

```math
 \Pr\left[\prod_{i=1}^B Q_{\sigma_i}(x_i)
                    \lt  2^{(1-2\zeta)B}\right]\le e^{-c_1B},\qquad c_1\gt 0 ,
 \qquad (3)
```

by Hoeffding on the clipped scores. Here $`x_i`$ denotes a whole block. Clipping is only for the probability estimate. The underlying polynomial score is unchanged.

## Parameters and multiscale sampling

Set $`\zeta=(1-\delta)/12`$, $`R=1-4\zeta`$. Choose $`\lambda`$ sufficiently small and then $W$ sufficiently large that

```math
 \frac{\delta(1+1/W)}{1-\lambda}\le 1-8\zeta .
 \qquad (4)
```

This is possible since $`\delta=1-12\zeta`$. Choose $`\xi`$ meeting (2) and $`\log_2(1+2\xi)\le\zeta`$, and the block parameters above. Increase $W$ to meet every requirement, including $`W\ge r`$ and $`2/W\lt (1-\delta)/2`$. Take a sufficiently large fixed integer $`L\ge2`$ for scale separation, specified below.

Let $`B_0=\lceil A\log_2 N\rceil`$ and $`B_j=B_0 L^j`$ through the last $`B_j\le N/W`$. Choose the fixed $A$ sufficiently large. At scale $j$ use $`B=B_j`$ disjoint blocks of common width $`w_j=\lfloor N/B_j\rfloor`$, ignoring remaining positions. The blocks may overlap those at any other scale. No divisibility is required. At this scale choose $`M_j=\lceil2^{R B_j}\rceil`$ independent uniform sign vectors of length $`B_j`$, independently between scales. Use the list with multiplicity. Write

```math
 F_{j,\sigma}(x)=\prod_{i=1}^{B_j}(1+\sigma_i g_j(x_i)),
 \qquad D_j(x)=\frac{1}{M_j}\sum_{\sigma\ {\rm in\ list}\ j} F_{j,\sigma}(x),
 \qquad D(x)=\prod_j D_j(x).
```

The subscript on $`g_j`$ uses the block width at that scale. Each $`D_j`$ is positive, and for each fixed $x$ its expectation over the random list equals one. We first use $D$ as an unnormalized density relative to $u$.

### Concentration simultaneously on small patterns

Fix all previous lists, put $`D_{\lt j}=\prod_{l\lt j} D_l`$ and condition on any prescribed pattern $`A_0`$ on at most $K$ positions. Use $`\rho`$ for the probability law proportional to $`D_{\lt j}\mathbf1_{A_0}`$ relative to $u$. For every current sign vector we claim

```math
               \mathbb E_\rho F_{j,\sigma}\le 2^{(1-7\zeta)B_j}.
               \qquad (5)
```

For a single bit flip the ratio bound for each earlier product density passes to its positive average $`D_l`$. Hence the logarithmic change of $`D_{\lt j}`$ is at most

```math
 H\sum_{l\lt j} w_l^{-1/2}
       \le \frac{H}{\sqrt {w_j}(\sqrt L-1)}=\frac{b_0}{\sqrt {w_j}},
```

using $`w_l\ge L^{j-l}w_j`$. Fix all bits outside one current block and any prescribed ones inside. On the remaining uniform signs let $`Y=\ln D_{\lt j}`$. Revealing them one at a time gives a martingale with difference ranges of length at most $`b_0/\sqrt{w_j}`$ by pairing completions. Hoeffding's exponential bound applied conditionally and iterated gives $`\mathbb E e^{2(Y-\mathbb E Y)}\le e^{b_0^2/2}`$. By Jensen the new density $`e^Y/\mathbb E e^Y`$ has second moment at most $`e^{b_0^2/2}`$. Its mean absolute distance from one is at most $`\sqrt{e^{b_0^2/2}-1}`$ by Cauchy–Schwarz. Take $L$ large enough that this is at most $`\xi`$.

Call a block good when at least $`\lambda w_j`$ bits are free in the prescription. For every outside fixing the conditional mean of its $`g_j`$ under $`\rho`$ has absolute value at most $`2\xi`$ by the block lemma and the density comparison. For every other block use $`f_\sigma\le2`$. The number of these other blocks is at most $`K/((1-\lambda)w_j)\le (1-8\zeta)B_j`$ by (4). Bound the expectation of the product by taking out one block at a time. The product of the remaining factors is nonnegative and depends only on the outside bits, so each bound holds inside the expectation. This proves (5), with room for the $`2^{\zeta B_j}`$ factor from good blocks.

For each $`A_0`$, the $`M_j`$ sampled values of the left side of (5) are conditionally independent with mean one. After division by the upper bound they lie in the unit interval. Thus, for $`t=N^{-2}`$, the two-sided multiplicative Chernoff bound gives

```math
 \Pr\left[\left|\mathbb E_\rho D_j-1\right|\gt t\right]
       \le 2\exp\left(-t^2\,2^{3\zeta B_j}/3\right).
```

Take $`3\zeta A\gt 6`$. A union bound over at most $`3^N`$ prescriptions, including the empty one, and all $`O(\log N)`$ scales works since the conditional bound is uniform in previous lists. Multiplication of the resulting ratios gives, simultaneously with probability tending to one,

```math
       \mathbb E_u[D\mathbf1_{A_0}]=(1+o(1))u(A_0).
       \qquad (6)
```

All relative errors here are uniform. The normalizing constant is covered by the empty pattern.

### Ensuring one witness on every word

At scale $j$ form a single polynomial score

```math
     Q^{(j)}(x)=\frac1{M_j}\sum_{\sigma\ {\rm in\ list}\ j}
                         \prod_{i=1}^{B_j} Q_{\sigma_i}(x_i).
```

Independence of the blocks under $u$ gives mean one. Expanding products of sums of squares gives sums of squares of multilinear polynomials of degree at most $`r B_j`$ since the variable sets within this product are disjoint. Call a word bad at this scale if no listed vector reaches the threshold in (3). The expected $D$-mass of bad words at scale $j$ is at most $`e^{-c_1 B_j}`$. In fact all the other factors have expectation one at each fixed word and are independent of this list. Integrating $`D_j`$ with the indicator of failure of the whole list is bounded by averaging its summands integrated on failure of that summand alone. Apply (3). This is a different use of independence from the conditional estimate (5).

By summing these expectations and applying Markov, the $D$-mass bad at any scale is $`o(1)`$ with probability tending to one. Fix lists satisfying that and (6). Discard the bad words and normalize the restriction, calling the result $`\nu`$. The total mass retained is $`1-o(1)`$, so (6) gives the upper cap $`(1+o(1))2^{-j'}`$ on every pattern of length $`j'\le K`$. Lower bounds on every atom are not needed after this operation. Every remaining word has, simultaneously at each scale,

```math
             Q^{(j)}(x)\ge 2^{(1-2\zeta)B_j}/M_j
                   \ge 2^{2\zeta B_j-1}\ge2^{\zeta B_j}.
             \qquad (7)
```

In particular no reweighting of the retained support can ignore a scale by putting all mass on a different component.

### A uniform set and all degrees

The largest atom of $`\nu`$ is at most $`2^{-N+2N/W+1}`$ since each product has density at most $`2^{B_j}`$ and $`\sum_j B_j\le2N/W`$. Draw $`n=\lceil 2^K N^6\rceil`$ independent words from $`\nu`$. For a pattern with mass at most $`(1+o(1))2^{-j'}`$, upper bound its empirical count by binomial domination at this upper probability, omitting the empty pattern. Multiplicative Chernoff with excess $`1/N`$ and a union bound again work since $`n2^{-j'}\ge N^6`$. The expected fraction lost in deleting repetitions is at most $`n2^{-N+2N/W+1}=o(1)`$. Thus some outcome gives a set $E$ of size $`(1-o(1))n`$ with the stated cap for its uniform law. Each of its words still satisfies (7).

Given $`r B_0\le d\le N`$, take the largest available scale with $`r B_j\le d`$. If there is a next scale, $`B_j\gt d/(rL)`$. At the last scale $`B_j\gt N/(WL)`$. Thus $`B_j\ge d/(WL)`$ throughout. Equation (7) proves (1), for example with $`a=2r A`$ and $`b=\zeta/(WL)`$. All constants can be chosen before $N$ or $d$. The law and set are the same for all these degrees.
