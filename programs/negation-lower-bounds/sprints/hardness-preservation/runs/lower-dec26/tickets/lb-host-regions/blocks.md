# Independent forbidden parity patterns on the pivotal winner

**HOST · family · dense interactions.** Use [the parameters and promises](reserve.md#target-and-model). In addition to any regional conditions, allow a term to impose any number of constraints, each an arbitrary Boolean function of at most

```math
 w=\left\lfloor\sqrt{\nu}/8\right\rfloor,\qquad
 \nu=\log_2\lambda,\qquad \lambda=\log_2 m
```

parities of **arbitrary subsets of the entire input**. The rank of the whole list can be $m$. We will control the case of many independent constraints directly on the same draw used for [outside observations](probes.md). No bound on region interaction is assumed here.

## Biased inputs and independent patterns

Take $r$ independent linear forms over the two-element field. Split them into $s$ disjoint nonempty blocks of lengths $`d_i\le w`$. On each block fix one forbidden answer vector. With independent input bits of common bias $`0\lt\beta\le1/2`$, the probability of avoiding every forbidden vector, even after any fixed affine shift, is at most

```math
 \prod_{i=1}^s(1-\beta^{d_i}).
 \qquad (1)
```

To prove this, complete the forms to an invertible affine change on the entire input cube and denote the new coordinates by $y$. Let $E$ be the set of original words avoiding all the patterns. The dimension of the restrictions to $E$ of polynomials of degree at most $j$ is unchanged by the coordinate change. This dimension is at least the number of points of $E$ of Hamming weight at most $j$. Indeed take the monomials on the supports of those points and evaluate on them in order of increasing weight. The resulting inclusion matrix is triangular with ones on the diagonal.

In the new coordinates we need only multilinear monomials of degree at most $j$ containing **no full block** in their support. The indicator of the forbidden pattern in a block is a product of its literals, hence is zero on the transformed set. This expresses the monomial on the entire block using only smaller degrees. Multiply by the remaining variables and repeat. Thus at every weight threshold the number of points below or at it is at most the number of supports below or at it containing no block. Weight the layers by $`\beta^i(1-\beta)^{N-i}`$ for $N$ input bits. These weights decrease, so summation by parts gives (1). Here the comparison family avoids **all ones** in each block, regardless of which answers the clauses forbid. The same bound holds for nonidentical independent biases in $`[\beta,1-\beta]`$, by expressing each bit as an independent bias-$`\beta`$ bit plus an independent random offset modulo two, then fixing those offsets.

## The exact draw and the needed estimate

Write $`h_0=64^{-w}`$. Fix a system as above, with

```math
 L\lambda^{1/8}\le s,\qquad r\le L\lambda^{2/5}.
 \qquad (2)
```

Sample a uniform ordered $k$-set $C$, the independent polynomial image $S$, and an independent mask $M$ on all $m$ positions with inclusion probability $`\theta=m^{-1/8}`$. Outside $C$ sample $B$ with independent bits of bias $`\rho=(p-k)/(m-k)`$, independently of $M$. Form $`P=B\cup M\cup C`$ and let $K$ be **any fixed rule of** $`P,S`$ with $`K\subseteq S\setminus P`$. Use the minimal choice in [the prediction proof](probes.md#arrange-the-winner-without-exposing-additional-unknown-positions) when possible and the empty set on failure. Write $`C'`$ for the initial $`k-|K|`$ positions of $C$, and $`X=B\cup C'\cup K`$.

Conditioning only on $`|B|=p-k`$ gives the previous draw, with $`R=M\setminus(B\cup C)`$. The event has probability at least $`1/(m+1)`$ by the binomial mode. The following estimate holds **before** this conditioning.

```math
 \Pr[X\text{ avoids all the patterns}]\le \exp(-h_0s/2).
 \qquad (3)
```

There is a dependence issue. The choice of $K$ can depend on the background. It may even use that dependence to change the answers of many parity tests. We will keep some fresh fair bits within $M$ after fixing $K$.

### Separate the columns

View the $r$ rows as a matrix $A$ with columns in $`\mathbb F_2^r`$. Repeatedly take a basis of the remaining columns and remove its indices. Use $`D=\lceil m^{1/4}\rceil`$ rounds, allowing empty bases. Write $I$ for the union of the removed indices, $H$ for the span of the columns outside $I$. Then

```math
 |I|\le Dr\le m^{3/4+o(1)}
```

and each removed basis spans a space containing $H$. Put $`\Delta=\lceil h_0s/64\rceil`$. By (2), eventually $`\Delta\le c`$, $`\Delta=m^{1/2-o(1)}`$ up to a subpolynomial factor, and $`h_0s\gg L`$. The probability that $`|(S\cup C)\cap I|\ge\Delta`$ is at most

```math
 \binom{|I|}{\Delta}(2k/m)^\Delta
 \le 2^{-\Omega(\lambda\Delta)}.
 \qquad (4)
```

Use interpolation up to $`\Delta`$ on the polynomial and uniform sampling without replacement on $C$, summing over which set supplies each point. This bound needs no assumption on $K$ except $`K\subseteq S`$.

### Sample enough directions

Independently mark each position of $M$ with probability $`1/64`$. Call the resulting set $J$. Let $`G_0`$ be the span of columns in $`J\cap I`$. Except with probability $`\exp(-\Omega(\theta D\Delta))`$,

```math
 \dim(H+G_0)-\dim G_0\lt\Delta .
 \qquad (5)
```

Scan the removed bases in order. Keep the span of the sampled columns so far and skip any column already in it. Test all others for membership of $J$. Each success increases the rank, so there are at most $r$ successes. If the final deficiency is at least $`\Delta`$, then it is at least $`\Delta`$ before each basis. Modulo the current span at the start of that basis, its columns span at least $`\Delta`$ dimensions. Even a skipped column is spanned by the previous span and the tested columns of the basis. Thus at least $`\Delta`$ columns must be tested in each round. The first $`D\Delta`$ tests would have at most $r$ successes. Their bits are independent of bias $`\theta/64`$ since the indices are fresh, appending independent trials if the scan ends early. The mean $`\theta D\Delta/64`$ exceeds $2r$ eventually because $`r\le ws`$ and $`w/h_0=m^{o(1)}`$. The binomial lower tail proves (5).

Let $G$ use $`J\cap I`$ **outside** $C$. On success in (4) and (5),

```math
 \dim(H+G)-\dim G\le 2\Delta
 \qquad (6)
```

because deleting those indices costs at most $`|I\cap C|`$ dimensions.

### Condition and then enlarge the uniform space

Generate $B$ as follows. Given $M$, take independent baseline bits $z$ on **all** positions. They have bias $`\rho`$ off $M$ and bias

```math
 \rho'=(\rho-1/128)/(1-1/64)
```

on $M$. Both lie in $`[1/64,1/2]`$ eventually on the specified strip. Generate the marks independently of the baseline given $M$. At a marked position add a fresh fair bit to the baseline modulo two. Use the resulting bits outside $C$ for $B$, and disregard the bits on $C$. Averaging the marks recovers exactly the original independent bias $`\rho`$, even given $M$.

Fix $`S,C,M,J`$ satisfying the good bounds. Then fix the baseline, and all fair bits except those on $`(J\cap I)\setminus C`$. This fixes $P$ since all still-random positions belong to $M$. Consequently it fixes $`K,C'`$ too. The vector $AX$ is distributed as

```math
 A_I z_I + A_I v + y + \text{a uniform vector on }G,
```

where $v$ is supported on $`(S\cup C)\cap I`$ and $`y\in H`$ collects everything from outside $I$. Both offsets may depend on the baseline. By (6), replacing the uniform vector by a uniform vector on $`G+H`$ costs at most a factor $`2^{2\Delta}`$ in an upper bound on any hit probability. Indeed the larger coset contains the smaller and its size increases by at most this factor. Now $y$ has disappeared. Sum over all possible $v$ at cost at most $`2^\Delta`$.

For each fixed $v$, average the remaining expression over the baseline. The columns on $I$ span all $r$ coordinates because $I$ contains the first basis. Fixing the new uniform vector as an additional offset, (1) applies on $I$ to the original independent blocks. Thus the good part of the probability is at most

```math
 2^{3\Delta}(1-h_0)^s\le \exp(-3h_0s/4)
```

eventually. Adding the failures in (4) and (5) proves (3). In particular we did not condition the baseline on the success of the term or the polynomial's validity.

## Checks

[Block.lean](Block.lean) verifies summation by parts for nonincreasing integer weights after a common scaling, inclusion of hit counts for a duplicate-free list in an enlarged list, and the scan count given the per-basis bound. Its three axiom reports used at most `propext`, `Classical.choice` and `Quot.sound`. The Hilbert dimension argument, linear algebra, coupling and probability estimates remain hand proofs. For context see the [affine Hilbert function discussion in the notes on Smolensky's method](https://www.cs.toronto.edu/~yuvalf/Smolensky.pdf#page=2). Here the dimension comparison uses forbidden independent answer patterns and a biased layer sum.

Run `python3 -B blocks.py` here. [The script](blocks.py) exhausts invertible four-bit maps and affine shifts for two choices of blocks. It checks 3,225,600 cumulative layer inequalities on 645,120 systems and finds 3,672 equalities in (1) at bias $`1/4`$. It also tests 12,288 column masks over 24 nine-column systems, with 5,616 positive deficiencies and 49,016 strict hit count increases under enlargement. These tests check the finite mechanisms. No independent review or priority claim.
