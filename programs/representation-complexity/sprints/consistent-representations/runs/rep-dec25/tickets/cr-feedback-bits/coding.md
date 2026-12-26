# A menu indexed by order square root of n bits

MIX · cr-feedback-bits · candidate hand proof

At $`T=n`$, $`d=10`$, $`\varepsilon=1/N`$, $`N=n^{1/4}`$, the original early experiment admits worst expected duration $`O(nN^2)`$ with a **hard** feedback budget $`O(N^2)`$. The list selected by the message includes all its own timings and lengths. Both full records are available for decoding.

Use the [preset group construction](groups.md) in batch one for $`(1-\chi)p`$. It requires no description. For the rest, modify [the two-batch construction, (4)–(9)](../cr-rounds/two.md#weights-prepared-before-observing-a-hit) at `7ffde1e5db965ea69be7d7b0c58b1a3478b3367e` by rounding *before* summing the coefficients. Here is the full accounting.

## First list and code

Use $`q=q_1`$, $`\ell=\lfloor n/3\rfloor`$ and write $`D_i=2q_{2\ell,i}-q_{\ell,i}-q_{3\ell,i}`$. By [the physical identities (1)](../cr-rounds/moments.md#model-and-physical-inputs),

```math
 \frac{D_i F_n(v_{n,i})}{n^2 q_i}
 =\chi_i p_i+O(n^{-8}),\qquad
 |D_i|\le C((np_i)^2+p_i n^{-6}).
```

The ratio is used only at positive sites. Let $A$ be the least power of two at least $PN$ for a large fixed $P$. At each power of two $`1\le w\le A`$ take

```math
 m=wn,\qquad
 M_w=\left\lceil K\left[N^2 w^{-3/2}+A(A/w)^{1/2}\right]\right\rceil
```

independent replicas. Each chooses a uniform site with replacement, independently of everything else. On the public tape choose all labels and random levels before observation. At that site use the [random-level estimator (2)](../cr-rounds/moments.md#localization-from-the-counts-themselves) at $`m,t=n`$ (that is, $m$ short trials per short time and $w$ long trials per copy) for

```math
 f_w(x,y,z)=\frac{\psi_w(x)}{x} F_n(y/x,z/x),\qquad
 \psi_1(x)=\phi(x)\zeta(x),\qquad
 \psi_w(x)=\phi(x)-\phi(x/2)\quad(w\ge2).
```

Here $`\phi`$ is a smooth increasing cutoff from zero at $`1/2`$ to one at one, and $`\zeta`$ is smooth, one through $`2C_0`$ and zero past $`2C_0+1`$. These cutoffs differ from those used for the large part. Extend by zero near $`x=0`$. At site $i$ the estimate $Y$ has mean $`\psi_w(m q_i)F_n(v_{n,i})/(m q_i)`$ and second moment at most $`Ce^{-c m p_i}`$. Zero sites give zero. The cost has expectation at most $Cm$.

Round $Y$ independently to one of its two adjacent integers with probabilities preserving its mean, leaving an integer intact. The resulting signed integer $J$ satisfies

```math
 \mathbb E(|J|\mid Y)=|Y|,\qquad
 \mathbb E(J^2\mid Y)\le Y^2+|Y|,\qquad
 \mathbb E(|J|+J^2\mid i,w)\le C e^{-c' m p_i}.
```

The weaker exponential bound without a factor $`\min(1,mp_i)`$ suffices here. These are statements before checking the code length.

In tape order send one sign bit (use zero for zero), then $`|J|`$ ones and a zero for each replica. No label, level, pool, time, weight denominator or end index has to be sent. The expected number of bits and the expected duration for this part satisfy

```math
 \mathbb E L_{\rm code}\le C\sum_w M_w\le C_{K,P}N^2,\qquad
 C\sum_w m M_w\le C_{K,P} nN^2.
```

Indeed the two duration sums before multiplication by $n$ are bounded by constants times $`N^2\sum_w w^{-1/2}`$ and $`A^{3/2}\sum_w w^{1/2}`$ plus $`O(A)`$ from ceilings. Both sums are over powers of two. Choose a deterministic cap $`B=\lceil24C_{K,P}N^2\rceil`$ for the code with the first bound's constant. **Before transmitting**, if the code would exceed $B$, send a single abort flag and use an empty second list and fixed fallback. Otherwise send a success flag and the code, with optional zero padding to $B$. This costs at most $`1+B`$ bits on every record and increases failure probability by at most $`1/24`$ by coupling to the unbounded version. No conditional unbiasedness on short codes is required.

## Reconstructing the list

For the unbounded analysis, at label $i$ form

```math
 Z_i=\sum_w \frac{w}{M_w}\sum_{r:\ i(w,r)=i} J_{w,r},\qquad
 Z_i'=\max(-1,\min(1,Z_i)).
```

These are also reconstructible on every successful transmission. Let $`\mathcal P`$ denote cell summation. By telescoping and $`F_n=0`$ for $`np_i\ge2`$,

```math
 \mathbb E Z_i=\frac{F_n(v_{n,i})}{n^2 q_i}\phi(An q_i).
```

The total absolute bias of $`\mathcal P(D_i\mathbb E Z_i)_i`$ for $`\mathcal P(\chi_i p_i)_i`$ is at most $`C/A+Cn^{-7}`$. Missing sites have $`q_i\le1/(An)`$. Also

```math
 \mathbb E|Z_i|\le\frac{C}{n}\sum_w w e^{-c'wnp_i}
 \le CA/n,\qquad
 \sum_i p_i\mathbb E|Z_i'|\le C/n,
```

using $`\sum_w wnp_i e^{-c'wnp_i}\le C`$ by splitting the dyadic sum at one. In particular $`|\mathbb E Z_i|\le1/2`$ for large $n$.

For $`a=1,2`$, $`|D_i|^a\mathbb E(J^2\mid i,w)\le C_P w^{-2a}`$ by exponential decay. Each independent replica contributes to just one site and one cell. Thus

```math
 \begin{aligned}
 \sum_{\rm cells}\mathrm{Var}\left[\mathcal P(D_i Z_i)_i\right]_{\rm cell}
 &\le C_P\sum_w\frac{1}{w^2 M_w}\le \frac{C_P'}{KN^2},\\[0pt]
 \sum_i |D_i|\mathrm{Var}(Z_i)
 &\le C_P\sum_w\frac{1}{M_w}\le\frac{C_P'}{KA}.
 \end{aligned}
```

The first sum uses the first term defining $`M_w`$, the second uses the other term. For $`|Z_i|\gt1`$, $`|Z_i-Z_i'|\le2|Z_i-\mathbb E Z_i|^2`$. This bounds the entire expected clipping error by $`2C_P'/(KA)`$, including repetitions and extreme random levels.

For each cell and sign and each time $`\ell,2\ell,3\ell`$, plan $`M_*=\lceil K' N^2\rceil`$ independent masks using a reserved independent part of the tape. Include matching-sign labels independently with probability $`|Z_i'|`$. Omit empty masks, inserting known zeros. Each nonempty mask is a proper pool. The entire second list is now fixed. The difference of the sign counts at each time, averaged and combined with coefficients $`-1,2,-1`$, has conditional mean $`\mathcal P(D_i Z_i')_i`$ given batch one, averaging over the reserved tape and new shots. By independence of included hits within a mask, expected total conditional cell variance is at most

```math
 \frac{C n}{M_*}\sum_i p_i \mathbb E|Z_i'|\le C'/M_* .
```

Duration is at most $`C n M_*`$. The masks require no downstream choices or variable-length continuation.

## Joint success

Add the two signed cell estimates. Choose $P$, then $K$ and $`K'`$ large enough for expected total absolute cell error in the unbounded analysis to be at most $`1/(48N)`$ by Cauchy–Schwarz and the group bound. With probability at least $`11/12`$ the error is at most $`1/(4N)`$. Clip negative coordinates and normalize, with fixed fallback on zero total. On this event normalization at most doubles the error and TV is half the resulting absolute error. Rounding by largest remainders to a histogram of total $`\lceil2dN\rceil`$ adds at most $`1/(4N)`$ in TV. Thus even with code abort, all unions simultaneously meet tolerance with probability greater than two thirds. The estimates are uniform for every fixed admissible input and independent partition. The final histogram costs $`O(\log n)`$ bits for fixed $d$. It is a different object from the message that chooses the masks.
