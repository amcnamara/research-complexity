# A linear number of changes far from the starting head

**UPDATE · candidate hand proof.** In the [one-head model](interface.md) let the $`m=2^d`$ rows of $A$ be independent uniform strings of $d$ bits. The state, initial head position and entire tape may have any joint law depending on the array, common to all queries. Fresh local fair coins are independent of the preparation. Require almost sure halting with one bit for $`z=A[i]`$ and error at most $`1/3`$ for each $`i\,z`$, including both sources of randomness. The distance origin is the initial head in that run. Changes within radius $R$ are unrestricted and free. Let $E$ count distinct positions farther away whose symbols actually change through the answer, including restored sites.

## Answer to the ticket

Fix a finite table $M$. **With at most $`2^{d^2}`$ work moves per query**, there is a constant $`\beta_M\gt0`$ that works for every fixed $`0\lt\gamma\lt1`$. Put $`R=\lfloor 2^{\gamma d}\rfloor`$. For all sufficiently large $d$, outside a set of arrays of probability at most $`2^{-2^{\Omega_\gamma(d)}}`$, the following holds for **every** admissible preparation law. On all but a $`2^{-\Omega_\gamma(d)}`$ fraction of the positive addresses,

```math
\Pr\left[\text{accept and }E\gt\lfloor\beta_M d\rfloor
\mid i,A[i]\right]\ge 1/3-2/d .
\qquad (1)
```

For example take $`\gamma=1/2`$. No bound on stays or on local coin use is needed. The address exceptions can depend on the law. The statement holds for the same positive input and the same accepting run throughout. It is not a sum of charges on separately chosen continuations.

**Without any move cap**, (1) still holds with $`\beta_{M,\gamma}\gt0`$ allowed to depend on $`\gamma`$. This second conclusion uses the supervisor's [sign argument](../../reports/2026-12-27-103044-scratch.md#counting-the-effects-of-unlimited-silent-retries) at `7de3d5f2065acb5a4237dc783a288c0a4375c63e`. The first conclusion does not require that argument. Both use the [description lemma](interface.md#description-lemma) at `1b467f0765af64bcd4ac8007a552d1f1bf36cc4d`, which relies on the [candidate density bound](../tape-update-choice/density.md) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c`.

## Counting profiles with a move bound

Let $`n=2d`$, $`H=2R+1`$, and consider $`0\le e\le n`$. A single preparation's profile gives its probability of accepting and making at most $e$ exterior changes, one number per word of length $n$. In this sentence and the budget below, changes are counted by distinct sites. A profile need not itself meet the error guarantee.

We need a finite family of vectors in $`[0,1]^{2^n}`$, fixed before choosing the array, that contains a coordinatewise approximation within $`1/n`$ for every such profile. Write $P$ for a bound on the logarithm to base two of the family's size, and use $F$ from the description lemma. With the stated move bound we can take

```math
P\le H\log_2 G+2^{O_M(F)} .
\qquad (2)
```

Indeed first choose the initial word of the center and the discrete data of the description. The substochastic evaluator has at most $`k=2^{O_M(F)}`$ real entries in addition to fixed constants. Write $a$ for the scaling exponent of the description lemma to distinguish it from the array. The evaluator's acceptance probabilities must be multiplied by $`2^a`$ with $`a=O_M(n)`$. Round the parameter entries of the substochastic rows down to multiples of $`2^{-n^3}`$, sending missing mass to failure. Use separate entries before merging transitions with equal destinations. There are at most $k$ entries per row after increasing the bound, and copies of a row in different live assignments use the same rounded values.

Couple the originally described process and the rounded one by killing the excess at each consultation. An acceptance lost this way must suffer a kill within the first $`2^{d^2}+O(n)`$ consultations. This follows from the finite-witness property of the description, even if some nonaccepting histories continue forever. Thus the loss after scaling is at most

```math
2^a\big(2^{d^2}+O(n)\big)\, k\, 2^{-n^3}\lt 1/(2n)
```

for large $n$. The number of actual steps inside the center does not enter this calculation. Taking the finite-description estimate into account and clipping to the unit interval gives the claimed accuracy. Each parameter costs at most $`n^3+1`$ bits. The center is stored once, giving (2). The same proof allows a move bound holding almost surely on each query. For almost every preparation it holds almost surely on all finitely many queries. A positive finite accepting history violating it would have positive conditional probability.

