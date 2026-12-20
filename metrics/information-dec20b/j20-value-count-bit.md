# When one noisy count bit makes hidden blocks learnable

**VALUE · j20-value-count-bit · 20 December 2026 · starting `7260e93ba`.** For monotone bits there is a sharp test for polynomial learning by bounded statistical queries, and for polynomial one-pass learning with near-linear storage. The bit must vary by at least an inverse polynomial somewhere in a band of width $`O_d(\sqrt{n\log n})`$ around the uniform count mean, allowing the constant in the width to depend on the channel family. This includes thresholds on polynomially rare levels. A parity bit shows why monotonicity matters.

## Model and quantifiers

Partition $`N=dn`$ labeled bits into $n$ unknown blocks of a fixed size $`d\ge2`$. Let $K$ count full blocks (all ones) and $H$ count individual ones. The unknown word law is uniform conditional on $K$ with any count masses $`p_k`$. Observe independent full words, each with one precomputed binary reading $T$ drawn by the same known channel

```math
\Pr(T=1\mid\text{word})=g_n(K).
```

There is no observed index or choice of the channel after seeing the sample. The learner must produce a model within whole-word TV $`\epsilon`$ with confidence $`1-\delta`$. Take $`0\lt\epsilon\le 1/16`$ and $`0\lt\delta\le1/4`$. The positive result can also preserve the joint law with the reading. For arbitrary rational channels charge the bit length of their table separately. [SYNTH `7260e93ba`](j20-synth-identify.md) concerns scans and an actual count reading. Here only the training bit supplements the full word.

Put $`q=2^{-d}`$, $`m=n-1`$, $`b=\lceil\sqrt{m\lceil\log_2 n\rceil}\rceil`$ for $`n\ge2`$. Call the following the variation condition. For fixed positive integers $C,D$ and all sufficiently large $n$,

```math
\max_{i,j\in[0,m]\cap\mathbb Z,\ |i-mq|,|j-mq|\le Cb}
 |g_n(i)-g_n(j)|\ge n^{-D}. \qquad (1)
```

For a monotone channel at each size, either orientation allowed, the following conclusions hold.

1. Under (1) a polynomial number of independent words and polynomial bit work suffice for **arbitrary** count weights. For fixed accuracy and confidence one pass with $`O_{d,C,D}(n\log n)`$ bits suffices. The learner uses only expectations of bounded functions to inverse polynomial accuracy. Parameters $C,D$ can be supplied as bounds, and the learner need not estimate individual channel probabilities.
2. If (1) fails, along a sequence of sizes no polynomial number of samples and $`o(n^2\log n)`$ bits can suffice in one pass, even with unrestricted work between words. No polynomial number of bounded statistical queries of inverse polynomial tolerance suffices either. These obstructions hold at fixed small TV and fixed confidence, even if the count law is given. They do not preclude an unrestricted offline polynomial-time algorithm.

For the one-pass bounds count all retained training data and workspace between words. The given channel can be read separately and need not be copied to learn the word law. A statistical query asks for the expectation of a bounded function of a fresh observation, with arbitrary error within its tolerance. Thus (1) is necessary and sufficient within each of these two resource tests. The negative direction needs no monotonicity.

## Four measurements of each pair

