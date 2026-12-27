# The minimax question and the two-rail consequence

## A single dual certificate

Write $`v(x)`$ for the vector of all square-free sign characters up to degree $d$. The squared norm ratio of a polynomial with unit coefficient vector $a$ is $`a^\top\mathbb E_\mu[vv^\top]a`$ by uniform orthogonality. Thus the best squared norm constant on support $E$ satisfies

```math
 \min_{\mu\ {\rm on}\ E}
       \lambda_{\max}(\mathbb E_\mu[vv^\top])
 = \max_{H\succeq0,\ {\rm tr} H=1}\ \min_{x\in E} v(x)^\top H v(x).
 \qquad (1)
```

This is the finite-dimensional bilinear minimax theorem on compact convex sets. For fixed $`\mu`$ the maximum over $H$ is the top eigenvalue by diagonalizing the moment matrix. For fixed $H$ the minimizing law may use a single word. Factoring $H$ gives precisely a normalized sum of polynomial squares, and conversely a sum of squares of uniform mean one gives a positive semidefinite matrix of trace one. The certificate in [the construction](support.md) uses only the easy inequality, valid directly by averaging. No numerical optimization and no exchange of the quantifiers on one polynomial and all laws is involved.

For comparison, if the capped law has factor $C$ through $K$, the projected Jensen calculation of [lift-comparison](../lift-comparison/comparison.md) gives the upper bound

```math
   C\binom Nd/\binom Kd \qquad (0\le d\le K).
```

In fact on a random set of size $K$ retain each supported coefficient of degree $j$ divided by $`q_j=\binom Kj/\binom Nj`$. The averaged polynomial is the original one. Jensen, the cap on this set, and Parseval give the weighted sum of coefficient squares with factors $`C/q_j\le C/q_d`$. For $`d\le K/2`$ this is $`2^{O_\delta(d)}`$ for fixed $C$ and $`d\ge1`$. Thus the worst logarithmic cost is linear in $d$ between the logarithmic starting scale and $`K/2`$ even after reweighting. Uniform cost one is possible with exact projections through $`2d`$. The distinction persists for projection caps tending to one.

## Making every polynomial homogeneous

For $`d\le N/2`$ the following operation takes a normalized sum of squares of polynomials of degree at most $d$ and makes all those polynomials homogeneous of degree $d$ with a pointwise loss factor at most $`(d+1)(2d+1)`$.

First split each summand polynomial into its homogeneous parts. The sum of the squared parts has the same uniform mean and is pointwise at least the original square divided by $`d+1`$ by Cauchy–Schwarz. Consider a homogeneous part $`P=\sum_{|S|=j}a_S x_S`$, $`0\le j\le d`$. Take a uniform permutation of the $N$ coordinates and let $T$ be its prefix of independent uniform length in the integer interval $`[d-j,d+j]`$. For every set of size $j$ denoted by $S$, the probability

```math
                     q=\Pr[|S\triangle T|=d]\ge 1/(2j+1)
```

is independent of $S$ by symmetry. Indeed the successive sizes of the symmetric differences start at $j$, end at $`N-j`$, and change by one in absolute value. Every hit is in this interval of prefix lengths. Define the homogeneous polynomial

```math
 R_T(x)=q^{-1/2}\sum_{S:\ |S|=j,\ |S\triangle T|=d}
                    a_S x_{S\triangle T}.
```

The index map is injective for fixed $T$, so $`\mathbb E_T\|R_T\|_{2,u}^2=\|P\|_{2,u}^2`$. And $`\mathbb E_T[x_T R_T(x)]=\sqrt q P(x)`$, giving $`\mathbb E_T R_T(x)^2\ge qP(x)^2`$. The expectations are finite sums with positive weights absorbable into the squares. The two steps give the claimed factor. At $`d\ge a\log_2 N`$ this polynomial factor is at most $`2^{bd/2}`$ for sufficiently large $N$, with $`a,b`$ from [the construction](support.md). The resulting homogeneous lower bound is $`2^{bd/2}`$. For $`d\gt N/2`$ one can complement every index by multiplying by full parity to get the same conclusion in terms of $`N-d`$ when $`N-d\ge a\log_2 N`$. At degree exactly $N$ the homogeneous space consists only of multiples of full parity, so a bound growing with $d$ there would be false.

## Which formula test fails?

Use the two-rail problem in [the preceding comparison](../lift-comparison/comparison.md) at `2cae18dc100fa240dd64a5212165c7b6a0f8dcab`. A star enables both rails. A monotone binary formula accepts all the support singletons. For a uniform sign word let $p$ be acceptance after placing $`h=\lfloor\eta N\rfloor`$ uniform independent stars without replacement, $`0\lt \eta\lt 1`$. For a partition into $s$ rectangles each certifying a known opposite sign on the product of the chosen rows with the rejected columns, the comparison gives

```math
      1\le\sqrt{A_d p}+\sqrt{s A_d r_{d+1}/2},
      \qquad r_l=\binom{N-h}l/\binom Nl.
      \qquad (2)
```