## Counting profiles with no move bound

Here the finite vector family can be taken with

```math
P\le (H+n)2^{O_M(F)} .
\qquad (3)
```

Keep the $k$ real parameters of the same **discounted** evaluator exactly. For clarity, these are the transition entries after turning weighted scores into actual probabilities. We do not take determinants of a system with arbitrary row sums. Fix the initial central word, discrete description and zero pattern of those entries. The initial uniform choice from the list of sample tables is part of this one chain. Each fixed input gives a finite substochastic chain with at most

```math
D_*=G^H(H+1)2^{O_M(F)}
```

states. Nonfailure weights are affine with nonnegative coefficients. Feasible parameters lie in a subset of $`[0,1]^k`$ with fixed support. The continuation graph on each word is therefore fixed, including states that have no path to acceptance. The counters and charge comparisons are discrete. Conditional normalization and likelihood division were already performed when defining the entries. They introduce no variable-dependent branch in this chain.

Apply the [supervisor reduction and polynomial count](../../reports/2026-12-27-103044-scratch.md#counting-the-effects-of-unlimited-silent-retries). After discarding states with no path to acceptance, comparing the chain's acceptance probability with a constant is a strict polynomial test of degree at most $`2D_*`$. This includes zero and terminal starts. Use thresholds $`j/(2n\,2^a)`$ for $`0\le j\le2n`$. Thus all comparisons, including possible equality to a grid point, use $`s=(2n+1)2^n`$ Boolean tests. The bound on patterns is $`(4sD_*+3)^k`$, or one pattern when there are no parameters. The log count is $`O_M(k(H+n))`$. Together with the discrete data, initial word and support bits this gives (3). The thresholds recover the scaled, clipped value within $`1/(2n)`$. The description lemma supplies the other $`1/(2n)`$.

This argument needs no lower bound on any positive exit probability. Treating all entry probabilities as if an additive error per **productive** trip sufficed would miss the amplification by repeated failed excursions.

## From profiles to the positive addresses

Put $`e=\lfloor\beta d\rfloor`$. As $d$ grows,

```math
F/d\longrightarrow \beta\log_2(2+2/\beta).
```

This expression tends to zero with $`\beta`$. In (2) choose $`\beta_M`$ so the second term is at most $`2^{d/2}`$ eventually. In (3) choose $`\beta_{M,\gamma}`$ so the factor after $`H+n`$ is at most $`2^{(1-\gamma)d/4}`$ eventually. Consequently in either case $`P\le2^{(1-\kappa)d}`$ for $`\kappa=(1-\gamma)/2`$ and sufficiently large $d$.

For a common preparation law independently sample $`b=O(n^3)`$ actual preparations. Some such list has mean true profile within $`1/n`$ of the population mean on all words by the [bounded sampling estimate](../tape-update-choice/sites.md#mixing-arbitrary-initial-tapes-including-erroneous-ones). Replace each sampled profile by one of the finite vectors. This ordering avoids selecting descriptions measurably for an infinite law. Let $g$ be the resulting mean. Its error on every word is at most $`2/n`$.

Declare each pair where $`g(i,z)\gt 1/3+2/n`$. For a law with the required error, no incorrect pair is declared. Every positive with actual probability of acceptance within budget greater than $`1/3+4/n`$ is declared. These facts use the common law and the **per-query** error condition. Individual sampled preparations may make arbitrary errors.

A fixed list with no conflicting declarations that declares at least $`r=\lceil 2^{(1-\kappa/2)d}\rceil`$ different addresses fixes at least $`dr`$ particular bits of the random array. Discard conflicting lists. Since the family was fixed independently of the array, the probability of any agreeing list this large is at most

```math
2^{bP-dr}\le 2^{-dr/2}.
```

All remaining arrays have fewer than $r$ exceptional addresses per admissible law, a fraction below $`2^{-\kappa d/2}`$. On the other positive addresses, subtract the mass at or below the exterior budget from completeness $`2/3`$ to obtain (1). This argument never fixes a chronological coin stream as finite control or selects a false query after seeing its coins.
