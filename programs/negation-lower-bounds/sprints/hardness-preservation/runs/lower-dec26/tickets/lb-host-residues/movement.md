# Restoring a vector of sums by changing a random subset

**HOST · family · finite lemma.** A random set of optional positions can compensate for dropping a position elsewhere, even under many overlapping sum tests. We charge the number of simultaneous values of the **vector**. The coordinates need not have the same coefficients, signs, modulus or support.

Let $`a_1,\ldots,a_m`$ be elements of an abelian group and write $`A(T)=\sum_{i\in T}a_i`$. Let $M$ bound the number of different $`A(T)`$ for $`T\subseteq[m]`$. It suffices to bound the number of sums on each fixed set of $r$ available positions. Choose $R$ uniformly of size $`r\le m`$ and $Z$ a uniform subset of $R$ with independent fair bits. Call a position $v$ outside $R$ blocked if

```math
 A(Z)+a_v\notin\{A(T):T\subseteq R\}.
```

For $`0\lt\delta\lt1`$,

```math
 \Pr[\text{at least }\delta m\text{ positions are blocked}]
 \le \left(M(1-\delta/4)^r\right)^{1/2}.
 \qquad (1)
```

In particular for $`\log_2 M\le\delta r/16`$ the probability is at most $`\exp(-\delta r/16)`$. A count coordinate of $`a_i`$ equal to one on the relevant positions ensures the move replaces exactly the lost weight. We make no small bit-query assumption on the tests.

## Forward count of lost choices

Present $R$ in a uniformly random order $`i_1,\ldots,i_r`$. Expose its elements and their membership bits in $Z$ alternately. Let $`R_j,Z_j`$ denote the prefixes. With $`D_j`$ the blocked positions after $j$ steps, $`D_j\subseteq D_{j-1}`$. Indeed any earlier realization extends by copying the new bit. Positions newly in $`R_j`$ are excluded by definition.

Set $`F_0=0`$ and increment $F$ by one exactly when $`i_j\in D_{j-1}`$ **and** its bit is one. Let $`E_j`$ be the event $`|D_j|\ge\delta m`$. While $`E_{j-1}`$ holds the conditional probability of an increment is at least $`\delta/2`$, as the next index is uniform among unexposed positions. Thus

```math
\mathbb E[{\bf1}_{E_j}2^{-F_j}]
\le (1-\delta/4)\,\mathbb E[{\bf1}_{E_{j-1}}2^{-F_{j-1}}]
\le (1-\delta/4)^j .
\qquad (2)
```

The indicator can only decrease. No independence of the blocked sets over steps is needed.

## Reverse count from a final value

Now fix the entire ordering. For each attainable final sum put its bit strings in a binary tree, branching on the bits in **reverse** order. At an increment step of a particular string, the suffix is already known, hence the prefix sum through step $j$ is known by subtraction. It equals $`A(Z_{j-1})+a_{i_j}`$. A zero bit at step $j$ would require this sum to be attainable using just $`R_{j-1}`$, impossible since $`i_j\in D_{j-1}`$. Thus that node has just one possible child.

Distribute unit mass down the tree, splitting equally at two children and passing the full mass to a sole child. A string receives mass at least $`2^{F_r-r}`$. Summing over leaves and then over at most $M$ trees gives

```math
\mathbb E[2^{F_r}\mid i_1,\ldots,i_r]\le M.
\qquad (3)
```

One need not recover the set of increments from the final value. Each increment merely guarantees a forced branch. Apply Cauchy–Schwarz to $`\mathbf1_{E_r}2^{-F_r/2}`$ and $`2^{F_r/2}`$ and use (2) and (3) to get (1).

The reverse count uses the elementary binary tree encoding principle also seen in the [satisfiability coding lemma of Paturi, Pudlák and Zane, §§2–3](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1997_focs.pdf#page=3). Here a forced bit comes from an unavailable translated partial sum. The random ordering is used to detect many forced bits from a **single final set** of blocked outside positions. There is no requirement that the fibers be given by bounded-width clauses.

## Ignoring a specified part of the input

For each measurement system one may designate a set $J$ to keep fixed. Replace its columns by zero and add a coordinate that is one precisely outside $J$, valued in the integers. For $`v\notin R\cup J`$ unblocked in this modified system, take any realizing subset $T$ of $R$ and copy the old bits of $Z$ back on $J$. This leaves the modified sum unchanged. If the original word has intersection $Z$ with $R$ and contains $v$, dropping $v$ and making that change in $R$ now preserves its weight, all the original measurements and every bit on $J$. The extra coordinate increases the number of sums by at most $`r+1`$ on each $R$ **relative to the bound for all subsets** or for all subsets of that $R$, since zeroing columns just restricts the subset.

The lemma controls simultaneous vector observations even when used by an arbitrary postprocessing function. Equating an individual predicate value such as membership in a residue set could be easier than equating its entire input. No assumption that the predicates are injective is needed.
