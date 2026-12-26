# Threshold for partial functionality

[Board model and product bound](product.md) · [Finite checks](blocks.py) · [Surplus register](../../../../../../OBLIGATIONS.md)

**Claim for review.** Uniformly for $`0\le k\le2n`$,

```math
\log T(n,k)=\Theta(\log n+k^2/n)\qquad(n\to\infty). \qquad (4)
```

Thus the cost is polynomial along a sequence exactly when $`k=O(\sqrt{n\log n})`$. At $`k=\lfloor n/2\rfloor`$ the cost is exponential in $n$. The lower bound even holds on the promise of at most two marks per plain row and at most one per functional row, allowing empty rows. The exponential part uses boards with no collisions at all. The bound allows arbitrary cancellation and all literal refinements.

We give a proof independent of the earlier functional leading constant and subset estimate. The two ingredients for the lower bound are a product restriction and the row-deletion method of [Tripodo, Hexagon v1, Lemmas 8–10 and 15](https://hexagonmath.org/pdf/2611.01187v1#page=3). We include the needed argument and use a two-hole table with explicit calibration.

## Two row-deletion tests

On a board with $m$ rows and $`p\lt m`$ holes, identify a board with no same-hole collision with a word of length $p$ over $`0,1,\dots,m`$. Each letter is an empty hole or the unique row using the hole. A literal cube in a hole becomes the empty set, a singleton positive label, or any set containing zero.

Take a signed law $L$ on words over $`0,\dots,m-1`$ of total one, invariant under permuting the nonzero labels, with absolute value at most one on each product of such sets. Extend to $m$ rows by assigning to each word the same per-word weight as its pattern had under $L$. The pattern records zeros and which nonzero positions agree. Every pattern is available since $`p\le m-1`$. Give all boards with collisions weight zero.

On any empty-row column the sum is exactly an allowed box sum for $L$ by deleting that row and renaming the others. A collision column vanishes, and if $L$ is supported on partial matchings all within-row columns vanish. A pattern using $v$ nonzero labels has its number of realizations multiplied by $`m/(m-v)`$ on extension. Therefore the test has total mass

```math
\mathbb E_L\frac{m}{m-v}
=m\int_0^1\mathbb E_L x^{m-1-v}\,dx . \qquad (5)
```

The expectation is a finite signed sum. Additional literals imposed simultaneously with the source were included in the deletion argument.

### Plain block with at most two marks per row

Let $`K\ge5`$, $`b=\lfloor K/5\rfloor`$, $`q=2b`$. Use $b$ independent two-hole blocks, each with four local nonzero labels. On one block take the signed table $`\nu`$ given by

```math
2\nu=
\begin{pmatrix}
2&-\mathbf1^\top\\[0pt]
-\mathbf1&\mathbf1\mathbf1^\top-2I_4
\end{pmatrix},
\qquad \mathbf1=(1,1,1,1)^\top.
```

The masses according to whether zero, one or two distinct nonzero labels occur are $`1,-6,6`$. To check calibration, summing rows over a positive singleton gives $`-1/2`$ at zero, $`-1/2`$ at its label and $`1/2`$ elsewhere. A singleton or a set containing zero thus sums to a value in $`[-1,1]`$. For a set consisting of zero and $s$ labels the sum at zero is $`1-s/2`$, at each of the $s$ labels it is $`(s-3)/2`$, and on the others it is $`(s-1)/2`$. For $`s=0,1,2,3,4`$ respectively, all existing coordinates have modulus at most one. The extrema on sets containing zero, found by adding all negative or all positive nonzero-label coordinates to the zero coordinate, are

```math
[-1,1],\quad[-1/2,1/2],\quad[-1,1],\quad[-1/2,1/2],\quad[-1,1].
```

The empty set gives zero. Inject all $`4b`$ labels jointly and uniformly into the $`K-1`$ available labels. This is possible since $`4b\le K-1`$. For each injection the pulled-back box is a product of allowed sets, so calibration survives the product and averaging. The blocks have disjoint labels, hence the distinct counts add. Each row occurs at most twice, even after extension. Formula (5) yields

```math
M_P=K\int_0^1 x^{K-1-2b}(6-6x+x^2)^b\,dx
\ \ge\ \frac K{200}(9/10)^3(101/100)^b. \qquad (6)
```

Indeed the integrand is nonnegative. On $`[9/10,181/200]`$ the quadratic is at least $`1389/1000`$, so multiplying by $`x^3`$ gives at least $`101/100`$. The remaining power is $`K-1-5b\le3`$. This proves an exponential lower bound for the plain block with all refinements, including positive pins. The two-hole table only needs to cover this fixed ratio of rows to holes.

### Functional block

Let $`m-p\ge2`$. Inject the $p$ holes uniformly into $`m-1`$ labels and give the assigned mark in each hole weight $`2`$ if present and $`-1`$ if absent. The product law averaged over injections has mass one and is supported on partial matchings. A box prescribing $s$ nonzero positions must prescribe distinct labels to survive. The probability the injection hits them all is $`1/(m-1)_{\underline s}`$, where the subscript denotes falling factorial. At these positions the factors are $`2`$. Every other factor is $`0`$, $`1`$ or $`-1`$. Thus the modulus is at most $`2^s/(m-1)_{\underline s}\le1`$, since each denominator factor is at least two. By (5) the lifted mass is

```math
M_F=m I(m-p,p),\qquad I(d,p)=\int_0^1 x^{d-1}(2-x)^p\,dx . \qquad (7)
```

Write $`\Delta=2p-m\gt0`$. On $`0\le v\le1/2`$ one has $`\log(1\pm v)\ge\pm v-v^2`$ by differentiation. Set $`x=1-v`$. The log integrand in (7) is at least $`\Delta v-mv^2`$, hence at least $`\Delta^2/(8m)`$ on $`[\Delta/(4m),\Delta/(2m)]`$. Thus

```math
M_F\ge\frac{\Delta}4\exp(\Delta^2/(8m)). \qquad (8)
```

## Combining the tests

Take $`K=\min(k,\lfloor n/2\rfloor)`$, initially $`K\ge5`$, and use the $q$ from (6) in [the product restriction (2)](product.md). On the other block $`m=2n-K`$, $`p=n-q`$ satisfy $`m-p\ge n/2`$ and $`\Delta=K-2q\ge K/5`$. After the ordinary cube normalization of each test, one product signed measure gives

```math
T(n,k)\ge
\min\left\{\frac K{200}(9/10)^3(101/100)^{\lfloor K/5\rfloor},
\frac K{20}\exp(K^2/(400n))\right\}. \qquad (9)
```

These measures use only the restricted boards stated after (4). If $`k\gt K`$ the extra plain rows have been treated as functional, so they too occur at most once. Independently, uniform random maps give $`T(n,k)\ge n^2`$ for all $k$. Every empty-row or within-row column vanishes on maps and each collision has probability at most $`1/n^2`$. Taking the larger lower bound proves the lower side of (4), since $`K=\Omega(k)`$ for $`k\ge5`$ and $`K\le n`$. Either witness may be chosen in advance for the applicable regime.

## Upper bound on every input

For $`k\le n/2`$ keep the $`m=2n-k`$ functional rows in (3) and write $`d=m-n=n-k`$. If the retained board has $z$ empty holes, the number of marks after the first in each hole, plus empty rows, minus marks after the first in each row, is $`d+z`$. Count each later mark by prescribing the first mark, all preceding zeros and the later mark. These are allowed columns. Multiply by

```math
\frac1{d+z}=
\sum_{H\subseteq[n]}
\frac{(-1)^{|H|}}{d\binom{d+|H|}{|H|}}\,
\mathbf1_{\text{every hole in }H\text{ is empty on retained rows}} .
```

This is the expansion of $`\int_0^1 x^{d-1}x^z\,dx`$ in powers of $`1-x`$. Before merging the cost is at most $`(m+n\binom m2+m\binom n2)I(d,n)`$, as in [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6). There are at most $`O(n^3 2^n)`$ terms, degree at most $mn$ and $`O(n)`$ bits per unmerged rational coefficient. Extra marks and empty rows anywhere outside the retained rows have no effect.

Set $`v=1-x`$. The integrand is $`(1-v^2)^{d-1}(1+v)^{k+1}`$. For $`n\ge4`$ it is at most $`\exp(-nv^2/4+(k+1)v)`$. Completing the square and integrating the Gaussian on the real line gives

```math
T(n,k)\le O(n^{5/2})\exp((k+1)^2/n).
```

For $`k\gt n/2`$ keep any $`n+1`$ rows, ignore all within-row sources and apply [Potechin and Zhang, Theorem 2](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). The plain upper bound $`2^{5(n+1)}`$ uses only empty rows and collisions, so it transfers unchanged by evaluating its twin-literal monomials on those rows. Here $`n=O(k^2/n)`$. This completes (4). The statements concern coefficient mass, with no claim that a polynomial mass representation has polynomially many terms.
