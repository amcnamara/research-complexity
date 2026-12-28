# A small set of possible bypass locations

**ESCAPE · negative test.** There is an obstruction to short lists even if the projection designer changes banks, programs, questions, order of the flags and order of the padding after seeing the circuit. It applies when most bypasses come from a fixed small set of possible physical ports. Each such port may instead be data, padding or constant in any of the other projections. There is no need to read the program or reconstruct an address.

Use [the specified tuple-first comparison](spread.md#exact-scope). Pick a set $B$ of $H$ distinct physical port indices before the choice of experiment. Compute the one integer
```math
 D(z)=\sum_{a\in B} z_a
```
by monotone unary thresholds, then use [the shared selector](spread.md#the-producer-price). This costs $`O(H^2+1)`$ binary gates and $`\lceil\log_2(H+1)\rceil`$ NOTs. The actual NOT inputs give precisely $D$ in binary. This is a producer alone.

## What it defeats

Use the original pooled law with $R$ copies and $`K=R-1`$ bypasses, switching distinct single physical ports in a face with all others constant. Draw the local blocks independently with the appropriate true or false law on $`[u,h]`$ of width at most $d$. Use a uniform score in any nonempty integer interval $`I\subseteq[Rh+K,Ru+L]`$ and a uniform stage $`i=0,\ldots,K`$, where $L$ is the number of pads. Use an arbitrary fixed order of padding. Let $e$ be the number of flags outside $B$ and $`H_0`$ the number of pads inside $B$ in this projection.

In each bypassable block $i$, let $`X_i,Y_i`$ count the enabled data ports in $B$ under the true and false laws respectively. The subset of columns used for these counts may differ from block to block. Write
```math
 \eta_i=\sum_{t=1}^n
 \left(\Pr[X_i\ge t]-\Pr[Y_i\ge t]\right)_+ .
```
When every monotone test of size $`2n^2`$ has advantage at most $`\delta`$, each $`\eta_i\le n\delta`$, by thresholding the subset. The predictor knows the entire layout, laws and score. Every additional observation must be a function of the score on this face. Then any list of $b$ possible transcripts satisfies
```math
 \Pr[\text{hit}]\le \frac bR+
 \frac{e+\sum_{i=0}^{K-1}\eta_i}{R}+
 \frac{K d H_0}{R |I|}.
 \qquad (1)
```
This has no parameter for the program weight, the number of ways to use the locations in $B$, or their uses as data in these experiments.

For the proof, couple the two counts at a common uniform quantile, sampling complete words conditionally on the counts. The expected positive part of $`X_i-Y_i`$ is exactly $`\eta_i`$. Indeed, at each threshold the events of crossing it are nested intervals of the quantile, so the probability of only the true count crossing is the positive tail difference. Sum over thresholds. Use independent pairs for the blocks and one independent true word for the mandatory block. The same words realize all stages and scores with the right marginal laws.

Let $`D_i(w)`$ be the resulting count and $`S_i`$ the total weight of the data and flags before padding, independent of $w$. For the fixed order let $`C(l)`$ count masked ports in the first $l$ pads. For every coupled sample,
```math
 D_{i+1}(w)-D_i(w)=[\text{flag }i\in B]+Y_i-X_i+
 C(w-S_{i+1})-C(w-S_i).
```
The constants in $B$ disappear. The difference $`S_{i+1}-S_i`$ is at most $`1+h-u\le d`$. When it is nonpositive the padding term cannot hurt. Otherwise each of the $`H_0`$ masked pads can be lost for at most $d$ consecutive scores, whatever the two words are. Thus the total positive shortfall from a unit increment, summed over $`w\in I`$, is at most
```math
 |I|\left([\text{flag }i\notin B]+(X_i-Y_i)_+\right)+d H_0 .
```

At each score put $`F(t)`$ equal to the number of distinct guesses below $t$. A hit at count $x$ followed by count $y$ is charged by
```math
 [x\text{ listed}]+F(x)\le F(y)+(1+x-y)_+ .
```
For $`y\gt x`$ the increment of $F$ pays. Otherwise the listed values in $`[y,x]`$ number at most $`1+x-y`$. The final hit plus its $F$ costs at most $b$. Summing over stages, averaging over scores and taking expectations proves (1). A different fixed padding order for every experiment is allowed, including a randomized order chosen independently of the sample and stage. An order varying arbitrarily with score or stage would invalidate the $`d H_0`$ calculation.

## Uniform menus and the decision cost

For fixed $`0\lt\epsilon\lt1`$, take $`R=\lfloor v^{1-\epsilon/2}\rfloor`$ and $`n=\lfloor c v^{\epsilon/4}/\sqrt{\log_2 v}\rfloor`$ with a small fixed $`c\gt0`$. Consider **any** family advertised before the producer in which every bypass set differs in at most $`o(R)`$ uncovered locations from a subset of one common $B$, with $`H\le v^{\epsilon/4}R`$. For example take the union of up to $`\lfloor v^{\epsilon/4}\rfloor`$ arbitrary proposed sets of $K$ flag locations. All $K$-subsets of this union may then be used. Other sites can be chosen after seeing the producer. Suppose $`|I|=\Omega(v)`$, $`d\le n+1`$, $`b=O(v^{1-\epsilon})`$ and $`\delta\le1/(vR)`$ as in the [earlier hard-law experiment](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/lists.md#an-asymptotic-consequence-on-the-difficult-side). Then
```math
 b/R=o(1),\quad n\delta=o(1),\quad
 dH/|I|=O(1/\sqrt{\log_2 v}).
```
Thus the very same producer defeats every one of these choices. It uses at most $`(1-\epsilon/4)\log_2 v+O(1)`$ NOTs. Even if $`H\ge K`$ is close to $R$, the example only produces a statistic. It gives no decision for the mandatory last block. This is especially clear when $B$ holds only flags. A diverging saving as large as this producer's would violate the [checked lower comparison](spread.md#other-choices-and-the-remaining-gap) for actual separators of polynomial size.

For a **correct separator** with this behavior on every eligible projection, add $D$ to the rank index $`q_0`$ of [the ordered rank construction](spread.md#a-correct-separator-at-the-original-cap) and recover that index by the two tight lower bounds there. Assume that $`q_0`$ is fixed at each score as in the simultaneous projection. Then a list at a score gives at most as many guesses for $D$. The decision is unchanged on every physical word, including words outside the projections. With $`H=o(v)`$ the cost remains $`O(P^6)`$ and at most $`\lceil\log_2 P\rceil-16`$ NOTs at $`P^8`$ for every sufficiently large order. The same separate exponent and subsequence comparisons apply as in [that construction](spread.md#other-choices-and-the-remaining-gap). This gives $`2^k=\Theta(v)`$, with no diverging saving. Discarding the statistic recovers a correct separator with a single transcript at each score.

## How changing the locations helps

If the designer is free to use the complement of $B$ and it has linear size, take [the omitted-port projection](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/anywhere.md) there. All ports of $B$ are constant, so one guess suffices even after summing with the old rank. More generally, a family that escapes **every** mask of size up to $H$ with probability at least a fixed $`\alpha\gt0`$ in the above regime must have many different bypass sets. Starting with the empty set, as long as the union so far has size at most $H$, use it as the mask. By (1) some placement must contribute at least $`\alpha R/2`$ new flags for all large orders. At least $`\lfloor H/K\rfloor+1`$ such placements can be selected with disjoint fresh parts, since each enlarges the union by at most $K$. This is only a necessary diversity condition. [Decoding the active factors](decode.md) allows some producers to handle even the entire set of placements in one bank.

This negative example is compatible with [the many-group implication](stages.md). The mask defines two classes. One can make a whole local experiment inside one class, forcing the mask count to be fixed by its local score. In (1) either the flags are not covered or an entire class of pads is counted. Either possibility removes the small upper bound. A universal choice of the mask winning against unrestricted changes of locations has not been shown.

[The finite replay](stages.py) uses true words supported on either of two disjoint pairs and false words choosing one bit from each, sometimes with an extra unused column enabled. There are three blocks. The third mask complements the first on the four relevant positions. The middle one is arbitrary on five positions. All two-flag and six-pad masks are tested, including missing flags. Across 262,144 examples it checked 524,288 optimal list bounds, with equality in 1,602. [Stages.lean](Stages.lean) checks the summation of the hit charges. The coupling, padding count and circuit construction are hand deductions.
