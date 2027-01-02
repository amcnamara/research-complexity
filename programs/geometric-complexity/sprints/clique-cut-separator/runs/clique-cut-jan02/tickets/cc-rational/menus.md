# Separately certified quadratic pieces need many different denominators across inputs

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author obstruction. This tests a way to avoid multiplying the whole loss. Even an unlimited number of pieces per input cannot make a small fixed collection of denominators sufficient. The cost here is in the number of possible denominator **functions**. A short rule can generate many functions.

## Statement

For all sufficiently large $r$ consider the [registered grid](../../../../MODEL.md) with field width $`w=dJ`$. There is a family of required inputs satisfying all of the following at once.

* The laws have full support on all $r$-cliques. The mass, every singleton frequency and the leading $`w-9r`$ bits of **each field** are identical across the family.
* Use only words selecting one fixed marker and a subset of $r$ fixed data labels. Split the normalized loss there into any finite sum of nonnegative quadratic functions of the data bits. Coefficients, number of pieces and the split can depend arbitrarily on the complete input. Nonnegative degree-zero or linear pieces are allowed.
* For each piece $f$ positive at the marker alone, require some denominator function $D$ from a common list with $`D(\varnothing)\gt0`$ and $Df$ a sum of squares on the data cube. The notation $`\varnothing`$ always refers to the data bits. The piece may use other tests elsewhere. Neither a common denominator for different pieces nor a square proof of $D$ is required. Arbitrary real functions $D$ are allowed, identified up to positive scaling.

If all the indicated products have square bases of degree $`o(r^{1/7})`$, the list has length at least $`2^{r-o(r)}`$. The same holds if, for each such product separately, the bases together use $`\exp(o(r^{1/7}))`$ distinct ordinary multilinear monomials, with no bound on degrees. In particular even a list tailored to the entire common profile above must be exponentially long. The claim permits arbitrary redesign of the pieces in this model. It does not require a method to cover all possible hidden decompositions of an input.

The near-maximal exponent uses a tunable parameter. Fix any $`0\lt\rho\lt1/2`$. The proof gives at least $`2^{(1-H_2(\rho))r}/(r+1)`$ denominators eventually, where $H_2$ denotes binary entropy.

## Hide a pure trace on the marked words

Take a set $R$ of $r$ data labels, a disjoint marker $b$, and disjoint fillers $`c_1,\ldots,c_{r-1}`$. Use $`u=\lfloor r/2\rfloor`$. Put $`C=\{b,c_1,\ldots,c_{r-1}\}`$. For each $u$-subset $A$ of $R$ use the special masks

```math
 I_A=A\cup\{c_1,\ldots,c_{r-u}\},\qquad
 I_i=\{b,i,c_1,\ldots,c_{r-2}\}\quad(i\in R\setminus A).
```

Write $e_I$ for a mask's pair indicator. Use the integer array

```math
 Y_A=2^{w-2}e_C+2^{8r}\left(e_{I_A}+\sum_{i\in R\setminus A}e_{I_i}\right)
     +\sum_{|I|=r}e_I . \qquad (1)
```

The last sum uses all $`3r`$ labels. Each data label occurs once among the special masks, and the marker and filler counts are independent of $A$. Mass is common. Each entry after removing the first term is less than $`2^{9r}`$ for large $r$, and $`w\gt9r+2`$. Use the positive fields and zero negative fields. Identical small offsets in both fields also work within the same bound. This is a subfamily of encodings that every correct method must accept.

On $`\{b\}\cup X`$ with $`X\subseteq R`$, the core has one hit and the $I_i$ have one or two. Multiply the normalized loss by the common mass divided by $`2^{8r}`$. The result is

```math
 H_A(X)=g(|A\cap X|)+e(X),\qquad
 0\le e(X)\le \epsilon=r^2\,2^{-5r}. \qquad (2)
```

Indeed each of fewer than $`2^{3r}`$ additional masks contributes at most $`r^2`$ before scaling. Scaling all pieces preserves the hypotheses.

## A positive piece must be nearly proportional

