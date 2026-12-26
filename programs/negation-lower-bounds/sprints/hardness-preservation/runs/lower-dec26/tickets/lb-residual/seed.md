# A hard separation after pinning a Harnik–Raz block

The [K3 comparison](../../../../../../../negation-bounds.md) fixes the seed of [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6). On a prime number $m$ of coordinates, each polynomial of degree below $c$ supplies the set of its values on $`1,\ldots,k`$ in the prime field. The seed $h$ accepts a set containing such a support of size at least $`k/2`$. Use the fixed parameters $`k=\Theta(\sqrt m)`$ and $`c=\Theta(\sqrt m/\log m)`$ there. The margin $`\Delta=k/2-c\log_2 m=\Omega(k)`$ is the one used in the [proof of CKR Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12). We use only supports of size strictly greater than $`k/2`$ for our positive examples, and at least $`k/2`$ in the negative union bound. This also covers either tie convention.

**Claim.** There exist constants $`\alpha,\beta\gt0`$ such that after fixing **any** disjoint sets $Z$ of at most $`\alpha m/\log m`$ zeros and $A$ of at most $`\beta\sqrt m`$ ones, the following two sets still need $`2^{\Omega(c)}`$ binary monotone gates to separate.

* Accept every positive on the face with ambient weight below $`m/4`$.
* Reject every negative on the face with ambient weight at least $`m/4`$.

The circuit sees only the $`m-|A|-|Z|`$ free bits. This is a promise for testing a total circuit. The choice of pins can depend on the circuit. Both kinds of examples exist, uniformly in the pins. A total lower bound alone would not imply this claim.

## The external approximation input

