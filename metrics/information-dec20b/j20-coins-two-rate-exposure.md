# Two damping rates raise the total exposure from linear to cubic

COINS · `j20-coins-two-rate-exposure` · 21 December 2026 UTC · start `d1e920828`

## Result

**The optimal worst-path total duration is $`\Theta(n^3)`$** at line Wasserstein-1 error $`0.05`$ and success $`2/3`$ when the allowed rates are one and two. The lower bound even permits disclosing the ordered vector of rates as long as every measurement is still a single total. The upper bound uses no assignments. The [homogeneous rate-one result](j20-coins-damped-spectrum.md) `63120b9fa`, checked at [`52e8c7ece`](j20-check-damped-spectrum.md), gives $`\Theta(n)`$ in its own total-duration model. Here every duration lies in $`1,\ldots,n`$.

Use [the finite damping model](j20-coins-finite-damping.md) `818ff63f4` with perfect detection. The $n$ fixed transmissions $`0\le p_i\le n^{-1/2}`$ sum to one and $`\gamma_i\in\{1,2\}`$. Return one estimate of $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$. A fresh shot after integer duration $t$ yields the sum $`C_t`$ of independent indicators with probabilities $`q_t=(1-z(t))/2`$, where the slow rate $r$ and amplitude $w$ satisfy

```math
 r(\gamma-r)=4(\arcsin\sqrt p)^2,\quad r\lt\gamma/2,\qquad  w=\frac r{\gamma-2r},\qquad z(t)=(1+w)e^{-rt}-w e^{-(\gamma-r)t}. \qquad (1)
```

Use large enough $n$ throughout. Each choice may depend on earlier totals and independent coins. All durations including repeats count. Computation and precision are free.

## Upper bound by estimating absolute variance

Write $`v=1/\gamma`$, $`x=nr`$. Uniformly $`p=r/(4v)+O(r^2)`$, $`\max r=O(n^{-1/2})`$, $`\sum r=O(1)`$. For $`j=0,1`$ define

```math
 L_j(u)=\sum_i r_i v_i^j e^{-u x_i}.
```

They are nonincreasing with uniformly bounded total variation. At $`u=2t/n`$, $`t\ge n^{1/3}/4`$, the measurements give

```math
 \begin{aligned}  2(\mathbb E C_{2t+1}-\mathbb E C_{2t}) &= \sum_i(z_i(2t)-z_i(2t+1)) = L_0(u)+O(n^{-1/2}), \\[0pt]  2\mathbb E C_{2t}-4\mathrm{Var}(C_t) &= \sum_i(z_i(t)^2-z_i(2t)) = L_1(u)+O(n^{-1/2}).  \end{aligned} \qquad (2)
```

The fast terms are exponentially small. For the slow terms use $`(1+w)(1-e^{-r})=r+O(r^2)`$ and $`(1+w)^2-(1+w)=rv+O(r^2)`$. This is why the second observable must be estimated to small absolute error.

Fix $`0\lt h\lt1/4`$ and take a geometric grid of $u$ from $`u_0=n^{-2/3}`$ to $`1/2`$ with log step $h$, including both endpoints. Use the nearest integer $t$ to $`nu/2`$. Rounding changes the transforms by $`O(n^{-1/2})`$ since $`\max x=O(\sqrt n)`$. Approximate by left-constant values on the log grid. For exact values the integrated absolute error against $`du/u`$ is $`O(h)`$ by monotonicity.

For a constant $`M\ge1`$, take $`\lceil M t^2/u`$ independent repetitions of each of the two means and that many independent **pairs** at $t$ for variance. The variance estimator averages half the squared difference within a pair. Each count variance at these times is $`O(t)`$ by (1), since $`q_t\le(1-e^{-rt})/2`$. Its centered fourth moment is $`O(t^2)`$ by expanding a sum of independent centered bits. Consequently the expected absolute estimation error in each line of (2) is $`O(\sqrt{u/M})`$ before bias. Integrated in log coordinates this costs $`O(M^{-1/2})`$, uniformly for the displayed spacings, by the geometric sum. Total duration including pairs is

