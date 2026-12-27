# An exponential cost for one threshold of projected ranks

**SUPPORT · circuit · unconditional hand proof.** Already on two adjacent central layers, exponentially many projections can be necessary for a single threshold readout, even when all ranks and nullities in a chosen projection are free and the input bits have arbitrary additional nonnegative weights. This is a **scalar** restriction. It differs from [requiring many simultaneous answers](omissions.md). The last section shows why arbitrary AND and OR combinations escape the present argument.

## Model and result

Fix one column $`a_i`$ per bit in a binary vector space $V$ and a nonzero target $`\tau`$. For the enabled set $X$ write $`U_X=\langle a_i:i\in X\rangle`$. A probe chooses an arbitrary fixed linear map $P$ on $V$ to any vector space and returns the two integers

```math
r_P(X)=\dim P(U_X),\qquad \nu_P(X)=|X|-r_P(X).
```

These are monotone since each new bit adds at most one dimension. Both include all fixed background contractions by taking the appropriate quotient. Adjoining constant columns before evaluating rank or nullity only adds constants to a contracted probe. Allow a different **arbitrary coordinatewise nondecreasing real function** $`F_j`$ of each pair, including arbitrary nonnegative combinations of thresholds on that pair. The proposed output is a single comparison

```math
\left[\sum_i w_i x_i + \sum_{j=1}^k F_j(r_{P_j}(X),\nu_{P_j}(X))\ \ge\ \theta\right],
\qquad w_i\ge0. \qquad (1)
```

A constant offset can be absorbed into $`\theta`$. We place no precision, uniformity or computation bound on the individual functions. Different occurrences of one projection can be collected into one term.

For every sufficiently large $m$ there is an instance on $`n=\Theta(m)`$ inputs such that agreement with $`[\tau\in U_X]`$ on weights $`\lfloor n/2\rfloor,\lfloor n/2\rfloor+1`$ implies

```math
16\max(1,k)^3\ \ge\ 2^{m-1}. \qquad (2)
```

The underlying unpadded instance has distinct nonzero columns and uses weights $`m-1,m`$. The two weights are both a constant fraction of its order. Padding just translates them. The same bound applies to wider windows containing this pair. It is a lower bound on the number of distinct projections in (1) even with full sharing and free local calculations. A general binary monotone circuit need not have form (1). In fact (2) still holds if each of the $k$ terms sees **an entire nested chain** of projections and computes one arbitrary nondecreasing function of all their ranks and nullities. Nesting means inclusion of the kernels in some order.

A motivation is the exact identity, writing $I$ for the identity and $Q$ for the quotient by the target line,

```math
r_I(X)+\nu_Q(X)=|X|+{\bf1}_{\tau\in U_X}. \qquad (3)
```

It succeeds on a single layer by one threshold if the counts are supplied. Already at adjacent layers a lower positive and upper negative tie in (3). The theorem rules out solving this by adding polynomially many arbitrary contracted counts and using any readout of form (1).

## Hard inputs

Take $`V=\mathbb F_2^m`$. Fix $`n_0=256m`$ distinct nonzero columns different from $`\tau`$ meeting every affine subspace of codimension at most four in at least two points. They exist for all sufficiently large $m$. For independent uniform columns each such set has density at least $`1/16`$. The probability of fewer than two hits is at most $`(1+n_0)(15/16)^{n_0-1}`$. There are at most $`5\cdot 2^{4(m+1)}`$ systems of up to four affine equations. The union bound tends to zero, as does the probability of a repetition or forbidden column.

In particular the available columns in every hyperplane span it, with at least one spare. Indeed a proper subspace is annihilated by a nonzero form on the hyperplane and there are at least two available points where that form is one. Even after removing any one column the span remains full there.

* A positive word consists of a basis of a hyperplane $H$ through $`\tau`$, of weight $`m-1`$.
* A negative word consists of a basis and one spare column in a hyperplane $W$ missing $`\tau`$, of weight $m$.

