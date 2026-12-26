# A superpolynomial ordering lower bound from signed rank moments

**Candidate theorem, pending independent review.** On $n$ labels the total absolute coefficient size of every real Nullstellensatz proof of the ordering principle in [Potechin and Zhang, ICALP 2024, Definitions 5–9 and 30](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) is at least

```math
n^{(1-o(1))\log_2\log_2 n}.
\qquad (1)
```

In particular this would answer the lower-bound part of their §4 question 2. It applies also to integer coefficients. This is a proof-system lower bound. It makes no assertion about unrestricted circuits, proof support with binary coefficients, or a complexity class separation.

## The columns and the idea

Use one bit per unordered pair. An arrow $i\to j$ means $i$ is smaller. A column is the indicator of a vertex beating all other vertices (a minimum), or of one specified directed three-cycle, times any conjunction of literals of either polarity. The identity to be tested is $`\sum_W c_W 1_W=1`$ on every tournament. We bound $`\sum_W |c_W|`$ at unrestricted degree, so expanding the axiom multipliers into any twin-literal decompositions, including minimizing ones, is allowed. Boolean axioms vanish on evaluation. Inconsistent conjunctions vanish and repetitions do not matter.

It suffices to give a signed measure of mass one on minimum-free tournaments with the mass of every cycle column at most $\epsilon$ in absolute value. Star columns vanish. Weighting the pointwise identity gives a lower bound of $1/\epsilon$ without invoking strong duality.

The [five-slot proof](../ge-order-components/five.md) at `dd8618aaea48d5c680d471dd3161036e5d238199` approximated observations by a product and then paid for all its errors. Here we arrange **exact** cancellation for every cycle test covered by a small number of vertices. Comparisons with many distinct endpoints either hit too few of those vertices in a random leading block, or force many independent comparisons in its ordered tail. This dichotomy holds for each entire refinement.

## 1. Signed laws on complete rows

Work first with $`m=2^d`$ vertices. A row means all comparisons incident to one vertex. Write $E(A)$ for the union of the rows in $A$. Select $s\ge4$ with $s\le d$ and $`2^{d-s}-1\ge 2s`$. Take the integer arrays $`w_t`$ from [the ordered-rank lemma](ranks.md) at `34295c8d76d51498e16d900390eeff5eacdbf030`. For a permutation $\pi$ giving a rank from zero through $m-1$ to each label, write $\pi(A)$ as a sorted tuple. For each $A$ of size $t\le s$ put on permutations the signed weights

```math
\lambda_A(\pi)=\frac{w_t(\pi(A))}{m!}.
```

Use the transitive tournament of that permutation when reading comparisons. In particular the empty-set law is uniform. Under $`\lambda_A`$ no member of $A$ can be the minimum on any permutation of nonzero weight. Each law has total variation (sum of absolute point weights) at most $`M=(2m)^{2m}`$.

**Consistency claim.** For sets $A,B$ of size at most $s$, these laws agree on all observations in $E(A)\cap E(B)$. This includes the cross edges between the two set differences. Agreement just on the rows of the intersection would not suffice.

Put $C=A\cap B$ and $H=A\cup B$. The shared edges consist of edges incident to $C$ and edges joining $A\setminus B$ to $B\setminus A$. To reduce from $`\lambda_A`$ to $`\lambda_C`$, remove labels outside $C$ one at a time. At a step let the current set be $U$, the removed label $v$, and $`L=U\setminus\{v\}`$. Compare the two laws on the **original** shared observation, even when some of its edges no longer touch $U$.

Group permutations by the following data.

* Fix the exact ranks of the labels of $L$.
* Specify the gap between those ranks occupied by each other label, including the two exterior gaps.
* Within each gap fix the relative order of the labels of $H\setminus L$ in it.

This fixes every comparison touching $C$ since $C\subseteq L$, and every comparison internal to $H$. It thus fixes the observation. Let the gap of $v$ run from rank $a$ through $b$ inclusive. Suppose within that gap $u$ specified labels precede $v$ and $q$ specified labels follow it. For rank $x$ of $v$ the number of permutations in the group is a constant independent of $x$ times

```math
\binom{x-a}{u}\binom{b-x}{q}.
```

Indeed choose the slots of those labels in the fixed order, then permute all unspecified labels of the gap freely. The binomial factors give zero where the order is impossible. This is a polynomial in $x$ of degree at most $`|H|-1\le 2s`$, also when $L$ is empty. By the gap identity of the rank lemma, summing over $x$ gives the same weight for this group under $`\lambda_U`$ as under $`\lambda_L`$. Iterate and likewise reduce $B$ to $C$. This proves the claim. Taking $B$ empty shows each law has mass one.

A simpler alternative suffices for superpolynomial growth with a smaller exponent. Use $2s\le d$, without the degree requirement above. When deleting one observed row and retaining only comparisons incident to the remaining rows, fixing those rows leaves uniform multiplicity over the deleted label's gap, so only the degree-zero identity is needed. Marginalize from the law on $A\cup B$ to either law. The larger $s$ in the main argument saves the factor of two in depth.

## 2. A single signed tournament measure

A set of unordered pairs has a vertex cover $A$ if each pair meets $A$. Give each pair a sign bit, in a fixed convention. For a pair set $F$, let $`\chi_F`$ be the product of its signs. If $F$ has a cover $A$ of size at most $s$, set $`a_F`$ equal to the expectation of $`\chi_F`$ under $`\lambda_A`$. This is independent of the cover by the consistency claim. Set the remaining coefficients to zero. On all tournaments $x$ on $m$ vertices use

