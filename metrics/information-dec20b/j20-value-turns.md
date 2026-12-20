# The width needed for a count alarm to reveal hidden blocks

**VALUE · j20-value-turns · 20 December 2026 · starting `d53b9ee31`.** A count alarm must cover order $`\sqrt{n/\log n}`$ central levels to guarantee efficient learning for arbitrary count weights. The criterion below covers a fixed number of monotone pieces with arbitrary jump heights and noise. It extends the [monotone criterion at `8bec9e375`](j20-value-count-bit.md) and uses the [hidden permutation construction at `1779787cb`](j20-value-hidden-count.md). All error guarantees concern the entire word.

## A criterion with a matching obstruction

Fix $`d\ge2`$. There are $`N=dn`$ labeled bits in $n$ hidden blocks of size $d$. A word is uniform given its count $K$ of all-one blocks. The count probabilities $`p_k`$ are arbitrary and unknown. Each independent training observation gives the full word and one bit $T$ of conditional mean $`g_n(K)`$, with the known channel fixed before sampling. Assume $`g_n`$ is monotone on each of at most $J$ consecutive intervals for a fixed $J$. There is no observed block index.

Write $`q=2^{-d}`$, $`m=n-1`$, $`b=\sqrt{n\ln n}`$ and $`r=\sqrt{n/\ln n}`$. Require constants $`C,D,c\gt0`$ such that for all sufficiently large $n$ and **every** $`a\in[0,1]`$,

```math
\#\{0\le k\le m:\ |k-mq|\le Cb,\quad |g_n(k)-a|\ge n^{-D}\}
\ \ge c r . \qquad (1)
```

This counts levels, independently of their actual probabilities.

- Under (1) a polynomial number of bounded statistical queries at inverse polynomial tolerance suffices. With samples, polynomial bit time and $`O(n\log n)`$ bits of one-pass training memory suffice at fixed accuracy and confidence. The learner can fit the **joint** law of the word and bit.
- If (1) fails, along a subsequence polynomially many words require $`\omega(n\log^2 n)`$ bits in one pass even with unbounded work per word. Inverse polynomial tolerance requires $`\exp(\Omega(n\log n))`$ bounded queries, even allowing a batch of $`c_d n\log n`$ observations per query for small $`c_d\gt0`$. These lower bounds apply already to word TV $`1/16`$ with success $`3/4`$, even with the count probabilities supplied. They require no bound on turns.

