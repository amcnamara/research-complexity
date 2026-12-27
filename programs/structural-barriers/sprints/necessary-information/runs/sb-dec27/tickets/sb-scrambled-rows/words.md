# Local descriptions of the entire data word on every changed row

**Claim.** Write $`m=2^a`$, $`w=a^2`$, $`k=\lfloor a/2\rfloor`$. Suppose two binary tables $A,B$ on the named digit cube have identical joint pattern counts through order $k$ on the $a$ digits and $w$ data columns. A row $x$ is changed if $`A(x)\ne B(x)`$ as data words. Fix any $`b=O(\log a)`$ digits. In each block of $`q=2^{a-b}`$ addresses given by the fixed digits, one can store
```math
 O(qR)\text{ bits},\qquad R=a^{1/4}(\log_2 a)^3 . \qquad (1)
```
They give the change flag of every row and **all** $w$ bits of **both** words on every changed row. Unchanged rows need no data answers. There is no bound on the number of differing columns in this lemma. The [movement argument](movement.md) only needs the target word. This strengthens the [parent local description](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/local.md) which charged for Hamming errors on a list of order $a$ columns.

A short pattern of data bits either leaves few matches near the chosen row or always leaves many. In the second case a majority of a few nearby sampled words recovers every coordinate. In the first case we compute a local weighted sum in a different way, by using a matrix of very small row norm on a shared sample of the **whole block**. Matching, testing and thresholding use only the stored information. In particular the decoder never calls a source for missing entries.

## Two matrices giving the same answer

All arguments are within a block. Write $`n=a-b`$, let $H$ be adjacency on its $n$ free digits and use the characters $`\chi_J(y)=(-1)^{\sum_{i\in J}y_i}`$. Pairing addresses on a digit gives orthogonality, and flipping single digits gives eigenvalues $`n-2|J|`$. Use natural logs for the following parameters.
```math
 d=\lceil 200 a^{1/4}\ln a\rceil,\quad
 t=\lceil100d\ln a\rceil,\quad
 s=30,\quad L=\sqrt n/4,\quad h=k-b-t-s-2.
```
Eventually $`n-2(h+1)\le L`$ since $`b+t+s=o(\sqrt a)`$. Let $P$ be the orthogonal projection onto characters of degree **greater** than $h$. Put
```math
 f(\lambda)=T_d\!\left(1+\frac{2(\lambda-L)}{n+L}\right),
 \quad \mu=q^{-1}\mathrm{tr}(f(H)^2),\quad
 K=f(H)^2/\mu,\quad E=KP.
```
Here $`T_d`$ is the Chebyshev polynomial of the first kind. Both matrices depend only on the distance between their two indices. Indeed the cube translations and digit permutations preserve both $H$ and the degree spaces. We will use
```math
 \begin{aligned}
 K_{xx}&=1,\qquad K_{xy}=0\quad\text{if }\mathrm{dist}(x,y)\gt 2d,\\[0pt]
 |K_{xy}|&\le (2\sqrt{d/n})^{\mathrm{dist}(x,y)},\\[0pt]
 \sum_y E_{xy}^2&\le a^{-300}. \qquad (2)
 \end{aligned}
```

