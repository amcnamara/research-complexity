# A linear number of raw probes after freezing

**PRODUCT · circuit · candidate improvement.** Keep the [very same laws, common base and independent completions](fresh.md#experiment). We can use a **linear** number of adaptive raw probes in [the arbitrary-reuse bound (7)](dispersion.md#a-bound-on-any-increasing-combination). Proposals for support and separation may separately read nearly half the remaining pool. The new estimate counts how often a single set can occur across a decision tree, including all the terms introduced to account for its many zero replies.

## Weighted sum over positive sets

Write $`r=\lceil\ell^3\rceil`$, $`N=M+r`$, $`s=r`$ or $`r+k`$, and $`P_0,P_1`$ for the ordinary and conditioned fresh laws on the pool, at a given base $S$. Let
$`t=\lfloor r/1024\rfloor`$. For each pool set $A$ of size at most $t$ let $`\Delta_A=|P_1[A\subseteq T]-P_0[A\subseteq T]|`$, where $T$ here denotes only the fresh set. With additional exceptions of probability $`2^{-\Omega(r)}`$ in the matrix and base, both sides satisfy

```math
                 \sum_{|A|\le t} 2^{|A|}\Delta_A\le 2^{-\Omega(r)} .     \qquad (16)
```

In fact the variance bound for $`Z_j(S,A)`$ from [the common-base proof](fresh.md#proof-of-the-uniform-estimates) still holds for each such fixed $A$, since $`t\le r/1024`$ still leaves at least $`\lfloor r/3\rfloor`$ extra coincidences at an overlap above $`r/2`$. Conditional on the independent base columns and mark, the mean of $`|Z_j(S,A)-p_j|`$ is at most $`2^{-r/6}`$. Weight it by $`2^{|A|}P_0[A\subseteq T]`$. The sum of these weights over all $A$ is

```math
         \sum_{i=0}^t 2^i\binom{s}{i}\le 2^{r/40}
```

eventually, by the binomial bound and $`s/r\to1`$. The expected weighted sum is at most $`2^{-r/6+r/40}`$. By Markov it is at most $`2^{-r/10}`$ except on probability $`2^{-\Omega(r)}`$. Its empty term forces $`Z_j(S,\varnothing)\ge p_j/2`$ eventually. Divide by that denominator, allowing the empty term again for each normalization error, at total cost at most

```math
      \frac{2}{p_j}(1+2^{r/40})2^{-r/10}=2^{-\Omega(r)} .
```

This proves (16), after the same averaging and Markov step to fix typical matrices. No uniform relative bound is asserted for every individual set of this larger size.

## How many times does a set occur?

Put $`J_*=\lfloor M/2^{20}\rfloor`$, $`q=\lfloor t/2\rfloor`$. Pad a fixed adaptive tree to $`J_*`$ distinct probes on the pool. Its seeds, frozen answers and knowledge of $S$ can be arbitrary. With $`p=s/N`$ we have $`J_*p\le q/100`$ eventually.

The probability of reaching a $q$th positive reply under the ordinary law is at most $`\binom{J_*}{q}p^q`$. For the conditioned law add at most (16). Indeed the set of $q$ positive positions through that reply determines the entire path up to it. Simulate on a mask with exactly these ones. Thus no set is charged twice in this estimate.

For a completed transcript with fewer than $q$ ones, write $B$ for the set of positive positions, $E$ for the negatives. Expand the absence of hits in $E$ through order $`q-1`$ with the error bounded by the order $q$ sum. A term, including an error term, calls the set $`A=B\cup C`$ for some $`C\subseteq E`$, $`|C|\le q`$. For fixed $A$ there are at most $`2^{|A|}`$ calls. Indeed $`B\subseteq A`$ pins the transcript by simulation on exactly $B$, and then $`C=A\setminus B`$. There is no need to pay separately for the orders of the queries or the zeros between hits. Therefore the discrepancy of the truncated sums across all these transcripts, and the difference in order $q$ error bounds, cost at most (16) in total. Twice the **ordinary** order $q$ bound is sufficient in addition. It is bounded by

```math
  2\sum_{i=0}^{q-1}\binom{J_*}{i}p^i\binom{J_*}{q}p^q
       \le 2e^{J_* p}(e J_*p/q)^q=2^{-\Omega(r)} .
```

This proves the transcript comparison with depth $`J_*`$ and error $`2^{-\Omega(r)}`$. It also proves (7) with this depth and the same improved additive error, including the joint use of [endpoint charges](dispersion.md#partial-answers-with-bounded-influence-on-a-reversal). Keep the original experiment and charge the small additional exceptional set of bases to the additive error. In particular the independence calculation does not require changing either full sign law.

## Separate trees for witnesses

Fix $`0\lt\gamma\lt1/2`$. Even $`\lfloor(1/2-\gamma)N\rfloor`$ adaptive probes are permitted in each **proposal** in [the partial-solution test](dispersion.md#a-partial-solution-with-few-further-observations), at a cost $`2^{-\Omega_\gamma(r)}`$ per proposal plus common exceptional sets. We only need this claim about proposing witnesses, not about arbitrary measurements of transcripts at this depth.

On typical bases the following two facts hold.

1. On the ordinary fresh success-side slice, except on mass $`2^{-\Omega_\gamma(r)}`$, any representation of the mark needs more than $`(1/2-\gamma/4)r`$ pool positions. Indeed before fixing the matrix, on any given $r$ fresh positions, union over the small subsets. Each has probability at most $`2^{-r-2g}`$ of summing to the mark modulo the base, by independence of the mark. The number of subsets is at most $`2^{H_2(1/2-\gamma/4)r}`$ with binary entropy $`H_2`$. Average and use Markov over matrices and bases.
2. Each nonzero functional killing the base is nonzero on at least $`(1/2-\gamma/2)N`$ pool positions. Given independent base columns there are at most $`2^{r+2g}`$ possibilities. The evaluations are independent fair bits for each one before the remaining columns are fixed, so the exceptional probability is $`2^{-\Omega_\gamma(N)}`$ by the binomial tail and a union bound. Again use averaging.

Under either ordinary law, after padding to the indicated depth, the observed number of fresh ones has hypergeometric distribution even for adaptive queries, by conditional uniformity on the as yet unseen positions. It is at most $`(1/2-\gamma/2)r`$ except on probability $`2^{-\Omega_\gamma(r)}`$, since $`k=o(r)`$. A successful support proposal must therefore include at least $`\gamma r/4`$ new positions among the unknown ones outside the observed pattern, except on the stated exceptional events. Conditional on a transcript the chance of hitting all these required ones is at most $`(2s/N)^{\gamma r/4}`$. A separating proposal which could still be valid must omit at least $`\gamma N/2`$ specified unobserved positions while at least $`r/2`$ ones are still to be placed. Its conditional chance is at most $`\exp(-\gamma r/4)`$. These are upper bounds for necessary events on the ordinary law. Conditioning on the exact sign and nullity at a good base loses at most $`2^{O(g^2)}`$, absorbed since $`g^2=o(r)`$.

Consequently the witness part of the obstruction alone accommodates $`2^{o(r)}`$ proposals, with different adaptive probes, at this larger depth. The final frozen receiver has the separate $`J_*`$ limit. A union with the earlier polynomial families satisfying (8) still gives negligible advantage. A tree which is allowed to read every remaining position can of course specify a valid witness on its own side. No conclusion about such a calculation is drawn.
