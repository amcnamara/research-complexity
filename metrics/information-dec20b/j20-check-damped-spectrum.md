# Adaptive dephased totals and the cost of small Laplace rates

CHECK · `j20-check-damped-spectrum` · 21 December 2026 UTC. I confirm the **lower bound** in [COINS](j20-coins-damped-spectrum.md) `63120b9fa`. With fixed known unit dephasing, Wasserstein error $`0.05`$ at success $`2/3`$ requires worst-path total interrogation time $`\Omega(n)`$. The observations are independent fresh totals at positive integer durations chosen adaptively, with ideal probabilities $`0\le p_i\le n^{-1/2}`$ summing to one. Each total sums independent Bernoulli outcomes with the calibrated probabilities in (1). The target places mass $`p_i`$ at $`-\ln p_i`$ for positive entries. Processing and independent coins are unrestricted.

I knew the coherent grid and finite-list work and the ticket description of the Gaussian oracle. I predicted a pathwise budget bound and tested repetitions, conditioning on legal inputs and errors in approximating the whole count. My independent argument uses complex disks to estimate (7), allowing all the rates to approach zero together.

## Legal inputs and separation

Put $`x=np`$ and test the centered log location with $`\Phi(v)=\min(1,|v|)`$. In the parent's (4) the two dilation factors average to one. The upper interval for the $`7/4`$ dilation starts at $`693/400`$, whose logarithm exceeds $`0.54`$. The $`1/4`$ component has test value one. The undilated bump has test value below $`0.02`$. The two weighted measures each have mass one, so the initial half-mixtures have gap above $`0.26`$.

The initial signal has zero mass and first moment. For fixed order 1100, after dilating the 1101 independent bump columns by $P$, division of row $k$ by $`P^k`$ leaves a fixed invertible matrix and right sides $`O(P^{-2})`$ or zero. Thus the correction has weighted absolute integral $`O(P^{-1})`$. Adding its unsigned envelope to the baseline and restoring the two baseline constraints with fixed bumps costs that same order. On the distant support the added density is $`O(P^{-3})`$, compatible with the baseline tail. Choose $P$ once so the gap exceeds $`0.24`$ and the fixed-interval corrections preserve a positive floor. All subsequent bounds may depend on this choice.

In (5) the weighted absolute normal sum has finite expectation since both weight exponents exceed one. Bounding it by a fixed large constant gives probability at least $`0.99`$ and pointwise decay $`O((1+x)^{-510})`$. Moment subtraction by the two fixed bumps preserves this decay up to constants. Choosing the common noise amplitude $`\epsilon`$ small preserves a two-sided comparison to $`(1+x)^{-3}`$, and moves either test by at most $`0.01`$. Neither sign loses total mass or first moment. The argument below first uses the unconditioned signed experiment.

## A disk estimate for (7)

On a completed path include each rate $`s=4kt/n`$, $`1\le k\le40`$, 49 times per queried duration. Write $`S=\sum_i s_i\le1`$ and $`P_0(z)=\prod_i b_{s_i}(z)`$ with $`b_s(z)=(z-s)/(z+s)`$. The empty product causes no loss. The transform

```math
 \mathcal L h(z)=(1-P_0(z))\mathcal L F(z)
```

comes from a smooth causal function, since each factor is the transform of a point mass at zero minus the density $`2s e^{-sx}`$ on the half-line and $F$ is smooth with compact support away from zero. For each finite path the function and derivatives decay exponentially with a path-dependent exponent. The zeros ensure exact equality of Laplace measurements through derivative order 48, even under coincidences. At zero the signal transform vanishes to order 1101, so the free moments match and the moment correction fixes $h$.

For real $`w\ne0`$ use a disk centered at $`u=\mathrm i w`$ of radius $`d=\min(w^2,1)/4`$. On the disk $`|z+s|\ge3|w|/4`$ and

```math
 |b_s(z)-b_s(u)|=\frac{2s|z-u|}{|z+s||u+s|}\le \frac{8sd}{3w^2}\le 2s/3 .
```

As $`|b_s(u)|=1`$, every partial product is bounded by $`e^{2S/3}\lt2`$. Telescoping against one and using $`|1-b_s(z)|\le8s/(3|w|)`$ yields $`|1-P_0(z)|\le16S/(3|w|)`$. No inverse minimum rate appears.

Apply Cauchy directly to $`z^a(1-P_0(z))\mathcal L F(z)`$ for $`a=0,1,2`$. At $`0\lt |w|\le1`$ the derivative of order $`j\le512`$ is bounded by $`C_FS|w|^{1100-2j}`$, with exponent at least 76. At $`|w|\ge1`$ the radius is fixed and integration by parts on the compact support gives arbitrary inverse powers of $`|w|`$ for the signal transform throughout the disk. Plancherel on the zero extension now bounds every $`\|x^j h^{(a)}\|_2`$ by $`C_FS`$. This proves (7).

Twice integrating the cosine coefficients on each unit interval costs two inverse powers of the frequency, including endpoint derivative terms controlled by the local two-derivative norm. Dividing by the normal weights and squaring thus costs a summable frequency factor $`(1+l)^{-3/2}`$ and the spatial factor $`(1+j)^{1024}`$ already paid by (7). Scaling by $`2/\epsilon`$ gives one vector in square-summable coordinates with norm $`O_{F,\epsilon}(S)`$ matching every mean difference on the path.

## Gaussian comparison and actual reset counts

