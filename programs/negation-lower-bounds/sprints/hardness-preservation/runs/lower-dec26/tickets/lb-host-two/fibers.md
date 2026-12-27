# At one exterior, many different accepted rows are necessary

**HOST · family · candidate lower bounds for dense interactions.** At each [original weight and price](exterior.md#model), one pivotal winner has the following properties for **every accepting term** of a correct OR. There are $`\Omega(k/c)`$ disjoint groups $U$ of its regions, each of size $`d=\Theta(m/\lambda)`$, with all of the following requirements.

1. At the actual exterior, the term accepts inside words in $`2^{\Omega(d)}`$ **different rows** of its communication matrix on the slice. Rows are distinguished as Boolean functions of the whole exterior. They all have a one in the **same** column.
2. A public-coin one-way protocol from inside to outside, with worst-case error $`1/3`$, costs $`\Omega(k)`$ bits. This even holds if it need only accept pivotal winners accepted by this term and reject required losers. At error $`2^{-10c}`$ the cost is $`\Omega(d)`$, even with up to $c$ bits in the reverse direction and arbitrary interaction.
3. In the two-region model, combine all clauses on each unordered pair into one binary relation. Choose **any** ordering of the possible words of the first region separately for each **ordered** pair, before drawing the winner. Across each cut, some pair from inside to outside has an allowed section at the actual outside word with $`2^{\Omega(d/G^2)}`$ runs in its prescribed order. A run is a maximal nonempty interval of allowed words. Thus even a complete graph of pair constraints with interval sections in both directions cannot suffice. The order on a region can be different for each neighbor.

The first two conclusions allow **arbitrary** Boolean terms. They use a prescribed grouping and the polynomial bound on the number of terms. Compare [the parent deterministic test](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/rows.md#consequences-on-the-actual-slice), which gave many rows without requiring acceptance in one column. We use only the losers covered by the original promises. Here up to $c$ witness positions may be missing.

## The local experiment

Use [the parent pool draw](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/rows.md#the-winner-and-the-eligible-groups) with no set-aside bits. This draw differs from [the thinner one](exterior.md). Group whole regions up to the cap $`\lfloor mc/(4096 k)\rfloor`$ by ending each group when it reaches half the cap. Set aside a last short remainder. Use $d$ for a full group's **size**, not a pivot count.

Take the independent polynomial image $S$ and pool $P$ of independent bits of bias $`1/10`$. Choose $`K\subseteq S\setminus P`$ minimal making $`P\cup K`$ true and $W$ a contained witness by fixed rules. Take a uniform $p$-subset $X$ of $`P\cup K`$ containing $W$. With probability tending to one these choices are possible and $X$ is pivotal. The cited calculation gives $`\Omega(k/c)`$ disjoint full groups in each term with

```math
 T=K\cap U,\qquad \eta c\le t=|T|\le c/128,\quad
 |W\cap U|\le c,\qquad \eta=2^{-22}.
```

Indeed $`|K|\gt k/16`$, every group has at most $`c/128`$ image points by interpolation and binomial bounds, and groups with more than $c$ witness points, fewer than $`\eta c`$ pivots or in the short remainder cannot together absorb all but $`k/64`$ pivots. The local sets and sizes satisfy

```math
 D=(P\cap U)\cup T,\quad h=|D|\in[d/12,d/7],\quad
 s=|X\cap U|,\quad 1/8\le s/h\le7/8.
```

For the bounds on $`h,s`$, the pool concentrates and the unforced part of $X$ is a uniform subset of the unforced pool. Its bias is bounded away from both endpoints of the indicated range, with only $`c=o(d)`$ forced positions locally. All exceptional probabilities pay for the polynomial lists. We call such a group eligible.

Given $`P,S`$ and the actual exterior $y$, the inside is uniform on the $s$-subsets of $D$ containing $`W\cap U`$. Relative to the uniform law $`\sigma`$ on **all** $s$-subsets of $D$, this costs at most $`16^c`$, by the successive inclusion ratios. The same bound holds given $`P,S,s`$. At this exterior, every inside word in the support of $`\sigma`$ missing any point of $T$ is a required loser. It stays in $`P\cup K`$, cannot be true by minimality, and loses at most $c$ points of $W$. We can change many positions together.

## Most words of the same label miss a pivot

There is a constant $`\delta\gt0`$ with the following property. Specify for each term and full group up to $`2^{c+1}`$ maps to at most $`2^{\delta d}`$ labels. They may depend arbitrarily on $`D,s`$, but must be fixed without knowing the exterior or the split of $D$. For the actual inside label $z$ of each map,

```math
 q_z(T)=\Pr_{x\sim\sigma}[T\subseteq x\mid \text{label}(x)=z]
 \le (15/16)^t .
 \qquad (1)
```

The probability of an eligible failure for **one** map can be bounded by $`2^{-6c}`$ for all large lengths. We prove this before requiring success, so that we may use interpolation. Maps chosen using public coins independent of the draw have the same failure bound on average.

**Intersection calculation.** Take a sufficiently large fixed integer $r$ and write $`\xi=2(7/8)^r`$. Choose $`\delta`$ small depending on $r$. For fixed $`D,s`$ ignore labels of $`\sigma`$-mass less than $`2^{-2\delta d}`$. Their total mass is at most $`2^{-\delta d}`$. For a remaining label let $`x_1,\ldots,x_r`$ be independent draws conditional on that label. Then

```math
 \Pr[|x_1\cap\cdots\cap x_r|\gt \xi d]\le 2^{-\Omega_r(d)} .
```

To see this start with $r$ unconditioned product words of bias $`s/h`$ on $D$. The intersection is binomial of mean at most $`\xi d/2`$. A binomial tail at $`\xi d`$ costs $`\exp(-\Omega(\xi d))`$. Fixing all sizes costs at most $`(h+1)^r`$, and imposing the labels at most $`2^{2r\delta d}`$. These preserve exponential decay for sufficiently small $`\delta`$.

Consequently the number $`N_z(t)`$ of $t$-subsets violating (1) satisfies

```math
 N_z(t)(15/16)^{rt}
 \le \sum_{|T|=t} q_z(T)^r
 = \mathbb E\binom{|x_1\cap\cdots\cap x_r|}{t}
 \le (\mathrm e\xi d/t)^t+2^{-\Omega_r(d)}\binom dt .
 \qquad (2)
```

This is the common-neighbor moment used in [dependent random choice, Fox and Sudakov, proof of Lemma 2.1](https://arxiv.org/pdf/0909.3271#page=2), with a separate bound on large intersections after the label restriction.

**Charge the unknown split.** Write $`\rho=k/m`$ and $`\mu`$ for the law of $`P\cap U`$. Sum for fixed $`s,t`$ over $D$ and all possible $T$ in it. We need $`P\cap U=D\setminus T`$ and $`T\subseteq S`$, with combined probability at most

```math
 \mu(D\setminus T)\rho^t=\mu(D)(9\rho)^t .
```

This step drops other conditions on $`P,S`$ **after** comparing the actual inside law with $`\sigma`$ at cost $`16^c`$. The law $`\sigma`$ and the map are then the same for every split. The probability of seeing this $s$ was bounded by one. Hence for each $D$ we pay $`16^c`$ times

```math
 (9\rho)^t\left(2^{-\delta d}\binom dt
       +\sum_{z\ {\rm retained}}\sigma(z) N_z(t)\right)
```

against $`\mu(D)`$, where $`\sigma(z)`$ denotes label mass. Terms with exponential decay in $d$ are negligible since $`t\le c`$, $`c\lambda=o(d)`$ and $r$ is fixed. For the main term of (2), use $`d\rho\le c/4096`$. Before the factor $`16^c`$ we get at most

```math
 \left(\frac{18\mathrm e}{4096\eta}(14/15)^r\right)^t .
```

Choose $r$ so the base is at most $`2^{-12/\eta}`$. This pays for $`16^c`$, for the polynomial in $m$ choices of $`s,t`$ and still gives the stated $`2^{-6c}`$. In particular the menu, terms and groups are affordable since $`L=o(c)`$.

## Consequences for accepted rows and protocols

**Rows.** Consider the rows on inside words of weight $s$ against exterior words of weight $`p-s`$. For each $`D,s`$ give every row of $`\sigma`$-mass at least $`2^{-\delta d/2}`$ a separate label and pool the rest. The winner cannot have a distinguished row in an accepting term. All words in that label would pass at $y$, contradicting (1). For each actual $`P,S,y`$, the chance of landing in any of at most $`2^{\delta d/4}`$ light rows specified by $`y,D,s`$ is at most $`16^c2^{-\delta d/4}`$. Apply this to the accepted light rows if there are at most that many. Union over groups and terms. Therefore the claimed number of different accepted rows must occur at that very exterior. We never union over exterior words.

**Protocols.** The exterior decides the final bit. All costs are worst case. For each term and cut admitting a cheap protocol preselect one. Suppose it uses at most $`\lfloor\delta d\rfloor-2`$ inside bits, at most $c$ exterior bits, accepts each stipulated positive for the term with probability at least $`2/3`$, and errs with probability at most $`2^{-10c}`$ on each required loser. Allow the speaking order to depend on the transcript. Fix the coins. For each possible string of exterior bits simulate the inside player against that string and label the inside word by its transmitted string. Use a failure symbol on mismatch of lengths. The sizes fit the menu. All words of the label corresponding to an actual transcript yield the same transcript and decision at the same exterior, by induction on messages.

At fixed $`P,S,y`$ and coins, consider all **accepting** transcripts obeying (1) for their labels. Their classes in $`\sigma`$ are disjoint. At least half of each class misses a pivot, eventually. Hence their total $`\sigma`$-mass is at most twice the $`\sigma`$-mass of required losers receiving a false positive. Average over the coins to bound this by $`2\cdot2^{-10c}`$. Comparing the inside law costs at most $`16^c`$. Add the probability of violating (1) in the menu. Thus the probability of an eligible winner for which this protocol says yes is $`2^{-\Omega(c)}`$. Completeness gives the same order for the probability of an eligible winner accepted by the term. A union over the polynomial list proves the claim. The argument does not fix the coins after seeing the true word.

A one-way protocol of error at most $`1/3`$ on both promises can repeat independently $`O(c)`$ times with majority decision to reach the small error by the binomial tail bound. Its original cost must be $`\Omega(d/c)=\Omega(m/k)=\Omega(k)`$. Compare [Miltersen, Nisan, Safra and Wigderson, §1](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=3) for asymmetric communication lower bounds. Here the hard column is selected with a witness, and the error comparison is within its local pool.

## Runs on each ordered pair

Fix $U$ and all prescribed orders. For each pair of regions with $i$ inside $U$ and $j$ outside it, order the possible words in region $i$ as prescribed for $`(i,j)`$. Under $`\sigma`$ discretize that ordered marginal into consecutive bins. With $`b=\lfloor\delta d/(4G^2)\rfloor`$, isolate each atom of mass above $`2^{-b}`$ as a singleton. On the intervening runs pack consecutive atoms greedily up to $`2^{-b}`$, keeping zero-mass atoms in the order. At most $`5\cdot2^b+1`$ bins suffice, since successive packed bins within a run have combined mass above the cap. Use as inside label the vector of these bin numbers, plus the conjunction of all clauses internal to $U$. It fits (1).

At fixed exterior, if a section has at most $`2^{b/2}`$ runs, at most $`2\cdot 2^{b/2}`$ bins can straddle its boundaries. No isolated singleton straddles. Under the actual inside law the probability of hitting any such ambiguous bin over these pairs is bounded by

```math
 16^c G^2\cdot 2^{1-b/2} .
```

Here $`b/c\to\infty`$ because $`G=O(\ell^5)`$ and $`d/c=\Theta(k)`$. This error pays for all terms and groups. If every section across a cut of an accepting term had few runs, the whole label would accept at that exterior. This contradicts (1). In fact some section with many runs must have a boundary in the winner's bin.

For example the lower bound permits a different arbitrary scalar statistic for each ordered pair and a different acceptance interval or short union of intervals for each value of the neighbor. If the resulting sections have few runs the cover fails even with cycles. There is no assumption that the order must be the natural binary order. A different ordering for each **value** of the outside word is not covered.

## Checks and scope

[The finite check](fibers.py) tests 2,172 intersection identities, 12,131 transcript comparisons and 409,600 sections for the ordered bins. [Fibers.lean](Fibers.lean) verifies the finite moment identity and two applications of a label. At trust zero the three reports use at most `propext`, `Classical.choice` and `Quot.sound`. Probability, conditioning, cost and asymptotic statements remain hand deductions. No independent review or priority claim.
