# A fixed space of quadratic witnesses loses a square root

SYNTH · `cr-clipping` · `reuse` · candidate proof of a limit on one transfer.

On $m$ disjoint nonempty sign blocks of lengths $`r_i`$, fix one cell $C$ by prescribing every block parity. Write $N$ for the total length, $`M=|C|=2^{N-m}`$, $`B_r=\binom r{\lfloor r/2\rfloor}`$ and $`b_r=B_r/2^r`$. We assume $`m\ge1`$. The proposed strict threshold bound with coefficient $`B=\prod_i B_{r_i}`$ is equivalent to at least $`M-B`$ classification errors for every real quadratic threshold predicting membership in $C$.

**Result.** One fixed linear space of squared witnesses, even with arbitrary functions of the whole word, cannot certify such an error count by dimension for two growing blocks. The best deficit in this method for fixed $m$ and equal lengths $n$ is $`\Theta_m(M/\sqrt n)`$. The desired deficit for two blocks is $`\Theta(M/n)`$. This tests the method. It leaves open whether all thresholds satisfy the desired inequality.

## The direct use of the voting polynomial theorem

See [Aspnes, Beigel, Furst and Rudich, author text dated 14 October 1993, §2, Lemma 2.1 and Theorem 2.2](https://www.cs.yale.edu/homes/aspnes/papers/stoc91voting.pdf) and [the journal record](https://doi.org/10.1007/BF01215346). On this finite cube shift a strict threshold down in score slightly to make all ties negative, preserving the event. Rational approximation followed by clearing denominators gives the same signs if integer coefficients are required.

The weak degree of the sign $`2{\bf1}_C-1`$ is exactly the shortest block length $s$. Indeed, a prescribed parity character on that block oriented to be positive on $C$, minus one, is a weak sign representation. For the reverse, the uniform measures on $C$ and its complement have the same moments below degree $s$. A nonconstant squarefree monomial of such degree has mean zero in **every** cell, by flipping one participating and one unused sign of a block. A weak representative must have strictly larger mean in the desired cell than on its complement.

Hence at $`s\ge3`$ Theorem 2.2 directly forces at least

```math
 \sum_{j=0}^{\lfloor(s-3)/2\rfloor}\binom Nj
```

errors. For two blocks of nine this is 988 errors. The desired bound needs $`65536-126^2=49660`$. The single-parity Theorem 3.1 is much sharper when applied separately after fixing one block. Our question concerns one certificate using all blocks.

## The more general method

Allow any linear space $H$ of real functions on the entire cube, chosen before the score. Require for every $`h\in H`$ and every polynomial $p$ of degree at most two that

```math
 \sum_{x\in C}p(x)h(x)^2=\sum_{y\notin C}p(y)h(y)^2 . \qquad (1)
```

If the error count were below $`\dim H`$, there would be a nonzero $h$ vanishing at all errors. With ties removed, (1) is impossible for the actual score. Thus a space of dimension $`M-B`$ would suffice. The square trick here is the one used in the voting polynomial argument. No degree or tensor form is imposed on $H$.

Taking $`p=1`$ shows that restriction to either side is injective and preserves equal norms across the two sides. Put $`d=M-\dim H`$. We claim

```math
 M\le d\sum_{i=1}^{m}\frac{1}{2b_{r_i}} . \qquad (2)
```

### Independent columns on central slices

Write $V$ for the restrictions of $H$ to $C$. The map taking these restrictions to the corresponding outside values is a linear injection. Extend it to a linear injection $`U:\mathbb R^C\to\mathbb R^{C^c}`$ by extending bases. This is possible because $`|C^c|\ge M`$. We use (1) only on $V$.

For block $i$, retain just the rows of $U$ indexed by words violating parity $i$. Choose a maximal independent set of columns $`P_i\subseteq C`$ of this row submatrix. Every outside row is retained at least once, so

```math
 \sum_i |P_i|\ge\mathop{\mathrm{rank}}\nolimits U=M .
```

In this block flip a fixed pattern of signs so that the required parity matches the central count $`k_i=\lfloor r_i/2\rfloor`$. Let $L$ count negatives after these flips. Write $S$ for the words of $C$ with $`L=k_i`$. We have

```math
 |P_i\cap S|\le d . \qquad (3)
```

Otherwise $V$, of codimension $d$, contains a nonzero vector supported on $`P_i\cap S`$. Take its lift $`h\in H`$. In (1) use $`p=(L-k_i)^2`$, a quadratic since $L$ is affine. The left side vanishes, so the outside values vanish everywhere $`L\ne k_i`$. In particular every row violating parity $i$ gives zero. The independent columns in $`P_i`$ forbid this nonzero vector.

Average (3) over all $`2^{r_i-1}`$ allowed flip patterns. Each inside word lies on exactly $`B_{r_i}`$ of these slices, one pattern for each central word of this block. Hence $`2b_{r_i}|P_i|\le d`$. Sum the resulting rank bounds to get (2).

The same obstruction permits several real output coordinates at any outside word, using their squared norm there and retaining all its rows. If a proof pays more than one vanishing equation per outside error it must separately account for that loss. The argument needs only the constant and the signed central count penalties in (1). It does not exclude a certificate chosen after seeing the score, or several spaces with a rule for combining their conclusions.

## Costs and controls

For equal lengths (2) gives $`d\ge 2M b_n/m`$. Conversely $`d=2M b_n`$ is available by using only the first block, with an independent space for each assignment of the remaining blocks meeting their required parities. Extend by zero to the other assignments. For odd $`n=2k+1`$ use polynomials of degree at most $`k-1`$ on the first block. Their squares times any quadratic miss full parity by degree, so (1) holds. Their dimension is $`2^{n-1}-B_n`$ by binomial symmetry. Use the zero space at $`n=1`$. At even $n$ condition on one spin and use independent spaces on both sections, since $`B_n=2 B_{n-1}`$. This proves the stated order and matches (2) exactly for one block.

For two blocks of nine, $`M=65536`$ and $`b_9=126/512`$. The method requires $`d\ge16128`$ where the product would need $`d\le15876`$. It thus falls short by at least 252 errors even with arbitrary joint functions. For equal growing lengths the ratio diverges. The [two-triple diagonal proof](triples.md) uses a different space for each restriction and a combinatorial count. The [exponential proof](../cr-two-marks/product.md) at `6c8cbb8285bd7143e23ab6545c28192e712507d1` uses the entire outside mass and avoids the common-space requirement.

## Verification

[Slices.lean](Slices.lean) proves the support dimension bound (`defect`), averaging on the slices (`count`), the equal-length sum (`blocks`) and the numerical incompatibility (`nine`). The square identity, extension and choice of independent columns, their rank sum, the implication from squared count penalties to the support hypothesis, and the binomial cover and construction are hand arguments. The Lean input hypotheses isolate these steps. The printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. Follow the [same pinned replay](triples.md#checks) with `Slices.lean` in place of `Hall.lean`. There is no independent verdict or priority claim.