Write $`H=\ker u`$ and $`W=\ker v`$. In the dual space let $`D=\{u:u(\tau)=0\}`$, $`N=|D|=2^{m-1}`$, and let $`E=\{v:v(\tau)=1\}`$ be the other coset. We choose separate distributions on $`D\setminus\{0\}`$ and $E$ **after seeing the probes**. Each projection term will have at least as large an expectation on the negatives as on the positives. We will also choose the actual bases to make this hold for the extra linear term. That is impossible for a comparison separating all these words.

## One distribution for all chosen projections

For a projection $P$ let $`K=\ker P`$, $`Z=K^\perp\subseteq V^*`$ and $`R=\mathrm{rank}(P)`$. On a word spanning the hyperplane with nonzero normal $f$ the rank is

```math
R-{\bf1}_{f\in Z}.
```

Indeed the rank drops just when $`K\subseteq\ker f`$. The nullity on any negative word is at least the nullity on **every** positive word because the weight rises by one and these ranks differ by at most one. It suffices for each probe that

```math
\Pr[u\in Z]\ \ge\ \Pr[v\in Z]. \qquad (4)
```

This makes the negative rank stochastically at least the positive rank. Equivalently, for this probe alone one can couple the two binary loss events by a common uniform number so that rank and nullity are both at least as high on the negative. The coupling may differ across probes. The marginal laws must be the same throughout (1).

Put $`k_0=\max(1,k)`$ and suppose $`N\gt16 k_0^3`$. If $`Z\cap E`$ is empty, (4) holds automatically. Otherwise $`C=Z\cap E`$ is an affine translate of $`L=Z\cap D`$ and their sizes are the same, say $s$. The case $`s=N`$ is automatic. For the remaining probes proceed as follows.

1. Delete from $E$ the union of all tested $C$ with $`s\le4k_0`$. At most $`4k_0^2`$ points are deleted. Take $v$ uniform on the remainder. Every small probe now satisfies (4).
2. Among the remaining proper probes with $`4k_0\lt s\lt N`$, choose one uniformly, then take $u$ uniform on its direction $L$ excluding zero. If there is no such probe take any nonzero $u$ in $D$.

To verify the second step fix one of these large proper probes with direction $L$ and density $`p=s/N\le1/2`$. For any selected direction $`L'`$ of size $`s'`$, dimension addition gives $`|L\cap L'|\ge p s'`$. Excluding zero, its conditional probability of hitting $L$ is at least

```math
\frac{p s'-1}{s'-1}\ \ge\ p-\frac1{4k_0}.
```

The probe itself is chosen with probability at least $`1/k_0`$ and then the conditional probability is one. Hence

```math
\Pr[u\in L]\ge p-\frac1{4k_0}+\frac{1-p}{k_0}
\ge p+\frac1{4k_0}.
```

Conditioning the uniform distribution on $E$ to avoid the deleted points increases the probability of any set by at most the original probability of the deletion event. Thus

```math
\Pr[v\in C]\le p+\frac{4k_0^2}{N}\lt p+\frac1{4k_0}.
```

This gives (4) simultaneously. It already proves the result without extra raw input weights.

## Whole flags of projected counts

For a term reading a chain of projections the corresponding $Z$ spaces are nested in reverse order of the kernels. Within this chain all $C$ sets and all $L$ spaces are nested. At the first sampling step delete only the largest small nonempty $C$ per chain. At the second step use only the smallest large proper $L$ per chain with such a probe. Each large proper probe still gets probability at least $`1/k_0`$ of a sample certainly in its direction, from its own chain's representative. The intersection estimate still works on all other choices. Thus (4) holds throughout all $k$ chains with the same bound.

For one chain the joint law of all loss bits under each marginal is determined by their individual probabilities, since the events are nested. Realize them by comparing one common uniform number with those probabilities. This couples every loss of the chain in the right order at once. The nullity inequality holds for every pair as before. Consequently the expectation comparison holds for any nondecreasing real function of that full flag. Distinct chains need only share the marginal laws. This proves the stronger claim with $k$ counting chains, regardless of their length.

## Allowing a linear score of the original bits

