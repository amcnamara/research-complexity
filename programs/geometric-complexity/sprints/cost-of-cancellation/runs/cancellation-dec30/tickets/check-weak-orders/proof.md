# Finite weak orders and a common mass threshold

**Claim checked.** The finite whole-assignment instance of [the adaptive estimate](../common-certificates/weak.md), equation (19) at `f0542890059f7167a35f5e8ed9f0a2192ce4b6e3`, holds with $`c_0=2^{-64}`$ and $`C_0=2^{101}`$. The following derivation gives a different maximal inequality, uses conditionally independent copies for the grid estimate and encodes the small terms in one sample list.

## Experiment and statement

Take positive integers $`t,p,q,r`$, put $`n=t+p+q`$, $`D=n(n+1)/2`$, $`h=pq`$, and let $`0\lt\delta\le1/128`$, $`P\gt h(1+\delta)`$. Each entry of $`X\in\mathbb R^{p\times q}`$ is independently uniform on its own list of $`L\ge2`$ levels in $`[1-\delta,1+\delta]`$ separated by at least $`\delta/L`$. Independently, each selector symbol $`A_i`$ is a star with probability one half and otherwise a uniform subset of $`[p]`$, with independent choices across selectors.

For binary selectors $y$, left bits $x$ and right bits $u$, let $c$ list all singles and distinct unordered pair products. The price is defined by

```math
 w\cdot c=P\Big(1-\big(\sum_i y_i-1\big)^2\Big)
    +\sum_{a,j}X_{aj}x_a u_j-\sum_{i,a,j}y_i X_{aj}v_{iaj},
```

where $`v_{iaj}=u_j`$ if $`A_i\ne\star`$ and $`a\in A_i`$, and $`v_{iaj}=x_a`$ otherwise. The square reduces on bits. Take any nonempty polytope $`Q\subseteq\mathbb R^D`$ with support function $`h_Q`$. Require nonnegative vectors of length $r$ with

```math
 f(w)\cdot g(c+z)=P+h_Q(w)-w\cdot(c+z)
```

for all sampled prices, all words and all $`z\in Q`$. There is one vector per visible sum. A deterministic finite label $`\Gamma`$ of the price specifies, for each $`i,j`$, a translation $`z_{ij}\in Q`$ and a nonnegative vector $`o_{ij}`$, both independent of the left query $S$. Write $`c_{i,S,j}`$ for the word with only selector $i$, left set $S$ and right set $`[q]\setminus\{j\}`$. At least three quarters of all $S$ at each label and pair must satisfy $`g(c_{i,S,j}+z_{ij})\ge o_{ij}`$ in **all** coordinates. Call these queries good. Put

```math
 \begin{aligned}
 b(i,S,j)&=(g(c_{i,S,j}+z_{ij})-o_{ij})_+,
 &G_\ell(i,S)&=\max_j b_\ell(i,S,j),\\[0pt]
 D_{ij}&=h_Q(w)-w\cdot z_{ij}-f(w)\cdot o_{ij},
 &R_{ij}&=\begin{cases}
 (D_{ij})_+ & A_i=\star,\\[0pt]
 f(w)\cdot b(i,A_i,j)&A_i\ne\star .
 \end{cases}
 \end{aligned}
```

The weak order $`W_\ell`$ records all comparisons of $`G_\ell`$ on $`(i,S)`$, including ties. With natural logarithms define

```math
 \begin{aligned}
 d&=\mathbb E\sum_{i,j}R_{ij}/(tq),&
 a_0&=(\mathcal H(\Gamma\mid A)+\ln 2)/h,\\[0pt]
 B&=r+\sum_\ell\mathcal I(A;W_\ell\mid X),&
 K&=\ln(2^{20}rp(2+tq)L/\delta).
 \end{aligned}
```

We prove

```math
 B+C_0\frac{t r K^3 d e^{3a_0}}{p\delta^3}
 \ \ge\ c_0\frac{\delta^2 t h}{K^3}
 \big(e^{-2a_0}-C_0 e^{-t/18}-C_0/L^2\big).                       \qquad (1)
```

## Two consequences of the same physical table

In the word calculation only, let $T$ be $`A_i`$ with a star replaced by the empty set. Cancelling each crossing separately gives