```math
 O\left(\sum_{u\text{ on grid}} (t+Mt^3/u)\right)  = O_{M,h}(n^3). \qquad (3)
```

We record why arbitrarily small fixed integrated error suffices. For any sequence of two admissible arrays with differences $`F_j=\Delta L_j`$ satisfying $`\int_{u_0}^{1/2}|F_j(u)|\,du/u\to0`$ for both $j$, their spectrum distance tends to zero. The $`F_j`$ are uniformly bounded analytic functions on the open right half-plane. By normal families and the identity theorem every subsequential compact limit is zero, so the same integral tends to zero up to any fixed upper endpoint. The root-weighted Laplace differences separated by rate one and rate two are respectively $`2F_1-F_0`$ and $`2(F_0-F_1)`$.

Move log atoms to $`-\ln(r/(4v))`$ at cost $`O(n^{-1/2})`$, retaining the true weights. Integrate the absolute difference of the resulting cumulative probabilities at threshold $`\ln(ns)`$ against $`ds/s`$. Equivalently use the indicators $`\mathbf1_{\{snr/(4v)\le1\}}`$. Below $`u_0`$ the difference is zero, and beyond fixed $B$ the integral is $`O(1/B)`$ since each included weight is $`O(1/(ns))`$. In between, replacing weights by $`r/(4v)`$ costs $`O_B(n^{-1/2}\ln n)`$. As in [the integrated comparison (5)](j20-coins-finite-damping.md), smooth the step over log width $`\epsilon`$ at cost $`O(\epsilon)`$. For each rate separately, write the resulting summand as $r$ times a smooth function of $`y=e^{-snr}`$ vanishing near zero. Its degree $b$ Bernstein approximation has no constant term and pointwise error $`O_\epsilon(y(1-y)/b)`$. This integrates at cost $`O_\epsilon(1/b)`$ by scaling. Each remaining monomial difference integrates to zero in the limit by the rate-separated bounds through $`bB`$. Taking $B$ large, $`\epsilon`$ small and then $b$ large proves the implication.

By contradiction along a sequence, some fixed positive integrated tolerance for the two differences therefore suffices for distance $`0.05`$ for all large $n$. Fit an admissible pair of lists of transmissions and damping rates minimizing the sum of the two integrated absolute deviations from the estimates. This is possible by compactness and finite data. The true list is feasible. Choose $h$ small and then $M$ large so that by Markov the sum of integrated errors for the true list is below half the tolerance with probability at least $`2/3`$. The biases in (2) and rounding integrate to $`o(1)`$. This proves the fixed-constant upper bound.

## Lower bound construction

At a node $x$ use slow rate $`r=x/n`$ and ideal transmission

```math
 p(x,\gamma)=\sin^2\left(\tfrac12\sqrt{(x/n)(\gamma-x/n)}\right).
```

All nodes stay in a fixed compact subinterval of the positive axis. We build two lists, first minus second denoted by $`\Delta`$. Write $`N=\lfloor n/400\rfloor`$ and $`a=N/n`$. The principal nodes and signed multiplicities are

```math
 x=(4,16,64),\qquad c=(64,-20,1),\qquad  \sum_i c_i x_i=\sum_i c_i x_i^2=0. \qquad (4)
```

Give each node $`N|c_i|`$ copies in both lists. In the first, assign damping two at positive signs and one at negative signs. In the second reverse these assignments. Add $`45N`$ zero transmissions in both lists, labeled with rate one in the first and two in the second, so the rate histograms agree. A reordering gives the same disclosed damping vector. For analysis the principal nodes are paired by $x$, since only total counts are observed.

In addition, for each interval $`[l,u]`$ between successive principal nodes use $N$ midpoint nodes of damping one in the second list. In the first list shift every such node by $`h(u-l)/N`$, with $`h=-128a`$ on the first interval and $`h=32a`$ on the second. All shifted nodes remain in their cells. These shifts satisfy, for any function $f$,

