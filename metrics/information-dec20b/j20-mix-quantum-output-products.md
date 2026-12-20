# Approximating ordered matrix products by terms on few positions

MIX · `j20-mix-quantum-output` · 20 December 2026 · hand argument. This is the product approximation needed to replace the finite deterministic maps in [the classical conversion](j20-mix-output-general.md). It works for continuous ranges of child products, including noncommuting unitary updates written as real matrices.

## Input, arity and error

At each of $n$ positions a letter selects a real $`D\times D`$ matrix $`M_i`$. The finite alphabets and tables can be arbitrary. Draw the letters independently with arbitrary marginals. Use Euclidean operator norm. Suppose that for fixed $`0\lt\alpha\le1`$ and $`C\ge1`$ every consecutive subproduct satisfies

```math
 \mathbb E\|M_i\cdots M_j\|^\alpha\le C .\qquad (1)
```

A function has arity at most $k$ here if it is a finite **sum** of real functions each using at most $k$ specified letter positions. Products add the arity costs and sums take their maximum. Give an array the maximum arity of its entries. We allow arbitrary coefficients and any finite number of terms.

**Product lemma.** Fix $`D,\alpha,C`$ and $`0\lt\eta\lt1`$. The worst minimum arity $`r_{D,\alpha,C}(n,\eta)`$ of an array $G$ with

```math
 \Pr\{\|G-M_1\cdots M_n\|\gt\eta\}\le\eta
```

satisfies $`r_{D,\alpha,C}(n,\eta)=o(n)`$, uniformly over the inputs satisfying (1). No boundedness of $G$ is asserted off the high-probability set. In particular, the statement by itself does not control normalized exponentials.

## Arity prices

Define

```math
 a_{D,\alpha,C}=\sup_{0\lt\eta\lt1}\limsup_{n\to\infty}\frac{r_{D,\alpha,C}(n,\eta)}n, \qquad A=\sup_{D,\alpha,C}a_{D,\alpha,C}.
```

All prices lie in $`[0,1]`$. We use two costs for a child interval. A matrix entry or its affine function costs asymptotically at most $`a=a_{D,\alpha,C}`$ times the child length, at any fixed probability and accuracy tolerances. Any fixed polynomial in the entries of its product costs at most $A$ times that length. To see this, represent a monomial of positive degree $h$ as an entry of the product of the $h$-fold tensor powers of the original matrices. These satisfy (1) at dimension $`D^h`$, exponent $`\alpha/h`$ and bound $C$. Add the approximations, taking their tolerances small enough for the fixed coefficients and desired error by a union bound. The same argument works for fixed finite lists of polynomials of bounded degrees and coefficients. All bounds are uniform in the actual matrix tables. No polynomial lift is charged for a factor that is merely affine.

We prove $`a\le(4/5)A`$ for each fixed triple. The improvement has to be independent of the triple for this argument. The fractional arity saving in a single level of the proof can itself be extremely small and depend on the triple.

## A random default in each child

Choose $`H\ge2`$ so large that $`C/(H/2)^\alpha\le1/16`$. Choose $`0\lt\rho\lt1`$ sufficiently small below, and put $`\lambda=(\rho/H)^{D^2}`$. We can require $`\lambda\le1/8`$. Both are fixed before choosing $`\eta`$ and the number of children.

Divide the input into $b$ nearly equal consecutive children, $b$ large and fixed while $n$ tends to infinity. Denote their ordered products by $`X_j`$. Independently for each child choose a matrix $`B_j`$ with entries independent uniform on $`[-H,H]`$, independently of the input. Mark $j$ if every entry of $`X_j-B_j`$ has magnitude at most $`\rho`$. Given $`X_j`$ the chance of this mark is at most $`\lambda`$, and is exactly $`\lambda`$ if $`\|X_j\|\le H/2`$. Thus the mark indicators are independent before freezing defaults, with probabilities in $`[15\lambda/16,\lambda]`$ by (1). Write $J$ for the marked set and $`m=|J|`$. With probability tending to one as $b$ increases, uniformly in the source,

