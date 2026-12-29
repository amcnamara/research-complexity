# A common partial set for the two exact uniform laws

**PRODUCT · circuit · candidate.** For typical fixed matrices in [the middle interval (1)](compression.md#model), even conditioning on both the sign and the exact nullity leaves a useful paired experiment. On most partial sets each sign looks ordinary to **every** small adaptive raw observation. The conditioning events can have probability as small as $`2^{-O(g^2)}`$. Everything below concerns the same two laws. No new matrix is selected in response to a proposed circuit.

## Experiment

Put $`k=g-1`$ or, more generally, fix any $`1\le k\le g-1`$. Use masks of weights $M$ and $`M+k`$. Condition the first on success and nullity exactly $g$, the second on failure and nullity exactly $`g+1+k`$. Call the uniform conditional laws $`\mu,\nu`$. Thus the two ordinary ranks are $`M-g`$ and $`M-g-1`$. These are the two extreme laws in [the local-table comparison](../../reports/2026-12-29-054629-local-tables.md#plenty-of-each-sign-on-a-single-matrix) at `65893f0bff7ba4f0ca7eda6f6715f6ec64876cf5` when $`k=g-1`$. Both have the required nullity even at one step. A successful mask has exactly $`2^g`$ supported coefficient vectors representing the mark. A failure has exactly $`2^{3g}`$ linear functionals zero on the enabled columns and one on the mark, since the quotient has dimension $`3g+1`$. Neither list is given to a test.

Set

```math
 r=\lceil\ell^3\rceil,\quad Q=\lfloor r/(1024\ell)\rfloor,\quad
 J=\lfloor M/(2^{20}\ell)\rfloor .
```

Use a uniform set $S$ of $`M-r`$ ordinary positions. Use a pool of the remaining $`N=M+r`$ positions. For either $`j=0,k`$, a fresh set is a uniform subset of this pool of size $`s_j=r+j`$. Call the preceding sign and rank condition on $S$ plus that set the event $`E_j`$.

**Claim.** Draw the augmented matrix with independent fair entries. With probability $`1-2^{-\Omega(r)}`$ all of the following hold, simultaneously for the indicated $k$.

1. The matrix meets all three global conditions of (1). Each conditioning event has probability at least $`2^{-16g^2}`$ on its original uniform layer.
2. There is a set of good $S$ of relative size $`1-2^{-\Omega(r)}`$. Take $S$ uniformly on this set and independently complete it on the two sides, each time conditioning the fresh set on $`E_j`$. Call the results $`X,Y`$. On either side the joint distribution of base and result is within $`2^{-\Omega(r)}`$ in total variation of first drawing the result under the **original** $`\mu`$ or $`\nu`$, then retaining a uniform $`M-r`$ of its positions as base. In particular the marginals approximate the specified laws.
3. At each good $S$, on each side, every adaptive observation of at most $J$ raw coordinates sees transcript laws within $`2^{-\Omega(Q)}`$ in total variation under the conditioned and ordinary fresh choices. The observation may be chosen knowing the whole base, matrix and laws. For the two ordinary fresh choices there is an inclusion coupling by taking nested prefixes of the same random permutation.

An observation can request any next coordinate as a function of all previous answers. Giving the base is just for this comparison. A circuit on the actual experiment has only its specified mask. The two sign-conditioned completions are independent given $S$. In particular no inclusion coupling of successful and failed masks is claimed.

## Proof of the uniform estimates

The three global conditions fail with probability $`2^{-\Omega(M)}`$ by the short-vector and rank bounds of [the same local-table calculation](../../reports/2026-12-29-054629-local-tables.md). Explicitly the number of short supports is at most $`2^{M/3}`$ eventually, whereas each specified nonempty dependence has probability $`2^{-m}`$ and each prescribed row output for one nonzero combination has probability $`2^{-(2M+1)}`$. This includes failure of full row rank. For a fixed subset of size $a$, put $`b=\min(m,a)-P`$. If $`b\ge0`$, rank at most $b$ requires some $b$ columns spanning every other one, at cost at most $`2^{-(a-b)(m-b)}`$ per specified choice. Even $`2^{4M+2}`$ choices cost at most $`2^{4M+2-P^2}`$. Negative $b$ needs no check.

Fix $S$ first. The columns on $S$ together with the mark are independent except with probability at most $`2^{1-r-2g}`$. Fix them independent. Let $`p_j`$ be the probability over fresh random **columns** at $`s_j`$ distinct positions that $`E_j`$ holds. By invariance under row basis change, this depends only on the dimensions. For success, extend the fixed ordinary list to $`M-g-1`$ independent columns still avoiding the mark. Have the next column fall in their affine translate by the mark and require the remaining $g$ columns to lie in the resulting enlarged span. For failure, extend to $`M-g-1`$ while still avoiding the mark, then have all other $`g+1+k`$ columns fall in that span. The growth probabilities are at least $`1/2`$ by the sum of the probabilities of a dependence including the mark. Consequently

```math
 p_0\ge 2^{-1-(3g+1)-3g^2},\qquad
 p_k\ge 2^{-1-(3g+1)(g+1+k)} .
```

In particular $`p_j\ge 2^{-12g^2}`$.

For every fixed set $A$ of up to $Q$ pool positions, let $`Z_j(S,A)`$ be the fraction of **fresh masks containing** $A$ that meet $`E_j`$ on the drawn matrix. Its mean conditional on the fixed independent base and mark is $`p_j`$. Its variance is at most $`2^{-r/3}`$ eventually. Indeed use two independently drawn fresh masks containing $A$. If their overlap has size at most $`r/2`$, expose the common columns. Except with probability at most $`2^{1-r/2}`$ they are independent modulo the base and mark. Given those columns the two events use disjoint further randomness. On independence each conditional probability is the same constant for that overlap size, by an invertible transformation fixing the base and mark. That constant differs from $`p_j`$ by at most the exceptional probability, by averaging over the common columns. The joint probability therefore differs from $`p_j^2`$ by at most $`3\cdot2^{1-r/2}`$. Larger overlaps have probability at most

```math
 \binom{s_j}{\lfloor r/3\rfloor}
       \left(\frac{s_j}{N-Q}\right)^{\lfloor r/3\rfloor}
     =2^{-\Omega(r\ell)}
```

by conditioning on the first fresh set, since beyond the forced positions there must be at least $`\lfloor r/3\rfloor`$ more coincidences. This proves the variance estimate.

Chebyshev with tolerance $`p_j2^{-r/32}`$ and a union bound over both signs, all $k$ and at most $`(N+1)^{Q+1}`$ sets $A$ now give, except with probability at most $`2^{-r/6}`$ eventually,

```math
              |Z_j(S,A)/p_j-1|\le 2^{-r/32}. \qquad (5)
```

Here $`24g^2=o(r)`$ and $`(Q+1)\log_2(N+1)\le r/500`$ eventually. This estimate also allows the cost of the initial independence check. Average first over uniform $S$ and then use Markov to fix typical matrices with bad fraction at most $`2^{-r/12}`$. Call the remaining bases good.

In the unconditional experiment retaining a random base from a uniform mask has the same joint law as completing a uniform base. Conditioning on $`E_j`$ tilts the base probabilities by $`Z_j(S,\varnothing)`$. Its average is $`(1+2^{-\Omega(r)})p_j`$ up to a signed relative error, since the bad fraction divided by $`p_j`$ is $`2^{-\Omega(r)}`$. This proves parts 1 and 2, including the comparison of the joint laws by conditioning both experiments on each base. In particular any statistic depending on the selected positions of a successful witness or separating functional can be evaluated under **these marginals**, subject to the stated total variation error. Such witnesses must still be paid for in any actual observation.

## Why many adaptive zero replies are allowed

For a good $S$, write $`P_0`$ for the ordinary law on a fresh slice of size $`s=s_j`$ and $`P_1`$ for the law conditioned on $`E_j`$. Write $`p=s/N`$ for the density, and $`\delta=4\cdot2^{-r/32}`$. For every set $A$ of at most $Q$ positions, (5) and division by the empty-set estimate give

```math
 |P_1[A\subseteq T]-P_0[A\subseteq T]|
          \le\delta P_0[A\subseteq T]\le\delta p^{|A|}. \qquad (6)
```

Here $T$ denotes the fresh part only. Even an adaptive probe order can be treated with a sparse expansion. Suppress all repeated and known probes, fix any coins, and pad to exactly $J$ distinct queries. A transcript with $u$ ones prescribes one set $A$ of $u$ ones and a disjoint set $D$ of $`J-u`$ zeros. There are at most $`\binom Ju`$ such transcripts. Put $`q=\lfloor Q/2\rfloor`$. The probability under either law of ever obtaining $q$ ones is at most

```math
 (1+\delta)\binom Jq p^q .
```

Indeed the locations of the first $q$ ones among the replies determine the probes through the last such reply. Drop all their zero requirements.

For a transcript with $`u\lt q`$, expand the zero requirements by inclusion-exclusion through order $`q-1`$ in the events of a one in $D$. The error is bounded by the sum at order $q$ by the alternating binomial identity. Every used term including the error has degree at most $Q$. The absolute discrepancy of this transcript's probabilities is at most

```math
           p^u\left(\delta e^{Jp}+(2+\delta)\binom Jq p^q\right).
```

The sum of the factors $`p^u`$ over these transcripts is at most $`e^{Jp}`$. Since $`Jp\le q/100`$ eventually and $`\binom Jq p^q\le(eJp/q)^q`$, the total variation bound is $`2^{-\Omega(Q)}`$. Here $Q$ grows quadratically in $`\ell`$, so this is negligible at every inverse polynomial scale. No union over decision trees is needed. This proves part 3.

**Interaction between the two comparisons.** Conditional on a good base, a Boolean function which is increasing on the unconditioned fresh masks and which has a probe tree of depth $J$ there has success-minus-failure advantage at most $`2^{-\Omega(Q)}`$. Use the transcript bound twice and inclusion once. The tree may depend on the base and have unlimited computation between probes. One cannot instead take a tree promised only to work on the sign-conditioned samples and assume that its answers are ordered on the unconditioned slices. The next argument first compares the partial answers on the two true laws and then restores the positive dependence on the remaining raw wires.