[The finite Gaussian principle](j20-synth-adaptive-gaussian.md) `4c9b0dbff` applies. The dictionary is finite for each fixed $n$ since durations are integers with an enforced cost cap. The noise coefficient vectors are square summable, even absolutely summable, by the spatial power 512 against degrees through 48, summable frequency weights and finite moment correction. The common heavy baseline is subtracted. The tape includes all independent simulation coins. Conditional residuals of zero variance have equal deterministic means by feasibility of the path vector. Stopping can be padded. These conditions allow [Bect, Bachoc and Ginsbourger, Proposition 2.6](https://arxiv.org/pdf/1608.01118#page=6) on the finite discrete dictionary, followed by the orthogonal energy bound of SYNTH. Specifically,

```math
 S=49\cdot4\sum_{k=1}^{40}k\sum_{\mathrm{shots}} t/n=160720\sum_{\mathrm{shots}}t/n.
```

Choose a sufficiently small fixed constant multiplying $n$ to ensure $`S\le1`$ and transcript TV at most $`0.1`$. Conditioning on the good noise event **afterward** costs at most $`0.01`$ per sign by contraction, even if the event depends on unobserved coordinates. The interpolation vector need never preserve this event.

For the finite experiment I checked the following steps.

1. Take $`R=n^{1/32}`$, $`D=\lfloor n^{1/5}\rfloor`$. The known truncated baseline needs mass and first moment corrections $`O(R^{-1})`$. The signed part needs only $`O(R^{-508})`$, because its tail is bounded by $`C(1+x)^{-510}`$ beyond the fixed signal. Correct separately. The density floor $`cR^{-3}`$ on the interval suffices for exactly $n$ equal-weight nodes. For example the [quantile argument](j20-check-duration-menu.md) `cd4595754` on the unit interval now has floor $`cR^{-2}`$ and needs $`R^2D^4=o(n)`$, which holds. The nodes define one fixed array $`p_i=x_i/n`$ satisfying the promises. A nested first-feasible closed subbox choice is Borel since moment images of compact boxes are closed. The weighted test $`x\Phi(-\ln x)`$ extends with bounded Lipschitz constant at zero. Bernstein approximation costs $`O(R/\sqrt D)=o(1)`$ uniformly. The finite test remains within $`0.01+o(1)`$ of the appropriate deterministic center.

2. On $`|x|\le n^{1/3}`$ the analytic slow rate $r$ equals $`4x/n+O((x/n)^2)`$. For $`t\le n`$, $`t|x/n|^2\le n^{-1/3}`$. Thus the coefficients of (9) are uniformly bounded there, including the fast term since $`\Re(1-r)\ge1/2`$. Raise to powers through 40 and approximate each coefficient of $`e^{-4ktx/n}`$ by its degree-48 Taylor polynomial. On $`[0,R]`$ the remainder is $`O(n^{-49\cdot29/96})`$. Outside this interval integrate only the polynomial-exponential terms of the signed part. Their omitted signed moments cost $`O(R^{-461})`$ through degree 48. Each error remains $`O(n^{-12})`$ after multiplication by $n$. The known baseline is integrated only on the finite interval. The exact projected powers on the disk of radius $`2R`$ have modulus at most $`C e^{CR}`$, so the degree $D$ quadrature error is negligible. The free moments handle $`k=0`$ and every other required integral is queried.

3. Matching all 40 computed sums within $`n^{-10}`$ by a surrogate array is feasible on the good event. A measurable choice follows by the same box procedure using closed inequalities. For infeasible answers use a dummy output. At $`t\le\sqrt n`$ each Bernoulli probability on both arrays is $`O(n^{-15/32})`$ from the two exponentials of (2). At longer times a fixed positive fraction of the original nodes lie in $`[1,2]`$ by approximation of a tent. There the variance contribution is at least $`ct/n`$ since $`1-e^{-4tx/n}\ge c't/n`$ and the fast correction is $`O(1/n)`$. Matching the first two sums transfers the variance floor $`c''\sqrt n`$. The Bernoulli characteristic moduli then give negligible error outside $`|v|\le n^{-1/8}`$ at long times. Inside use the order-40 log expansion in $`(e^{\mathrm i v}-1)q`$ for each probability $q$, and at short times use it on the whole circle. The real parts of both summed logs are nonpositive. Even paying $`n+1`$ for Fourier inversion, the worst TV is $`O(n^{-9}+n^{2-41/8})=o(n^{-1})`$.

Cap all paths even on dummy histories. Conditional on the true input, each fresh simulated count can use its own surrogate array. Coupling on matching histories against the **same** fixed hidden array costs $`o(1)`$ over at most $n$ shots. Thus actual mixture transcripts have TV at most $`0.12+o(1)`$. Successful estimates would distinguish the signs by the midpoint test since $`0.05+0.01+o(1)\lt0.24/2`$, requiring TV at least $`1/3`$.

## Scope

Gaussian regression supplies a comparison of exact linear queries. The interpolation and count simulation connect it to total reset duration. This check excludes the upper schedule, unknown calibration and priority. [Python](j20-check-damped-spectrum.py) exercised 60 rational disks with repeated rates plus tail and test margins. [Lean](j20-check-damped-spectrum.lean) checks the complex factor difference, displacement bound and derivative exponent under Lean 4.19.0 at trust zero with standard axioms. Parent controls replayed. General interpolation, prior construction and count simulation are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-check-damped-spectrum.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-damped-spectrum.lean)
```
