# Keeping a large contact while avoiding whole spaces of directions

This is the counting step for [exact repairs](repairs.md). It applies to any current set $S$ of tied words. All logarithms below are base two. The only use of probability is to prove the existence of a common geometric restriction.

Write $`H_x=(1,-p(x))`$ for the apex gap vector on $`k\ge2`$ bits. Let $`V_1,\ldots,V_m`$ be rational linear spaces of dimension at most $R$ in these coordinates, with $`m\ge1`$ and $`1\le R\le k^2`$. A rational space here is a real span of rational vectors. Put

```math
 H(R)=1+R\,2^{\sqrt{2R}}.
```

**Claim.** If $`|S|\gt mH(R)`$, there is a nonempty subset $`S'\subseteq S`$ cut out within $S$ by simultaneous levels of integral linear forms on the bits such that

```math
 \begin{aligned}
 \mathop{\rm span}\{H_z:z\in S'\}\cap V_i&=\{0\} &&(1\le i\le m),\\[0pt]
 |S'|&\ge (|S|-mH(R))\,2^{-1-4G}.
 \end{aligned}                                                     \qquad (1)
```

One can take

```math
 G=O\left(
 \sqrt R\log(2+k/\sqrt R)
 +\big(\sqrt{k\log(16km)}+\log(16m)\big)\log(k+1)
 \right).                                                          \qquad (2)
```

The estimate is useful even when $R$ is just slightly subquadratic. No discreteness bound on the slopes or denominator sizes enters. We give explicit constants below.

## How many individual gap lines lie in one space?

Let $T$ be the set of words with $`H_x\in V_i`$. The evaluation columns on $T$ of the constant, bits and squarefree pairs have rank at most $R$. Scan **all** squarefree monomials by degree and then lexicographically on exponent vectors. Retain a column when it increases rank. The retained sets form a down-set. In fact, multiplying a dependence by a missing variable keeps the replaced monomials earlier, after reducing squares. A repeated variable drops the degree, and otherwise the common added variable preserves the lexicographic comparison. Thus all supersets of a discarded monomial are discarded.

All squarefree monomials together span the functions on $T$ by expanding the point indicators. Hence the down-set has size $`|T|`$. It has at most $R$ singletons and at most $R$ pairs. Every nonempty member is a clique on these singletons with these pairs as edges. Successively delete a vertex of minimum degree. Any remaining graph of minimum degree $d$ has at least $`d(d+1)/2`$ edges, so $`d\le\sqrt{2R}`$. Count each clique at its first deleted vertex and choose a subset of its remaining neighbors. This proves $`|T|\le H(R)`$.

## Centering at a label

Take a word $`x\in S`$ outside all these individual exceptions. Identify $`(a,-b,-(Y_{ij})_{i\lt j})`$ with a symmetric moment array by putting $`Y_{ii}=b_i`$. Use the linear map

```math
 D_x(a,b,Y)=Y-bx^\top-xb^\top+a xx^\top .
```

Its kernel in the original coordinates is exactly the line of $`H_x`$. The diagonal equations give $`b_i=ax_i`$ for both bit values and the remaining equations then fix $Y$. Moreover

```math
 D_x(H_z)=(z-x)(z-x)^\top.
```

For an integral row $q$ with $`q^\top z=q^\top x`$ this matrix kills $q$. Consequently to remove all directions in $`V_i`$ from the span of the level through $x$, it suffices that the only matrix in $`D_x(V_i)`$ killing every chosen row be zero.

Use the binary field for a sufficient test. In any rational matrix space of dimension $s$ the integral matrices reduce modulo two to a space of the same dimension. Indeed, choose a primitive integral vector in the space if nonzero, split off a coordinate where it is odd by taking the subspace zero in that coordinate, and induct to find $s$ independent reductions. More independent reductions would give a nonzero minor over the rationals. If killing the integral rows has a nonzero real solution in the space, the rational homogeneous system has a nonzero rational solution. Clearing denominators and dividing by the common divisor produces a nonzero reduction. Thus it suffices to eliminate the reduced space. We reduce **after** centering. We do not assume that the span of arbitrary generators retains its rank on reducing those generators.

## Sparse rows on a symmetric matrix space

