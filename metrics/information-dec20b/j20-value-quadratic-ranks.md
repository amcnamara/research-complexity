# When a quadratic transcript pays the forwarding cost

**VALUE · j20-value-quadratic · companion to [`56cfdc7df`](j20-value-quadratic.md) · 20 December 2026.** The cost of reusing one pool changes if the measured quadratics have limited concentration at small polar ranks. For the same fixed-bias, two-bit-block assignment experiment let $`H=\log_2 J=\Theta(n\log n)`$. Under the condition (1) below the reply cost of worst-case identification at error $`1/4`$ is

```math
\begin{aligned}
\Omega(nH) &\quad\text{on }O(H)\text{ words},\\[0pt]
\Omega(nH/\log n) &\quad\text{on any finite pool}.
\end{aligned}
```

The first lower bound matches forwarding on sufficiently many words. This is a condition on the **measurements along each prefix**, calculated under uniform bits and independent of the true assignment. The unrestricted bounds in `56cfdc7df` remain necessary because the condition can fail. A separate comparison of fresh and reused pools appears at the end.

## A test on polar ranks

Fix a protocol of total reply cap $B$ and fix its random tapes. For each nonempty prefix event $E$, let $F$ be the binary coefficient space of the equations along the path. For $`v\in F`$, let $`q_v`$ be the corresponding sum of the equations with prescribed answer constants included. Let $U$ denote the uniform input.

Choose a linear subspace $T$ of the input space of codimension $d$. Let $W$ be the subspace of coefficients whose polynomials are constant on each coset of $T$, where the constant can depend on the coset. Write $`E_W`$ for the event that these combinations are all zero. It contains $E$. For $`v\in F/W`$ write $`A_v`$ for the polar matrix restricted to $T$, well defined because the polar form of any member of $W$ vanishes on $T$. Write $`b=\dim(F/W)`$.

Our hypothesis is that there is a fixed $`C\ge1`$ for which every nonempty prefix on every tape admits $T$ with

```math
d\le CB,\qquad
K=\frac{U(E_W)}{2^b U(E)}
\sum_{v\in F/W} 2^{-\mathrm{rank}(A_v)/8}
\le 2^{CH}. \qquad (1)
```

The test is invariant under invertible recombinations of the equations and invertible affine changes of the input coordinates. The proof still uses the actual assignment geometry on the original words. Enumerating the test need not be efficient. The checkpoint prediction was that a common restriction could pay a rank loss only once for many different assignment scores. The weighted sum handles translates with many representatives, the obstruction to charging just one witness in `56cfdc7df`.

### Shifted comparison

For any input quadratic $q$ let $A$ be its polar matrix on $T$ and put $`r=\min_v\mathrm{rank}(A+A_v)`$. We claim

```math
\left|\mathbb E_U[\mathbf 1_E(-1)^q]\right|
\le U(E)\min(1,K2^{-r/8}). \qquad (2)
```