```math
\mu(x)=2^{-\binom m2}\sum_F a_F\chi_F(x).
```

The characters are orthogonal under uniform averaging by independent sign flips, so the expectations are exactly $`a_F`$. In particular $\mu$ has mass one. Every conjunction of edge literals is a product of factors $`(1\pm\chi_{\{e\}})/2`$, whose expansion has coefficient absolute sum at most one. Two consequences follow.

* Every subcube has absolute $\mu$-mass at most $M$, whether or not it has a small cover.
* Every subcube supported on $E(A)$ with $`|A|\le s`$ has exactly its mass under $`\lambda_A`$. In particular a directed triangle with all specified edges covered by $A$ has zero mass. A star at a vertex of $A$ also gives zero, since the rank of that vertex is never zero on the support of $`\lambda_A`$.

Now delete every tournament with a minimum from $\mu$ to give $\nu$. Each individual star has zero signed mass and stars are disjoint, so the resulting measure still has mass one. On **any** subcube the new absolute bound is $K=(m+1)M$, by subtracting the intersections with the $m$ stars. Moreover, a cycle column whose entire fixed graph has a cover of size at most $s-1$ still has zero mass. Each subtracted intersection adds at most the star center to the cover. This one-row loss avoids any assumption that zero signed mass implies pointwise vanishing.

## 3. An exact estimate for every refinement after placement

Choose a uniform $m$-set of the $n$ labels, called the block, with $n\ge m$. Transport $\nu$ to it by any fixed bijection for each set. Let the block beat every other label and give the rest an independent uniform transitive order. Average over placements and tails to obtain $Y$ of mass one, supported on minimum-free inputs. A triangle can occur only inside the block.

Fix a consistent refinement $W$ of a specified cycle $T$. Put $`C_j=2\binom j3`$ and $N=n-3$. The probability of placing all labels of $T$ in the block is $`C_m/C_n`$. Condition on this placement event. Write $G$ for the graph of comparisons required by $W$ **between outsiders of $T$**, ignoring orientations. Choose a maximal matching of $q$ edges in $G$ and let $P$ be its $2q$ endpoints. Maximality makes $P$ a vertex cover of $G$.

For a fixed block and tail, the internal column is empty or a refinement of $T$. All its fixed edges are covered by $T$ together with those members of $P$ in the block. This includes every orientation into or out of $T$. Set $r=s-3$. If fewer than $r$ members of $P$ are selected, this cover has size at most $s-1$, hence the contribution is exactly zero. The probability of reaching at least $r$ is at most

```math
\binom{2q}{r}\left(\frac{m-3}{N}\right)^r
\le (2qm/N)^r
```

by a union bound and sampling without replacement. For any fixed selected block, at least $q-m$ matching edges are wholly in the tail. Their prescribed orientations have probability at most $`2^{m-q}`$ since disjoint pairs have independent fair orientations in a uniform order. We may ignore the other fixed noninternal edges for this upper estimate. We first bound the **absolute signed internal sum** by $K$ or zero and then average over the tail and block. No independence of the selection event and the remaining matching size is assumed.

Thus, including $q=0$ where the contribution vanishes,

```math
|Y(W)|\le \frac{C_m}{C_n} K (2qm/N)^r 2^{m-q}
\le \frac{C_m}{C_n} K\,2^m (4rm/N)^r .
\qquad (2)
```

Here $`q^r 2^{-q}\le(2r)^r`$ by maximizing over nonnegative reals. This controls high-degree tests, including those comparing outsiders with one another. It would be invalid just to bound the probability of seeing a matching in the block without the tail estimate.

## 4. Growth and cost

The same $Y$ works in (2) for every column. Consequently the minimum total absolute coefficient size is at least

```math
\frac{C_n}{C_m}\frac{1}{(m+1)(2m)^{2m}2^m}
\left(\frac{n-3}{4rm}\right)^r .
\qquad (3)
```

For fixed admissible $d,s$ this is $`\Omega_{d,s}(n^s)`$, already allowing every fixed power. For (1), put $`L=\log_2 n`$ and choose

```math
d=\left\lfloor\log_2\!\left(\frac{L}{(\log_2 L)^2}\right)\right\rfloor,\quad
m=2^d,\quad s=d-\lceil\log_2(2d+1)\rceil .
```

For sufficiently large $n$ these parameters meet all requirements. We have $`s=(1-o(1))\log_2 L`$ and $`m\log_2 m=o(L)`$. The binary logarithm of (3) is $`sL-O(m\log_2 m+s\log_2(sm))`$, proving (1). The lower bound uses an explicit signed functional rather than a procedure for finding short proofs.

The integer rank arrays make the core entries rational with common denominator dividing $`m!2^{\binom m2}`$. The remaining averages use a block choice and an ordered complement, giving denominator dividing $`n!2^{\binom m2}`$ for $Y$. In particular no precision or approximation premise enters the argument. The proof does not require enumerating $Y$ in polynomial time. Enumeration of core assignments, permutations and placements suffices if explicit entries are desired.

## Status

This is a hand derivation. The [rank tests](ranks.py) check the supplied interpolation construction for finite depths. A review should separately test the two contraction orders in the rank lemma, the group multiplicities under row deletion, the extra cover vertex for star removal and conditioning in (2). The [reviewed upper comparison](../../results/ge-check-two.json) is $`2^{(\log_2 n)^2/2+O(\log n)}`$. This leaves a gap to (1). Neither bound uses a premise about the other. Priority is unresolved.
