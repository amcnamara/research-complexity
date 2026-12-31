# A matching bound when pieces respect carry-free addition

**TENSOR · conditional on a property of the decoder.** Use the [original grid and common-list model](../../../../SPRINT.md). Require that the selected terms can be split into one-reading pieces, disjoint at each query, whose **evaluated contributions** are additive under carry-free binary addition. The minimum worst-case number of distinct readings in this class is

```math
                        \Theta\left(\frac{u^2\log\log u}{\log u}\right).
```

The upper bound is [CONSTRUCT's pruned table](https://github.com/amcnamara/research-complexity/blob/3c37c6027079c26f98b873eb820c34210e9ec46d/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/rectangular.md), with the fixed-count and [Lee](https://arxiv.org/pdf/2612.07975v2#page=7) inputs and the formal scope specified in [the carry test](splitting.md). Each slot has its own labels and is linear in the query digits once evaluated. The lower bound below also allows projections with constant fractional dimension and bounded average reuse. The unrestricted cost $`T(u)`$ still has **no such lower bound from this argument**.

## Charge and theorem

Continue with [the additive quotient](amplification.md) and [the split test](splitting.md). For each query let $`B_a=\sum_t B_a^t`$ be any finite split of the decoder, padding unused pieces by zero. Write $`\pi`$ for one linear map on label space killing every full decoder defect and each carry-free piece defect, and $`d_*=\dim\pi V`$. The map can be the dictionary $D$ itself if the evaluated pieces respect carry-free addition. Let $B$ be the largest power of two at most $`\lfloor\log_2 K\rfloor`$, where $`K=u^4`$. In particular $`B\ge4`$ and $`B=\Theta(\log u)`$. Use the entire low-digit cube $`\mathcal X=\{0,\ldots,2^B-1\}^u`$ with its uniform distribution. Even for nonpowers of two this is a subset of the legal grid.

For piece $t$ define

```math
 k_t(a)=|\{\text{nonzero rows of } B_a^t\}|,\qquad
 \mu_t=\mathbb E_{\mathcal X} k_t(a),\qquad
 h_t=\max_{i,\,0\le b\lt B}\mathrm{rank}(\pi B^t_{2^b e_i}).
```

The following inequality has no upper bound assumption on the number of pieces. Use natural logarithms in the estimate and put $`\alpha_B=2^{-B}\binom B{B/2}`$. Then

```math
 d_* \le \left(2+\frac{2\log(2(L+1))}{\log(1/\alpha_B)}\right)\sum_t h_t\mu_t
       =O\left(\frac{\log u}{\log\log u}\sum_t h_t\mu_t\right). \qquad (8)
```

The last estimate uses $`L\le u^{O(1)}`$ and $`\alpha_B=\Theta(B^{-1/2})`$ by the central binomial estimate. A piece using one reading has $`h_t\le1`$. In the disjoint one-reading class with $`\pi=D`$, one has $`d_*=u^2`$ and $`\sum_t h_t\mu_t\le s`$ for a common-list bound $s$. This proves the stated lower bound. The count is still over distinct labels at each query. No bound on the magnitude of a coefficient, or on the stability of changing bases, is involved.

## Why the digit layers all contribute

Write $`F_{tbi}=\pi B^t_{2^b e_i}`$. On the low-digit cube, carry-free addition within each piece implies

```math
       \pi B^t_a=\sum_{b=0}^{B-1}\sum_{i=1}^u x_{bi}F_{tbi},\qquad
       a_i=\sum_{b=0}^{B-1}2^b x_{bi},\qquad x_{bi}\in\{0,1\}.
```

The zero relation fixes the constant term. Full addition of the total, including all carries, implies $`\sum_t F_{tbi}=2^b\pi B_{e_i}`$. Since the coordinate images generate $`\pi V`$, **each** digit layer must span all $`d_*`$ dimensions after summing over the pieces.

For each $t$ choose one $`z_t\in\mathbb R^u`$ that maximizes the rank of the family $`(F_{tbi}z_t)_i`$ for every $b$ simultaneously. For each layer choose a nonzero maximal minor polynomial in $z$, taking one for rank zero. Their finite product is nonzero somewhere over the reals. Call the ranks $`r_{tb}`$ and write $`\bar r_t=B^{-1}\sum_b r_{tb}`$. By [the contraction lemma](Local.lean) each layer of this piece spans image dimension at most $`h_t r_{tb}`$. Summing over pieces for each layer and averaging over layers gives

```math
                       d_*\le \sum_t h_t\bar r_t. \qquad (9)
```

This uses the rank at a common test vector, even if different test vectors would reveal different individual readings.

## Why one support cannot cover too much

The probabilistic input is exactly [Ferber, Jain and Zhao, *On the number of Hadamard matrices via anti-concentration*, published Theorem 1.10](https://doi.org/10.1017/S0963548321000377), numbered [Theorem 1.11 on p. 5 of the preprint](https://arxiv.org/pdf/1808.07222#page=5). For an even number $B$ of blocks of real vectors, the largest atom of their random signed sum is at most $`\alpha_B`$ raised to the **average** block rank. Independent fair zero-one coefficients give the same bound by shifting and scaling. No disjointness of the block spans or common basis for them is required.

Fix a piece $t$ with $`h_t\gt0`$. A nonzero bit map implies $`\mu_t\ge1/2`$ by toggling its bit in the cube. On at least half the cube the piece uses at most $`j=\lfloor2\mu_t\rfloor`$ labels by Markov's inequality. For a particular list of at most $j$ labels let $S$ be the span of their projected axes. If this list supports the piece, then

```math
                          \sum_{b,i} x_{bi}F_{tbi}z_t\in S.
```

Pass to the quotient by $S$ **once for the whole random sum**. The layer ranks there are at least $`r_{tb}-j`$. The concentration theorem bounds this event by $`\alpha_B^{\bar r_t-j}`$, also valid when the exponent is negative. The list is allowed to be chosen after seeing all bits. Padding with blanks and taking a union gives

```math
 \frac12 \le (L+1)^j\alpha_B^{\bar r_t-j},\qquad
 \bar r_t\le 2\mu_t+\frac{2\mu_t\log(L+1)+\log 2}{\log(1/\alpha_B)}.
```

Use $`2\mu_t\ge1`$ and (9). Inactive pieces contribute zero. This proves (8). Counting independent Boolean inputs in a single layer as in (4) loses the denominator of order $`\log\log u`$. The repeated rank comes from full-grid addition, while the randomness here is solely a proof device.

## Self-contained check of the concentration step

For our dyadic $B$ the following direct argument suffices. Let $`X_b`$ be independent layer sums after taking a quotient. For each layer let $`c_b`$ be the probability that the sum of $`B/2`$ independent copies of $`X_b`$ equals the sum of another $`B/2`$ copies. Then for any point $y$,

```math
                 \Pr\left[\sum_b X_b=y\right]^B\le\prod_b c_b .
```

Split into two equal halves. By Cauchy–Schwarz the square of the atom is at most the product of the two collision probabilities of the half sums. Each collision is an atom at zero of a sum of independent differences, one difference of copies per layer in that half. Repeat on each half. At the leaves each layer has undergone $`\log_2 B`$ difference steps. This gives exactly the two equal-sized sides defining $`c_b`$.

If the layer rank is $r$, keep $r$ linearly independent vectors and condition on all the other bits in every copy. The collision now determines at most one required integer difference of bit counts per vector. Each such difference plus $`B/2`$ has a binomial distribution with $B$ trials of probability one half, independently across the $r$ vectors. Thus $`c_b\le\alpha_B^r`$. Taking the geometric mean proves the needed theorem. This is a verification of an existing inequality.

[Layers.lean](Layers.lean) proves the complete dyadic convolution inequality for finite-support counting measures on any abelian group. Multiplication is convolution and `diff f` is the count distribution of one draw minus an independent draw. With $`B=2^{h+1}`$ the theorem `balanced` bounds the $B$-th power of the atom by the product of the zero coefficients of $`(\mathrm{diff}\, f_b)^{2^h}`$. Normalization cancels on both sides. [Local.lean](Local.lean) supplies the image dimension lemma. The axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The bit conditioning, simultaneous test-vector choice, covering, asymptotic estimates and decoder application are hand proofs.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-additive
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Layers.lean")
```

## What a redesign would have to control

A sufficient test for an unrestricted result is to convert **every** exact system of common cost $s$ into an array with polynomially many labels and $`d_*=\Omega(u^2)`$ for which

```math
                        \sum_t h_t\mu_t\le A s.
```

This would force $`s=\Omega(u^2\log\log u/(A\log u))`$. In particular $`A=O(\log\log u)`$ gives the near-quadratic lower target and $`A=O(\sqrt u\log\log u/\log u)`$ gives the other one. Bounded $A$ would match the credited upper rate. For $`m=O(s/p)`$ pieces with at most $p$ rows per piece, one can take $`A=O(p)`$. Even if the number of pieces is uncontrolled, disjoint supports and singleton ranks at most $p$ suffice for $`A=p`$.

Two unconditional decompositions illustrate the issue. With one piece the rank at a singleton query may be $u$. With one piece per output coordinate that rank is at most one, but the same dense reading can be used in every piece. Both can cost a factor $u$ here. [Shortest lists](splitting.md) and [arbitrary reselection](colors.md) rule out several choices for forcing the needed split on a fixed physical dictionary. The latter proof distinguishes all dictionary relations from the smaller set actually tested by a decoder. Neither argument excludes all designs.

This application uses [the common right-map principle of Briët et al.](https://arxiv.org/pdf/2306.01718#page=17) as discussed in [the split test](splitting.md). Earlier [MIX, bilinear estimate on independent sources](https://github.com/amcnamara/research-complexity/blob/2bd7508b0fec6dd454d9c441a1be88bca1313bd2/metrics/information-dec20b/j20-mix-minor.md) used the same Ferber–Jain–Zhao theorem with full-rank blocks after conditioning in a different problem. Here the layer ranks may vary. Each total layer recovers the same coordinate images, and the same projected list must handle every test vector at a query. These are the two additional facts used in (9) and (8). Priority for the application is open.
