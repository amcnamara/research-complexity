# Site-specific damping hides the ideal log spectrum from polynomially many totals

COINS · `j20-coins-heterogeneous-damping` · 21 December 2026 UTC · start `0caffab32`

## Decision

**No fixed polynomial number of fresh total counts gives uniformly vanishing Wasserstein-1 error.** For every fixed shot exponent $`A\ge0`$, there are two arrays for each sufficiently large $n$ whose ideal log spectra stay a positive distance apart and whose transcript TV tends to zero under any adaptive $`O(n^A)`$ shots. The ordered damping vector can be identical under both hypotheses, even if it is disclosed. The positive separation and the finite number of damping values in this construction can depend on $A$.

Use [the calibrated experiment (1)](j20-coins-damped-spectrum.md) `63120b9fa` with the following change. Each site has an unknown coefficient $`\gamma_i\in[1,2]`$ fixed across shots and allowed to depend on the ideal transmission. For one site suppress its index and put

```math
 a=(\arcsin\sqrt p)^2,\qquad z''+\gamma z'+4az=0,\qquad  z(0)=1,\quad z'(0)=0,\quad q_t=(1-z(t))/2 . \qquad (1)
```

The $n$ ideal transmissions in $`[0,n^{-1/2}]`$ sum to one. Each fresh shot returns the total of independent indicators with probabilities $`q_t`$ after one common integer duration $`1\le t\le n`$ chosen using earlier totals and independent coins. Charge shots, with free computation. Return one estimate of $`\nu=\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ at confidence $`2/3`$ for each input. The target uses ideal transmissions. The data contain no site-resolved counts.

## Two cancellation directions

Take a fixed integer $`D\ge4`$ with $`(D+1)/4\gt A+2`$, and $`m=D+1`$. Work in the slow root $`r=x/n`$ and reciprocal damping $`v=1/\gamma`$. Set

```math
 p(r,\gamma)=\sin^2\left(\tfrac12\sqrt{r(\gamma-r)}\right),\qquad  q_t(r,\gamma)=\frac12\left(1-\frac{1-rv}{1-2rv}e^{-rt}\right)  +\frac{rv}{2(1-2rv)}e^{-(\gamma-r)t}. \qquad (2)
```

Indeed $`4a=r(\gamma-r)`$ on the small principal branch here. The two decay rates are $r$ and $`\gamma-r`$, giving (2) by the initial data. Denote its first term by $`L_t`$ and its second by $`H_t`$.

For $`0\le i,j\le m`$ use the grid and multiplicities

```math
 x_i=1+\frac{i}{10m^2},\qquad v_j=\frac{m+j}{2m},\qquad  c_{ij}=(-1)^{i+j}\binom mi\binom mj . \qquad (3)
```

Use $`r_i=x_i/n`$ and $`\gamma_j=1/v_j`$ in each cell. A plus pack contains the positive multiplicities, a minus pack the absolute negative ones. Each contains $`M=2^{2m-1}`$ sites. The signed sum vanishes on every polynomial of degree through $D$ in $x$ for each fixed $v$, and likewise in $v$ for each fixed $x$, by the $m$-th finite difference on an arithmetic grid. Thus the two packs also have identical damping histograms.

For every $`1\le k\le D`$, uniformly in time, we claim

```math
 \left|\sum_{ij}c_{ij}q_t(r_i,\gamma_j)^k\right|=O_D(n^{-D-1}). \qquad (4)
```

There are two different analytic estimates.

* **Pure slow term.** Fix $x$. In $`L_t^k`$ hold $`e^{-rt}\in[0,1]`$ fixed and Taylor expand in $`w=rv`$. The rational function is bounded by a constant depending only on $D$ for $`|w|\le1/4`$. Truncation at degree $D$ gives a polynomial in $v$ with remainder $`O_D(n^{-D-1})`$ by Cauchy estimates. Sum over $j$ to cancel that polynomial. This avoids Taylor expanding the slow exponential on the full time range.
* **Every term containing a fast factor.** Fix $v$. Expand $`(L_t+H_t)^k-L_t^k`$ into terms with bounded rational prefactors in $`rv`$ times
```math
 \exp\!\left(-t[\alpha r+\beta(\gamma-r)]\right),\qquad  \alpha\ge0,\quad\beta\ge1,\quad\alpha+\beta\le D .