```math
 \sum_{[l,u]} h(f(u)-f(l))=\frac a2\sum_i c_i x_i f(x_i). \qquad (5)
```

In particular the sum of actual node shifts vanishes by taking $`f(x)=x`$. For a twice differentiable function the sum of its changes on the midpoint nodes differs from (5) by $`O(\|f''\|_\infty/n)`$, by integrating the first derivative on each cell.

### Unit normalization and a fixed separation

The principal total transmission tends to $`(1/400)(3/2)(640)/4=0.6`$ on both sides. The two interval groups contribute $`(10+40)/(4\cdot400)`$ in the limit. The difference of combined transmissions is $`O(n^{-2})`$. Indeed expand $`p(x,\gamma)`$ in $`x/n`$ through second order. At the principal nodes both orders cancel by (4). On the intervals the linear difference vanishes and the higher terms contribute $`O(n^{-2})`$ by bounded total node displacement.

Use one extra site of damping one, with transmission $`1/n`$ on the side with larger mass and $`1/n`$ plus that mass difference in absolute value on the other side. Divide the remaining common mass equally among the $`n-132N-1`$ remaining sites, all of damping one. Thus both lists have unit transmission mass, and every positive transmission is comparable to $`1/n`$. In particular they obey the cap. The common sites alone number more than $`0.65n`$ for large $n$.

Translate log locations by $`-\ln n`$. The principal sites converge to locations $`-\ln y`$ for $`y=1,2,4,8,16,32`$. Prescribe a test with value $`0.3`$ at each first-list location and $`-0.3`$ at each second-list location. Linear interpolation and constant extension give a bounded one-Lipschitz test since adjacent spacing is $`\ln2`$. The shifted interval locations differ by $`O(1/n)`$ per paired site and their weights differ in total absolute sum by $`O(1/n)`$. Together with the common and extra sites they contribute a vanishing difference. The test separates the two spectra by $`0.36+o(1)`$.

### Matching means while keeping the second powers close

For a fixed $`1\le t\le n`$ put $`s=t/n`$. Write $q_i$ for the second list's probabilities and $`q_i+\delta_i`$ for the first, pairing as above and leaving out the zero sites. We claim

```math
 \begin{aligned}  q_i,\ q_i+\delta_i &\asymp s,\qquad q_i,\ q_i+\delta_i\le1/2,\qquad |\delta_i|\le C/n, \\[0pt]  \mu=\sum_i\delta_i&=O(t/n^2),\qquad  P_2=\sum_i\big((q_i+\delta_i)^2-q_i^2\big)=O(t^2/n^2).  \end{aligned} \qquad (6)
```

The size bounds follow from integrating $`q'_u=r(\gamma-r)e^{-ru}(1-e^{-(\gamma-2r)u})/(2(\gamma-2r))`$ on the last half of the duration for the lower bound, and from (1) for the upper. All positive sites have $`nr`$ bounded above and below by positive constants. For the main and interval sites decompose

```math
 q_t(x,\gamma)=\tfrac12(1-e^{-s x})+D_\gamma(x),\qquad  D_\gamma(x)=-\frac{x}{2n\gamma}(e^{-s x}-e^{-\gamma t})+O(n^{-2}).
```

This follows from (1) since $`t e^{-(\gamma-x/n)t}`$ is bounded. Also $`D_\gamma=O(1/n)`$ and, with $`d_\gamma=-(1-e^{-\gamma t})/(2\gamma)`$,

```math
 D_\gamma(x)=d_\gamma x/n+O(t/n^2),\qquad  D_\gamma'(x)=d_\gamma/n+O(t/n^2)
```

by differentiating the exact expression in (1), here with respect to $x$. Thus paired differences are $`O(1/n)`$ at the principal sites, and $`O(t/n^2)`$ on the intervals and extra site, for which the difference in $`nr`$ is $`O(1/n)`$.