Let $W$ be a space of symmetric $`k\times k`$ matrices over $`\mathbb F_2`$. Write $`Wb=\{Db:D\in W\}`$. Suppose $`u\ge1`$ is integral and $`\dim W\gt u^2/4`$. Set $`g=4096u`$. Let a random binary $`g\times k`$ matrix $A$ have independent columns. Form each column by adding four independent uniform coordinate vectors modulo two, with replacement. Let $b$ be independent of $A$, distributed as the transpose of its first row. Its entries are independent with probability $p$ of one, where

```math
 1/g\le p=\big(1-(1-2/g)^4\big)/2\le4/g,\qquad p\le1/2 .
```

We will use the uniform estimate

```math
 \mathbb E\dim Wb\ge 2^{-18}u.                                    \qquad (3)
```

This includes spaces with a few coordinates whose evaluations have very large rank.

**Injectivity on any fixed small space.** For any fixed subspace $V$ of dimension at most $u$, $A$ fails to be injective on $V$ with probability at most $`96/4096^2`$. Choose pivot coordinates identifying $V$ with a binary cube. There are at most $`\binom u j`$ vectors of pivot weight $j$. Each has total weight $`l\ge j`$, so its image is the sum of $`4l`$ independent uniform coordinate vectors. The probability of zero decreases weakly with $l$. Indeed it is

```math
 2^{-g}\sum_{\sigma\in\{-1,1\}^g}\left(\frac{\sum_i\sigma_i}{g}\right)^{4l},
```

by averaging the product of the sampled signs, which kills every odd multiplicity. For $`4j`$ samples, even multiplicities admit a pairing of equal positions. There are at most $`(4j)^{2j}`$ pairings and each has probability $`g^{-2j}`$. Summing for $`j\ge1`$ and using $`\binom u j\le(3u/j)^j`$ gives a sum bounded by $`\sum_{j\ge1}(48/4096^2)^j\lt96/4096^2`$.

**Two orders of sampling.** Suppose (3) fails. For rows $`a_i^\top`$ of $A$ put $`L=\sum_i\dim W a_i/u^2`$. Then $`\mathbb E L\lt4096\cdot 2^{-18}`$. With probability at least $`7/8`$ we have $`L\lt1/8`$. For each such $A$, the common kernel

```math
 K_A=\{D\in W:Da_i=0\text{ for every }i\}
```

has dimension greater than $`u^2/8`$. Let $d$ be the dimension of the sum of its matrix images. Every matrix in $`K_A`$ vanishes on the orthogonal complement of this sum by symmetry. It maps the $d$-dimensional quotient into the $d$-dimensional image sum. Thus $`d^2\ge\dim K_A`$ and $`d\ge u/4`$, without requiring a nondegenerate form on that sum.

Conditionally, $`K_A b=\{0\}`$ requires $b$ to lie in that orthogonal complement. Conditioning away from $d$ pivot coordinates bounds this probability by $`(1-p)^d\le 1/(1+pd)`$. So $`K_A b\ne\{0\}`$ has conditional probability at least $`1/32768`$.

In the other order, a nonzero $`Db`$ with $`D\in K_A`$ witnesses failure of injectivity of $A$ on $`Wb`$, since $`a_i^\top Db=(Da_i)^\top b=0`$. The probability of $`\dim Wb\gt u`$ is less than $`2^{-18}`$. On its complement condition on $b$ and apply the preceding injectivity bound to the fixed space $`Wb`$. This gives

```math
 \frac{7}{8\cdot32768}\le\Pr(K_A b\ne\{0\})
 \le 2^{-18}+\frac{96}{4096^2},
```

a contradiction. This proves (3). Only the marginal law of **one** row will be used for each subsequent independent restriction.

## Uniform rows for the final steps

For $`s=\dim W\gt0`$ and a uniform binary $b$, the probability of $`\dim Wb\ge\sqrt s/4`$ is at least $`1/2`$.

To see this let $`t=\max_b\dim Wb\ge1`$. If $`s\gt t(t+2)`$, the common kernel of $`t+2`$ independent uniform rows always contains a nonzero matrix. An independent uniform $b$ detects such a matrix with probability at least $`1/2`$. Conversely, for fixed $b$ the probability that these rows kill any nonzero vector of $`Wb`$ is at most $`2^t2^{-t-2}=1/4`$. Symmetry gives the same contradiction as above. Thus $`t\ge\sqrt{s/3}`$. Translate the uniform test by any vector attaining $t$. The two evaluation ranks sum to at least $t$ by linearity, proving the assertion.