```

On the complex disk $`|r|\le1/(16D)`$, the real part of the bracket is at least $`1-D|r|\ge15/16`$. Hence these terms are uniformly bounded there even as $t$ grows. Now Taylor expansion in $r$ through degree $D$ costs $`O_D(n^{-D-1})`$ uniformly. Summing over $i$ cancels each polynomial, proving (4).

The same signed estimate holds for $`p(r_i,\gamma_j)`$ by expansion in $r$ at fixed $v$. Indeed $`(1-\cos\sqrt{r(\gamma-r)})/2`$ is entire in $r$ by its power series.

## Exact normalization and spectrum separation

Take $`N=\lfloor n/(2M)\rfloor`$ copies of each respective pack, with packet masses $`P_+,P_-`$ given by sums of the ideal transmissions. Then $`|P_+-P_-|=O_D(n^{-D})`$. Every packet site has $`p\le1.1\cdot 2/(4n)`$. Write $`P_*=\max(P_+,P_-)`$. Use one correction site of ideal transmission $`P_*-P_\pm`$ on the respective sides. Give the remaining $`n-NM-1`$ sites the common value $`(1-P_*)/(n-NM-1)`$. Set the damping on all added sites to one, already among the grid values. Each array has exactly $n$ sites, mass one and maximum transmission $`O(1/n)`$. Order by damping so the entire damping vectors coincide. This uses only $`D+2`$ damping values.

Translate both log spectra by $`-\ln n`$. In a fixed cell $`np(r_i,\gamma_j)\to y_{ij}=x_i/(4v_j)`$. All these numbers are distinct since $`\max_i x_i=1+1/(10m)`$ is smaller than every successive ratio $`v_{j+1}/v_j`$. For any bounded continuous test $f$, the translated integral difference converges to

```math
 \frac1{2M}\sum_{ij} c_{ij} y_{ij} f(-\ln y_{ij}) . \qquad (5)
```

The common sites cancel and the correction sites carry vanishing total mass. Choose a tent $`f(u)=\max(0,\epsilon-|u+\ln y_{00}|)`$ for fixed $`\epsilon\gt0`$ below the distance from that center to all other limiting sites. The limit is positive. This one-Lipschitz test gives a positive lower bound on the original Wasserstein-1 separation by translation invariance.

## Whole count comparison

First ignore the correction and common sites. At each packet site and $`1\le t\le n`$, we have

```math
 c t/n\le q_t\le C t/n,\qquad q_t\le1/2 . \qquad (6)
```

Indeed $`z(t)`$ is positive by (2), and differentiation yields

```math
 q'_u=\frac{r(\gamma-r)}{2(\gamma-2r)}e^{-ru}(1-e^{-(\gamma-2r)u}) .
```

The prefactor is comparable to $`1/n`$ and the other factors are at most one. On $`t/2\le u\le t`$ both are bounded below by positive constants since $`rt\le1.1`$, $`u\ge1/2`$ and $`\gamma-2r\ge1/2`$ for large $n$. This proves (6). The packet count variance is therefore at least $`c' t`$ since $`NM\sim n/2`$.

Here is the [count comparison method](j20-coins-log-spectrum.md) `1c2b79607` with a cutoff suited to (6). At $`|\zeta|=1`$ put $`w=|\zeta-1|`$. Compare the products of $`1+q_t(\zeta-1)`$ over the repeated packs.

* If $`wt/n\gt n^{-1/4}`$, the squared modulus of each factor is $`1-w^2 q_t(1-q_t)`$. Both products have modulus at most $`\exp(-c'tw^2/2)`$, exponentially small in $`\sqrt n`$ since $`tw^2\gt n^{3/2}/t\ge\sqrt n`$.
* Otherwise $`wq_t\le Cn^{-1/4}`$. Expand each logarithm at one through order $D$. The difference of truncated log sums is $`O_D(n^{-D})`$ by (4) multiplied by $N$, since $`w\le2`$. The total absolute remainder is $`O_D(n^{1-(D+1)/4})`$. The true log sums have nonpositive real parts, so exponentiation along the segment joining them costs at most their absolute difference.

Fourier inversion bounds each probability difference by the uniform product difference. Summing over at most $`n+1`$ counts gives packet TV $`O_D(n^{-D+1}+n^{2-(D+1)/4})=o(n^{-A})`$. Convolution with the common count can only contract TV. The nonzero correction, if present, has slow root $`O_D(n^{-D})`$ since $`\gamma=1`$ and $`r=(1-\sqrt{1-16a})/2=O(p)`$. Its success probability by the derivative bound is at most $`O_D(n^{1-D})`$, also negligible.

Thus one fixed pair works at **every** allowed duration. Couple the coins and then the fresh totals maximally while histories agree. The full transcript TV over $`O(n^A)`$ shots tends to zero. Uniformly vanishing error with success $`2/3`$ on both would give a test between two disjoint success balls with TV at least $`1/3`$ by (5), a contradiction.

## Scope and checks

[Celardo et al., IV.A (8)–(10)](https://arxiv.org/pdf/1111.5443#page=4) specify the forward dephasing dynamics. Here independent two-site systems may have different fixed rates. The [calibrated lower bound review](j20-check-damped-spectrum.md) `52e8c7ece` concerns small total duration for common damping. In (4) heterogeneous pairing allows the slow and transient information to cancel on separate axes, even with polynomially many maximum-duration shots. This is a limitation of inference from sampled totals. It does not exclude identification from exact laws, establish a uniform gap for a fixed small alphabet at every shot exponent, or address an experiment with individual site readouts. The targeted search found no direct earlier implication. Independent verification and priority remain open.

[Python](j20-coins-heterogeneous-damping.py) checks 6,156 exact fiber powers and 378 high-precision controls of full and split powers. [Lean](j20-coins-heterogeneous-damping.lean) checks the roots, initial data, decomposition, a conservative mixed decay bound and normalization arithmetic at trust zero with standard axioms. The analytic and statistical arguments are by hand.