```math
 P-w\cdot c_{i,S,j}=
 \sum_{a\in S\setminus T} X_{aj}+
 \sum_{a\in T\setminus S}\sum_{b\ne j}X_{ab}.
```

A nonstar has loss zero at its own subset. At a star and every good $S$ we have

```math
 0\le f(w)\cdot b(i,S,j)=\sum_{a\in S}X_{aj}+D_{ij}\le2p+R_{ij}.    \qquad (2)
```

The shift may be negative. The empty subset and star can give the same price and remain different symbols in the probability space. At all stars, fix one selector and one translation in $Q$. Subtract the factorization at the empty left query from that at a singleton, with the same missing right bit. This puts every entry function $`X_{aj}`$ in the span of the $r$ row functions restricted to all stars. Varying just one coordinate proves linear independence, so $`r\ge h`$.

## The cost of an adaptive upper set

Fix $X$ and **first fix an order**. List its upper level sets starting with the empty set and adding entire tie classes. At a level $m$ let $`u_i`$ be the fraction of subsets included for selector $i$, $`U_m=\sum_i u_i`$ and $`J_m`$ the number of nonstars whose actual subset is included. The sampling law gives

```math
 s_m=e^{U_m/8},\qquad y_m=2^{-J_m},\qquad
 \mathbb E y_m=\prod_i(1-u_i/4)\le e^{-U_m/4}=s_m^{-2}.
```

The sequence $s$ increases from one and $y$ decreases from one. Simultaneously at every level $k$,

```math
 s_k y_k\le Z=1+\sum_{m\ge1}(s_m-s_{m-1})y_m,\qquad
 \mathbb E Z\le1+\sum_{m\ge1}(s_{m-1}^{-1}-s_m^{-1})\le2.
```

Indeed replacing $`y_k`$ by the earlier $`y_m`$ in the increments only increases the sum, and $`(b-a)/b^2\le1/a-1/b`$ for $`0\lt a\le b`$. All sums stop at the full set.

Now let the order and level depend arbitrarily on $A$ at this $X$. Given a realized order of probability $`\pi`$, the conditional expectation of the corresponding $Z$ is at most $`2/\pi`$ by nonnegativity and the fixed-order bound. Apply Jensen to the log, average the records, then average $X$. Since each order is deterministic given $`(A,X)`$, its conditional entropy is its conditional mutual information. At the chosen level,

```math
 \mathbb E U\le 8\mathcal I(A;W\mid X)+8\ln 2\,(1+\mathbb E J).      \qquad (3)
```

The threshold itself may use more data than the order. The proof incurs no charge for its numerical value. See [the finite chain lemmas](Adaptive.lean).

## Conditional cells and row means

Append the bit $`\mathbf 1\{\sum_{i,j}R_{ij}\le tqp\}`$ to the label. Keep its one-cells. At fixed $A$ each nonempty cell $E$ is uniform on a subset of the grid. Including dropped cells, write $`a_E=\ln(L^h/|E|)/h`$. The mean surprise is the conditional entropy of the augmented label divided by $h$, so $`\mathbb E a_E\le a_0`$ and $`\mathbb E e^{-2a_E}\ge e^{-2a_0}`$. The drop probability is at most $`d/p`$. On kept cells use a star pair if $`\mathbb E_E R_{ij}\le p`$ and call it eligible. The expected number of kept star pairs failing this test is at most $`tq d/p`$ by summing their conditional means.

On a kept cell, write $`m_\ell=\mathbb E_E f_\ell`$. Omit rows with zero mean from the correlation calculation. For the others put

```math
 F_\ell=f_\ell/\max_E f_\ell,\qquad \mu_\ell=\mathbb E_E F_\ell,\qquad
 \beta_{\ell,S,j}=m_\ell b_\ell(i,S,j)/p
```

at a fixed selector. For good $S$ at an eligible pair, (2) in expectation and at a maximum of each row gives

```math
 \sum_\ell\beta_{\ell,S,j}\le3,\qquad
 0\le\beta_{\ell,S,j}\le(2+tq)\mu_\ell.                              \qquad (4)
```

Here $b$ stays fixed throughout the cell, because the label fixes the translation and offset and the same visible sum always has the same vector. The estimate uses no bound on a factor by itself.

## Variation left inside a cell