At the principal nodes the mean difference from $D$ is $`(a/4)\sum_i c_i x_i e^{-s x_i}+O(t/n^2)`$. To see the required precision, subtract the displayed leading formula for $D$ from its exact expression. The prefactor remainder has leading quadratic $`-x^2/(n^2\gamma^2)`$ times $`1-e^{-\gamma t}`$. The fast exponential change adds $`x^2t e^{-\gamma t}/(2n^2\gamma)`$. The remaining terms are $`O(t/n^3)`$ per site, using $`1-e^{-s x}=O(t/n)`$ and bounded $`t^2 e^{-(\gamma-x/n)t}`$. Both quadratic coefficients cancel by (4), as do the linear fast terms. On the two intervals the contributions from $D$ differ by $`O(t/n^2)`$ since the linear shifts sum to zero. By (5) the interval changes in the first term $`(1-e^{-s x})/2`$ cancel the displayed principal mean up to $`O(s^2/n)`$. This proves the mean estimate in (6).

For the principal second powers, the square of the rate-independent first term cancels exactly. In the cross term and $`D_\gamma^2`$ replace the first term by $`t x/(2n)`$ and $D$ by $`d_\gamma x/n`$. The cost per site is $`O(t^2/n^3)`$ by the displayed error bounds. All resulting rate-dependent terms are quadratic in $x$ and vanish in the difference by (4). The other sites together contribute $`O(t^2/n^2)`$ by their paired differences and probability sizes. This proves (6).

## Smoothing the count difference

We prove a one-shot chi-squared bound. Identify a signed law with its probability generating polynomial in $z$, put $`X=z-1`$ and use

```math
 P=\prod_i(1+q_iX),\qquad  \|F\|_P^2=\sum_k [z^k]F\, [z^k]F / [z^k]P,\qquad  K_A=X^{|A|}\prod_{i\notin A}(1+q_i X).
```

The norm sums over the common count support. Denote the many identical common Bernoulli probabilities by $b$. Let $I$ consist of the $`87N+1`$ potentially changing sites.

### A weighted difference bound

If $`|A|=d\le |I|+2`$, then

```math
 \|K_A\|_P\le (C d/t)^{d/2} \quad(d\ge1). \qquad (7)
```

Indeed replace the factors indexed by $A$ in the denominator law by Bernoulli factors of parameter $b$. By (6) the old law dominates this replacement pointwise times $`c^d`$, for fixed $`c\gt0`$, by comparison of each success and failure probability. At least $`0.4n`$ original common sites remain untouched. Combine these with the replaced sites into an iid group of size $l$. Convolution with all other sites contracts the weighted norm by Cauchy–Schwarz. On this group the numerator is $`X^d(1+bX)^{l-d}`$. Its squared norm against $`(1+bX)^l`$ is

```math
 \left(\binom ld [b(1-b)]^d\right)^{-1}.
```