```math
 3\lambda b/4\le m\le2\lambda b .\qquad (2)
```

For example use the variance bound $`b\lambda`$. On (2) we will truncate the expansion of the ordered product around the defaults **on the marked children only**, retaining at most $`r=\lfloor\lambda b/4\rfloor`$ differences there. Unmarked children keep their full matrices.

### Error of the truncation

Let $E$ denote the discarded matrix, defined by this truncation even outside (2). For any specified marked set $J$ of size $m$, the discarded sum ranges over subsets $`U\subseteq J`$ of size greater than $r$. Each term uses differences on $U$, defaults on $`J\setminus U`$, and the full unmarked runs in order. Its norm is bounded by

```math
 (D\rho)^{|U|}(DH)^{m-|U|}\prod_{\text{unmarked runs }I}\|X_I\|,
```

where $`X_I`$ denotes the ordered product of the child matrices on run $I$. For fixed input the probability of this exact pattern is at most $`\lambda^m`$. After this bound we integrate under the **original independent input law**. The unmarked runs are then independent for the specified set $J$, and each has moment bounded by $C$ because it is one consecutive interval. We do not condition their moments on an absence of marks.

Take $`\rho`$ so small that $`D\rho\lt1`$. Using subadditivity of the $`\alpha`$-power, counting at most $`2^m`$ choices for $U$, and bounding the number of runs by $`m+1`$, we get

```math
 \mathbb E\|E\|^\alpha \le C(D\rho)^{\alpha\lambda b/4}       \sum_{m=0}^b \binom bm [2C(DH)^\alpha\lambda]^m \le C\exp\left(\lambda b\left[2C(DH)^\alpha+\tfrac{\alpha}{4}\log(D\rho)\right]\right). \qquad (3)
```

Choose $`\rho`$ so the bracket is below $`-1`$. Its effect on $`\lambda`$ changes the required branching but keeps it a fixed positive fraction. Thus (2) and $`\|E\|\le\eta/3`$ hold simultaneously outside a set of joint probability below $`\eta/4`$ if $b$ is sufficiently large for $`\eta`$.

## Checking marks only on queried children

The truncation just described looked at all children to identify $J$. Paying for this would lose the saving. Expand the full product using all defaults. For $`S\subseteq\{1,\ldots,b\}`$ let $`W_S`$ be the ordered product using $`X_j-B_j`$ on $S$ and $`B_j`$ elsewhere. For any fixed input and defaults, summation over the unmarked choices gives the exact truncated answer

```math
 \sum_{S:\ |S\cap J|\le r} W_S .
```

On (2), every retained set has size at most $`b-m+r\le b-\lambda b/2`$. Also $`|S\cap J|\le\lfloor 2\lambda b\rfloor`$ for every $S$. Let $P$ be a real polynomial of degree at most $`\lfloor2\lambda b\rfloor`$ interpolating the indicator of values at most $r$ at the integers from zero to $`\lfloor2\lambda b\rfloor`$. Write $`I_j`$ for the mark indicator. The following expression equals the desired answer on (2),

```math
 \sum_{|S|\le b-\lambda b/2} W_S\,      P\left(\sum_{j\in S} I_j\right). \qquad (4)
```

Crucially each term uses marks **only in $S$**. Expand the interpolation polynomial and the entries of $`W_S`$. In each product at most $`2\lambda b`$ children require a factor involving a mark. The rest of the queried children contribute affine functions of their own matrix entries. For a child involving a mark, all powers of its indicator can first be replaced by that indicator.

### Making the indicators polynomial