Index entries by columns and then rows. Write $`Z_u`$ for the increasing integer rank of the level at position $u$, and $`d_u=\ln L-\mathcal H_E(Z_u\mid Z_{\lt u})`$. The chain rule gives $`\sum_u d_u=h a_E`$. Given the earlier entries, draw an independent copy $`Z'_u`$ from the conditional law, with corresponding value $`X'_u`$. Set

```math
 \xi_u=\mathbb E_E[\mathop{\mathrm{sgn}}\nolimits(Z_u-Z'_u)\mid Z_{\le u}],
 \qquad M=\mathbb E_E|Z_u-Z'_u|.
```

The copy serves only to define a function of the prefix. This function has magnitude at most one and is centered given the past. It has zero correlation with earlier weights. Exchanging the two copies gives

```math
 \mathbb E_E \xi_u X_u=\tfrac12\mathbb E_E |X_u-X'_u|\ge\delta M/(2L).
```

If $`M\gt0`$, compare the conditional distribution at any fixed past to the distribution on all integers proportional to $`\exp(-|z-z'|/M)`$, for fixed copy value $`z'`$. Its normalizer is $`1+2/(e^{1/M}-1)\le1+2M`$. On the support of the first distribution, the elementary inequality $`\ln v\le v-1`$ applied to the probability ratio of the second to the first bounds entropy by cross entropy. Average over the independent copy and the past to get

```math
 \ln L-d_u\le \ln(1+2M)+1.
```

For $`M=0`$ the left side vanishes. Thus when $`e^{-d_u}\ge2\mathrm e/L`$, we have $`M\ge L e^{-d_u}/(4\mathrm e)`$ and

```math
 \mathbb E_E \xi_u X_u\ge\delta e^{-d_u}/(8\mathrm e).               \qquad (5)
```

Define $`v_\ell=\mathbb E_E[F_\ell\xi]/\mu_\ell`$. For any deterministic vector $a$, the exponential moment of $`a\cdot\xi`$ is at most $`\exp(\|a\|^2/2)`$. In reverse order, conditional centering and the chord on $`[-1,1]`$ bound each factor by $`\cosh a_u\le e^{a_u^2/2}`$ using the power series. Jensen under density $`F_\ell/\mu_\ell`$ gives

```math
 a\cdot v_\ell\le\ln\mathbb E_E[F_\ell e^{a\cdot\xi}/\mu_\ell]
 \le\|a\|^2/2+\ln(1/\mu_\ell).
```

Taking $`a=v_\ell`$ bounds $`\|v_\ell\|^2`$ by $`2\ln(1/\mu_\ell)`$. Call a row heavy if $`\mu_\ell\ge e^{-2K}`$, so its squared norm is at most $`4K`$. For every active row, each entry of $`v_\ell`$ lies in $`[-1,1]`$. See [the comparison and tilt lemmas](Probes.lean).

## Selecting positions with one common threshold

For each column $j$, sort its deficits in increasing order. Write $`\bar d_j`$ for their mean and choose $`1\le k\le p`$ maximizing $`(k/p)^3 e^{-2d_{(k)}}`$. The maximum is at least $`e^{-3-2\bar d_j}`$ by the geometric mean over ranks and $`p!\ge(p/\mathrm e)^p`$ (integrate the log). Put

```math
 \gamma_j=(k/p)\delta e^{-d_{(k)}}/(8\mathrm e),\qquad k_j=k .
```

Skip the column if $`e^{-d_{(k)}}\lt2\mathrm e/L`$, losing at most $`p\delta^2/(16L^2)`$ in $`k\gamma_j^2`$. Otherwise $`\gamma_j\ge k\delta/(4pL)`$. Use the best $k$ positions $`U_j`$ in their original order. Jensen over columns now gives

```math
 \sum_{\text{unskipped }j} k_j\gamma_j^2
 \ge h\delta^2\left(\frac{e^{-2a_E}}{64\mathrm e^5}-\frac1{16L^2}\right).
```

An informative row at $j$ is heavy and has $`\|v_\ell|_{U_j}\|\ge \gamma_j/(2^{16}\sqrt K)`$. Let $`N_j`$ count such rows. Since the selected blocks are disjoint, summing the squared norm bounds gives $`\sum_j N_j\gamma_j^2\le2^{34}r K^2`$. Use the following threshold on **every** cell, regardless of the cell's surprise.

