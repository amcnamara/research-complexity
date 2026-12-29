# Local relations under two random permutations

GEOMETRY · 29 December 2026 UTC · [Application to observed table and report bits](observations.md)

All spaces are binary. We charge a shared space only once. The lemma is about **fixed** subspaces chosen before the permutations. The choices of which relations hold can depend on the permutations.

## Statement

Take $`p=b^2`$, $`n=b/2`$, $`w=\log_2 p`$ as in the [read test](thinning.md#precise-statement). A linear form on all the table and report pins has $b$ blocks, each with $b$ table coefficients and two sets of $n$ report coefficients. For group $g$ project to the $n$ used table coefficients $x$ and the two report vectors $y,z$ in fixed row orders. Write this projection as $`\pi_g`$. On these three vectors define

```math
 T_g(x,y,z)=x+P_g y+Q_g z ,
```

where the two permutation matrices per group are independent uniform and all groups are independent. Define $K$ by $`T_g\pi_g=0`$ for every group, and zero coefficients on unused table bits. Thus $K$ is exactly the annihilator of the true table and report subspace, once names are chosen. Its report projection has dimension $`p=2nb`$.

Choose a common space $C$ of dimension at most $`p/w^{30}`$. Give any fixed collection of spaces $`R_j`$ of dimension at most $`n^{1/8}`$ with total dimension at most $`p n^{1/8}`$. There is no bound on the weight of a linear form or on the number of times an element of $C$ can be reused. Then

```math
 \Pr\left[\sum_j\big((C+R_j)\cap K\big)=K\right]
 \le \exp(-\Omega(p/w^8)). \qquad (1)
```

All bounds here and below are for sufficiently large $b$. We can include $`R_0=0`$. The estimate permits a union over all members of a prescribed menu of size $`2^{p/w^{30}}`$. It does not permit choosing the original spaces freely after seeing the permutations.

The proof needs a tail estimate because a common space can be selected using a record of many controlling ports. An expectation estimate on the number of nontrivial relations in one small space would not suffice.

## Rank consumed in one group

Write $`T(x,y,z)=x+P y+Q z`$ on $`3n`$ coordinates for a fresh group. If a fixed space $D$ has dimension $r$, then

```math
 \Pr[\dim T(D)\lt r/12]\le
 \sqrt{(n+1)2^{-r/6}} . \qquad (2)
```

Indeed one of the three block projections has rank $`s\ge r/3`$. Equivalently use independent uniform permutations on all three blocks, since multiplying the output by the inverse of the first gives the stated law. Fix the other two permutations. Subtract two independent copies of the remaining map on $D$. If both images have dimension less than $`r/12`$, their difference has rank less than $`r/6`$. Yet its rank is at least $`s-c`$ where $c$ counts cycles of the relative permutation, because the fixed vectors are constant on cycles. Thus $`c\ge r/6`$. The mean of $`2^c`$ is $`n+1`$ by counting invariant subsets, with expected count one at each size. Markov's inequality and taking the square root prove (2).

## A support estimate

For a space $V$ on a finite set of sites let its support be the sites used by any of its words. Say $V$ satisfies the support inequality with parameter $l$ if

```math
 |\mathop{\mathrm{supp}}\nolimits B|\ge l\dim B
 \quad\text{for every subspace } B\subseteq V . \qquad (3)
```

Two elementary facts will be useful.

1. Delete sites by projecting away the support of any subspace violating (3), iterating until (3) holds. This deletes at most $l$ times the total dimension lost. The projection kernel contains each subspace used in that step. If $D$ already satisfies (3) with $`2l`$ and $`V=D+R`$ with $`\dim R\le a`$, at most $`2la`$ sites are deleted in this procedure with parameter $l$. Indeed if the full deleted set has size $u$, the kernel on $V$ has dimension at most $`u/(2l)+a`$ by intersecting with $D$. Thus $`u\le l(u/(2l)+a)`$. Use deterministic choices in every such deletion.
2. If (3) holds on at most $`3n`$ sites, the number of words of weight at most $t$ in $V$ is at most

```math
 2\sum_{i=0}^{\lfloor 2t/l\rfloor}\binom{\dim V}{i}
 \le 2(3n+1)^{2t/l}. \qquad (4)
```

For the second fact, there is a distribution on information sets (coordinate bases of the dual of $V$) including each site with probability at most $`1/l`$. To verify this, assign arbitrary nonnegative real costs to sites and greedily take independent coordinates in order of increasing cost. At every threshold $u$ the number of selected coordinates with cost above $u$ is the dimension of the space of words vanishing on the cheaper sites of cost at most $u$. By (3) this is at most the number of sites above $u$ divided by $l$. Integrate over $u$. For every cost vector, the minimum basis cost is at most the sum of costs divided by $l$. The convex hull of the basis indicator vectors must therefore meet the box of vectors bounded above coordinatewise by $`1/l`$. Otherwise strict separation from this downward closed box gives a nonnegative cost vector contradicting the bound. This is finite-dimensional separation, with a compact convex hull and a closed box. On a random such basis a word of weight at most $t$ has weight at most $`2t/l`$ with probability at least half by Markov. Projection onto the basis is injective, giving (4). The last inequality can be seen by listing the chosen sites in order with zero padding.

## Small common space and few further spaces

For one group let $`D\subseteq\mathbb F_2^{3n}`$ have dimension at most $`n/w^6`$. Give at most $`n^{5/4}`$ further spaces $`B_j`$ of dimension at most $`n^{1/8}`$, fixed before $T$ is sampled. Include the zero space. Then

```math
 \Pr\left[\dim\sum_j\big((D+B_j)\cap\ker T\big)\ge n\right]
 \le e^{-\Omega(n)}. \qquad (5)
```

View $T$ as a uniformly random partition into matched triples, one site from each block. A relation is a word even on every triple. We reveal whole triples, and always use the remaining coordinates in the three blocks. Conditional on specified exposed triples the remaining matching is uniform. Throughout this proof set $`l=\lceil w^2\rceil`$. Adjoin the three individual all-one block vectors to the **initial** common space before starting. This costs three dimensions, immaterial to the bounds. The vectors restrict to constants on all remaining sites.

**Common deletions.** Project all spaces to the remaining sites. Whenever the current common space violates (3) with $`2l`$, choose a violating subspace and expose and delete all triples meeting its support. Repeat. Throughout the process the total number of triples deleted for this reason is at most $`2l(\dim D+3)=o(n)`$ using the initial dimension before adjoining constants. This follows by dimension loss even though each forced exposure can also remove partners of the selected sites.

**Individual exceptional sites.** When the common space now satisfies (3) with $`2l`$, for each current $`V_j=D+B_j`$ apply fact 1 **in analysis only** with parameter $l$. It gives a set $`S_j`$ of at most $`2l\dim B_j\le n^{1/6}`$ sites and a projected space satisfying (3) off $`S_j`$. No partners are revealed yet. If some current even word of $`V_j`$ is nonconstant on at least one block off $`S_j`$, take a representative minimizing its weight there by flipping any two blocks or none. Evenness is preserved. Call the projection of this representative off $`S_j`$ a possible exposure. Its weight $t$ is at least $l$.

**Cost of one exposure.** Suppose the remaining block size is $`m\ge n/2`$. For such a minimum-weight projection of weight $t$ off a fixed $`S_j`$, the probability it can be even on all triples after filling the exceptional sites is at most $`e^{-c t}`$ for an absolute constant $`c\gt0`$. Here are the details.

* For $`t\le m/100`$, the ones of the projection have to pair with one another or meet an exceptional site. At most two of them can occupy a triple. A singleton must have an exceptional partner. Partition the $t$ ones into $a$ pairs and $`t-2a`$ singletons. There are at most $`\binom{t}{2a}t^a`$ partitions and at most $`|S_j|^{t-2a}`$ ways to choose distinct exceptional partners for the singletons. For the resulting disjoint pairs the probability of all required alignments is at most $`(m-t)^{-(t-a)}`$. Use independent permutations of the three site sets to label triples, exposing the disjoint pairs in order. Two sites in the same block cannot align, and at most $t$ sites of any block are involved. Summing gives an upper bound

```math
 \left(\sqrt{t/(m-t)}+|S_j|/(m-t)\right)^t .
```

* For larger $t$ suppose every block is within $`m/400`$ of a constant off the exceptional sites. The three constants must have even parity. Otherwise at least one triple avoids all deviations and exceptional sites and violates the equation. Flipping the even constants would then give weight at most $`3m/400`$, contrary to minimality for $`t\gt m/100`$. Hence some block has at least $`m/400`$ ones and as many zeros, even before filling the exceptional sites. For any one of the at most $`2^{|S_j|}`$ fillings, condition on the other two block permutations. The required image of this block has probability at most $`1/\binom{m}{\lfloor m/400\rfloor}`$. This proves the exponential estimate since $`t\le 3m`$. The estimate is for the chosen minimum-weight representatives. A constant projection on every block needs no exposure and is handled below.

**Many exposures.** For each allowed projection reveal all triples meeting its ones, checking the necessary event that every singleton meets an exceptional site and no triple has three projected ones. This event is equivalent to the possibility of filling the exceptional sites to make that projection even. It is determined by the revealed triples. Remove these triples, at most $t$ of them, and restart with common deletions. We consider all possible such branches. We never condition on an unsuccessful search for a different projection.

By (4) the number of possible projections at weight $t$ over all indices is at most $`2n^{5/4}(3n+1)^{2t/l}`$. Since $`t\ge l`$, its logarithm is $`o(t)`$ uniformly. Thus at every step, conditional on the revealed matching, the sum of probabilities of the allowed branches weighted by $`e^{ct/2}`$ is bounded by $`\sum_{t\ge l} e^{-ct/4}\lt1`$ for large $n$. Common deletions have total probability one over their possible outcomes and no weight. It follows by iterating this inequality until stopping that the probability of **some** branch accumulating sum of exposure weights $`\sum t\ge n/10`$ is at most $`e^{-cn/20}`$. Stop at the first such crossing. Before it we always have $`m\ge n/2`$. This is a union bound over histories, using the conditional matching after each exposure. The weight $t$ counts sites, distinct from the exponential factor used to sum histories.

**Remaining pairs.** At any stage with $`\sum t\lt n/10`$ consider the graph of allowable pairs inside any one $`S_j`$. It has at most $`n^{5/4+2/6}\le n^{5/3}`$ edges. The conditional probability of at least $`d=\lceil n/10\rceil`$ distinct remaining triples each containing such a pair is bounded by

```math
 \binom{\lceil n^{5/3}\rceil}{d}(m-d)^{-d}=\exp(-\Omega(n\log n)).
```

Indeed choose one disjoint edge per triple and expose them as before. This bound holds before testing whether there is another exposure. A union over all reached stages costs at most $`3n+1`$ by summing the previous branch bound without its exponential weights at each possible exposure count. It is enough to test just after each deterministic round of common deletions.

Off these exceptional events, start at the initial matching, choosing any possible exposure whenever one exists. At termination every remaining even word under consideration is blockwise constant outside its $`S_j`$. Those constants have even parity since some triple misses $`S_j`$. Subtracting them leaves an even word supported in $`S_j`$, hence supported on the triples with allowable pairs. All original solutions restrict to even words of the current projected spaces. Their combined dimension is at most three for the block constants plus three times the number of touched triples, namely at most

```math
 3+3(n/10+o(n)+\lceil n/10\rceil)\lt n .
```

This proves (5). The use of actual matched pairs avoids multiplying a single shared exception by its number of occurrences.

## Many spaces with small actual loss

In one group now let $D$ have dimension at most $`n/w^8`$. There may be arbitrarily many further spaces $`B_j`$ of dimension at most $`n^{1/8}`$. Include a zero space. Define their total rank loss modulo the common image by

```math
 L=\sum_j(\dim T(D+B_j)-\dim T(D)).
```

Even for this many spaces, the probability of **both**

```math
 L\le n^{1+1/8}w^2,\qquad
 \dim\sum_j((D+B_j)\cap\ker T)\ge n
 \qquad (6)
```

is at most $`e^{-\Omega(n/w^6)}`$.

To prove this, sample indices independently with probability $`\alpha=n^{-1/8}w^{-12}`$. Adjoin their spaces to $D$ to get $`D'`$. Before revealing the matching, the expected number of indices with $`B_j\not\subseteq D'`$ is at most $`3n/\alpha`$. Indeed expose all sampling decisions other than $j$. If $`B_j`$ is not contained in the span of the others selected with $D$, selecting $j$ makes it indispensable. The number of indispensable sampled indices is at most $`3n`$ because each has a vector outside the sum of the rest. Compare selection and omission probabilities.

For any fixed matching satisfying (6), the expected increase in $`\dim T(D')`$ is at most $`\alpha L\le n/w^{10}`$. By Markov, with probability at least half over the sampling, the number still outside is at most $`12n/\alpha`$ and $`\dim T(D')\le n/w^8+4n/w^{10}`$.

Reverse the order and fix the sampling. If too many spaces remain outside, this joint event is impossible. If $`\dim D'\ge n/w^6`$, apply (2) to bound the small-image event. Otherwise $`12n/\alpha+1\le n^{5/4}`$, so apply (5) with $`D'`$, the spaces outside, and the zero space. The enlarged intersections cover all the original ones. This proves the bound on (6), paying a factor at most two. In particular we did not assume that the sampler preserves some special collection of dependent relations.


## Charging the shared space once

To prove (1) reveal the groups in order. Initially keep $C$ and $`V_j=C+R_j`$. At each step intersect every current space with the single new equation $`T_g\pi_g=0`$, meaning all $n$ coordinate equations in that group. We may ignore the zero conditions on unused bits, since we seek an upper bound on the probability of acquiring full report rank. Before the step put $`D=\pi_g(C)`$ using the **current** $C$, and write $`\pi_g(V_j)=D+B_j`$ with $`\dim B_j\le n^{1/8}`$. These choices depend only on previously revealed groups. The quotient dimensions $`\dim V_j-\dim C`$ are nonincreasing. Their total drop at this step is exactly $L$ in (6) by rank-nullity. The drop of $`\dim C`$ itself is $`\dim T_g(D)`$.

If the event in (1) holds, then at every step the projected intersections in (6) together have dimension at least $`2n`$. Indeed the final spaces contain the original intersections with $K$, whose report projections together must span all $`2n`$ report coordinates of this group. They already satisfy this group's equations at the step in question.

* At most $`p n^{1/8}/(n^{1+1/8}w^2)=o(b)`$ steps have $`L\gt n^{1+1/8}w^2`$.
* At most $`12(p/w^{30})/(n/w^8)=o(b)`$ steps spend at least $`n/(12w^8)`$ of the common dimension.

At every remaining step, if $`\dim D\ge n/w^8`$, (2) bounds the probability that the common dimension drops so little by $`e^{-\Omega(n/w^8)}`$. If $`\dim D\lt n/w^8`$, (6) gives at least as strong a bound for the necessary event. These estimates are conditional on arbitrary previous outcomes. At least half of the $b$ steps must have these exceptional outcomes if (1)'s event holds. Sum over the at most $`2^b`$ choices of steps and multiply the successive conditional bounds. This proves (1).

No assertion about independent transfers of the two copies is needed. Both permutations enter the **same** matching of triples. For example the sum of the reports in either half equals the sum of the used data in that group for every permutation. The proof deliberately retains such relations.