Here $`A_d`$ is any squared norm constant through degree $d$ on the chosen row law. The second term can use just the homogeneous constant at degree $d$. Each formula leaf gives a transcript rectangle by row choices at OR and column choices at AND. The converse inference from a partition lower bound counts formula leaves. One physical gate may supply many leaves after unfolding.

For the constructed $E$, take a fixed positive $`\eta`$ so small that $`-\log_2(1-2\eta)\lt b/4`$. For every $`a\log_2N\le d\le N/2`$, each factor in the product for $`r_{d+1}`$ is at least $`1-2\eta`$. Thus **even the homogeneous constant**, for every choice of row law, gives

```math
        A^{\rm hom}_d r_{d+1}\ge 2^{bd/2}(1-2\eta)^{d+1}
                      \ge 2^{bd/4-b/4}.
```

For smaller $d$ the constant is at least one and survival is at least inverse polynomial. This defeats the norm input to (2) on the entire range through half the dimension, in particular the customary degrees through $`K/2`$. Independent per-position stars of the same rate give the larger survival $`(1-\eta)^{d+1}`$, with the same failure. At very high degrees the survival for a fixed count can vanish. There the *full* first term of (2) also matters.

Indeed for $`d\ge N/2`$ a direct evaluation at a heaviest atom gives $`A_d\ge 2^{N-1}/|E|`$. To see it, use the sum of all characters through $d$ with signs taken from that atom, divided by the square root of their number. Its squared value at the atom equals that number, at least $`2^{N-1}`$. We can ensure that for any permitted formula $`A_d p\ge1`$ there as well for the fixed-count test. In making the sparse set at the end of the construction, increase $W$ if needed and ensure distinct words have Hamming distance greater than $h$. The details follow.

### Rare acceptance is attainable

Choose $`H_2(\eta)+2/W\lt 1-\delta`$, $`\eta\lt 1/2`$, by further decreasing $`\eta`$ if needed. For each pair of sampled indices in the final sampling step the probability of distance at most $h$ is bounded by $`2^{-N+2N/W+1+NH_2(\eta)}`$ using the atom estimate and the volume of a Hamming ball. Thus the expected fraction lost by deleting one endpoint of each such pair is $`o(1)`$. Use this stronger deletion in place of removing repetitions. It preserves the cap and every certificate on the remaining set. Then each mask of size $h$ has distinct projections of $E$ on the live coordinates, so any accepting formula satisfies $`p\ge |E|\,2^{-(N-h)}`$. The first term of (2) has $`A_d p\ge2^{h-1}`$ for $`d\ge N/2`$. With independent stars at the original rate the exact count $h$ has probability $`\Omega_\eta(N^{-1/2})`$ by Stirling, enough for the same conclusion.

The disjunction over $E$ of the conjunctions specifying each word accepts exactly when a word is offered. Its ordinary acceptance at count $h$ is $`|E|2^{-(N-h)}`$. Even choosing **up to** $h$ erasures after seeing the word gives probability at most

```math
            |E|\,2^{(H_2(\eta)-1)N}=2^{-(1-\delta-H_2(\eta))N+O(\log N)} .
```

Under independent stars of probability $`\eta`$ the probability is at most $`|E|((1+\eta)/2)^N`$, exponentially small by choosing also $`\log_2(1+\eta)\lt 1-\delta`$. Thus the obstruction is compatible with the small acceptance premise under all three conventions. It concerns the norm-based estimate (2). Bounding the actual signed error by other means, a different matrix on the two inputs, and an upper bound for a small formula are separate questions. In particular the disjunction just given has exponential size. We do not infer an upper bound on the optimum other than that cost.

## Finite comparisons and verification

A small sign test explains the difference between support and law. On eight signs take all 56 words with absolute sum four, uniformly. Each bit is fair. Exchangeability and the square of the sum give pair correlation $`(16-8)/(8\cdot7)=1/7`$, hence projection cap $`8/7`$ through two coordinates. The normalized square $`(\sum_i x_i)^2/8`$ equals two everywhere on this support. Adding even one balanced word would defeat this particular minimum. This example has fixed order and only illustrates the quantifier.

From the repository root run `python3 -B` followed by the path of [finite.py](finite.py). It checks the 128 pattern ratios, 111 prefix probabilities and 29 polynomial comparisons, the last at every word. An exact two-scale calculation checks all 64 pairs of sample lists for the score identities and the expectation of lost mass. The toy frequencies and thresholds in this check are separate from the large-block construction.

[Witness.lean](Witness.lean) proves the finite summed obstruction, the tilted second-moment identity, the list miss inequality, the pointwise squared-mean bound and the integer walk step in homogenization. Use the checkout's Lean 4.19.0 toolchain and the adjacent built mathlib. The reported axioms lie in `propext`, `Classical.choice` and `Quot.sound`. The construction, concentration and asymptotic comparisons are hand arguments.