```math
 \theta=2^{-100}\frac{q\delta^3 e^{-3a_0}}{r K^3}.
```

Discard $j$ if $`N_j\theta\gt2^{-17}\gamma_j/K`$. On these columns the sum of cubes $`\sum_j\gamma_j^3`$ is at most $`2^{17}K\theta\cdot2^{34}rK^2=2^{-49}q\delta^3e^{-3a_0}`$. Bounding $`k_j\le p`$ and applying Hölder to the squares costs at most $`2^{-32}h\delta^2 e^{-2a_0}`$. Thus on each kept cell the survivors satisfy

```math
 \sum_{\text{surviving }j} k_j\gamma_j^2\ge h\delta^2
 \left(\frac{e^{-2a_E}}{64\mathrm e^5}-\frac1{16L^2}-2^{-32}e^{-2a_0}\right).
                                                                    \qquad (6)
```

## Counting at a single eligible pair

Fix a surviving column, write $`k=k_j`$, $`\gamma=\gamma_j`$, and fix an eligible star selector. Hold the subset bits outside $`U_j`$ fixed. For good queries, multiply (2) by the selected coordinates of $`\xi/p`$ and average over the cell. In terms of the remaining $k$ bits $x$,

```math
 \sum_{\ell\space\mathrm{active}}\beta_{\ell,S,j}\,v_\ell|_{U_j}=a+T x .
```

Here $a$ contains the contribution from fixed bits and the vector $`\mathbb E_E[D_{ij}(\xi|_{U_j})]/p`$ (restriction of coordinates). It is common to every good query at those outside bits. The entries of $T$ are $`\mathbb E_E[\xi_u X_v]/p`$ on selected indices. Earlier weights have zero correlation, so the matrix is upper triangular with diagonal at least $`\gamma/k`$ by (5).

Count informative terms with $`\beta_{\ell,S,j}\ge\theta`$. We show that the expected count over uniform $S$ is at least $`k/(2048K)`$. Suppose the count is at most $`k_0=\lfloor k/(256K)\rfloor`$. Approximate the sum above by one rounded list and one sample list.

* Round each counted mass down to a multiple of $`\gamma/(4096k^2\sqrt K)`$. The total norm error is at most $`\gamma/(2048k)`$ by the heavy norm bound and $`k_0\le k`$.
* The sum of mass times projected norm over all remaining terms is at most $`V=\gamma/(8192\sqrt K)`$. Indeed light rows cost at most $`r(2+tq)e^{-2K}\sqrt k\le2^{-18}\gamma e^{-K}/\sqrt k`$ by (4) and the lower bound on $`\gamma`$. Heavy uninformative rows cost at most $`3\gamma/(2^{16}\sqrt K)`$. Remaining informative rows cost at most $`2\sqrt K N_j\theta\le2^{-16}\gamma/\sqrt K`$. These bounds sum to at most $V$ since $`e^K\ge2^{20}\cdot3\cdot2\cdot128\gt(11/4)^{20}`$ implies $`K\ge20`$.
* Divide the remaining sum by $V$. It is a convex combination of zero and the unit directions of nonzero projections, with coefficients given by mass times norm divided by $V$. For $`k_0\ge1`$, take $`k_0`$ independent samples from that combination and multiply their mean by $V$. Centering cancels cross terms, so the expected squared error is at most $`V^2/k_0`$. As $`k_0\ge k/(512K)`$ when positive, some list has error at most $`\gamma/(256\sqrt k)`$. For $`k_0=0`$, using zero costs at most $`V\le\gamma/(512\sqrt k)`$ since $`k\lt256K`$.

The combined error is below $`\gamma/(64\sqrt k)`$. The rounded list, padded with blanks, has alphabet size at most $`1+r(1+12288 k^2\sqrt K/\gamma)\le e^{5K}`$ by (4), $`4096rk/\gamma\le e^K`$ and $`k,\sqrt K\le e^K`$. The sample alphabet has size at most $`1+r\le e^K`$. Thus there are at most $`\exp(6Kk_0)`$ approximations in a common list for the fixed outside bits.

