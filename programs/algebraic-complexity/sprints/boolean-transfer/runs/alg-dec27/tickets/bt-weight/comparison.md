# What survives redesign of a weight bit?

**SYNTH · compare · candidate.** Yes. On the full Boolean cube use binary ANDs, arbitrary free affine operations over $`\mathbb F_2`$, constants and free reuse. For $`k=2^s\ge2`$ and $`n=qk+a`$ with $`q\ge2`$, $`0\le a\lt k`$, let $`w(a)`$ be binary digit sum. The comparison gives

```math
 \lfloor n/2\rfloor+k-2
 \ \le\ q(k-1)+\lfloor a/2\rfloor
 \ \le\ \min_{\deg E\lt k} M(e_k+E)
 \ \le\ M(e_k)
 \ \le\ C(n,k)=n-q-w(a).
```

The first difference is $`(q-2)(k/2-1)`$. The sharper bound and $`C(n,k)`$ also hold for $`q=1`$. Degrees are squarefree. The function $E$ need not be symmetric or separately available. Each circuit may be designed for the chosen function.

| Output required | Conclusion |
|---|---|
| One place $k$ | The proposed lower bound is exact through $`2k+3`$. The sharper bound is exact whenever $`a\le3`$, covering every length at $`k=2,4`$. |
| All low places through $k$ | Exactly $`C(n,k)=\sum_{j=1}^s\lfloor n/2^j\rfloor`$. It suffices to ask for $k$ and the places set in $a$. The same price holds for the minimum when each place may have its own lower terms. |
| First gap in the original comparison, $`n=2k+4`$ | At $`k=4`$ the scalar cost is nine. At $`k\ge8`$ the scalar interval is $`[2k,2k+1]`$. With place four included the cost is $`2k+1`$. |

Throughout, exactness for the minimum is witnessed by setting every perturbation to zero. There is no uniform small upper bound for every alteration. For example at $`k\ge4`$ there are $`2^{\binom n3}`$ choices from cubic changes alone. Circuits with at most $n$ ANDs can be padded to $n$ and described in $`\sum_{i=0}^{n-1}2(n+i+1)+(2n+1)=3n^2+3n+1`$ bits, using two affine inputs per gate and an affine output. This is fewer bits than $`\binom n3`$ for $`n\ge24`$.

## The shortest route from earlier work

