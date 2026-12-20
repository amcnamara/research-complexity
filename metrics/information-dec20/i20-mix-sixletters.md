# Constant cross coefficients suffice on the six-letter law

MIX · i20-mix-sixletters · Start `c32d07a99` · Hand proof with partial formal checks.

## Answer

For $`x\in\{-1,1\}`$ and $`y\in\{-1,0,1\}`$ take $`p(x,y)=2^{xy}/7`$ and $`P=p^{\otimes n}`$. Use natural logs and $`\kappa=\log 2`$. One hidden label selects a law on all visible pairs before sampling. Sampling randomness is free. A component may have arbitrary fields linear in $`x_i,y_i`$, and arbitrary two-block terms $`(x_i,y_i)A_{ij}(x_j,y_j)^\mathsf T`$ on the complete graph, with an entry cap on the combined coefficients. There are no within-block interactions, separate $`y_i^2`$ terms or additional hidden variables.

**A fixed cap of 2 suffices.** There are positive mixtures with

```math
 \max_{i\lt j}\|A_{ij}\|_{\rm entry}\le2,\qquad
 \log M=O(n^{2/3}\log n),\qquad
 \mathrm{TV}(P,Q_*)\to0. \qquad (1)
```

Here $`\|A\|_{\rm entry}`$ means the largest absolute entry. For every constant cap at least two and every fixed global TV tolerance strictly between zero and one, the least label count is therefore subexponential and, by the earlier polynomial criterion, superpolynomial. We do not determine the least constant cap.