For example take an interval centered within $`O(b)`$ of $`mq`$, of width $`o(b)`$, with an inverse polynomial difference between its two reading probabilities inside and outside. The threshold width is $`\Omega(r)`$. Below it a hidden assignment can avoid the entire alarm. One exact central level can be avoided by opposite parity. For a monotone channel, variation in the earlier criterion gives (1) by enlarging the band on both sides. Unrestricted sample complexity at fixed error remains $`\Theta_d(n\log n)`$ for every channel by [`8bec9e375`](j20-value-count-bit.md#samples-inference-and-reuse).

## If all pair differences are small

Write $H$ for total ones, $`M=\mathbb E[(n-K)/n]`$. The case $`M=0`$ is the all-one word. Otherwise define $`\nu_k=(n-k)p_k/(nM)`$ on $`0,\ldots,m`$. Below, $`g=g_n`$ and $`\rho`$ stands for either $`\nu`$ or the subprobability $`g\nu`$. For each $`j=0,\ldots,m-1`$ let $`H_j`$ be the sum of

- $d$ and an independent $`\mathrm{Bin}(d-2,1/2)`$ variable,
- $`dj`$ and the number of ones in $`n-2-j`$ independent uniform nonfull blocks.

For a weight $f$ put $`F_j=\mathbb E f(H_j)`$ and

```math
L_f(k)=(1-q)(k/m)F_{k-1}-q(1-k/m)F_k . \qquad (2)
```

Use $`F_{-1}=F_0`$, $`F_m=F_{m-1}`$ where the coefficient vanishes. The statistic is a pair's two-zero indicator times $`f(H)`$, additionally multiplied by $T$ for $`\rho=g\nu`$. Its same-block mean minus its different-block mean is $`M\sum_k\rho_k L_f(k)/(4(1-q)^2)`$ by [the swap of `dfd652d02`](j20-value-hidden-count-inference.md#a-swap-identity) and [`8bec9e375` (2)](j20-value-count-bit.md#four-measurements-of-each-pair). Multiplying by $T$ replaces the mass at each true count by its product with $`g(k)`$ before swapping.

**Claim.** Under (1), for some fixed $P$ depending only on $`d,J,C,D,c`$, the maximum of $`|\sum_k\rho_k L_f(k)|`$ over both measures and all singleton weights $`f(H)=1_{\{H=h\}}`$ is at least $`n^{-P}`$ for all large $n$.

Otherwise choose increasing sizes and examples where this maximum decays faster than every inverse power. Call such errors negligible. By linearity the drift sum is negligible for every weight of polynomial supremum, uniformly for a fixed polynomial bound, including complex weights. We prove two consequences.

1. For every fixed integer $`j\ge0`$, $`\sum_k (\rho_k-\|\rho\|_1\beta_k)k^j`$ is negligible for $`\beta=\mathrm{Bin}(m,q)`$.
2. For any fixed $`\eta\gt0`$, every interval of $`\eta r`$ consecutive levels in the central band of (1) has $`\nu`$ mass bounded below by an inverse polynomial.

### Bounding the tails before transforming

For any sufficiently large **fixed** $B$ and sign $`s=\pm1`$ use

```math
f(H)=\min\{1,\exp((B/r)[s(H-N/2)-10d^2 B b])\}.
```

Neighboring $`H_j`$ may be coupled at distance at most $d$ by filling one nonfull block. Thus $`|F_{k-1}-F_k|\le 2dB F_k/r`$ for large $n$. Writing (2) as $`(k/m-q)F_k+(1-q)(k/m)(F_{k-1}-F_k)`$ gives

```math
s L_f(k)\ge (d B/r)F_k\quad \text{if } s(k-mq)\ge3dB b .
```

The means satisfy $`\mathbb E H_j=N/2+\kappa(j-mq)+O_d(1)`$, $`\kappa=d/(2(1-q))`$. On the remaining side $`s(k-mq)\lt3dB b`$, both relevant signed means relative to $`N/2`$ are at most $`4d^2 B b`$. The exponential moment bound for independent variables with ranges at most $d$ gives both $F$ values at most

```math
\exp(-6d^2B^2 b/r+nd^2 B^2/(8r^2))\le n^{-5d^2 B^2}.
```

For $`s(k-mq)\ge T_0 B b`$, $`T_0=40d^2`$, concentration around the same means gives $`F_k\ge1/2`$. The negligible drift and both signs therefore imply

```math
\nu\{|K-mq|\gt T_0 B b\}\le n^{-3B^2}. \qquad (3)
```

### The binomial transform on a complex disk

Fix any constants $`A,P_0\ge1`$. Restrict $`\rho`$ to $`|k-mq|\le T_0 B b`$ without normalizing, denoting this measure by $`\rho^*`$. Choose $B$ sufficiently large depending on $`A,P_0,d`$. With $`Z_\mu(z)=\sum_k\mu_k e^{z(k-mq)}`$ we show

```math
\sup_{|z|\le A/r}|Z_{\rho^*}(z)-\|\rho\|_1 Z_\beta(z)|\le n^{-P_0}. \qquad (4)
```

Let $`R(v)=\mathbb E e^{vJ_0}`$ for the number $`J_0`$ of ones in a uniform nonfull block. Use the analytic inverse near zero of $`z=dv-\log R(v)`$, whose derivative in $v$ at zero is $`\kappa\gt0`$. Thus $`|v|\le O_d(A/r)`$. For $`f(H)=e^{v(H-N/2)}`$ the transform factors exactly as

```math
F_j=W(v)e^{z(j-mq)},\quad
W(v)=e^{v(d-N/2)}((1+e^v)/2)^{d-2} R(v)^{n-2} e^{mq z}.
```

Both $W$ and its reciprocal have modulus at most $`n^{O_d(A^2)}`$. The logarithm at zero vanishes, its first derivative is $`O_d(1)`$ by centering, and its second derivative is $`O_d(n)`$ in a fixed neighborhood.

To justify using this unbounded test, first set it to zero outside $`|H-N/2|\le 4d T_0 B b`$. The supremum becomes $`n^{O_d(AB)}`$. The drift is negligible and deleting the count tail costs at most $`n^{-3B^2+O_d(AB)}`$ by (3). For each retained count, the probability that either relevant Hamming variable exceeds the cutoff in absolute deviation is at most $`4n^{-8T_0^2B^2}`$ by Hoeffding. The second moment of the uncut modulus is at most $`n^{O_d(AB+A^2)}`$ by the same exponential moment bound. Cauchy–Schwarz thus permits restoring the uncut weight on retained counts with error below $`n^{-2B^2}`$ for large enough $B$. This truncation avoids using the real exponential tilt on arbitrary distant count masses.

Divide the drift by $W$ and multiply by $`e^z`$. Setting $`Y=Z_{\rho^*}`$, we have uniformly

```math
(1-q+qe^z)Y'(z)/m+q(1-q)(1-e^z)Y(z)=O(n^{-B^2}).
```

The left side vanishes identically for $`Z=Z_\beta=e^{-mqz}(1-q+qe^z)^m`$. Both $Z$ and its reciprocal are bounded by $`n^{O_d(A^2)}`$ by centering. Subtract the two equations after cross multiplication and divide by $`Z^2`$ to bound $`|(Y/Z)'|\le n^{-B^2+1+O_d(A^2)}`$. Integrate along straight segments from zero, using (3) at zero. This proves (4).

Cauchy's derivative estimate at zero for any fixed order loses only a polynomial factor. Expanding ordinary powers about $`mq`$, then restoring the omitted moments by (3), gives consequence 1 since $`P_0`$ can be arbitrarily large. The transforms and constants here establish separation. None are numerical inputs to the pair tests.

### Seeing short intervals even near the edge of the band

Take an integer midpoint $j$ in the interval from consequence 2, and choose $`h=\eta/4`$ so that $`|k-j|\le hr`$ lies inside it for large $n$. Set

```math
\lambda=\log\frac{j(1-q)}{(m-j)q},\qquad
\mu^\lambda_k=\mu_k e^{\lambda(k-mq)}/Z_\beta(\lambda).
```

Here $`|\lambda|=O_{d,C}(1/r)`$, $`Z_\beta(\lambda)\ge1`$ by Jensen, and $`\beta^\lambda=\mathrm{Bin}(m,j/m)`$. Use the following explicit band-limited lower bound for the interval, in the spirit of [Gonçalves v1, (1.1)–(1.2)](https://arxiv.org/pdf/1704.00837v1#page=1). No extremal theorem is required. For a sufficiently large fixed $L$ put

```math
U(x)=(1-x^2/h^2)\left(\frac{\sin(Lx)}{Lx}\right)^4
\le 1_{\{|x|\le h\}},\qquad U(0)=1 .
```

Under $`\beta^\lambda`$ the mean of $`U((K-j)/r)`$ is at least a positive constant times $`r/\sqrt n`$, uniformly in $j$. Indeed all point masses are $`O_d(1/\sqrt n)`$, and those within $`r/(2L)`$ of the mean are $`\Omega_d(1/\sqrt n)`$ by Stirling, since $`j/m`$ stays away from zero and one. Thus this inner part contributes at least $`c_d r/(L\sqrt n)`$ for $`L\ge1/h`$. The negative part has absolute expectation at most

```math
\frac{O_d(1)}{\sqrt n}\sum_{|l|\gt hr}\frac{r^2}{h^2 L^4 l^2}
= O_d(r/(h^3 L^4\sqrt n)).
```

Choose $L$ so that this is less than half the inner contribution.

These expectations agree to $`o(r/\sqrt n)`$ for $`\beta^\lambda`$ and $`(\nu^*)^\lambda`$. Indeed the sinc fourth power is the average of $`e^{i t x}`$ for $t$ a sum of four independent uniforms on $`[-L,L]`$. Apply (4) for $`\rho=\nu`$ at $`z=\lambda+it/r`$, choosing $A$ to leave a disk margin of $`1/r`$. Multiplying by the phase $`e^{it(mq-j)/r}`$ and dividing by $`Z_\beta(\lambda)`$ does not increase the error. The additional quadratic factor uses derivatives through order two of the transform difference with factors bounded by a polynomial in $n$. Cauchy's estimate on that margin therefore gives the assertion, for instance with $`P_0=10`$. Integrate over $t$. This bounds the tilted interval mass below. On the interval the tilt multiplier is at most $`n^{O_{d,C}(1)}`$, proving consequence 2. The real tilt is important because an additive error on the ordinary central limit scale need not see a polynomially rare interval.

### Using the bound on turns

Let $`a=\sum_k\nu_k g(k)`$. Consequence 1 for both measures makes $`\sum_k\nu_k(g(k)-a)k^j`$ negligible for each fixed $j$. The nonzero signs of $`g-a`$ change at most $`2J-1`$ times, allowing one change per piece and one at each boundary. As in [`dfd652d02` (5)](j20-value-hidden-count-inference.md#constructing-the-moment-tests), take a polynomial with a factor $`2k-2l-1`$ at each change after index $l$, oriented to match these signs. It has bounded degree, polynomially bounded coefficients and absolute value at least one at every integer. Testing against it yields

```math
\sum_k\nu_k |g(k)-a|\ \text{ is negligible}.
```

But (1) gives at least $`cr`$ exceptional levels, in at most $`2J`$ intervals by piecewise monotonicity. One interval has length at least $`cr/(2J)`$, contradicting consequence 2. This proves the claim.

## Learning and reusing the model

For $`0\lt\epsilon\le1/16`$, estimate each of the $`O(N^3)`$ pair and cell means to $`\xi=\epsilon n^{-P}/(512n)`$. A common batch of $`O(\xi^{-2}\log(N/\delta))`$ independent observations suffices at failure probability $`\delta/2`$. If $`M\ge\epsilon/(4n)`$, the claim implies some pair range of at least $`32\xi`$ before estimation. Use the [midpoint rule of `8bec9e375`](j20-value-count-bit.md#from-drift-to-recovery). If any estimated range exceeds $`10\xi`$, split at its midpoint and recover the within-block graph as the type of degree $`d-1`$. The other type has degree $`N-d\gt d-1`$. On the accuracy event the two true means are then over $`8\xi`$ apart. Otherwise the all-one word with its true reading law costs at most $`nM\lt\epsilon/4`$ TV.

After recovery estimate the count histogram using a fresh $`O((n+\log(1/\delta))/\epsilon^2)`$ words. A union bound over count subsets gives TV at most $`\epsilon/2`$ except with probability $`\delta/2`$. Uniform filling within levels and attaching the true bit preserve this TV bound. Statistical queries instead use the indicated pair tolerances and count indicators to $`\epsilon/(8(n+1))`$ before normalization. As in `8bec9e375` one can process the tests on separate fresh batches, retaining only extrema for the current test, deciding the type at one vertex from fresh estimates, and then storing only within-block edges using fresh observations again. Abort if the edge budget is exceeded. This costs another $`O(N^3)`$ factor in samples and $`O(n\log n)`$ bits at fixed accuracy and confidence. The degree $P$ is an existence bound for fixed family constants. Finite initial sizes can use direct joint frequencies.

The histogram and partition support the [coefficient inference and conditional sampler of `dfd652d02` (6)](j20-value-hidden-count-inference.md#storage-sampling-and-inference-once-a-model-is-supplied). Include the reading likelihood at each count when conditioning. Charge rational input length for the known channel separately. A uniform table error at most $`\epsilon/4`$ adds at most that much TV for simulation. The pair tests themselves use observed bits only. Adaptive readings of one fitted word and bit retain the joint TV bound by contraction. Conditioning on evidence of probability $`p\gt\epsilon`$ instead costs up to $`\epsilon/p`$ in conditional TV.

## Avoiding every exceptional level

When (1) fails take increasing sizes with $`C=D=j`$, $`c=1/j`$ and an $`a=a_n`$ witnessing failure. Let $E$ be the set counted there. Put $`L=2\max(1,|E|)`$, so $`L=o(r)`$. On residues modulo $L$, choose a sign $F$ with half its values positive and every residue appearing in $E$ negative. We now construct a common count histogram supported on the positive residues.

Use the separated permutations in [`1779787cb` (2)](j20-value-hidden-count.md#a-large-separated-collection), of number $`2^\ell`$ with $`\ell=\Theta(n\log n)`$. Each block has a known prefix of $`d-1`$ bits and one bit assigned by a hidden permutation $`\sigma`$. Any two assignments differ on at least half the places. Under uniform words $U$ let $`f_\sigma=F(K_\sigma)`$. Then for distinct assignments

```math
|\mathbb E_U f_\sigma|,\quad
|\mathbb E_U f_\sigma f_\tau|\le 2^{-\Omega_d(n/L^2)} . \qquad (5)
```

To see this, expand on the residue cycle. Each Fourier coefficient has modulus at most one and the constant term vanishes. For one nonzero frequency the single-block characteristic function has squared modulus $`1-4q(1-q)\sin^2(\pi u/L)`$ at frequency $u$. Raise the modulus to power $n$. For two nonzero frequencies, condition on the independent all-one prefix indicators of probability $`a_0=2^{1-d}`$. Each last bit assigned to different prefixes compares two indicators, an edge in a union of permutation cycles. At least $`n/6`$ of these edges can be chosen vertex-disjoint by greedy selection. When their indicators differ, averaging the fair last bit gives modulus at most $`\cos(\pi/L)\le1-2/L^2`$ since exactly one frequency is active there. All other factors are at most one in modulus. Independence for selected edges bounds each joint Fourier term by

```math
(1-4a_0(1-a_0)/L^2)^{n/6}.
```

The factor $`L^2`$ from summation is absorbed since $`n/L^2=\omega(\log n)`$.

Set $`e=\mathbb E_U f_\sigma`$, common to all assignments. Use the word density $`(1+f_\sigma)/(1+e)`$ relative to $U$. This is uniform conditioned on a positive residue. The count law is common, and pairwise TV is $`(1-\mathbb E_U f_\sigma f_\tau)/(2(1+e))=1/2+o(1)`$. On the central band all supported counts have $`|g_n(k)-a|\lt n^{-j}`$. The band complement under the word law has probability at most three times the binomial tail, negligible by Hoeffding (include $`k=n`$ separately if needed). Replacing the reading by an independent bit of mean $a$ therefore costs negligible TV per draw. This replacement suffices for polynomial sample counts or any inverse polynomial tolerance on polynomial size batches.

### Memory and bounded expectations

Apply [Garg, Raz and Tal v1, Definition 2.1 and Theorem 1](https://arxiv.org/pdf/1708.02639v1#page=8) to the **sign matrix** of uniform rows and assignment columns, as in [`1779787cb`](j20-value-hidden-count.md#why-a-short-streaming-representation-of-the-training-data-fails). For clarity let $`s=n/L^2`$. For any probability weights $w$ on the columns with $`\sum w_i^2\le 2^{-\ell/2}`$, (5) bounds the mean squared weighted sign by $`2^{-\ell/2}+2^{-\Omega_d(s)}`$. Thus with normalized second-to-first norm ratio at most $`2^{\ell/4}`$, Markov bounds the row fraction with absolute bias at least $`2^{-c_d s}`$ by $`2^{-c_d s}`$ for small enough $`c_d\gt0`$. The theorem applies with extractor parameters $`k'=r'=\lfloor c_d s\rfloor`$, $`\ell'=\lfloor\ell/4\rfloor`$, theorem constants $`1/10,1/2`$ as in the parent. Width exponent is of order $`s\ell`$, length exponent of order $s$.

On the labeled stream just retain the positive signs and attach the independent replacement bit. Acceptance probability is $`(1+e)/2`$, so any polynomial target sample size can be supplied with vanishing failure using polynomially many rows and a logarithmic counter. Accepted words have exactly the specified law. A successful model identifies a unique assignment by TV separation. This contradicts the theorem for sufficiently small memory, requiring $`\Omega_d(n^2\log n/L^2)`$ bits. The replacement error is only claimed negligible on polynomial samples.

For statistical queries the word densities have diagonal second moment at most three and cross inner products $`1+2^{-\Omega_d(s)}`$ up to either sign of the error by (5). In a batch of $`t\le\ell/8`$ words the centered product densities have diagonal at most $`3^t\le2^{\ell/4}`$ and negligible cross inner products. For a bounded query of tolerance $`\tau`$ inverse polynomial, at most $`O(2^{\ell/4}/\tau^2)`$ assignments invalidate the uniform answer after integrating the independent reading. Indeed average the centered densities for one sign of discrepancy exceeding $`\tau/2`$ and apply Cauchy–Schwarz, absorbing the negligible batch error. Follow the uniform transcript and take a union bound as in [`1779787cb`](j20-value-hidden-count.md#a-different-obstruction-for-bounded-expectations). This proves the query bound even for randomized learners.

## Verification and scope

[Python](j20-value-turns.py) checks 80 exact transform identities by enumerating words, 1,458 polynomial sign tests and 3,052 residue and matching controls. [Lean](j20-value-turns.lean) checks the scalar outward drift, centered operator identity, integrating factor cancellation and minorant inequality with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. The analytic estimates, lower-bound transfer and resource accounting are hand proofs. Independent review and priority remain open.

The number of monotonicity pieces is used only in the passage from moments to separation. An alternating parity reading meets (1) but still has the [two barriers of `8bec9e375`](j20-value-count-bit.md#why-a-rapidly-changing-bit-need-not-help). Neither result decides unrestricted offline running time or identifies a general criterion for unbounded oscillation.
