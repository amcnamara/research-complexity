# Arbitrary residue sets and signed literals in one wide clause

**HOST · family · candidate bound for large supports and high joint rank.** Return to [the same strip, parameters and promises](reserve.md#target-and-model). Here only one missing witness element is needed. We give a condition on **short combinations** of measurements. It is compatible with complete recovery of all the raw input bits from the joint measurement vector. The argument allows arbitrary allowed-residue sets and many measurements of the **same** region within a clause.

Let $`\lambda=\log_2 m`$. Fix constants $`A,B_0\ge1`$ and put

```math
 w=\lfloor L/\lambda^{12}\rfloor,\quad q=\lfloor m/\lambda^{13}\rfloor,\quad
 D=\lfloor m/\lambda^6\rfloor.
```

Consider up to $`n^A`$ terms, each a conjunction of at most $`n^A`$ constraints. A term has at most $`m^{B_0}`$ distinct measurements. Each constraint is any Boolean function of at most $w$ symbols in total, taken from the raw bits and that term's measurements. This grants more combining power within a clause than a disjunction of atoms. There is no price per entry of this arbitrary Boolean function for the lower bound.

Measurement $j$ has the form $`\sum_i a_{ji}x_i`$ modulo $`h_j`$, with $`2\le h_j\le m`$. We give a sufficient hypothesis for the **impossibility** of such a cover. For every term and every nonzero tuple of frequencies $`0\le t_j\lt h_j`$ supported on at most $q$ measurement indices, set

```math
 u_i=\sum_j t_j a_{ji}/h_j \pmod 1 .
```

Require at least $D$ disjoint pairs of positions $`(i,i')`$ such that the circular distance between $`u_i`$ and $`u_{i'}`$ is at least $`1/\lambda`$. The pairs may depend on the frequencies. There is **no condition on raw literals** and they can always be taken directly. No restriction on locality is needed for this lower bound. In the application use the [specified partitions and price](https://github.com/amcnamara/research-complexity/blob/32ccb04c66d194e891a5a2e3e8f88a18a8d9f733/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md#atoms-and-local-data), with single-region atoms. The bound includes the actual prime $`h_j=m`$. For subset counts on one region, reduction modulo a smaller integer followed by any membership test is also allowed because the count is less than $m$.

**Claim.** Under the short-combination hypothesis the OR cannot meet the promises for all sufficiently large lengths at any weight in the strip. For example, each term may use a different full-rank matrix of dense parity rows on each region, subject to the hypothesis, and may reuse any row in any number of clauses. It may mix both signs of literals, arbitrary prime-residue sets and allowed periodic count tests in a single clause when the joint hypothesis holds. The bound does not impose a common region per clause or limit how many clauses link two regions.

## Couple the measured and unmeasured tests

Draw the independent uniform polynomial image $S$, the ordered uniform $k$-set $C$, and a background $B$ consisting of independent bits of bias $`\rho=(p-k)/(m-k)`$ off $C$. Leave $B$ zero on $C$. Independently draw a uniform matching of the positions, leaving one unmatched. Select each pair independently with probability $`\theta=\lambda^{-2}`$ and let $M$ be the union of the selected pairs. Put $`P=B\cup C\cup M`$.

As in [the earlier prediction draw](probes.md#arrange-the-winner-without-exposing-additional-unknown-positions), require $`|B|=p-k`$, a valid image and every witness missing more than $`k/16`$ positions from $P$. Choose $`K\subseteq S\setminus P`$ minimal with $`h(P\cup K)=1`$ and a witness $`W\subseteq P\cup K`$, by a fixed rule of $`P,S`$ only. Require $`W\cap P\subseteq B`$. Denote this whole event by $E$.

Here $`\Pr[E]\ge 2^{-o(L)}`$. Indeed the background count is a mode of probability at least $`1/(m+1)`$. Conditional on this count, $`|M|\le 2\theta m`$ with probability tending to one by the variance bound. Given its size the pool is uniform and has size at most $`m/8`$ on this event eventually, so use [the pool estimate](reserve.md#draw-a-pool-independently-of-the-polynomial). Given $`P,S`$ and the two sizes of $`B,M`$, the set $B$ is uniform of its prescribed size within $P$ by symmetry. The chance of containing $`W\cap P`$ is at least

```math
 \prod_{i=0}^{k-1}\frac{p-k-i}{p+2\theta m-i}
 \ge\exp(-O(k\theta+k^2/m))=2^{-o(L)}.
```

Write $`C'`$ for the first $`k-|K|`$ members of $C$. On $E$ use

```math
 X=B\cup C'\cup K,\qquad
 Y_{v,z}=(X\setminus\{v\})\cup\{z\}
 \quad(v\in K,\ z\in C\setminus C').
```

The first word is a required winner and **every** indicated exchange is a required loser by minimality. Each side of the exchange has $`|K|\gt k/16`$ options. We will compare acceptance probabilities separately for the winner and for each legal pair, without needing the measured values to agree on a single exchange.

## Keep many independent choices at fixed weight

Reveal the matching, mask, $`S,C`$, the background off $M$ and the unordered pair of background bits at each selected pair. Also reveal the bits of selected pairs meeting $C$. The pool and the choices of $`K,W`$ when needed are determined. Reveal all pairs touching $S$ or $W$. The event $E$, all legal pairs and all inputs outside the remaining pairs are now fixed. A remaining selected pair with one background one has an independent fair orientation, by the original product distribution. These orientations are the same source of randomness in $X$ and each $`Y_{v,z}`$. Their positions all lie outside $`S,C,W`$.

With probability $`1-2^{-\omega(L)}`$ we have the following property simultaneously for all frequencies in the hypothesis, on draws where the choices exist. At least $`\Omega(\theta D)`$ remaining fair pairs have phase distance at least $`1/(2\lambda)`$ for each frequency tuple. To see this, fix one tuple.

* For each of its $D$ disjoint pairs, at least one endpoint has distance at least $`1/(2\lambda)`$ from at least $`m/2`$ positions, by the triangle inequality. Use one such endpoint per pair. Expose the unmatched position first, then a partner of a still unexposed chosen endpoint, repeating for $`\lfloor D/3\rfloor`$ rounds. There are always enough chosen endpoints, since each round consumes at most two. The conditional probability to expose an edge at the desired distance is at least $`1/3`$ eventually, since $`D=o(m)`$. Thus there are $`\Omega(D)`$ such edges except with probability $`\exp(-\Omega(D))`$, by comparison with independent Bernoulli trials using fresh uniforms.
* Remove the at most $k$ edges meeting $C$. Each remaining edge independently is selected and has one background one with probability $`\theta\,2\rho(1-\rho)=\Omega(\theta)`$. This calculation is before imposing any condition on the background. By a binomial lower tail, except with probability $`\exp(-\Omega(\theta D))`$ at least $`\Omega(\theta D)`$ pass. Even removing all edges meeting $`S,W`$ costs at most $`2k=o(\theta D)`$ deterministically, regardless of dependence on the background.
* There are at most $`n^A(1+m^{B_0+1})^q=\exp(O(L+q\lambda))`$ choices. Here $`L+q\lambda=o(\theta D/\lambda^2)`$, so the union bound suffices.

Call the intersection of $E$ with this property $`E_*`$. This event uses only revealed data and has probability at least $`2^{-o(L)}`$.

## Replace the answers by independent symbols

Fix the revealed data on $`E_*`$, a term and one test word, either $X$ or any legal $`Y_{v,z}`$. The raw bits are constants, orientations or their complements. In the expression of the term use one binary symbol per remaining fair orientation and one symbol per distinct measurement. Take $`\sigma`$ to be their actual joint law. Take $`\mu`$ to retain the orientations but use **fresh independent uniform symbols** of the given orders for the measurements. Under either evaluation all occurrences of the same measurement use one symbol.

For any character of degree at most $q$ with at least one measurement frequency present, delete from consideration the at most $`q=o(\theta D)`$ pairs where orientation characters also occur. At each of the remaining well-separated pairs the two possible measurement phases are apart by at least $`1/(2\lambda)`$, including for the exchanged word. Averaging its fair orientation costs a factor at most

```math
 \cos(\pi/(2\lambda))\le\exp(-\Omega(1/\lambda^2))
```

in absolute value. The average factors because the phases add. Nonconstant characters using only orientations have mean zero. Thus [the short-list estimate](sandwich.md) applies with

```math
 \delta=\exp(-\Omega(\theta D/\lambda^2)),\quad N\le m+m^{B_0},
 \quad q/w=\Theta(m/(L\lambda))=\omega(L).
```

The difference in passing probabilities is $`2^{-\omega(L)}`$, uniformly over the revealed data on $`E_*`$, terms and legal tests. In particular, if the original term always rejects the required losers, then for each legal pair its probability of accepting the exchanged word with fresh symbols is at most this error. An upper bound on acceptance of $X$ with fresh symbols will transfer back up to the same error.

## Use switching with the auxiliary symbols held fixed

Draw the fresh symbols independently of the whole experiment, reusing them in **every** test of a term. Fix their values temporarily. The remaining constraints on the original raw bits give ordinary signed CNFs by expanding the false assignments, at most $`n^A 2^w`$ clauses per term. This step is on the unrestricted raw cube, before conditioning on any revealed data.

Leave $`S\cup C`$ live. Its inclusion probabilities through order $c$ are at most $`(2k/m)^j`$ on a specified $j$-set by interpolation and independent sampling. Off this live set the background bits have the original independent bias, bounded away from both endpoints. By [the switching estimate](https://github.com/amcnamara/research-complexity/blob/b303720a653dd0f6b4e00818bff221d42b9f8a81/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/switching.md#finite-estimate) except with probability $`2^{-\omega(L)}`$ every such term has a decision tree of depth less than $`\lfloor c/2\rfloor`$ under this restriction. Directly, all clauses already have width at most $w$. In the decoder take whole blocks from depth $`\lfloor c/2\rfloor`$ up to at most $`\lfloor c/2\rfloor+w\le c`$. The per-query factor is $`O(wk/m)=o(1)`$, and $`c/L\to\infty`$. Sum the geometric tail and pay for $`n^A`$ terms. There is no union bound over values of the fresh symbols. Average the estimate over them, using their independence.

On $`E_*`$ a short path accepting $X$ misses at least one $v$ and at least one $z$ among the legal choices. The exchanged word on these positions therefore passes with the **same** auxiliary symbols. For a fixed term, bound its original probability of accepting $X$ jointly with $`E_*`$ by the sum of

1. the error of the comparison at $X$,
2. the unconditional probability of a switching failure with fresh symbols,
3. the probabilities with fresh symbols of passing $`Y_{v,z}`$ jointly with $`E_*`$ and legality, summed over at most $`m^2`$ pairs.

The last probabilities are each at most the comparison error on that loser, since every original term rejects it. All three costs together are $`2^{-\omega(L)}`$. This contradicts covering $`E_*`$ even after summing over $`n^A`$ terms. Switching was used only on the auxiliary formula, so the true high-rank measurements can change on every exchange.

## Full rank is compatible with the hypothesis

Use almost equal regions of size $`\Theta(m/\lambda^5)`$ within the allowed cap. In each choose a square matrix of independent uniform prime-field entries. Each nonzero frequency tuple has some region where it selects a nonzero linear combination. Across positions there the phases are independent uniform multiples of $`1/m`$. A prescribed disjoint pairing within that region has a positive constant probability per pair of distance at least $`1/\lambda`$. By a binomial bound and the same union count as above, failure of the short-combination property costs at most $`\exp(-\Omega(m/\lambda^5))`$. Each square matrix is invertible with probability $`\prod_{j=1}^{|H|}(1-m^{-j})`$ for region $H$, by exposing successive independent rows. All are invertible together with probability tending to one since there are $`O(\lambda^5)`$ regions.

The argument also works for binary matrices and parity measurements. The chance of invertibility of each matrix is bounded below by a positive constant since $`\prod_{j\ge1}(1-2^{-j})\gt0`$. The resulting $`\exp(-O(\lambda^5))`$ lower bound still dominates the failure probability. Thus these banks can determine the entire word in both examples. To allow many different residues of a count, choose independent random subsets of each region, one per row, and a modulus $`2\le h\le\lambda`$. Given any nonzero frequency in this region, condition on all subset rows but one with a nonzero frequency. Each prescribed pair now has probability at least $`1/2`$ of a nonzero phase distance, by fixing the random membership at one endpoint last. Nonzero distance is at least $`1/h`$. The same proof works for polynomially many such rows in $m$, including different moduli bounded by $`\lambda`$, using $`1/(2\lambda)`$ as the threshold for the distance if the already fixed offsets do not lie on the same grid. In the latter case take distance $`1/(2\lambda)`$ also in the sufficient hypothesis and halve it again in the matching argument. Only the absolute constants change.

**Failures of the condition.** A single unweighted count taken modulo $m$ has distance at most $`1/m`$ for frequency one. An invertible binary matrix can also fail. In even dimension, the all-ones matrix plus the identity over the binary field squares to the identity. Two rows sum to a vector supported on just two positions, and each individual row is constant except at one position. Thus neither full rank nor long supports imply this condition. The [local parity guard](https://github.com/amcnamara/research-complexity/blob/81bfefb71cae060b8249c8c870de9579cd5cc3d1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-slices/result.md#a-control-on-extending-the-restriction-estimate) does not enforce the negative promise. The [third partition](https://github.com/amcnamara/research-complexity/blob/3f00a7db6435793da7314d962ae85920e2b718ec/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/third-partition.md) is a reminder that exact counts need not permit successive small corrections. Here the legal swaps are used on the auxiliary formulas. There is no requirement on which counts survive a swap in the actual formula.

## Verification

[Swap.lean](Swap.lean) checks the two pointwise bounds after clearing denominators and the transfer from separate marginal errors to the overall acceptance estimate by summing legal exchanges in finite spaces. The three declarations used only `propext` and `Quot.sound` at trust zero. Run `python3 -B swap.py` here. The [finite control](swap.py) checks the binary-choice identity at all four levels over 144 pairs of settings, 2,880 sandwich comparisons including 1,246 strict gaps, and 2,024 character averages on pairs, with 1,618 forced cancellations. It also checks the adverse invertible matrix on every ten-bit word. The estimates for the mask, characters, switching, asymptotics and existence of the matrices are hand proofs. No independent review or priority claim.
