# Exact moments can miss a quarter of the words

SYNTH · [Realization](../../../../../../OBLIGATIONS.md) · [Integer tests](moments.py) · [Formal cancellation](Moments.lean)

**Answer.** Two fixed machines can have identical power sums through a superlinear number of orders in the data length $r$ while the proportions of words with any acceptance differ by $1/4$. Both have polynomial branch time, the same polynomial deadline and the same attained ambiguity cap $`r^4`$. A second result locates the transition for a cap of $`r^2`$. In that case vanishing worst-case error from the first $k$ powers is possible exactly when $`k/r\to\infty`$.

## What the decoder receives

For one fixed machine on each of the $`N=2^r`$ data words let $H(w)$ count **indexed** accepting histories by the common deadline. Count the choices of instructions, even when two choices have the same effect. A forced accepting halt contributes one terminal choice. Use

```math
a_i=\#\{w:H(w)=i\},\quad
M_j=\sum_{i=0}^D a_i i^j,\quad
M_0=N,\qquad p=1-a_0/N .
```

The bound $D$ on $H$ is known. Here $k$ denotes the largest requested order and may grow with $r$. Order zero uses $`0^0=1`$. The decoder gets $r,D$ and the exact $`M_0,\ldots,M_k`$, with the common deadline allowed. Dividing by $N$ or by known powers of $D$ changes nothing at exact precision. A moment counts tuples of histories sharing one word. Taking a power of the total number of histories allows different words in that tuple.

The claims concern a rule using these numbers alone across machines. The witness pair is fixed as $r$ grows. A decoder using a program description or hardwired to a particular machine can exploit more information. Indeed the examples explicitly compute their own histograms. The comparison does not charge a hypothetical algorithm for obtaining information it can bypass.

As a small check, use the following populations on $128$ words.

| Histories | 0 | 1 | 4 | 16 |
|---|---:|---:|---:|---:|
| First | 45 | 0 | 20 | 63 |
| Second | 0 | 64 | 0 | 64 |

Both give $`(M_0,M_1,M_2)=(128,1088,16448)`$. Their proportions differ by $45/128$. The construction below keeps a fixed positive gap through growing orders without specifying a separate machine at each order.

## A rational starting point

For $m\ge1$ take nodes $`S=\{0,1\}\cup\{4i^2:1\le i\le m\}`$. Define

```math
w_x=\frac{\prod_{y\in S\setminus\{0\}}(-y)}
           {\prod_{y\in S\setminus\{x\}}(x-y)},\qquad
F_m(z)=\sum_{x\in S}w_x z^x .
```