The scalar comparison follows by putting two arguments in [Tsang, Xie and Zhang, full version](https://arxiv.org/pdf/1508.02158v1) together with gate elimination and Fourier granularity. The cited results concern linear rank and Fourier spectra. The following is a deduction about ANDs.

1. Start at a multiple $`n'=qk`$. [Section 5, Lemma 16, Claim 17 and the proof of Theorem 14](https://arxiv.org/pdf/1508.02158v1#page=12) give granularity $`n'-q`$ for the sign function of **every** polynomial with this complete top layer on $`n'`$ bits. In particular a normalized Walsh coefficient has that power of two in its reduced denominator. Claim 17 is the odd count of partitions into $q$ unordered blocks of size $k$. [Chistopolskaya and Podolskii, Lemma 5 and Theorem 6](https://arxiv.org/pdf/1810.08668v2#page=7) give $`M\ge D_\oplus-1\ge\mathrm{gran}`$, where $`D_\oplus`$ counts adaptive parity queries. This proves the robust endpoint $`q(k-1)`$. One can use the affine-leaf divisibility proof directly.
2. Their Fourier argument sets the $a$ leftover names to zero. To **save gates** as well, use [the proof of Claim 9, equation (8) and the next restriction](https://arxiv.org/pdf/1508.02158v1#page=8). On $`l+2`$ inputs pick a first nonlinear AND. Set a nonconstant affine input to zero and solve for one name, leaving it equal to an affine form $L$ in the others. This saves the AND at every use. Set a second name equal to the parity $P$ of the $l$ remaining names. With the arity shown explicitly, the restriction of the top polynomial is

```math
 e_{l,k}+P e_{l,k-1}+L e_{l+1,k-1}(x,P).
```

For even $k$ we have $`e_{k-1}=e_1 e_{k-2}`$ by the binary weight rule, including $`k=2`$ with $`e_0=1`$. Thus the last summand vanishes on the even word $`(x,P)`$ and the middle one has degree at most $`k-1`$ since $`P^2=P`$. The offset in $L$ never matters. All earlier lower terms stay lower. This is the restriction from Claim 9 used on a gate chosen as in [Boyar and Peralta, Lemma 7](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208).
3. Repeat $`\lfloor a/2\rfloor`$ times. A degree-$`k`$ layer persists, so a nonlinear gate is available whenever required. If $a$ is odd, set the one leftover name to zero. Apply step 1 and add the saved gates.

The [determinant route](weight.md) describes **every** affine pullback and gives the same transfer by choosing nonsingular subspaces. The special Pfaffian identity is already [Ishikawa, Theorem 2.1 and (2.3), crediting Okada](https://fpsac-archive.github.io/FPSAC95/ARTICLES/38.ISHIKAWA.pdf#page=2). [Ishikawa and Wakayama, III, Theorem 3.2](https://arxiv.org/pdf/math/0312358v3) state their displayed version for an even ambient size and a nonsingular skew matrix. The direct binary determinant calculation also covers odd ambient size, singular maps and translations.

## What the low-bit theorem buys

[Boyar and Peralta, 2008](https://doi.org/10.1016/j.tcs.2008.01.030), Lemmas 1–2, Theorem 7, Lemma 11, Corollary 3 and Theorem 8 give the binary product rule, the exact **full** weight price $`n-w(n)`$ and the relevant low-bit and scalar upper bounds. The full price exceeds $`C(n,k)`$ by $`q-w(q)`$. Their Theorems 2–5 give symmetric lower bounds under their degree and binomial conditions. Theorem 9 settles $`e_2`$.

[Rosenbaum, ePrint 2026/3158, Corollary 1.3 and §5.2](https://opencryptology.org/2026/3158.pdf#page=11) gives the exact unaltered **low vector** price $`C(n,k)`$. Theorem 1.2 allows a Walsh witness using an XOR of outputs. Example 5.5 and §5.3 explicitly discuss the scalar multiple-of-degree case and credit Tsang, Xie and Zhang. The single highest bit statement for uniform addition does not imply it for an arbitrary weight heap. In particular Remark 5.4 gives the ten-input example below. The bit-heap theorem is used here for comparison. The direct [joint proof](counts.md) stands on its own.

With $`W_f(\ell)=\sum_x(-1)^{f(x)+\ell(x)}`$ define the scalar Walsh bound as $`n-\min_\ell \nu_2(W_f(\ell))`$, omitting zeros. Here are direct checks. Each mixed witness is one scalar XOR.

| $n$ | $k$ | Walsh bound for $`e_k`$ | Scalar lower after cuts | $`C(n,k)`$ | XOR attaining the last price |
|---|---|---|---|---|---|
| 10 | 4 | 6 | 7 | 7 | $`e_4+e_2`$ |
| 16 | 4 | 12 | 12 | 12 | $`e_4`$ |
| 20 | 8 | 15 | 16 | 17 | $`e_8+e_4`$ |
| 36 | 16 | 31 | 32 | 33 | $`e_{16}+e_4`$ |

The first two rows reproduce Remark 5.4 and Example 5.5. The last two illustrate the first missing implication. A circuit for one place has no obligation to expose a particular lower one. [The output tests](outputs.md) give necessary conditions on a hypothetical equality circuit, including even pair incidences in every available quartic. They do not exclude such a circuit.

## The general scalar upper pattern

[Brandão, Çalık, Sönmez Turan and Peralta, revised author version of 14 June 2019](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926913#page=22), Appendix A (28), observe the following pattern for their Table 5 upper bounds through length 25. For degree $`1\le p\le n`$ it is an upper bound for all lengths,

```math
 U(n,p)=p-1+\sum_{j=1}^{\lfloor\log_2 p\rfloor}\left\lfloor\frac{n-p}{2^j}\right\rfloor .
```

At $`p=1`$ take parity. For odd $`p\gt1`$, multiply $`e_{n-1,p-1}`$ on the first $`n-1`$ names by parity of all $n$. Each monomial of degree $p$ occurs once if it uses the last name and $p$ times otherwise. Repetitions occur $`p-1`$ times and cancel. This costs $`1+U(n-1,p-1)=U(n,p)`$. For even $p$, use one carry column costing $`\lfloor n/2\rfloor`$ and take the elementary symmetric function of degree $`p/2`$ on its carry bits. Its correctness follows by halving weight and degree in the binary rule. The cost is $`\lfloor n/2\rfloor+U(\lfloor n/2\rfloor,p/2)=U(n,p)`$. This proves the observed upper pattern without any search assumption.

At $`p=k`$ it gives $`C(n,k)`$. At $`p=n-k`$ with $`n\ge2k`$ it gives $`n-2`$. Alternatively after the first $s$ columns the $q$ remaining bits have total weight equal to the integer quotient of input weight by $k$. Use [Boyar and Peralta, Lemma 13](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208#page=15) to compute degree $`q-1`$ on those bits, then multiply by the low places of $a$, for $`C(n,k)+q-2+w(a)=n-2`$ gates. The supervisor's [symmetric-layer report](https://github.com/amcnamara/research-complexity/blob/76bf294d8dbdb012fd9e58fbd85010f6c2e505c0/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/symmetric.md) gives the matching robust lower bound and a separate construction.

At $`(n,k)=(8,4)`$ [Brandão et al., §5.1 and Figure 3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926913#page=19) already report six gates and a computational exclusion of five for the unaltered function. I did not repeat their optimizer or exclusion. The closed cases here use analytic lower bounds. The general upper pattern alone does not establish exactness.

See [the joint-count comparison and handback](prior.md) for the second route from earlier work, attribution, adoption, test commands and formal coverage.
