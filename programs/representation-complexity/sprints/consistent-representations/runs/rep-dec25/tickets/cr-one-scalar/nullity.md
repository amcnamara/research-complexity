# An easy stationary law with hard likelihood decisions

RANK · `cr-one-scalar` · adverse control · 26 December 2026 UTC

The [rank requirement on the likelihood decision](screen.md) and [the necessary tails](tails.md) place simultaneous demands on a successful scalar. Could the two demands alone be incompatible with a narrow train? The answer is no. The following control has **vanishing whole-word TV, diverging likelihood second moment, and an exponentially expensive decision even for bounded real filters**, on tables of the same length scale. A different scalar on the very same source has zero error at width one.

## One train and all trials

Use the fixed instrument of a fair binary product law, with the same independent visible erasures as in [the question](response.md#scales-and-test). It has memory one. Write $P$ for the observed law and $`s_N=(\log\log N)\sqrt{\log\log\log N}`$. Set

```math
 n=\left\lfloor\sqrt{s_N/100}\right\rfloor,\qquad
 L=\lfloor n^{1/3}\rfloor,\qquad a=3L,\qquad m=n+a .
```

In consecutive trials of $`2nm`$ positions, load two binary matrices of size $`n\times m`$ in row order. A mark supplies a zero bit to this computation. Keep the observation and its probability factor at **every** site including any unused suffix. Let $X,Y$ be the respective sums of these matrices over all whole trials, over the field of two elements. Set $`A=X+Y`$ and $`J=n-\mathrm{rank}_{\mathbb F_2} A`$. Form the one globally normalized real amplitude

```math
 f(w)=\sqrt{P(w)}\,2^{LJ(w)}/\sqrt Z,\qquad Z=\mathbb E_P 2^{2LJ}.
 \qquad (1)
```

Indeed

```math
 2^J=\#\{v\in\mathbb F_2^n:v^\top A=0\}
 =2^{-m}\sum_{v\in\mathbb F_2^n,\,t\in\mathbb F_2^m}(-1)^{v^\top A t}.
```

Every character is a product of local signs over the original observations. Expanding the $L$-th power and multiplying by the product amplitude gives a common chronological train of width at most $`2^{L(n+m)}=(\log N)^{o(1)}`$. The identity counts a kernel in a proof of the expansion. There are no internal discarded labels. The competing exact train simply uses the local square roots.

There are $`b=\lfloor N/(2nm)\rfloor`$ complete trials. Under $P$ the entries of $X,Y$ are independent with parity bias $`(1-r_N)^b`$. Thus the density relative to two independent uniform binary matrices is between $`(1\pm(1-r_N)^b)^{2nm}=1+o(1)`$, with the two choices of sign giving the two bounds. In fact the relative error is smaller than every fixed inverse power of $N$ since $`br_N=N^{1-o(1)}`$. This comparison works even for nonnegative functions with very large values.

For uniform $A$ let $`p_j=\Pr[J=j]`$. The number of $`n\times m`$ binary matrices of rank $k$ is

```math
 B_k=\prod_{i=0}^{k-1}\frac{(2^n-2^i)(2^m-2^i)}{2^k-2^i}
 \asymp 2^{k(n+m-k)} .
```

Count full-rank factorizations modulo changes of basis and use $`\prod_{i\ge1}(1-2^{-i})\gt0`$. Thus $`p_j=2^{-nm}B_{n-j}\asymp 2^{-j(a+j)}`$ uniformly. Consequently $`Z=1+O(2^{-L})`$ by summing $`p_j 2^{2Lj}`$ for $`j\ge1`$. With $`R=f^2/P`$ this gives

```math
 \mathrm{TV}(P,f^2)\le Z-1=O(2^{-L}),\qquad
 \mathbb E_P (R-1)^2\ge c\,2^L
 \qquad (2)
```

for an absolute $`c\gt0`$. Use $`R\ge1/Z`$ everywhere and the $`j=1`$ contribution to the second bound. The high likelihoods lie on positive target words.

Now fix **any** trial and **any** exterior. Restrict its two halves to fully visible bits. All settings are possible actual observations with positive probability. The two variable matrices run over all $X,Y$ up to fixed translations. A full visible trial has probability $`r_N^{2nm}\ge N^{-1/20}`$ eventually, so even such rare trials occur many times with probability tending to one. On this table $`R\le 2`$ holds precisely when $`J=0`$ for large $N$.

## Bounded filters

Give the two halves uniform independent bits, as under the target conditional on visibility. There is an absolute $`c_0\gt0`$ such that for **every** table $`H(X,Y)\in[0,1]`$ of ordinary real rank at most $`2^{c_0 n^2}`$,

```math
 \left|\mathbb E[H\mid J=0]-\mathbb E[H\mid J=1]\right|
 \le 2^{-\Omega(n)}.
 \qquad (3)
```

This is a version of the known matrix rank communication obstruction. See [Sherstov and Storozhenko, Theorem 1.1](https://arxiv.org/pdf/2410.20094#page=3) for the communication problem and [Lemma 3.6](https://arxiv.org/pdf/2410.20094#page=34) for the polynomial property of the square matrix character average. We give the elementary rectangular real-rank argument to specify the conditioning and error in this application.

Write $`h(A)=\mathbb E_X H(X,A+X)`$, using uniform $X$. Use normalized Fourier coefficients on the matrix group with characters $`\chi_C(A)=(-1)^{\sum C_{ij}A_{ij}}`$. Then $`\sum_C|\widehat h(C)|\le\sqrt{\mathrm{rank}_{\mathbb R} H}`$. In fact these coefficients are the diagonal of the two-input Fourier coefficient matrix of $H$. The latter has the same rank and Frobenius norm at most one by Parseval, so use the nuclear norm.

The average of $`\chi_C(A)`$ on $`J=j`$ depends only on $`k=\mathrm{rank}_{\mathbb F_2} C`$, by invertible row and column changes. Call it $`u_k(j)`$. By Parseval on the normalized layer indicator,

```math
 B_k |u_k(j)|^2\le 1/p_j .
```

Set $`d=\lfloor n/20\rfloor`$. For $`j\le 2d`$ and $`k\gt d`$, $`p_j B_k\ge 2^{n^2/40}`$ eventually, by the counting estimates and $`a=o(n)`$. Thus in the expansion of $`\mathbb E[H\mid J=j]`$ the total contribution of ranks above $d$ is $`2^{-\Omega(n^2)}`$ uniformly on those layers, taking for example $`c_0=1/200`$.

For fixed $k$, $`u_k(j)`$ is a polynomial of degree at most $k$ in $`2^j`$. To see this, average the character at any fixed $A$ of left nullity $j$ over a random $C$ formed by choosing a uniform $k$-dimensional column space candidate and choosing each column independently uniformly in it. The average equals the probability that this space lies in the left kernel of $A$, namely

```math
                    \prod_{i=0}^{k-1}\frac{2^j-2^i}{2^n-2^i}.
```

On the other hand the distribution is a mixture of uniform rank layers through $k$, with strictly positive weight at $k$. Double averaging the characters identifies each such average with $`u_i(j)`$ for its rank $i$. Induction proves the assertion.

Thus one degree-at-most-$d$ polynomial $F$ fits the means to $`2^{-\Omega(n^2)}`$ on $`2^j`$ for $`0\le j\le2d`$. It is bounded by two at the interpolation nodes $`2^d,\ldots,2^{2d}`$. On $`[1,2]`$ every Lagrange basis product at these nodes is bounded in absolute value by $`\prod_{i\ge1}(1-2^{-i})^{-2}`$ by bounding each numerator by the corresponding node. Its logarithmic derivative has absolute value at most $`\sum_{j=d}^{2d}1/(2^j-2)=O(2^{-d})`$ for large $d$. Hence $`|F(2)-F(1)|=O(d\,2^{-d})`$. This proves (3).

## What the control reproduces

For each of these tables, (3) forces the decision $`Q\le2P`$ to have real rank $`2^{\Omega(n^2)}=\exp(\Omega(s_N))`$. Even a constant-error two-sided randomized protocol needs $`\Omega(s_N)`$ worst-case bits by applying (3) after fixing all its coins. Most importantly, the analogue of [the filtered discrepancy bound](screen.md#the-test) holds. Under the uniform table measure,

```math
 \mathbb E H(R-1)^2
 \ge c\,2^L\left(\mathbb E H-O(2^{-3L})-2^{-\Omega(n)}\right)
 \ge \tfrac12\mathbb E H-o(1).
```

Indeed use $`J=1`$ and (3), with $`\Pr[J\ne0]=O(2^{-3L})`$. This holds even with separately chosen filters for each exterior. Thus expensive likelihood decisions, the weighted inequality on large tables, and exceptional tails can occur together on a width-one law with an accurate narrow scalar. The control uses its own visible tables and uniform insertions. The angular tests of the hard source impose additional constraints on the dependence of **the same scalar** on all rotations. The control supplies no way of meeting those constraints.

Run `python3.13 -B nullity.py` for the [exact checks](nullity.py). They exhaust 4,688 binary matrices at four sizes for the character expansion, counts and rank polynomial, check five interpolation sizes, and compare the two costs by integer counts at $`n=40`$, $`L=4,8,12,16`$ with $`a=3L`$ varied separately from the asymptotic schedule. At power eight the uniform-matrix TV is below $`0.004`$ and squared discrepancy exceeds $`4\cdot10^5`$. These checks are finite. Equations (1)–(3) and the asymptotic application are hand proofs.