This is square interpolation as in [Špalek, Section 3](https://arxiv.org/pdf/0803.4516v1#page=3) and the [earlier union comparison](https://github.com/amcnamara/research-complexity/blob/13fe9abae7d00e4e4a42dc239c8c00b007c4123a/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-source-union/moments.md#construction) with a different dilation. Comparing leading coefficients in interpolation through degree $m+1$ gives $`\sum_x w_x f(x)=0`$ for every polynomial of degree at most $m$. In particular $`(1-z)^{m+1}`$ divides $`F_m`$, by taking falling factorials and expanding at one. Factoring the differences of squares gives

```math
w_0=1,\qquad
w_{4i^2}=\frac{(-1)^{i+1}2\binom{2m}{m+i}}{(4i^2-1)\binom{2m}{m}},\qquad
w_1=-1-\sum_{i=1}^m w_{4i^2}.
```

Indeed $`\prod_{1\le j\le m,\ j\ne i}|i^2-j^2|=(m-i)!(m+i)!/(2i^2)`$. Write $`\|P\|_1`$ for the sum of absolute coefficients. Since $`2/(4i^2-1)=1/(2i-1)-1/(2i+1)`$, the absolute square weights sum to less than one. Thus $`\|F_m\|_1\lt4`$. The rational signs alone need not give the required integer populations of prescribed cardinality.

## Round a quotient to keep the equalities exact

Let $R$ be a rational polynomial of degree $d\le D$ with constant coefficient one and $`\|R\|_1\le 4^u`$. Let $B$ be an integer polynomial with constant coefficient one dividing $R$ over the rationals and divisible by $`(1-z)^{k+1}`$ over the integers. Assume

```math
D\ge1,\quad r\ge 2u,\quad (d+1)\|B\|_1\lt N.
\qquad (1)
```

Take $`a=N/4^u`$, floor each coefficient of $`aR/B`$ to obtain $Q$, and set $P=BQ$. This preserves $P(0)=a$ exactly, even for negative nonconstant coefficients. The degree is at most $d$. Submultiplicativity gives

```math
\|P-aR\|_1\le(d+1)\|B\|_1\lt N,\qquad
\|P\|_1\lt2N .
```

Since $P(1)=0$, the positive and negative parts each have the same integral mass less than $N$. Use these parts as histograms and add the same remaining number of words at $D$ to both. The maximum is attained on both sides. The difference in zero counts is exactly $a$. Applying $`(z\,d/dz)^j`$ at one shows that the ordinary power sums agree for every $`0\le j\le k`$. This last implication for arbitrary integer quotients is [machine checked](Moments.lean). The support gap is $`4^{-u}`$, forcing worst-case absolute error at least half that gap for any common answer. The same holds for expected absolute error by the triangle inequality.

For a first instance take $`m=\lfloor r/2\rfloor`$, $`R=F_m`$, $`u=1`$, $`B=(1-z)^{m+1}`$ and $`D=r^2`$. The norm of $B$ is $`2^{m+1}`$, so (1) holds eventually. Rounding the histogram coefficients directly would generally spoil the equalities.

## A smaller integer divisor

Use a Vandermonde product, an established small-norm construction [discussed by Cipu, p. 39](https://doi.org/10.1112/S1461157000001030). For $L\ge2$ set

```math
J=L!,\qquad b=\binom L2,\qquad V_L(z)=\prod_{j=1}^{L-1}(1-z^j)^{L-j}.
```

The Vandermonde determinant on $`1,z,\ldots,z^{L-1}`$ is $`V_L`$ times a signed monomial. Its expansion has $L!$ signed monomials before collection, so $`\|V_L\|_1\le J`$. It has a zero of order $b$ at one. Every $j$ in the product divides $J$, hence $`V_L\mid(1-z^J)^b`$. This last divisibility lets us round through a small-norm factor even when the binomial of the desired order would be too expensive.

For integers $`h,u,m\ge1`$ put

```math
B=V_L^h,\qquad R=F_m(z^J)^u,\qquad k=bh-1,\qquad d=4Jum^2 .
\qquad (2)
```

If $`u(m+1)\ge bh`$, then $B$ divides $R$. It suffices for (1) that $`(d+1)J^h\lt N`$ and $r\ge2u$. All polynomials in this argument are in one variable.

**One fixed pair with superlinear order.** Put $`D=r^4`$ for $r\ge1$. Let $L$ be largest with $`L!\le r`$, and take

```math
h=\left\lfloor\frac{r}{4\lceil\log_2 J\rceil}\right\rfloor,\qquad
m=bh-1,\qquad u=1.
```

Eventually the parameters are valid. Indeed $`J^h\le2^{r/4}`$. By bounding $L!$ between $`(L/2)^{\lfloor L/2\rfloor}`$ and $`L^L`$ and using $`r\lt(L+1)!`$, we get $`L=\Theta(\log r/\log\log r)`$ and $`\log J=\Theta(L\log L)`$. Thus

```math
k=m=\Theta\left(\frac{r\log r}{(\log\log r)^2}\right),\qquad
d=4Jm^2=O\big(r^3(\log r)^2\big)\le D
```

eventually. The numerical expression for $k$ in the algorithm uses integer operations, including bit length for the ceiling. Both histograms have $`2^r`$ words and their proportion gap is exactly $1/4$.

**Quadratic cap, every constant multiple.** For each fixed positive integer $C$ choose a fixed $L$ so large that $`C\log_2(J)/b\lt1/2`$. Put $`D=r^2`$, $`h=\lceil(Cr+1)/b\rceil`$ and choose a fixed integer $`u\gt 4J(C+1)^2`$. Set $`m=\lceil bh/u\rceil`$. Then $k\ge Cr$, $`h\log_2 J\lt r/2+O(1)`$ and $`d/r^2\to4JC^2/u\lt1`$. Again (1) holds eventually and the gap $`4^{-u}`$ is independent of $r$. The pair may depend on the constant $C$. One pair covers **all** orders through $Cr$ at every sufficiently large length. In particular if $k(r)/r$ does not tend to infinity, a single such pair defeats the proposed numerical rule at infinitely many lengths.

## Realizing the histograms by indexed histories

Both parameter choices above admit a polynomial-time procedure in $r+1$ for constructing their entire histograms. Use the same procedure for both signs. To handle initial exceptions, use a single occupied bin at $`D=\max(1,r)^4`$ or $`D=\max(1,r)^2`$ as appropriate whenever a parameter is undefined or the stated sufficient inequalities fail. At those lengths there is no claimed gap. This rule includes the empty word.

Here are bit costs. The product of the central binomial coefficient and the $m$ denominators $`4i^2-1`$ is a common denominator of bit length $`O(m\log(m+2))`$. Raise it to power $u$ to clear $R$. Naive multiplication by convolution suffices, since $u$ is fixed and $d$ polynomial. Divide the cleared scaled numerator successively by the $bh$ factors $`1-z^j`$. In increasing degree, add the quotient entry $j$ places earlier to the current dividend entry, using zero beyond the low boundary. Exact divisibility leaves the final $j$ updated entries zero at each step. Each pass increases the maximum absolute entry by a factor at most $d+1$. Including the scale, signed numerators and intermediate sums fit in

```math
O\big(r+um\log(m+2)+bh\log(d+2)+u+1\big)
```

bits. Floor-divide once per quotient entry by the cleared denominator. Restore the factors by reverse scans and subtraction, costing at most one additional bit per factor. There are $`O(u(d+1)^2+bh(d+1))`$ basic arithmetic operations for the products and divisions by linear differences, besides polynomial-time binomials, coefficientwise flooring, population counts and parameter preparation. Sequential tape scans for this arithmetic still take polynomial time. No real-valued weight oracle is involved.

Each of two fixed programs reads the data word in binary order **including leading zeros**, constructs the two histograms, and finds the bin $i$ containing its zero-based rank on its fixed side using cumulative counts. Make exactly $`\lceil\log_2(D+1)\rceil`$ binary instruction choices, recording the bits of an integer, then accept exactly when that integer is less than $i$. Each index in $`[0,i)`$ occurs once. All remaining instructions are deterministic and there is a single forced accepting halt. This gives exactly $i$ histories, including none for $i=0$. The same table with two initial states can implement the two programs, with unreachable states retained on both sides. A single polynomial bounds **all** paths on both sides. If a power-of-two deadline is needed, round this common polynomial up to the next power of two. An exact common finishing time can instead be imposed by the parallel timer in [CLOCK](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger), with $r+1$ used for its tally and a fixed sufficiently large exponent. Its deterministic waiting adds no choices.

## Recovery and cost given the numbers

If $D=0$ the answer is zero. For $D\ge1$ the polynomial $`\prod_{i=1}^D(1-x/i)`$ is exactly the indicator of zero on the grid. The first $D$ moments recover the exact answer. Clear denominators by $D!$. At $D=1$ the first power suffices. These reconstruction tests are pointwise and still apply if the words come from different machines with the same cap.

For $D\ge2$ use the Chebyshev polynomial $`T_k`$ of the first kind. Average

```math
g(x)=\frac{T_k((D+1-2x)/(D-1))}{T_k((D+1)/(D-1))}
```

by expanding the numerator against the given moments and dividing by $N$ and the denominator. Subtract that average from one. We have $g(0)=1$ and on $[1,D]$,

```math
|g(x)|\le 2\left(\frac{\sqrt D-1}{\sqrt D+1}\right)^k
\le 2\exp(-2k/\sqrt D).
```

Indeed $`T_k(\cos t)=\cos(kt)`$ and $`T_k((v+1/v)/2)=(v^k+v^{-k})/2`$ follow by the three-term recurrence. Take $`v=(\sqrt D+1)/(\sqrt D-1)`$ and use $`\log((1+y)/(1-y))\ge2y`$ for $`0\le y\lt1`$ with natural logarithm. This proves sufficiency for vanishing error at $`k/\sqrt D\to\infty`$, and finishes the quadratic-cap claim.

A power sum needs at most $`r+1+j\lceil\log_2(D+1)\rceil`$ bits. For $k\lt D$, multiply the Chebyshev numerator by $`(D-1)^k`$. The integral recurrence has initial polynomials $1$ and $D+1-2x$, then multiplier $`2(D+1-2x)`$ and subtraction of $`(D-1)^2`$ times the preceding polynomial two steps back. Its coefficient norms are at most $`(6(D+1))^k`$ by induction. Use the constant term of the scaled numerator as denominator. Including all reads and the final rational answer takes $`O((k+1)^2)`$ integer operations on $`O(r+(k+1)\log(D+1))`$ bits. For $k\ge D$ take the exact product with analogous bounds and stop at order $D$. This counts arithmetic on supplied data. It gives no cost bound for obtaining the moments of an arbitrary computation.