For a direct proof average products of $d$ distinct scores $`(Y_i-b)/(b(1-b))`$ over all $d$-subsets of independent Bernoulli bits. The average is symmetric, hence a function of the count, and multiplying by the law gives the stated numerator by generating functions. Different score products are orthogonal, giving the formula. This is the binomial orthogonality underlying [Roos, Section 1, Krawtchouk expansion](https://www.math.uni-trier.de/~roos/bin57.pdf#page=1). Since $`\binom ld\ge(l/d)^d`$ and $`b(1-b)\ge c' t/n`$, we get (7).

### Keeping both cancellations

The first law minus the second is exactly

```math
 P'-P=\sum_{\emptyset\ne A\subset I}\delta_A K_A,\qquad  \delta_A=\prod_{i\in A}\delta_i.
```

Write $`K_d^0`$ when $d$ common indices are removed. For $`i\in A`$ and a fresh common index $j$,

```math
 K_A=K_{(A\setminus\{i\})\cup\{j\}}+(b-q_i)K_{A\cup\{j\}}.
```

Telescope over the original $d$ removed sites, then do the same on each first-order correction to replace its remaining noncommon deletions. This gives

```math
 K_A=K_d^0+\sum_{i\in A}(b-q_i)K_{d+1}^0+R_A,\qquad  \|R_A\|_P\le C d^2 s^2 (C(d+2)/t)^{(d+2)/2}. \qquad (8)
```

There are at most $`d^2`$ second-order terms with two factors bounded by $`Cs`$. There are always enough common sites. By $`\sum|\delta_i|\le C`$, $`\sum_{|A|=d}|\delta_A|\le C^d/d!`$. Thus the summed remainder in norm is $`O(s^2 t^{-3/2})`$ for $`t\ge1`$. Here and below factorials dominate $`C^d(d+2)^{(d+2)/2}`$ times any fixed polynomial in $d$.

Write $`e_d=\sum_{|A|=d}\delta_A`$, and $`e_d^{(-i)}`$ for the sum excluding index $i$. The coefficients of $`K_1^0,K_2^0`$ after (8) are

```math
 \mu,\qquad e_2+\sum_i(b-q_i)\delta_i=b\mu+(\mu^2-P_2)/2.
```

They are $`O(t/n^2)`$ and $`O(t^2/n^2)`$ by (6). It matters here that the square sum of the individual perturbations cancels.

For $`k\ge1`$,

```math
 |e_k|,\ |e_k^{(-i)}|\le \frac{k C^k}{n\, k!}.
```

Indeed sum over the last index first in the ordered expansion over distinct indices. Its available signed sum is at most $`|\mu|+k\max|\delta_i|\le Ck/n`$, and the other indices cost at most $`C^{k-1}`$. Now for $`d\ge3`$,

```math
 d e_d =\mu e_{d-1}-\sum_i\delta_i^2 e_{d-2}^{(-i)} .
```

Since $`\sum_i\delta_i^2=O(1/n)`$, this bounds $`|e_d|`$ by $`C^d d^2/(n^2 d!)`$ after increasing $C$. The remaining first-order coefficients from (8), for $`d\ge2`$, satisfy

```math
 \left|\sum_i(b-q_i)\delta_i e_{d-1}^{(-i)}\right|  \le \frac{C^d d^2 s}{n\,d!}.
```

Using (7) to sum gives the bound

```math
 \|P'-P\|_P  \le C\left(\frac{t}{n^2\sqrt t}+\frac{t^2}{n^2 t}  +\left(s^2+n^{-2}+s/n\right)t^{-3/2}\right)  \le C'\frac{t}{n^2}. \qquad (9)
```

In particular the one-shot chi-squared divergence is $`O(t^2/n^4)\le O(t/n^3)`$ since $`t\le n`$.

## Adaptive lower bound and status

Relative entropy in nats is bounded by chi-squared divergence. Condition on the common independent tape and pad after stopping with identical dummy outcomes. At each history the same duration is chosen under the two alternatives. By the chain rule, transcript relative entropy is at most $`CT/n^3`$ for a worst-path sum of durations $T$. Success at radius $`0.05`$ on both arrays would force TV at least $`1/3`$ by their fixed separation. Pinsker therefore gives $`T=\Omega(n^3)`$.

[Celardo et al., IV.A (10)](https://arxiv.org/pdf/1111.5443#page=4) give the forward dephasing term. The [finite-rate proof](j20-coins-finite-damping.md) `818ff63f4` gives polynomial identifiability via aligned moments without this exposure bound. The [calibrated converse](j20-check-damped-spectrum.md) `52e8c7ece` is linear. The present lower bound combines the changes of sites between the principal nodes, cancellation of the first two coefficients in (8), and binomial smoothing relative to the actual second list. The upper bound prices the two absolute moment estimates. This concerns aggregate access only and does not identify an optimal procedure for site-resolved data. No matching cost result was located in the targeted search. Priority and independent verification are open.

[Python](j20-coins-two-rate-exposure.py) checks 408 exact weighted norms, 1,872 deleted-factor replacements and 28 numerical controls for the principal nodes and intervals. [Lean](j20-coins-two-rate-exposure.lean) checks six algebraic steps, including (4), (5), the deleted-factor identity and the combined second coefficient, at trust zero with standard axioms. The uniform estimates, statistical proof and exposure conclusion are by hand.