For the last line use the [Chebyshev estimate in the parent](https://github.com/amcnamara/research-complexity/blob/b681e04a050a302e7a4c9d8df8ec89e16e7f1d24/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-profile-access/local.md#a-local-matrix-on-the-digit-cube). For completeness, the eigenvalue $Z$ at a uniform character is a sum of $n$ independent fair signs. Its second and fourth moments are $n$ and $`3n^2-2n`$. At least $`3n/4`$ of the second moment is on $`|Z|\ge\sqrt n/2`$, so Cauchy-Schwarz and symmetry give $`\Pr(Z\ge\sqrt n/2)\ge3/32`$. On that event the polynomial argument is at least $`1+1/(4\sqrt n)\ge\cosh(1/(2n^{1/4}))`$ for large $n$. Thus $`\mu\ge (3/128)\exp(d/n^{1/4})\ge a^{150}`$ eventually, using $`T_d(\cosh u)=\cosh(du)`$. On the range of $P$ the eigenvalues of $H$ lie in $`[-n,L]`$, so $`|f|\le1`$ there. The operator norm of $E$ is at most $`a^{-150}`$. The squared norm of any row has the claimed bound.

For the other lines write $`z_x=f(H)e_x/\sqrt\mu`$. These are unit vectors by symmetry and the trace normalization. Each is radial about its index and supported in the ball of radius $d$, since each step flips just one digit. The matrix $K$ is their Gram matrix. Under the squared mass of $`z_x`$, the chance of disagreement with $x$ on all of any specified $j$ digits is at most $`(d/n)^j`$. Conditional on the number of flips the set is uniform, and the successive fractions for those specified digits are at most $`d/n`$. For $x,y$ at distance $r$, split the inner product by the subset of the $r$ disagreements on which the summation point differs from $x$. For a subset of size $j$ the other $`r-j`$ digits differ from $y$. By Cauchy-Schwarz the absolute contribution is at most $`(d/n)^{r/2}`$. Summing the $`2^r`$ bounds proves the distance exponent in (2).

Use one further polynomial on the distance $r$,
```math
 U(r)=\prod_{i=1}^s (1-r/i).
```
Its value is one at zero and vanishes for $`1\le r\le s`$. At larger integers its absolute value is $`\binom{r-1}{s}\le\min(a^s,2^r)`$ for $`r\le n`$. For fixed $x$, $`U(\mathrm{dist}(x,y))`$ is a polynomial of degree at most $s$ in the digits of $y$. Consequently
```math
 |K_{xy}U(\mathrm{dist}(x,y))|\le a^{-10}\quad (x\ne y). \qquad (3)
```
Indeed for $`r\gt30`$ the product is at most $`(4\sqrt{d/n})^r`$, and $`4\sqrt{d/n}\le a^{-1/3}`$ eventually.

## The signed identity for a chosen pattern

The two words at every changed row are called its endpoints. Give the $B$ endpoint sign $`+1`$ and the $A$ endpoint sign $`-1`$, independent of any input sign selectors. Fix one endpoint $v$ at $x$ with sign $`\sigma`$, and a data position distinguishing its mate. A test $F$ requires agreement with $v$ at this position and at a list of at most $t$ more data positions. Repetition is allowed. For **each** requested data column $j$ define
```math
 g_j(y)=U(\mathrm{dist}(x,y))
 \left(\mathbf 1_{F(B(y))} B_j(y)-\mathbf 1_{F(A(y))} A_j(y)\right).
```
Then $`P g_j=g_j`$. Indeed a character of degree at most $h$ times the digit polynomial expands into terms using at most $`h+s`$ free digits. After adding the fixed digits, the test and column $j$, each term uses at most $`b+h+s+t+2=k`$ named positions. Its two counts cancel. This argument applies separately to any test, including tests specific to an endpoint. It gives the exact identity
```math
 \sum_y K_{xy}g_j(y)=\sum_y E_{xy}g_j(y). \qquad (4)
```
The left side has local support. The right side can use the small squared norm in (2). Unchanged rows have zero contribution on both sides.

One may use different tests for different endpoints. It would be unjustified to promote a mean over rows for a fixed test to a guarantee for tests chosen separately at every row. Here the degree identity is exact for all of them.


## One sample, two decoding rules

Count matches to a test among endpoints at changed rows within distance $`2d`$ of $x$, **excluding** row $x$. If some test has at most $`a^6`$ matches, call the endpoint sparse and fix one such test before sampling. Otherwise call it dense. Sample changed rows independently with probability $`p=a^{-4}`$, storing each sampled address with both full words. One sample will work for the whole block.

**Sparse endpoint.** At row $x$ only $v$ passes the test, so the diagonal term in (4) is $`\sigma v_j`$. By (3) the other terms on the left have total absolute contribution at most $`a^{-4}`$. Use the estimator
```math
 Z_j=\frac1p\sum_{y\ \mathrm{sampled}} E_{xy}g_j(y).
```
Its mean is the right side of (4). Independence and $`|g_j(y)|\le a^{30}`$ give
```math
 \mathrm{Var}(Z_j)=\frac{1-p}{p}\sum_y E_{xy}^2 g_j(y)^2
 \le a^{4+60-300}=a^{-236}.
```
The chance of an error from the mean exceeding $`1/8`$ in **any** data position of this endpoint is at most $`64w a^{-236}`$ by the second moment bound. If that happens store this endpoint literally. Testing every bit to decide whether to do this is free preparation.

Use dyadic approximations to the $`n+1`$ possible entries of $E$ with absolute errors at most $`2^{-3a}`$. The deterministic error in any sum is at most $`q a^{34}2^{-3a}\lt1/8`$ eventually. Thus for every sparse endpoint without a literal record, compare the rounded estimator times $`\sigma`$ with $`1/2`$ to recover $`v_j`$. All coefficients have polynomial bit length. The only endpoint-specific data needed are the test positions and their required values, the side being implicit.

**Dense endpoint.** Every test has matches at more than $`a^6/2`$ distinct other rows nearby, as a row supplies at most two endpoints. The probability that the sample misses every one of them is at most $`\exp(-a^2/2)`$. There are at most $`(w+1)^t`$ test lists after fixing the distinguishing position, by padding with blanks. Declare a literal exception if any list has no sampled match. The probability is at most $`(w+1)^t\exp(-a^2/2)\le a^{-20}`$ eventually.

For every remaining dense endpoint, consider the set of sampled endpoints in this neighborhood at other rows agreeing on the distinguishing bit. Its size is bounded by $`2(a+1)^{2d}`$, by listing flips with padding. For **any** probability distribution on the data positions, some member has disagreement mass at most $`1/4`$. Otherwise take $t$ independent draws from that distribution. The chance that even one member matches all draws is at most
```math
 2(a+1)^{2d}(3/4)^t\lt1.
```
But every list is matched. This finite argument allows the distribution to depend arbitrarily on this row and its earlier predictions.

Start with weight one at each data position. Choose a member wrong on at most one quarter of the total weight and double the weight of every mistake. Do this $`\ell=\lceil100\ln a\rceil`$ times, allowing repeats. The total weight at the end is at most $`w(5/4)^\ell\lt 2^{\ell/2}`$ eventually. A coordinate with at least half the votes wrong would already have that much weight. Hence a **strict majority** recovers each bit, using the same list for the entire word. Store each vote by at most $`2d`$ digit flips from $x$ and a side bit.

**Fixing the sample.** The expected sample size is at most $`q a^{-4}`$. The expected number of literal exceptions across **both** endpoints is at most $`2q a^{-20}`$ for large $a$. Choose one outcome with their sum at most $`2q a^{-4}`$. There is no random choice by the reader. The sample and exception tables with names use $`O(q a^{-2})`$ bits, and all row records with tags and spare padding use
```math
 O\big(q(1+t\log a+\ell d\log a)\big)=O(qR).
```
The radial coefficients, fixed block name and field lengths use polynomial space in $a$, absorbed since $q$ is exponential. This proves (1). If there are no changed rows the flags alone suffice.

## Local work cost

The prepared block lists rows in the free digit order, including unchanged flags. For a selected local row number, find its record with a moving binary counter and keep its digits in scratch. For a literal exception search the exception list by name. For each vote compute the sampled name from the selected digits and fetch its requested bit. For the sparse rule visit each sampled pair, compare both words to the short test, form its signed contribution at the requested column and sum the rounded terms using the distance from the selected row. The digit and constant columns come directly from the name. The reader need not evaluate a Chebyshev polynomial or perform a spectral transform.

For clarity, a scan with a register of length $`O(a^3)`$ on other tracks shifts it across one physical cell by one sweep and return. It can keep the name, pattern or vote list, accumulator, radial coefficients, one sampled pair and counters. Such a register fits since names have $`O(a)`$ bits, each stored word has $`a^2`$ bits and each rounded coefficient has $`O(a)`$ bits. Use a common scale $`2^{3a}`$. A sum of $q$ terms multiplied by $`a^4 U(r)`$ still takes $`O(a)`$ bits beyond its binary point and $`O(a)`$ before it. Compute the integer $`U(r)`$ by the fixed product with denominator $`30!`$. No precision grows with the number of tape traversals.

Even treating the data of each record as $`O(a^3)`$ bits, one can load it into moving scratch and use $`O(a^{20})`$ moves per record. For instance, use indexed scans of scratch for every elementary bit operation, with $`O(a^3)`$ moves per operand, at most $`O(a^3)`$ position comparisons on fields of length at most $`O(a^3)`$, and schoolbook multiplication on those fields. Padding the register and locating its ends use prepared length marks. At most $`O(a)`$ traversals of the list suffice even if repeated once per vote. A loose bound of $`O(a^{24}(q+1))`$ moves covers the lookup with one head. The [transfer](movement.md) chooses blocks small enough for this term. No constant-time indirect addressing is used.