Let $`H_A=\sum_\nu f_\nu`$ be any permitted split. Take the data sets of sizes at most three with exactly one or two hits in $A$, and call their number $N$. The total over these sets and all pieces is at most $`N\epsilon`$. Since $`\sum_\nu f_\nu(\varnothing)\ge1`$, one piece positive there, divided by its value there, gives $p_A$ with

```math
 p_A(\varnothing)=1,\qquad 0\le p_A(X)\le N\epsilon
 \quad\text{on every one of the designated sets}.
```

This follows by taking a weighted average using just the positive pieces at the empty data set. It costs no factor for the number of pieces.

Set $`a=N\epsilon`$. Compare the multilinear coefficients of $p_A$ and $`g(|A\cap X|)`$. On singleton and pair terms internal to $A$ the errors are at most $a$ and $`3a`$ by differencing. For $`j\notin A`$ the first difference $`\Delta_j p_A`$ is affine on the remaining bits. At two distinct singletons from $A$ and their union it has absolute value at most $a$. Hence at zero it has absolute value at most $`3a`$ and its linear coefficients within $A$ have magnitude at most $`4a`$. A mixed difference for two outside labels is constant and can be evaluated at a singleton from $A$, giving absolute value at most $`4a`$. Thus

```math
 \|p_A-g(|A\cap\cdot|)\|_\infty
 \le 4(r+1)^2N\epsilon \le 2^{-4r} \qquad (3)
```

eventually. In the exact case this is the extremality of the pure loss among nonnegative quadratics. Higher-degree pieces would invalidate this coefficient step.

## A quantitative form of the product obstruction

Use [the product proof](blocks.md) at `c3c4a716ad809f0fd14d18a2c1cff8d7c5d2149d` with parameters $`m=1+256t^2`$, $`q=65536m^2t`$. We can take its one-block $L$ with two extra properties. For $U$ uniform expectation,

```math
 L(h^2)\ge 2^{-m}U(h^2)\quad(\deg h\le t+1),
 \qquad \|L\|_1\le 2^m , \qquad (4)
```

where the norm is the total absolute mass on words. Indeed first separate $`g+1/100`$ instead. In the same interpolation proof the lower bound on $`Q(2)-Q(1)`$ becomes $`1/2-3/20=0.35`$, still sufficient. Normalize a strict separating functional at one, adding a small uniform part first if necessary. Replace it by its mixture with $U$ of weight $`2^{-m}`$. This costs at most $`2^{-m}(m^2+1/8)`$ in the mean of $B$, preserving $`L(B)\lt3/25`$ for large $m$. Here the initial $B$ mean is nonnegative by square positivity. Keep the resulting values on parity characters through degree $`2(t+1)`$ and set higher ones to zero. Each retained value has magnitude at most one by factoring the character into two shorter ones and applying Cauchy–Schwarz. Fourier inversion bounds the absolute density relative to $U$ by $`2^m`$. This proves (4).

Consequently $`\Lambda=L^{\otimes q}`$ has norm at most $`2^{mq}`$. For a sum of squares $P$ with bases of degree at most $t$ on the product, the tensor Gram inequality from (4) gives

```math
 \Lambda(P)\ge2^{-mq}U_{\rm prod}(P)\ge 2^{-2mq}\|P\|_\infty .
```

The first inequality follows by expanding the tensor of the uniform lower bound plus a positive semidefinite remainder. For $`G=q^{-1}\sum_i g(J_i)`$, the strict estimate in the product proof gives $`\Lambda(GP)\le-\Lambda(P)/1024`$.

## Shattering forces incompatible products

Assign each $A$ one denominator from the statement for $p_A$. For a fixed $D$, suppose its assigned family realizes every intersection with some $`2mq`$-set of data labels. Partition that set into $q$ blocks of size $`2m`$. Take one assigned mask for the empty trace and one for each whole single block. Set all other data bits to zero. Next retain $m$ bits per block and set the others to zero. Use the *same* restriction throughout.

Choose the largest $t$ with $`2mq\le\rho r`$, so $`t=\Theta_\rho(r^{1/7})`$. In the degree case every selected numerator has bases of degree at most $t$ eventually. In the sparse case choose the retained bits independently and uniformly within each block. Each high monomial survives with probability at most $`2^{-(t+1)}`$, so a union bound over the $`q+1`$ lists gives a choice making the same statement true. Factors of positive scaling can always be put into the square bases.