Here $b$ is fixed. With joint failure probability less than $`\eta/4`$, we may exclude both large child matrices and all near-boundary comparisons as follows. By (1) choose a fixed box containing all $`X_j`$ with failure below $`\eta/8`$. For each entry the probability that its distance to the corresponding default entry is within $u$ of $`\rho`$ is at most $`2u/H`$, conditioning on the entire input. Use the union bound over $`bD^2`$ entries and fix a small $`u\gt0`$ for failure below $`\eta/8`$. Together with the errors in (2) and (3) the joint failure probability is below $`\eta/2`$. Freeze the defaults with input failure probability below $`\eta/2`$ by averaging.

On the box, outside the excluded strips, each mark can be approximated to any fixed accuracy by a polynomial in its own matrix entries. Use a continuous cutoff with linear ramps across the strips and multiply the entry cutoffs. Polynomial approximation on the box, for example by Bernstein polynomials, works uniformly even as the frozen defaults vary, since the cutoffs are bounded with a common Lipschitz bound. For each fixed accuracy the degrees and monomial coefficient bounds can be taken uniform. In (4) the number of terms, the coefficients and the magnitudes on the box are bounded in terms of constants already fixed. Thus one can choose a fixed accuracy to incur operator error at most $`\eta/3`$. This produces only a bounded list of polynomial factors on the exceptional queried children. Their degrees may be enormous and are charged at price $A$.

Finally approximate these polynomial factors and all the other affine factors by the child approximations. Choose fixed tolerances small enough for total additional failure at most $`\eta/2`$ and total additional operator error at most $`\eta/3`$ on the box when all approximations succeed. This is possible by uniform continuity of a fixed finite sum of products on a bounded box and the coefficient bounds above. The constants can depend on $`b,\eta,D,\alpha,C`$ and are independent of $n$. On the simultaneous success set the three operator errors sum to at most $`\eta`$.

## Closing the inequality

Every summand in (4) queries at most $`(1-\lambda/2)b`$ children, of which at most $`2\lambda b`$ use the larger price. Taking $n$ to infinity with this $b$ fixed and using $`A\ge a`$ gives

```math
 \limsup_{n\to\infty}r_{D,\alpha,C}(n,\eta)/n \le (1-\lambda/2)a + 2\lambda(A-a).
```

The coefficient $`\lambda`$ does not depend on $`\eta`$. Take the supremum over tolerances on the left and cancel $`\lambda\gt0`$ to obtain $`a\le(4/5)A`$. Taking the supremum over triples forces $`A=0`$. This proves the lemma.

The proof never changes the order of multiplication. For a real orthogonal or complex unitary product (realified), (1) holds even with $`C=1`$. In the subsequent application the matrices may have signs, zeros and no bound on their worst-case norm.


## Checks and comparison

* In [the classical proof](j20-mix-output-general.md) a deterministic child map could equal a default with fixed positive probability. For real matrices this can fail even at one position as alphabets grow. Equations (3) and (4) use proximity with an independent default and interpolation of the number of queried marks. [Alman and Williams, Lemma 3.2](https://arxiv.org/pdf/1611.05558v2#page=7) give integer interpolation on consecutive Hamming levels. Here even elementary univariate interpolation suffices. The issue is to limit which indicators are queried and how often to charge a higher tensor power in the recursion. The archive and primary searches on matrix products, bounded-width products and probabilistic polynomials did not give a direct resolution. No priority claim.
* [Lean](j20-mix-quantum-output-products.lean) checks `regroup` by induction over an arbitrary ring, without assuming commutativity. The marked-only difference expansion agrees with a full expansion checking marks only on the difference branches at each leaf. It also checks `price` for the scalar contraction. Pinned `--trust=0` reports only `propext` and `Quot.sound` for `regroup`, and also `Classical.choice` for `price`. The probabilistic and asymptotic arguments are by hand.
* [Python](j20-mix-quantum-output-products.py) uses two noncommuting orthogonal matrices with a common denominator and tests all 256 marking patterns on eight positions. Across 65,536 expanded subsets all 1,280 truncated identities hold by exact arithmetic. Keeping the same size cutoff without the interpolation filter fails in 762 cases. This is a finite algebra test independent of the asymptotic probability estimates. Independent proof review remains open.