Predict each bit in reverse order by subtracting the common shift and the already recovered suffix from the approximation. Pick the nearer diagonal outcome, with ties going to one. When the true suffix is used, every wrong prediction costs at least $`\gamma/(2k)`$ in absolute error at that position. Hence at most $`k/1024`$ predictions are wrong. Their positions alone suffice, since each such prediction is flipped as it is made. Equivalently, two different strings with the same approximation disagree at a last index with the same predictor, forcing distinct mistake sets. The number of masks is at most

```math
 \sum_{m\le k/1024}\binom{k}{m}
 \le 1024^{k/1024}(1+1/1024)^k\le 2^{k/64}.
```

See [the recovery count](Recovery.lean). Including the lists gives at most $`2^{k/8}`$ good short strings, using $`\ln2\ge1/2`$. Average over outside bits **before** applying the good fraction. At least $`3/4-2^{-7k/8}\ge1/8`$ of all subsets are good and have more than $`k_0`$ counted terms. This proves the expected count, including $`k=1`$. There is no need to intersect good subsets across pairs.

## Charging the upper sets

On kept cells take $`B_\ell=\{(i,S):m_\ell G_\ell(i,S)\ge p\theta\}`$, and take the empty set on dropped cells. This is a whole upper set at every realization, even for a zero row. Let $U$ and $J$ denote its mass and hits as in (3). Two deterministic inequalities on each kept cell connect the two sampling laws. See [the charge lemmas](Charge.lean).

First, each term counted at a surviving eligible star pair has squared projected norm at least $`2^{-32}\gamma_j^2/K`$ and puts $`(i,S)`$ in $`B_\ell`$. At a fixed query and row, the sum of those squared norms across columns is at most $`4K`$ by disjointness. Summing the expected counts gives

```math
 \sum_\ell\mathbb E U(B_\ell)\ge 2^{-45}K^{-3}\mathbb E
 \sum_{\text{surviving eligible pairs}} k_j\gamma_j^2.              \qquad (7)
```

The inner sum is zero on dropped cells. The number of stars falls below $`t/3`$ with probability at most $`e^{-t/18}`$. Indeed for independent fair bits the centered exponential moment at parameter $s$ is at most $`e^{t s^2/8}`$ by the same cosh estimate, and the lower tail uses $`s=-2/3`$. Apply (6) on kept cells with enough stars, using $`t/3`$ for the positive term and at most $t$ for subtractions. Losing cells from the positive term costs at most $`e^{-t/18}+d/p`$ in mean exponential weight since $`e^{-2a_E}\le1`$. Each ineligible star pair on kept cells loses at most $`p\delta^2`$, with expected count at most $`tq d/p`$. Jensen for the full cell distribution now gives

```math
 \begin{aligned}
 \frac{\mathbb E\sum_{\text{surviving eligible pairs}}k_j\gamma_j^2}{t h\delta^2}
 &\ge \frac{e^{-2a_0}-e^{-t/18}-d/p}{192\mathrm e^5}
       -2^{-32} e^{-2a_0}-\frac1{16L^2}-\frac d p\\[0pt]
 &\ge 2^{-16} e^{-2a_0}-2(e^{-t/18}+L^{-2}+d/p).
 \end{aligned}
```

Second, every hit at a nonstar has $`m_\ell b_\ell(i,A_i,j)\ge p\theta`$ for some column. For each such selector, summing over all rows and all columns bounds the hit cost by $`\sum_j\mathbb E_E R_{ij}`$. This uses exactly the clipped nonstar definition even on bad subsets. Thus $`\sum_\ell\mathbb E J(B_\ell,A)\le tq d/(p\theta)`$. Applying (3) yields

```math
 \sum_\ell\mathbb E U(B_\ell)\le8 B+8\cdot2^{100}\frac{t r K^3 d e^{3a_0}}{p\delta^3}.
```

Combine with (7) and divide by eight. The extra error $`2^{-47}\delta^2 t h d/(pK^3)`$ is at most $`2^{-47}t r K^3 d e^{3a_0}/(p\delta^3)`$ since $`r\ge h`$, $`K\ge1`$, $`\delta\le1`$ and $`a_0\ge0`$. The leading coefficient is $`2^{-64}`$. The two remaining errors each have coefficient $`2^{-47}`$ after extracting $`\delta^2 t h/K^3`$. Taking the single larger constant in (1) covers all three errors. This proves the assigned inequality.