Call the selected functions on this common restriction $`p_0,p_1,\ldots,p_q`$. By (3), $p_0$ is within $`2^{-4r}`$ of one. Both $`P=Dp_0`$ and $`V=D\sum_{i=1}^q p_i/q`$ are sums of squares with bases of degree at most $t$, and $`P(\varnothing)\gt0`$. Regardless of the size of the values of $D$,

```math
 \|V-GP\|_\infty
 \le 2(1+m^2)2^{-4r}\|P\|_\infty .
```

Indeed $`\|D\|_\infty\le 2\|P\|_\infty`$ on this cube. Applying (4) and the product estimate yields

```math
 0\le\Lambda(V)\le
 \left(-2^{-2mq}/1024+2^{mq}\,2(1+m^2)2^{-4r}\right)\|P\|_\infty\lt0 ,
```

a contradiction. The empty trace recovers a square denominator even when the original list promised no such representation.

Thus each assigned family shatters no set of size $`2mq`$. Its size is at most $`\sum_{j\lt2mq}\binom rj\le 2^{rH_2(\rho)}`$. For the first inequality, split by a last coordinate and recurse on the union and intersection of the two traces. The intersection can shatter only sets of size below $`2mq-1`$, since adjoining that coordinate also gives a shattered set. The resulting Pascal recurrence starts at one for a nonempty family with no shattered singleton. For the second inequality sum the binomial probabilities at parameter $\rho$ and lower bound the probability of each word of weight at most $`\rho r`$ by $`2^{-rH_2(\rho)}`$. There are at least $`2^r/(r+1)`$ possible $A$. Divide, then take arbitrarily small fixed $\rho$.

## What this excludes

A list can depend on the common mass, singletons and protected prefixes. It can also be a union of menus selected using $`o(r)`$ extra bits of advice if each menu has $`2^{o(r)}`$ entries. Those budgets fail. Computing a new denominator from the low bits of the pairs, using higher-degree summands, or proving a joint implication without a split into nonnegative quadratics is outside this bound. The use of $`2^{r-o(r)}`$ functions across inputs is compatible with polynomial work on each one. In particular the pure rule $`1+\binom{J_A}2`$ ranges over many different functions but has a short formula.

The trace count is the classical Sauer–Shelah argument. The construction combines a marked pure trace, quantitative rigidity of a nonnegative split and the product localization bound. This is a hand proof, with the arithmetic coverage of [Localize.lean](Localize.lean) inherited for (2) of the product proof only. Priority and independent verification remain open.

## Checks and adaptive comparison

Run `python3 -B checks.py` from this directory. The exact test covers 24,096 marked choices of mask and data subset at $`4\le r\le8`$. It represents the large common field bit symbolically, checks the carry bound for a common cancellation of seven, compares profile equality, and recovers every special mask. On these inputs the sum over all cliques has a known count $`\binom{3r-2}{r-2}`$ per edge. The high bit identifies the core clique. After subtracting these two arrays and dividing by $`2^{8r}`$, every data label has exactly $`r-1`$ positive neighbors. Together with that label they give the unique special mask containing it. Keep the distinct masks and compare the reconstructed integer array, including the uniform and core terms, to the entire input. This verification suffices for acceptance even if the input was arbitrary. It uses polynomially many additions, bit shifts and comparisons on $`w+O(\log r)`$ bits, plus the polynomial-bit binomial calculation. The uniform term is genuine by symmetry and needs no listing of all its masks. Alternatively its word sign is a quadratic in the word size, with just $`3r+1`$ readings.

For the two parity laws of the [opening controls](../../../../MODEL.md#opening-controls), the script checks all 1,024 word readings and the pure identity. On the three labels corresponding to zero in their pairs the true loss is $`1/4`$ for both laws. Taking the ratio of the averaged pure numerator and denominator instead yields $`4/7`$ and $`1/7`$. The script also checks the genuine block tie, five strict perturbations through $`2^{-8192}`$, the free block and the scalar bounds used in the product proof. Finite checks do not establish the asymptotic claim.