Use [Cavalar, Kumar and Rossman, Algorithmica 84 (2022), 3655–3685](https://doi.org/10.1007/s00453-022-01000-3), hereafter CKR. Lemma numbers refer to [arXiv v2, 5 August 2022, §§2.3–2.7](https://arxiv.org/pdf/2012.03883v2#page=7). Let $Y$ be the support of the $k$ evaluations of a uniform polynomial of degree below $c$, and $N$ a uniformly random subset of the $m$ coordinates. For $Y$ the evaluations at any $c$ distinct positions are independent and uniform, by interpolation. In particular the probability that $Y$ contains a specified $`\ell`$-set is at most $`(k/m)^\ell`$ for $`\ell\le c`$.

We spell out a choice of the trimming parameter independent of the integer rounding in the seed. With $B$ the constant of CKR Lemma 2.11, use the largest even integer $u$ satisfying

```math
u\le c,\qquad (6Bu\log m) k/m\le 1/4.
```

Here the logarithm in the CKR bound uses its original base. Thus $`u=\Theta(c)`$. This changes only the analysis of a circuit. The degree parameter of $Y$ and of $h$ is still $c$.

For any monotone circuit $G$ of size $s$ on the original positions, there is an approximator $`G'`$ with minterms of size at most $`u/2`$ and at most $`(6Bu\log m)^\ell`$ minterms of size $`\ell`$ for $`1\le\ell\le u/2`$, satisfying

```math
\begin{aligned}
\Pr[G(Y)=1,\ G'(Y)=0] &\le s\sum_{\ell=u/2}^{u}4^{-\ell},\\[0pt]
\Pr[G(N)=0,\ G'(N)=1] &\le s m^{-u}.
\end{aligned}
\qquad (1)
```

Indeed apply the closure and trimming of CKR Lemmas 2.10–2.12 and 2.15–2.18 with width $u$. Before closing, each binary combination of trimmed functions has minterms of size at most $u$. Closure adds only generators of size at most $u$ and incurs at most $`m^{-u}`$ false positives on $N$. The closed minterm bound and the unconditioned inclusion estimate above give the displayed sum for the loss at trimming. A first error of the stated sign requires a local error of that sign at some gate, by monotonicity. Constants can be simplified first. This is the argument of Lemma 2.18 with smaller trimming width. In particular (1) uses no independence assertion **after** conditioning.

## Avoiding the fixed zeros

Take $`|Z|\le um/(100k)`$ and $`|A|\le\Delta/2`$, which imply the claim for sufficiently small $`\alpha,\beta`$. Write $`\delta=|Z|/m`$ and $`E=\{Y\cap Z=\varnothing\}`$. Fix any $`\ell\le u/2`$ evaluation positions and prescribe values outside $Z$, allowing repetitions. Conditional on those prescriptions, the remaining evaluations are still $`(c-\ell)`$-wise uniform. The probability they avoid $Z$ differs from $`(1-\delta)^{k-\ell}`$ by at most

```math
\binom{k-\ell}{u/2}\delta^{u/2}
\ \le\ (2 e k\delta/u)^{u/2}
\ \le\ (e/50)^{u/2}.
\qquad (2)
```

Indeed the two successive inclusion-exclusion bounds through orders $`u/2-1`$ and $`u/2`$ for a hit are identical to the corresponding bounds for fully independent samples. The independent and actual probabilities therefore lie in the same interval. The same estimate applies with no prescriptions. Since $`(1-\delta)^k\ge e^{-2k\delta}\ge e^{-u/50}`$ eventually, all these are relative $`1+o(1)`$ estimates, uniformly in $`\ell`$ and the prescriptions. In particular $`\Pr[E]\ge e^{-u/50}/2`$.

By dividing by $`\Pr[E]`$, any specified tuple outside $Z$ on the chosen positions now has conditional probability at most $`(1+o(1))(m-|Z|)^{-\ell}`$. Assigning distinct positions to the members of an $`\ell`$-set $S$ gives

```math
\Pr[S\subseteq Y\mid E]\ \le\ (1+o(1))
       \left(\frac{k}{m-|Z|}\right)^\ell
\qquad (1\le\ell\le u/2).
\qquad (3)
```

For pairs of positions sum the repeated-value bound over their common value. The expected number of collisions given $E$ is at most $`(1+o(1))\binom{k}{2}/(m-|Z|)=O(1)`$. Losing half the distinct values would require at least $`k/2`$ collisions. Thus $`|Y|\gt k/2`$ with conditional probability $`1-o(1)`$.

## Applying the separator

For a proposed separator use $G$ on the ambient cube by ignoring the pinned coordinates. Interpret its input set $X$ as $`(X\setminus Z)\cup A`$ at the seed. Given $E$, the installed positive sample contains $Y$ and has weight at most $`k+|A|\lt m/4`$. Thus $`\Pr[G(Y)=1\mid E]=1-o(1)`$.

For $N$ the installed weight is $`|A|`$ plus a binomial with $`m-|A|-|Z|`$ independent fair trials. The probability of weight below $`m/4`$ is $`o(1)`$ by the variance bound. A given qualifying polynomial needs at least $`k/2-|A|`$ extra ones, or is impossible because of $Z$. Consequently

```math
\Pr[h((N\setminus Z)\cup A)=1]\ \le\ m^c 2^{-k/2+|A|}
\ \le\ 2^{-\Delta/2}.
```

Thus $`\Pr[G(N)=0]=1-o(1)`$. This also proves existence of low positives and high negatives for every permitted face.

Suppose $`s\le 2^{u/4}`$. The first error in (1) divided by $`\Pr[E]`$ is $`o(1)`$ and so is the unconditioned second error. Hence $`G'`$ must accept almost all of $Y$ given $E$ and reject almost all of $N$. The latter rules out the constant one. For any remaining approximator (3) bounds its conditional acceptance by

```math
(1+o(1))\sum_{\ell=1}^{u/2}
\left(\frac{1}{4(1-\delta)}\right)^\ell
\ \le\ 1/3+o(1),
```

a contradiction. This proves the claimed separation. The different allowances for the two signs of pins are deliberate. For example, setting the $k$ positions of the identity polynomial to one already forces a constant output.

**Status.** Hand derivation using the published CKR estimates. The changes are the avoidance estimate for arbitrary pinned zeros, the negative law after pinning ones and the two weight promises on the same residual. A quantitative statement about the printed seed uses the displayed positive margin $`\Delta`$ and the fixed asymptotic choices above. No assumption about fast ordinary circuits for that seed is used.