## Simultaneous choice and number of levels

Set $`u_0`$ to the least power of two at least $`\sqrt R`$. Let $v$ be the smaller of $`u_0`$ and the least power of two at least $`\sqrt{k\log(16km)}`$. For $`u=u_0,u_0/2,\ldots,2v`$ in turn, use $`2^{21}u`$ independent sparse rows of the law in (3). This list of scales is empty when $`v=u_0`$. Finish with

```math
 n=64v+8\lceil\log(16m)\rceil
```

independent uniform binary rows. All spaces see the **same** rows. For a fixed space and label follow its reduced symmetric matrix space, intersecting with the kernel of each successive evaluation. The dimension decreases by precisely the evaluation rank.

At a sparse scale the starting dimension is at most $`u^2`$ if the preceding scales succeeded. While the remaining dimension exceeds $`u^2/4`$, the next rank drop $d$ satisfies

```math
 \mathbb E[2^{-d/k}\mid\text{past}]
 \le 1-\mathbb E[d\mid\text{past}]/(2k)\le 2^{-2^{-19}u/k},
```

by the chord on $`[0,1]`$ and (3). Multiply these factors, setting the product to zero upon reaching the threshold. Its expectation is at most $`2^{-4u^2/k}`$. On failure the total rank drop is at most $`u^2`$, hence failure probability is at most $`2^{-3u^2/k}`$. Summing over at most $k$ scales with $`u^2\ge k\log(16km)`$ gives at most $`1/(16m)`$.

In the uniform part start with dimension at most $`v^2`$. Each good step of rank at least $`\sqrt{s}/4`$ at current positive dimension $s$ decreases its square root by at least $`1/8`$. Multiply by $`1/2`$ on good steps, by one on others, and set the product to zero on extinction. The expected product is at most $`(3/4)^n`$. Failure therefore has probability at most $`2^{8v}(3/4)^n\le 1/(16m)`$.

For each fixed nonexceptional $x$, the union over the $m$ spaces thus has failure probability at most $`1/8`$. Average over **labels**, without assuming independence between them. With probability at least $`3/4`$ at least half the nonexceptional labels pass.

View each sampled row $b$ now as integral with entries zero and one. It takes at most $`1+|b|`$ levels on the cube, where $`|b|`$ is its weight. The expected sum of logarithms of these bounds is at most

```math
 G=\sum_{u\gt v}2^{21}u\log(1+k/u)+n\log(k+1),                     \qquad (4)
```

where the sum uses just the sampled scales. This follows by concavity and $`p\le 4/g`$. The dyadic sum is $`O(u_0\log(2+k/u_0))`$ since halving $u$ increases the logarithm by at most one. This gives (2).

With probability at least $`3/4`$ the number of simultaneous levels is at most $`2^{4G}`$. Fix one draw meeting this and the label guarantee. Some level contains at least $`(|S|-mH(R))2^{-1-4G}`$ passing labels. Take **all** words of $S$ on that level for $`S'`$. A single passing label $x$ there suffices for the centered test against every space. This proves (1).

## Scope of verification

[Restriction.lean](Restriction.lean) proves the diagonal kernel and level identities, the symmetry obstruction, the double counting estimate with the two conditional bounds supplied, and the translation count for uniform tests. In `probe` the two samples run over independent copies of the full finite experiment. The second uses its first row only. The inputs are the evaluation rank divided by $u$, the quantity $L$, and the indicator of nonzero detection. The five reports use at most `propext`, `Classical.choice` and `Quot.sound`. The lattice reduction, dimension and pairing bounds, probability estimates and selection of levels are written arguments.

For comparison, [Cooper, Frieze and Pegden, introduction](https://arxiv.org/pdf/1806.04988v2#page=1) and [journal article](https://doi.org/10.37236/8092) treat the rank of random binary matrices with fixed column weight. Here column positions are drawn with replacement and may cancel. The application requires injectivity on an arbitrary fixed space followed by the two orders of sampling, with a bound on the number of integral levels consumed. No random matrix theorem is used as a premise. Priority and independent review are open.