Assume (1), reversing the bit if needed so $g=g_n$ is nondecreasing. Use the common contrast of [`dfd652d02` (2)](j20-value-hidden-count-inference.md#a-swap-identity). For each weight $f$ on the observed Hamming count let $`D(f)`$ denote the mean of the two-zero indicator times $`f(H)`$ in a same-block pair minus its mean for a different-block pair. Write $`D_T`$ for the same contrast using just the bit as weight. Define

```math
M=\mathbb E[(n-K)/n],\qquad
\nu_k=\frac{(n-k)p_k}{nM}\quad(0\le k\le m),\qquad t_k=k/m .
```

If $`M=0`$ the word is all ones. Otherwise let $`H_k`$, $`0\le k\lt m`$, count the ones in one full block, a block with two zeros fixed and other bits fair, $k$ full blocks and $`n-2-k`$ independent uniform nonfull blocks. Set $`F_k=\mathbb E f(H_k)`$ and

```math
L_f(k)=(1-q)t_k F_{k-1}-q(1-t_k)F_k ,
```

omitting terms with zero coefficient. Then

```math
\begin{aligned}
D(f)&=\frac{M}{4(1-q)^2}\,\mathbb E_\nu L_f(K),\\[0pt]
D(1)&=\frac{M}{4(1-q)^2}\,\mathbb E_\nu(t_K-q),\\[0pt]
D_T&=\frac{M}{4(1-q)^2}\,\mathbb E_\nu[(t_K-q)g(K)]. \qquad (2)
\end{aligned}
```

Indeed swapping one coordinate between the tested pairs changes the count from $`k+1`$ to $k$ on the event of two zeros and a full opposite block, of reference probability $`q/4`$. Write $`w_k=p_k/\Pr(\mathrm{Bin}(n,q)=k)`$. The contribution is proportional to $`w_{k+1}-w_k`$ times the $`\mathrm{Bin}(n-2,q)`$ mass at $k$. Collect the two occurrences of each $`w_k`$ to get the first formula. For the bit multiply each point mass by $`g(k)`$ before collecting. The bit is applied at the **true** count, including on the swapped configuration.

The first two tests are the unit weight and the observed bit. To force mass on both sides of the band we construct two more, increasing and decreasing clipped exponentials of $H$. Without clipping a few high observations could dominate the error of estimating a mean.

### Clipped exponential weights

Set $`w=b/m`$. Choose integers

```math
A=\left\lceil\frac{32(C+1)}{q(1-q)}\right\rceil,\quad
B=100d^2(A+C+d),\quad u=Aw,\quad r=1+u,\quad
\lambda=r^{-2Bb}/32,\quad z=w\lambda .
```

With $`h_0=\lfloor N/2\rfloor`$ and sign $`s=\pm1`$ let

```math
f_s(h)=\lambda+r^{\min\{0,\ s(h-h_0)-Bb\}} .
```

These rational weights lie in $`[0,2]`$ and $`z\ge n^{-O_{d,C}(1)}`$ because $`\ln r\le u`$ and $`b^2/m=O(\log n)`$. We claim, for sufficiently large $n$,

```math
L_{f_+}(k)\le-z\ \ (k\le mq+Cb),\qquad
L_{f_-}(k)\ge z\ \ (k\ge mq-Cb). \qquad (3)
```

The neighboring $`H_{k-1},H_k`$ can be coupled by replacing a nonfull block by a full one, increasing the count of ones by at least one. Thus for the positive tilt $`F_{k-1}\le F_k`$, and conversely for the negative tilt. Rewrite

```math
L_f(k)=(t_k-q)F_k+(1-q)t_k(F_{k-1}-F_k).
```

At the right endpoint set $`F_m=F_{m-1}`$. Outside the band on the relevant side, (3) follows from monotonicity and $`F_k\ge\lambda`$.

For $`|k-mq|\le Cb`$, the means of both coupled variables are within $`B b/2`$ of $`h_0`$ for large $n$. In fact $`\mathbb E H_k=d+(d-2)/2+dk+(n-2-k)\mu`$ with $`\mu=d(1/2-q)/(1-q)`$. Both are sums of independent bounded block counts. The probability $p$ that either is outside $`[h_0-Bb,h_0+Bb]`$ is bounded by

```math
p\le 4\exp(-B^2 b^2/(2nd^2))\le u\lambda .
```

The last inequality follows from $`\lambda\ge\exp(-2A B b^2/m)/32`$ and the choice of $B$. In particular $`F_k\ge16\lambda`$ under either tilt. Work at sizes with $`u\le1`$.

For the positive tilt, off the exceptional event the exponential part grows by at least the factor $r$. Thus $`rF_{k-1}\le F_k+u\lambda+rp`$, giving $`F_{k-1}-F_k\le-uF_k/4`$. For the negative tilt interchange the indices to get $`rF_k\le F_{k-1}+u\lambda+rp`$ and $`F_{k-1}-F_k\ge uF_k/4`$. Since $`t_k\ge q/2`$ and $`|t_k-q|\le Cw`$, substitution proves (3). These inequalities are needed only at large sizes. Each can alternatively be checked directly using the finite distributions of $`H_k`$, independent of the unknown partition and weights.

### From drift to recovery

Suppose both tilted expectations of $`L_f`$ under $`\nu`$ have absolute value below $`z/2`$. Then $`\nu`$ puts mass at least $`z/6`$ strictly above the band and at least $`z/6`$ strictly below it. Indeed with $a$ the upper tail mass, (3) bounds the positive-tilt expectation above by $`2a-z(1-a)`$. Use the opposite tilt and reverse signs for the lower tail. Here $`|L_f|\le2`$.

For independent $`K,K'`$ of law $`\nu`$, monotonicity makes every contribution to the following covariance nonnegative. Restricting to opposite tails and using (1) gives

```math
\mathrm{Cov}_\nu(t_K,g(K))
=\tfrac12\mathbb E[(t_K-t_{K'})(g(K)-g(K'))]
\ge 2Cw\,n^{-D}(z/6)^2 .
```

Subtracting $`\mathbb E_\nu(t_K-q)\mathbb E_\nu g(K)`$ from $`\mathbb E_\nu[(t_K-q)g(K)]`$ gives this covariance. Hence at least one of the four contrasts in (2) with weights $`1,T,f_+,f_-`$ has absolute value at least

```math
Mh/4,\qquad h=\min\{z/2,\ w n^{-D}(z/6)^2\}. \qquad (4)
```

No assumption on where the unknown count law places mass was used. In particular the reading can be constant on its support. The Hamming weights handle the case in which it misses one side of the band.

Set $`\xi=\epsilon h/(512n)`$. Estimate all pair means for all four tests within $`\xi`$ on one common batch of $`O(\xi^{-2}\log(N/\delta))`$ words, by Hoeffding and a union bound. Reserve half the failure probability for a histogram below.

- If the empirical range in any test exceeds $`10\xi`$, the two population means differ by more than $`8\xi`$. Splitting the estimates at the empirical midpoint recovers the two pair types, since the midpoint error is at most $`\xi`$. The graph of degree $`d-1`$ is the within-block graph since the other has degree $`N-d\gt d-1`$. Its connected components recover the partition. Estimate the recovered count histogram on a fresh batch of $`O((n+\log(1/\delta))/\epsilon^2)`$ words. Simultaneous Hoeffding over all count subsets bounds its TV error by $`\epsilon/2`$. Uniform filling within levels preserves that TV, as does attaching the known reading at each level.
- Otherwise (4) forces $`M\lt\epsilon/(4n)`$, since larger $M$ would give a true range of at least $`32\xi`$. Return the all-one word with the reading drawn at $`K=n`$. Its joint TV error is at most $`\Pr(K\lt n)\le nM`$.

Take arbitrary fallback outputs for invalid graphs. A bounded statistical query implementation divides the weights by two and asks at tolerance $`\xi/2`$. After recovery use $`n+1`$ count indicator queries at tolerance $`\epsilon/(8(n+1))`$ and clip and renormalize. For the finitely many initial sizes outside the bounds, estimate the entire joint law by point frequencies or queries. One can also search for the closest model there by enumerating partitions and a fine histogram grid.

To reduce one-pass memory, estimate one pair and one test at a time on fresh independent batches of the indicated size. Keep the extrema, then estimate the chosen test again on the pairs incident to coordinate one to identify the smaller degree, then on all pairs to store just the within-block edges. The midpoint remains valid under fresh errors at most $`\xi`$. Abort on excess edges. The union bound changes by only a constant factor in the number of estimates, and total word cost grows by $`O(N^2)`$. All training arithmetic has polynomial bit cost. For fixed accuracy and confidence the powers of $r$ have common denominators with $`O_{d,C,D}(n\log n)`$ bits since the maximum exponent magnitude is $`O_{d,C}(n)`$. Counters, sparse edges and histogram also fit this bound. One can round $`\xi`$ down by a factor at most two to a dyadic threshold.

## Examples and precision

- A uniform random block inspected without telling the learner its index gives $`g(k)=k/n`$. More generally $`g(k)=a+\rho k/n`$ with valid probabilities and $`|\rho|`$ inverse polynomial suffices. There is a cheaper sample bound here. In the midpoint weight of [`dfd652d02`](j20-value-hidden-count-inference.md#if-the-block-count-is-also-observed) replace $K$ by $`n(T-a)/\rho`$ and multiply the weight by $`|\rho|`$. The conditional mean of the new weight given the word is exactly $`|\rho|`$ times the original. The new weight is bounded by an absolute constant. The same histogram and gap proof therefore uses $`O_d(n^4|\rho|^{-2}\epsilon^{-2}\log(n/\delta))`$ words with common batches. This shortcut certifies word TV. Use (4) for the stronger partition or all-ones guarantee.
- For $`g(k)=a+\rho\,1_{\{k\ge j\}}`$ with an inverse polynomial jump, (1) holds precisely when $`|j-mq|=O(\sqrt{n\log n})`$. A threshold offset by a fixed multiple of $`\sqrt{n\log n}`$ can fire with only polynomially small probability under uniform words. Indeed a single binomial mass there is inverse polynomial by Stirling's formula, and Hoeffding bounds the more distant tail. The result holds even when the true training law makes the reading deterministic.
- The observed output needs one bit, including for probabilities supplied by a high-precision source. For (4) the learner only needs the orientation and valid bounds in (1). If the device instead rounds monotonically within $`n^{-D}/4`$, the variation loses at most a factor two. Thus $`O_D(\log n)`$ fractional bits suffice to implement such a device. To simulate a joint model within another $`\eta`$ TV, approximate the actual table uniformly within $`\eta`$, using $`O(\log(2/\eta))`$ fractional bits per entry. The proof does not require estimating the channel from the data.


## When the bit can be simulated for free

Use the hard family of [`1779787cb` (2)–(4)](j20-value-hidden-count.md#a-hidden-family-with-exact-low-order-agreement). At fixed $`0\lt\epsilon\le1/16`$, it has $`2^\ell`$ hidden permutations with $`\ell=\Theta_d(n\log n)`$, pairwise word TV greater than $`2\epsilon`$, and densities relative to uniform $U$

```math
1+\alpha(f_\sigma-e_\sigma),\quad
\alpha=8\epsilon,\quad f_\sigma=(-1)^{K_\sigma},\quad
\|e_\sigma\|_\infty\le 2^{-\Omega_d(n)} .
```

They are bounded by two, with a common known count histogram. If (1) fails choose increasing sizes with variation less than $`n^{-j}`$ for $`C=D=j`$ as $`j\to\infty`$. Under $U$ the count is binomial with parameters $`n,q`$. Replace the true reading by an independent bit of probability $`g_n(\lfloor mq\rfloor)`$. The joint TV change per draw is bounded by

```math
\mathbb E|g_n(K)-g_n(\lfloor mq\rfloor)|
\le n^{-j}+2\Pr_U(|K-mq|\gt jb)
\le n^{-j}+n^{-\Omega(j^2)} .
```

The bound follows by Hoeffding, absorbing the fixed shift in center. This is negligible for any polynomial number of draws, so the one-pass lower bound in `1779787cb` transfers with vanishing change in success probability. The simulating transitions can toss the independent bit and use the augmented learner's next-state distribution. No storage for past bits is needed. For bounded statistical queries integrate out independent readings and answer to half the requested tolerance. The remaining error is at most twice the batch size times the displayed TV. This transfers the exponential query lower bound even for batches of $`c_d n\log n`$ at fixed accuracy, for small enough $`c_d`$.

A constant channel transfers both bounds exactly. At $`g(k)=1_{\{k=n\}}`$ the extra bit is already computable from the word. For a threshold displaced by a fixed positive fraction of $n$ from $`mq`$, or an exponentially small jump anywhere, the simulation error is exponentially small, preserving even the exponential sample lower bound for one-pass memory below a sufficiently small multiple of $`n^2\log n`$. A law concentrated at that rare threshold may itself be easy, as in the single-level learner of `dfd652d02`. These are worst-case results over the allowed count histograms.

### Why a rapidly changing bit need not help

With no monotonicity assumption, take the informative sign $`T=f_\sigma`$ encoded as one bit. It has unit variation in probability between consecutive levels. The application of [Garg, Raz and Tal, Definition 2.1 and Theorem 1](https://arxiv.org/pdf/1708.02639v1#page=8) in [`1779787cb`](j20-value-hidden-count.md#why-a-short-streaming-representation-of-the-training-data-fails) starts from uniform labeled rows with exactly this sign. Retain a row with probability

```math
(1+\alpha(T-(1-2q)^n))/2 .
```

Keep its supplied sign as well. The same exponentially small TV error holds after attaching that deterministic sign under each fixed permutation, so the same one-pass lower bound applies.

For statistical queries compare against a reference consisting of a uniform word and an independent sign $s$ with probabilities $`(1+\alpha s)/2`$. Up to exponentially small TV, the true joint law has density relative to this reference

```math
L_\sigma(x,s)=\frac{1+s f_\sigma(x)}{1+\alpha(1-2q)^n}.
```

Indeed this puts the correct deterministic sign on a word of density proportional to $`1+\alpha f_\sigma`$ under $U$. Its reference inner products are

```math
\langle L_\sigma,L_\tau\rangle
=\frac{1+2\alpha(1-2q)^n+\mathbb E_U f_\sigma f_\tau}
       {(1+\alpha(1-2q)^n)^2}.
```

These are at most two on the diagonal and exponentially close to one off it by the cycle estimate of `1779787cb`. In batches of size $`t\le\ell/4`$, the Gram matrix of $`L_\sigma^{\otimes t}-1`$ therefore has diagonal at most $`2^{\ell/4}`$ and exponentially small off-diagonal entries. The [bounded expectation argument](j20-value-hidden-count.md#a-different-obstruction-for-bounded-expectations) there applies unchanged at half the inverse polynomial tolerance, absorbing the approximation error. Both barriers also survive any further randomization of this sign by a fixed known channel.

## Samples, inference and reuse

For **every** channel the unrestricted sample price at fixed small accuracy and confidence stays $`\Theta_d(n\log n)`$. Ignore the bit for the upper bound in `1779787cb`. For the lower bound each word under the separated family gives at most a constant number of information bits relative to $U$, and adding one reading increases information by at most one bit. Sum over independent draws conditional on the hidden permutation and use the same Fano bound. The guaranteed improvement from (1) concerns computation and training memory.

Store the recovered partition and count histogram. To sample, draw a count, choose that many full blocks uniformly, fill the rest with independent uniform nonfull patterns and attach a reading at the count. For evidence including a reading multiply each term of [`dfd652d02` (6)](j20-value-hidden-count-inference.md#storage-sampling-and-inference-once-a-model-is-supplied) by its reading likelihood before normalizing. Its coefficient recurrence uses $`O(n^2)`$ integer operations on $`O_d(n)`$-bit counts, followed by rational arithmetic polynomial in $n$ and the histogram and channel description lengths. The same suffix tables give exact conditional sampling of the fitted law in expected polynomial bit time on positive evidence.

Any later adaptive transcript reading the same sampled word and bit has TV error at most the joint TV error by contraction, as in [`e5b8ddc8d`](j20-value-adaptive-word.md). Conditioning is different. For true evidence probability $`p\gt\epsilon`$ and joint TV error $`\epsilon`$, conditional TV is at most $`\epsilon/p`$ by the submeasure bound in `dfd652d02`. Moving mass $`\epsilon`$ from the all-one word to count zero can eliminate a reading that fires only on that word. Even exact partition recovery would leave this sensitivity to histogram error.

## Checks and limits

[Python](j20-value-count-bit.py) checks 72 exact level and drift cases, 100 tilted tails and 4,372 covariance controls. [Lean](j20-value-count-bit.lean) verifies the positive central drift inequality, the tail implication and positivity from the covariance gap at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. For the central lemma use its error input $`p+u\lambda/r`$, at most $`2u\lambda\le u F_k/8`$. The concentration, reductions and algorithms are hand arguments. Independent review and priority remain open. This criterion is for monotone channels and the two specified learning resources. A general characterization of nonmonotone channels and the unrestricted offline running time remain unresolved.