The issue in [`61285a5ec`](i20-mix-blockcaps.md#six-letters-and-an-unbounded-local-price) is that a local positive semidefinite quadratic would require the mixed coefficient $`\kappa`$ and zero second diagonal. This is impossible, though one can approach the local table by letting the first diagonal diverge. The [fixed-cap polynomial criterion](i20-mix-featurecap.md), checked at [`d6579429e`](i20-check-featurecap.md), rules out polynomial count. The [shrinking-cap obstruction checked at `43d276c7a`](i20-check-blockcaps.md) forces exponential count for cross coefficients bounded by $`C\log(n)/\sqrt n`$. On the [ten-letter control](i20-mix-blockcaps.md#vanishing-caps-can-accommodate-a-diverging-local-completion), a faster local approximation permits a direct product approximation followed by a Gaussian construction. Here [SYNTH at `9bf8f41a7`](i20-synth-curvature.md) shows that even mixtures of product surrogates with local first diagonal $`o(\sqrt n)`$ need exponential count at fixed error. That restriction concerns an intermediate model. We use a joint constraint on the signs and sum the **unnormalized** visible laws. The proof of (1) is independent of the surrogate lower bound.

## Signed lines and integer labels

Take $`q=2^k`$ the least power of two at least $`n^{1/3}`$ and $`d=q^2`$. It suffices to consider large $n$. In the affine plane over the field of $q$ elements, use all lines

```math
 v=a u+b,\qquad a,b\in\mathbb F_q.
```

On a line use each of the $q$ sign characters $`(-1)^{h\cdot u}`$ of the binary coordinates of $u$, extended by zero off the line. Each slope gives a basis of $d$ orthogonal columns of squared length $q$. Columns of different slopes have inner product of absolute value one because they meet once. These are the real frames from [`264764470`](i20-synth-frames.md#real-frames-for-every-size). Select any $n$ of the $`q^3`$ columns and collect them in the integer matrix $B$ with columns $`c_i`$. In particular,

```math
 B B^\mathsf T\preceq q^2 I,\qquad
 \langle c_i,c_i\rangle=q,\qquad
 |\langle c_i,c_j\rangle|\le1\quad (i\ne j). \qquad (2)
```

Use one label for each **distinct** value $`s\in B\{-1,1\}^n`$. There are at most $`(2n+1)^d`$ such labels. Write $`x,y`$ also for the two vectors of length $n$. At label $s$ use the positive unnormalized table

```math
 R_s(x,y)=P(x,y)\exp\left(
 \frac{\kappa}{q}\langle s-Bx,By\rangle-\|s-Bx\|^2
 \right). \qquad (3)
```

The within-pair terms $`\kappa x_i y_i`$ in $`\log P`$ cancel against the diagonal of $`B^\mathsf T B`$ in the mixed term. The diagonal of the square contributes only constants since $`x_i^2=1`$. All remaining terms are free fields, constants or cross blocks

```math
 A_{ij}=-\langle c_i,c_j\rangle
 \begin{pmatrix}2&\kappa/q\\[0pt]\kappa/q&0\end{pmatrix}.
```

They obey the cap. Give each label weight proportional to the sum of its table, and at that label use the normalized table. The mixture is the normalization of $`\sum_s R_s`$. This specifies weights before drawing the word.

## Cost of wrong sums

On each word the term $`s=Bx`$ gives exactly $`P(x,y)`$. Every other label has $`s-Bx=2z`$ for a nonzero $`z\in\Lambda=B\mathbb Z^n`$. For fixed $x$ each such difference occurs at most once. For an upper bound sum over all nonzero $z$ in this same integer span for every word. Under $P$ the $`y_i`$ are unconditionally independent and symmetric in $`[-1,1]`$. Hence

```math
 \mathbb E_P\exp\left(\frac{2\kappa}{q}\langle z,By\rangle\right)
 \le\exp\left(\frac{2\kappa^2}{q^2}\|B^\mathsf Tz\|^2\right)
 \le\exp(2\kappa^2\|z\|^2).
```

The first bound follows from $`\cosh t\le e^{t^2/2}`$. It uses the unconditional law after enlarging the sum of nonnegative terms. Conditioning on $x$ here would change the means. Since $`4-2\kappa^2\gt3`$, the excess mass is at most

```math
 \sum_{z\in\Lambda\setminus\{0\}} e^{-3\|z\|^2}. \qquad (4)
```

If this tends to zero then normalization leaves TV tending to zero. Indeed the normalized sum consists of $P$ with weight one divided by one plus the excess, and the normalized excess with the remaining weight.

## Why the integer span has small mass

Write $`J=\lceil\log_2 k\rceil`$. We show that the sum in (4), with zero included, is at most $`1+o(1)`$. The key is a restriction on binary digits even after carries.

Identify the $d$ coordinates with binary inputs in $2k$ variables. A column as a function of the input is the indicator of $k$ affine binary equations multiplied by a sign character. Its multilinear integer polynomial on the binary cube has each coefficient of degree $t$ divisible by $`2^{\max(0,t-k)}`$. In fact the sign of a parity is a product of factors $`1-2u_j`$, up to an overall sign, and an equation indicator is $`(1+\chi)/2`$ for the appropriate signed parity $`\chi`$. In their product the only denominators contribute $`2^k`$. A term of degree $t$ after reducing repeated variables to the first power has used at least $t$ factors of two in its numerator. Integrality also follows by inclusion-exclusion on subsets since values are integers. Field multiplication by the fixed slope is binary linear, so the line equations here do have the stated affine form.

The divisibility is preserved under integer linear combinations. If $`z\in\Lambda`$ has all entries divisible by $`2^j`$, inclusion-exclusion also gives divisibility of every polynomial coefficient by $`2^j`$. Dividing by $`2^j`$ and reducing modulo two now shows

```math
 2^{-j}z\bmod 2\ \in\ {\rm RM}(k+j,2k)
 \ \subseteq\ C={\rm RM}(k+J,2k)\qquad(0\le j\lt J), \qquad (5)
```

where $`\mathrm{RM}(r,m)`$ consists of evaluations of binary polynomials of degree at most $r$ on $m$ bits.

### Weight bound used

The rate of $C$ tends to $`1/2`$ since it is the probability that a fair binomial of size $2k$ is at most $`k+J`$, with largest atom $`O(1/\sqrt k)`$. Its minimum nonzero weight is at least $`D=2^{k-J}`$. For the latter standard bound, splitting on a variable gives two equal halves if the polynomial is independent of that variable. Otherwise their difference is nonzero of degree one less and its weight is at most the sum of the two weights. Induction from constant polynomials proves the bound.

Use [Samorodnitsky and Sberlo, *On codes decoding a constant fraction of errors on the BSC*, arXiv:2008.07236v2, Proposition 1.3, first bullet](https://arxiv.org/pdf/2008.07236v2#page=2). For this positive-rate binary Reed–Muller family the weight counts satisfy $`a_w\le O((1-R_*)^{-2(\log 2)w})`$ with $`R_*\to1/2`$. In particular $`a_w\le C_0\,4^w`$ for a common constant $`C_0`$ and all large $k$. The constant prefactor in this proposition is important. A generic subexponential prefactor could exceed the gain at the minimum weight. We use only this enumerator result.

For $`0\le t\le1`$ the sum of $`t^{\mathrm{wt}(b)}`$ on any coset of the binary code $C$ is at most its sum on $C$. Indeed make a random set of coordinates by including each independently with probability $t$. The sum is the expected number of words supported in this set. In each realization, if the coset has any such word, subtracting it injects the supported coset words into supported codewords.

### Sum over digit prefixes

Write each integer coordinate as its sign times the binary expansion of its absolute value. Thus

```math
 z=\sum_{j\ge0}2^j b_j,\qquad b_j\in\{-1,0,1\}^d,\qquad
 \|z\|^2\ge\sum_{j\ge0}4^j\mathrm{wt}(b_j).
```

The inequality holds coordinatewise because all nonzero digits of a coordinate have the same sign. Fix a prefix of signed digits below $`j\lt J`$. Any two possible completions differ by a member of $`\Lambda`$ divisible coordinatewise by $`2^j`$. By (5) their next **support vectors** differ modulo two by a word of $C$. Hence the possible supports at this step lie in one coset. The signs give at most $`2^w`$ choices per support of weight $w$. The total weight of children of any realized prefix, using only the factor for digit $j$, is bounded by

```math
 \sum_{w=0}^d a_w(2e^{-3\cdot4^j})^w
 \le 1+C_0\sum_{w\ge D}(8e^{-3})^w .
```

Since $`8e^{-3}\lt1`$, multiplying these bounds over $J$ levels gives $`1+o(1)`$. For every later level permit all ternary digits independently. The remaining product is bounded by

```math
 \prod_{j\ge J}(1+2e^{-3\cdot4^j})^d
 \le\exp\left(2d\sum_{j\ge J} e^{-3\cdot4^j}\right)=1+o(1),
```

since $`4^J\ge k^2`$ and $`d=4^k`$. These estimates apply first to vectors with a finite common bound on digit lengths and then to all vectors by increasing that bound. Zero has weight one. Thus (4) vanishes and proves (1).

## Checks and remaining question

The [Python checks](i20-mix-sixletters.py) run with `python3.13 -B` and NumPy. They verify the signed bases for $`q=2,4,8,16`$, integer multilinear divisibility and 4,340 quotient columns with binary carries, including equality in the degree bound. They test all 256 shifts of a small coset enumerator. The 2,788,992 word-label comparisons enumerate every word and distinct label in three small instances and compare the legal linear and cross scores with (3). For $`q=2`$ at six sites, there are 54 distinct labels for 64 sign words, excess mass about 0.00679 and TV about 0.00244. This checks multiplicities at collisions.

[Lean](i20-mix-sixletters.lean) verifies the support-restricted coset injection, summing a conditional prefix bound, mixed cancellation and the scalar exponential estimate. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero with only standard axioms. Frame construction, digit divisibility, external weight bound, mixture normalization and asymptotics remain outside the formal coverage. The external proposition covers binary weight counts. The integer sums and the visible mixture are deductions here. Priority and independent verification are open.

The decision here is existence at a fixed finite cap for this law. The gap between a shrinking cap covered by the exponential obstruction and the constant construction remains. In particular multiplying the penalty by a vanishing factor would lose the geometric bound at digit zero. A new small-coefficient construction or a converse for coordinated sums would change that question. Nothing here establishes sufficiency of membership in the closure of local quadratic representations for all finite feature alphabets.