Fix one common order of columns from largest to smallest $`w_i`$, breaking ties arbitrarily. In $H$ take a basis greedily from the **end** of that order. In $W$ take a basis greedily from the **start**, adding the earliest unused column of $W$ as a spare. Each basis is formed by accepting an available column exactly when it increases the span. In this section a column set also denotes its index set.

For any prefix $T$ of this order, put $`A=\langle H\setminus T\rangle`$, where the notation means the span of available columns in $H$ outside $T$. The positive word uses exactly

```math
m-1-\dim A
```

columns of $T$. The negative word uses the rank of the columns in $`W\cap T`$, plus one if they are dependent. We compare these numbers for every prefix.

If $`H\cap W\not\subseteq A`$, the columns in $`(H\cap W)\setminus A`$ span $`H\cap W`$ with redundancy. To see this, fix a nonzero form on the intersection vanishing on $`A\cap W`$. For any other nonzero form on the intersection, making both forms one is consistent, including when they coincide. Together with the two hyperplane equations this is an affine set of codimension at most four. It contains at least two columns. Thus even after any one deletion the remaining columns outside $A$ in the intersection escape every proper subspace. All these columns belong to $T$, and the intersection has dimension $`m-2`$. The negative word therefore uses at least $`m-1`$ columns of $T$.

If $`\dim A\lt m-2`$, the preceding case always applies. If $`\dim A=m-1`$, the positive count is zero. In the only case left, $`\dim A=m-2`$, the positive count is one. For fixed $H$ at most two possible $W$ contain $A$, since there are just three hyperplanes over a fixed codimension-two subspace and one is $H$ itself. Our negative distribution is uniform on at least $`N-4k_0^2`$ normals, so its expected count is at least

```math
(m-1)\left(1-\frac{2}{N-4k_0^2}\right)\ \ge\ 1
```

for sufficiently large $m$. This works for each fixed $H$ and each prefix, using the same negative words. Express the nonnegative linear term as a nonnegative sum of prefix counts by consecutive differences of weights. Its negative expectation is at least its positive expectation.

Adding the probe inequalities now contradicts (1), since every positive score must be strictly larger than every negative score. This proves (2). The proof uses only monotonicity and linearity of the **last sum**, allowing arbitrary correlations among the input counts and all probe answers.

## Hamming location and limit

Add $`n_0-2(m-1)`$ zero columns fixed high on the tested words. At order $`n=2(n_0-m+1)`$ the positive weight becomes $`n/2`$ and the negative weight $`n/2+1`$. Every rank on the restricted words is unchanged, nullities acquire a common offset and the raw linear score gains a constant. Each readout is still allowed in (1), proving the central result. More generally for adjacent weights $`a,a+1`$ at any order $n$, add high and low zero columns when $`a\ge m-1`$ and $`n-a\ge n_0-m+1`$. This gives exponential dependence on distance to the nearer tail whenever that distance tends to infinity, by choosing $m$ a sufficiently small constant fraction of it.

The challenge words themselves admit a short **nonlinear** readout with the same free probes. Choose a basis of $V$ including $`\tau`$. For each other basis vector $b$ take the two projections modulo $`\langle b\rangle`$ and $`\langle b+\tau\rangle`$. AND their rank-at-least-$`m-1`$ bits, then OR over $b$. On hyperplanes the AND asks for $`f(b)=f(b+\tau)=1`$. Such a $b$ exists for every nonzero normal with $`f(\tau)=0`$, and for none with $`f(\tau)=1`$. This covers all the tested pairs and demonstrates exactly where simultaneous coupling would fail. It does not cover every input in the window and does not pay for computing those free ranks.

The theorem permits unrestricted choices of projections of the **common enabled span**. It does not permit a new arbitrary label for each individual column on each probe, deleting selected variable positions, or arbitrary interactions between incomparable projections within a term. The positive [boundary construction](boundary.md) uses more than such a scalar score. Neither restricted lower bound proves a lower bound on general shared binary monotone circuits or on a closed host separator with sublinear global comparisons.
