# How much exterior information can a term require?

**HOST · family · candidate obstruction.** On the fixed seed strip there is a pivotal winner at which **every accepting term** must use large directed cycles of dependence, in the sense of a strongly connected component occupying a constant fraction of the positions. This persists even after deleting an arbitrary sufficiently small constant fraction of the positions in whole regions. In particular, an independent set occupying all but that fraction is impossible. The argument pays for exposing an entire exterior by counting the planted ones it contains. An independent set of arbitrary positive density need not leave such a cheap exterior.

## Model

Use [the parent strip and promises](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/result.md#the-common-target) without changing either. Write $`L=\log_2 n`$, $`\ell=\log_2 L`$, $m$ the least prime at least $`L^2\ell^3`$, and $`\lambda=\log_2 m`$. Take the polynomial image seed at parameter one of [Kardeş, v1 §3](https://arxiv.org/pdf/2612.00464v1#page=6) with [CKR, v2 Theorem 2.19](https://arxiv.org/pdf/2012.03883v2#page=12) parameters. Here $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\lambda)`$ and $`m^c\le2^{k/2}`$. A witness is the set of distinct values at $`1,\ldots,k`$ of a polynomial of degree below $c$ over the field of order $m$, provided there are at least $`\lceil k/2\rceil`$ of them. The seed tests containment of a witness.

For each integer $`m/32\le p\le m/16`$ at all sufficiently large lengths, accept all true words of weight $p$ with a pivotal deletion. Reject every false word of that weight missing at most $`\lceil2k/\log_2\ell\rceil+\lfloor L/\ell^6\rfloor`$ points of some witness. This includes the specified anchors. We identify a word with its support.

Take an OR of CNFs, at most $`n^A`$ terms and at most $`n^A`$ clauses per term for fixed $`A\ge1`$. Each term has its own fixed partition into $`G=O(\ell^5)`$ regions of size at most $`\lfloor L\rfloor\lfloor L/\ell^2\rfloor`$. A clause is a disjunction of two arbitrary Boolean tests on distinct regions or one regional test. The original price charges all occurrences, choices of partition, subset counts, allowed sets and wiring within one polynomial bound. We grant free internal tests for the obstruction. There is no assumption on rank, incidence or the order of positions.

## Winner and reserve

Use exactly [the planted law](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/raw.md#a-small-live-reserve-inside-the-larger-pool), without the auxiliary thinning. Independently choose a uniform polynomial image $S$ before testing its validity, a uniform ordered $k$-set $C$, and a mask $M$ of independent bits of bias $`\theta=m^{-1/8}`$. Given $C$, draw $B$ off $C$ by independent bits of bias $`\beta=(p-k)/(m-k)\in[1/64,1/8]`$, independently of the other data. By [CKR, v2 Lemma 2.5](https://arxiv.org/pdf/2012.03883v2#page=7),

```math
 \Pr[T\subseteq S]\le (k/m)^t \quad (t=|T|\le c).
 \qquad (1)
```

Indeed assign distinct evaluation indices to the points and apply interpolation. We use (1) only before conditioning.

Put $`P=B\cup C\cup M`$. Require $`|B|=p-k`$, a valid $S$ and every witness missing more than $`k/16`$ points from $P$. Choose $`K\subseteq S\setminus P`$ minimal making $`P\cup K`$ true and a witness $`W\subseteq P\cup K`$ by fixed rules of $`P,S`$. Require $`W\cap P\subseteq B`$. The [pool and padding estimates](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/probes.md#arrange-the-winner-without-exposing-additional-unknown-positions) give joint success probability $`2^{-o(L)}`$ or larger. In brief the size event costs at most $`m+1`$ at its mode. Given the size of the pool it is uniform and usually has at most $`m/8`$ points, so a union over witnesses gives the distance condition. Conditional on the pool and $S$, a uniform background of the prescribed size inside it contains $`W\cap P`$ with probability at least $`\exp(-O(k\theta))`$ for typical pool sizes. The expected number of polynomial collisions is bounded.

With $`C'`$ the first $`k-|K|`$ entries of $C$, take $`X=B\cup C'\cup K`$. All of $K$ is pivotal, since every true subset of $`P\cup K`$ contains $K$. Replacing any nonempty subset of $K$ of size at most $c$ by equally many unused points of $M$ gives a required loser. It loses at most $c$ points of $W$. Use $`d=\lfloor c/2\rfloor`$. With probability tending to one, each original region of every term contains fewer than $d$ points of $S$, by [the region estimate](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/reserve.md#draw-a-pool-independently-of-the-polynomial).

## Reweighting a visible part of the word

Fix a term, disjoint unions $`U,E`$ of its regions, and a test that can use the whole of $U$ and **read the actual exterior on $E$**. We allow up to $`2^{c\lambda/16}`$ such tests per triple, fixed before the draw. Equivalently for each of the possible words on $E$ one may specify a fresh list of this length of tests on $U$. There is no cost per exterior value.

Choose a constant $`\eta\in(0,1/128)`$ so small that

```math
 k(H_2(\eta)+6\eta)\le c\lambda/32
```

eventually, with $`H_2`$ the binary entropy. One common winner works for all the tests as follows. Whenever

```math
 |K\cap U|\ge d,\qquad |K\cap(U\cup E)|\le\eta k ,
 \qquad (2)
```

a test passing at $X$ must pass on a required loser obtained by the above replacement **only in $U$**. Different tests may have different losers.

**Proof.** Hide some $d$ points $`T\subseteq K\cap U`$. Keep the other planted ones in the visible background of $`D=U\cup E`$. Specifically, set

```math
 I=(K\cap D)\setminus T,\qquad B^+=(B\cap D)\cup I,\qquad
 J=(M\cap U)\cup T .
```

Given $`C,|K|,B^+,J`$ consider all $d$-subsets $Z$ of $`J\setminus(B^+\cup C)`$ for which the test passes on $`B^+\cup(C'\cap D)\cup Z`$. The old $T$ passes. Every other passing $Z$ gives the desired replacement, since $`T\setminus Z`$ is nonempty and $`Z\setminus T\subseteq M`$. Hence on failure $T$ is specified uniquely by this record, **without knowing $I$ or $S$**. There is no union bound over choices of $T$.

Fix $C$ and guess $`|K|`$. Write $`\mu,\xi`$ for the Bernoulli laws on $`D\setminus C`$ and $U$ with biases $`\beta,\theta`$ respectively. For a fixed record giving a unique $T$, the old mask on $U$ was $`J\setminus T`$, of mass at most $`\theta^{-d}\xi(J)`$. For fixed $S$ the old background on $D$ was $`B^+\setminus I`$. Summing over its possible preimages costs at most

```math
 \mu(B^+) \sum_{j\le\eta k}\binom{k}{j}63^j
 \le \mu(B^+)2^{k(H_2(\eta)+6\eta)} .
 \qquad (3)
```

Indeed $`I\subseteq S`$, and changing one observed one back to zero costs $`(1-\beta)/\beta\le63`$. This bound holds pointwise in $S$. We can now drop every condition on $S$ except $`T\subseteq S`$. We also drop all requirements on the unobserved background and mask and the rules selecting the minimal set. Summing the two reference probabilities over records and using (1), the cost for one test is at most

```math
 2^{c\lambda/32}\bigl(k/(m\theta)\bigr)^d
 =2^{-(5/32-o(1))c\lambda}.
 \qquad (4)
```

The displayed rate uses $`d=(1/2-o(1))c`$. All test lists, $`3^G`$ choices of disjoint unions, terms and numerical guesses fit, since $`L+G=o(c\lambda)`$. Conditioning on success still leaves a vanishing error. In particular this pays for **adaptive** selection of which exterior regions to expose among these unions. It does not license filtering on an arbitrary complete exterior for free.

## Directed dependence in the actual accepting term

At $X$ put an arrow from the region with a true test to the region with a false test in each two-region clause with **exactly one** true test. Count multiplicities. Ignore both-true clauses. For every $`U,E`$ satisfying (2), more than

```math
 q=\lfloor c\lambda/(64AL)\rfloor
```

arrows enter $U$ from outside $`U\cup E`$. In fact take a list of at most $q$ clauses to omit. Require all the other clauses touching $U$, discarding their alternatives outside $`U\cup E`$. This uses at most $`(q+1)n^{Aq}\le 2^{c\lambda/16}`$ tests. If there were at most $q$ such arrows, omit precisely their clauses. Every retained requirement passes at $X$. The promised loser still passes the term, since the omitted clauses keep their true outside alternatives and all untouched clauses are unchanged. This contradicts rejection.

There is also a claim about the full relation after fixing $E$. Regard the term on $U$ against the remaining positions outside $`U\cup E`$, with $E$ fixed at its actual value. Its accepting rectangle cover number, even if correctness is required only on the weight slice, exceeds $`2^{c\lambda/16}`$. Otherwise preselect for each exterior value with a small cover all its inside factors. The rectangle witnessing acceptance of $X$ still accepts its losing replacement. Include this second menu in the same union bound. This statement does not require the term to be a CNF.

## Components after deletion

For a sufficiently small constant $`\delta\gt0`$, every union of at most $`\delta m`$ positions in whole regions has fewer than $`\eta k/4`$ points of $S$ simultaneously. For one such union the probability of at least that many is bounded by

```math
 \binom{\lfloor\delta m\rfloor}{c}
 (k/m)^c \big/ \binom{\lceil\eta k/4\rceil}{c}
 \le (8\delta/\eta)^c
```

eventually, by (1) and counting contained $c$-sets. Take $`\delta\le\eta/32`$ and use $`L+G=o(c)`$. This also survives conditioning.

Delete any such regions $E$. Even deleting a further $q$ arrows arbitrarily leaves a strongly connected component with **more than $`\delta m`$ positions**. Otherwise take the remaining components in topological order and stop when the prefix $U$ first contains at least $d$ pivots. There are enough pivots to reach this point. The last component contributes fewer than $`\eta k/4`$, so (2) holds. All entering arrows from the undeleted part must be among the $q$ removed arrows, impossible.

Thus the conclusion applies to the undirected interaction graph as well. It excludes, for example, terms that become disjoint small components after deleting a sufficiently small constant fraction of the positions. In the independent-set test the remaining components are singleton regions. This improves on [the earlier adaptive probe allowance](https://github.com/amcnamara/research-complexity/blob/b0d6c991f088a62f03dbc905e6a73a78a16bcc36/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-regions/probes.md#a-prediction-bound-for-every-small-menu) of order $`m/\lambda`$ for a new kind of observation. Here we see an actual exterior word, with the pivots mixed into its background. We do not see individual pivot indicators.

## Checks

[Exterior.lean](Exterior.lean) checks the record identities, uniqueness implication and the incoming-clause argument. The three axiom reports at trust zero use at most `propext`, `Classical.choice` and `Quot.sound`. The probability estimates, union bounds and component deduction are hand proofs. [The finite test](exterior.py) checks the reweighting on 60,768 preimages and the directed cut argument on 2,110 graphs and 2,304 edge deletions. Run `python3 -B exterior.py` in this directory. No independent review or priority claim.