Choose linear representatives of $`F/W`$. On $`E_W`$ expand the remaining answer indicator as the mean of their phases. Condition on each coset of $T$, where $`E_W`$ is decided. [Gowers and Wolf, Lemma 3.1](https://arxiv.org/pdf/1002.2208#page=12) gives an absolute bound of $`2^{-u_v/2}`$ for the translated phase, where $`u_v=\mathrm{rank}(A+A_v)`$. For a minimizing $`v_*`$,

```math
r+\mathrm{rank}(A_{v+v_*})\le 2r+u_v\le 4u_v.
```

Sum the resulting bounds, permuting the quotient by $`v_*`$, to obtain (2). In particular the estimate needs no union over the values of the $d$ linear restrictions.

## Counting near translates at every scale

Use the reduction [`56cfdc7df` (3)](j20-value-quadratic.md#reducing-any-path-event-to-polynomially-many-true-records) to retain $`m=O(B^2)`$ true words per prefix, or retain all $`m=O(H)`$ in the smaller-pool setting. The original event and reference measure do not change in this comparison. Assume $`B\le n^3`$, and use $`\max(B,\lceil H\rceil)`$ in the reduction's negligible error if necessary. In the latter convention the general bound on $m$ becomes $`O((B+H)^2)`$. For each assignment $i$ and support $`S\subseteq[m]`$ let $`r_i(S)`$ be the distance $r$ in (2) for the sum of the corresponding assignment scores $`Q_{i,S}`$. Write

```math
N_i(R)=|\{S:r_i(S)\le R\}|.
```

Choose a large constant $`D\ge32(C+1)`$, $`R_0=\lceil DH\rceil`$ and $`\eta=1/(64D)`$. Take $k$ so every ball of radius $k$ among subsets of the retained words has size at most $`2^{H/256}`$. This permits $`k=\Theta(H)`$ if $`m=O(H)`$, or $`k=\Theta(H/\log n)`$ otherwise, by the entropy bound or $`(m+1)^k`$ respectively. We prove that if $`B\le c_* n k`$ with $`c_*`$ sufficiently small depending on $C,D$, outside $`2^{O(n)}`$ assignments we have

```math
N_i(R)\le 2^{\eta R}\quad\text{for every integer } R\ge R_0 . \qquad (3)
```

For $`R_0\le R\le nk/16`$ fix $`t=\lfloor nk/(16R)\rfloor`$. If more than $`2^t`$ assignments violate at this radius, select $t$ of them so that every nonempty sum of their single-record polar forms has rank at least $`n/4`$. As in [the earlier packing argument](j20-value-quadratic.md#packing-translated-phases), each sum of earlier choices excludes at most one new assignment by pair separation. From each collection of near supports select more than $`2^{\eta R/2}`$ supports at mutual distance greater than $k$ by greedy deletion of Hamming balls. Indeed $`\eta R/2\ge H/128`$.

Choose a nearest quotient representative per selected support. Map each tuple of supports to the sum of these representatives in $`F/W`$. Two different tuples give an unperturbed polar difference of rank greater than $`nk/4`$ in the full input since at least $k$ words change. Restricting the entire difference to $T$ costs at most $`2d`$ in rank, by dropping $d$ rows and columns in a suitable basis. Replacing both tuples by representatives costs at most $`2tR`$ more. Choose $`c_*`$ so $`32d\le nk`$. Then

```math
2d+2tR\le nk/16+nk/8\lt nk/4 .
```

Thus the map is injective. Since $`tR\ge nk/32`$, this forces $`B\ge b\gt t\eta R/2\ge \eta nk/64`$, impossible for small enough $`c_*`$. The exceptional count over these radii is at most a polynomial times $`2^{nk/(16R_0)}=2^{O(n)}`$.

For $`R\gt nk/16`$, supports at distance at most $R$ from one fixed representative differ on at most $`(R+d)/n`$ words. Their full polar difference has rank $`2n`$ times their Hamming distance and restriction costs at most $`2d`$. Therefore

```math
N_i(R)\le 2^B(m+1)^{(R+d)/n}\le2^{\eta R}
```

for all $i$, since $`B/R\le16c_*`$, $`d\le CB`$ and $m$ is polynomial. This proves (3).

## Consequence and limits

In the retained product replace each density by its uncorrected $`1+f_i/2`$ with multiplicative error $`1+2^{-\Omega(n)}`$, using the notation of `56cfdc7df`. Expand over supports and use (2), bounding the coefficients by one. For a nonexceptional index the probability of the event in this unnormalized product divided by $`U(E)`$ is at most

```math
2^{\eta R_0}+2^{CH}\sum_{R\gt R_0}2^{(\eta-1/8)R}
\le 2^{H/16}
```

for large $n$. After the reduction to retained words, the prefix probability is at most $`4\cdot 2^{H/16}U(E)+O(2^{-8B})`$. Summing the regular parents of first exceptional edges and regular leaves as in [`56cfdc7df` (6)](j20-value-quadratic.md#first-exceptional-prefix) gives uniform-prior success at most $`(B+1)2^{O(n)}(4\cdot 2^{H/16}+O(2^{-7B}))/J=o(1)`$. This proves both lower bounds.

**Passing tests.** For affine paths take $T$ to annihilate the measured linear forms, giving $`K=1`$. If every nonzero answer combination on a path of length $h$ has polar rank at least $`16h`$, take the full space as $T$. Then $`b=h`$, the rank sum is at most $`1+2^{-h}`$ and the relative error in $`2^h U(E)`$ is at most $`2^{-7h}`$ by the phase bound. Another example uses disjoint groups of bits with one quadratic per group of rank at least $`16\log_2(B+1)`$. The ranks add across groups and the rank sum is at most $`(1+(B+1)^{-2})^B`$. The relative factor $`2^b U(E)`$ is at least $`(1-(B+1)^{-8})^B`$ by independence and the phase bound. These examples allow arbitrarily many fresh variables in a reply.

**Failing test.** Take $`B=\lfloor H\sqrt n\rfloor`$ independent quadratic polynomials on disjoint groups, each a sum of $`r/2`$ pair products with even $`r\sim\sqrt{\log n}`$. These fit on $`O(H)`$ words. Consider the prefix where all answers equal one, each of probability $`p=(1-2^{-r/2})/2`$. For any $T$ as in (1), a combination in $W$ has rank at most $`2d`$ before restriction, so can involve at most $`2d/r`$ groups. Independent pivot coordinates show $`\dim W\le 2d/r=o(B)`$ by summing basis rows in reduced form. Conditional on answers off those pivots, satisfying $W$ costs probability at least $`p^{\dim W}`$. The quotient has a basis of $`b=B-o(B)`$ original equations of restricted rank at most $r$ each. Consequently

```math
K\ge (2p)^{-b}(1+2^{-r/8})^b,\qquad \log_2 K\gg H .
```

Thus the criterion is genuinely additional. This example is a collection of measurements, without any claim that it solves the learning task.

## What the fresh-pool separation establishes

The exponential lower bound in [`56cfdc7df` (1)](j20-value-quadratic.md) applies independently of (1) here. It blocks **physical answer bits** for the same worst-parameter identification task with error at most $`1/4`$. Each pool can have arbitrarily many independent words drawn under the same hidden assignment. It cannot evaluate more than $`cn`$ binary quadratics for a small fixed $c$, including across interleaved visits. Exponentially many total replies are necessary. In particular a polynomial number of such pools cannot suffice even with unlimited local computation. Exponentially many fresh one-bit measurements suffice. At $`2n`$ replies per pool, $`O(nH)`$ total replies and $`O(H)`$ records suffice by forwarding. This is an exponential cost of replacing access to each reusable observation by limited quadratic answers from fresh independent observations. Both cases use the same family and statistical error. The result imposes no training-time lower bound. Unrestricted reuse of a pool already has a polynomial upper bound, with or without (1).

The closest comparisons give different guarantees.

- [Gowers and Wolf, Lemma 3.1](https://arxiv.org/pdf/1002.2208#page=12) bounds a phase mean under uniform input by its polar rank. Here the input has an assignment-dependent product density. The single-exception estimate uses a density floor, a reduction of the effective pool and separation of translated polar forms. A joint adaptive event is an intersection of many tests.
- [Steinhardt, Valiant and Wager, COLT 2016, Theorem 2](https://proceedings.mlr.press/v49/steinhardt16.pdf#page=6) compare learning with logarithmic communication per party on one sample each to polynomially many unary statistical queries, changing the failure allowance. Here a party can measure a whole pool jointly. Treating the whole pool as one sample permits arbitrary functions in the corresponding statistical query model. With $`O(H)`$ words per pool an arbitrary local function can already report a bit of an offline estimate as in [`5deea4ead`](j20-value-offline.md). Thus a restriction to quadratic answers matters even with a single reply.
- [Feldman and Ghazi v1, Theorem 1.5 and Definition 5.2](https://arxiv.org/pdf/1703.00066v1#page=23) estimate a $k$-sample expectation with unary statistical queries assuming a public-coin protocol on separately held samples with cost $b$ per party and success $`2/3`$ on every input. Their tolerance varies as $`\tau^{O(b)}/k`$ for target accuracy $`\tau`$. A jointly evaluated quadratic can include the inner product of two separately held strings. On uniform $n$-bit strings its correlation with any rectangle indicator is at most $`2^{-n/2}`$ by Walsh orthogonality and Cauchy–Schwarz. With $b$ bits per party, fixing coins and including the output bit gives at most $`2^{2b+1}`$ rectangles. Correlation at least $`1/3`$ thus requires $`b=\Omega(n)`$. Counting a joint answer as one bit does not supply the low per-sample cost for that comparison, and the pool size here is unbounded.

What remains after these comparisons is a separation for **joint quadratic measurements**, and the rank criterion above for repeated access. They do not establish a literature priority claim. The comparison does not settle the optimal total cost for arbitrary quadratic reuse or remove the restriction to quadratic answers.

## Verification

[Python](j20-value-quadratic-ranks.py) checks 128 conditioned cells, 8,192 phase decompositions and 7,488 nearest-rank charges. [Lean](j20-value-quadratic-ranks.lean) verifies three arithmetic steps at trust zero with standard axioms. The rank packing, comparisons, bounds and failure example are handwritten. Independent verification of both records is outstanding. An automatic bound on the rank sum is ruled out by the failing test. A replacement that measures cancellation between disjoint low-rank terms, or a protocol exploiting the remaining freedom, would reopen the general question.
