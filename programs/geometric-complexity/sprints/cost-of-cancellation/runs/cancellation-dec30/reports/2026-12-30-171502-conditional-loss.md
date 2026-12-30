# Geometry · The precision cost of conditional winners

**Supervisor candidate, 30 December 2026, 17:15 UTC alignment.** [Obligations](../../../../../OBLIGATIONS.md) · [Hour seven](2026-12-30-164502-hour-07.md) · [Exact records](2026-12-30-170002-conditional-masks.md). Reviewed main at `e7f7adbb907c3687d8a628ea7fd06c3140c30983` and the COVER return at `7a9cbc9d6caf8092e0927421b75843deb5023e85`. Written proof with local Lean and finite tests. Independent review and priority open.

**Decision.** There is a sharp information bound even with a list of predictions per outside word, fractional predictions and only a bound on the **mean objective loss**. In the balanced test below with polynomial list size $m$, mean loss $`\eta`$, dimension $`D=n(n+1)/2`$ and binary logarithms, the optimal number of description bits per price has order

```math
 D\left(\log n+\frac{\min\{n,\log(1/\eta)\}}{1+\log m}\right).
```

At inverse polynomial tolerance, counting order suffices for this prediction task. With polynomial lists, to force an unbounded factor above counting one needs $`\log(1/\eta)=\omega((1+\log m)\log n)`$. The theorem prices descriptions, with an arbitrary fixed interpretation at each outside word. **The missing step is still a bound on how many different records a single graph or lift can use across these words.**

## 1. Model and result

Take $`k=\lceil\log_2(2m)\rceil=o(n)`$, $`m\ge1`$ an integer, $`t=2k`$, $`p=\lfloor n/3\rfloor`$ and $`g=L=\lfloor n/(3t)\rfloor`$. Put $`N=2^L`$ and $`P=pgt`$. An outside word $x$ specifies one of $p$ selectors $a$ by a unit vector $S$, and $t$ disjoint binary banks giving integers $`q_i\in[0,N-1]`$. There are $gt$ free bits, indexed by $`j\le g,i\le t`$. Use the full hull of binary singles and unordered pair products, fixing any spare bits on the outside. Choose a threshold array $A$ of $P$ integers in $`[0,N-1]`$. As in [the strict test, §2](2026-12-30-170002-conditional-masks.md#2-a-family-of-tests-with-no-secondary-target-ties), a single price on free singles and crosses has normalized score

```math
  \sum_{j,i} u_{ji}
     \frac{1+2q_i-2\sum_a A_{jai}S_a}{2N}.                                  \qquad (1)
```

All price entries have magnitude at most one. On the specified outside word let $`c_{ji}=(1+2q_i-2A_{jai})/(2N)`$. A prediction $`u\in[0,1]^{gt}`$ loses

```math
       \Delta(A,x,u)=\sum_{j,i}\left([c_{ji}]_+-c_{ji}u_{ji}\right).
```

This is the **total** loss, without dividing by the number of free bits. Use uniform independent $a$ and bank integers. For each of at most $`2^K`$ descriptions and each $x$, fix a nonempty list of at most $m$ predictions. An array is covered if some **one** description gives expected minimum loss at most $`\eta`$ over $x$. A different member may be chosen for free at each $x$ with knowledge of the whole array. Lists and their interpretation may depend arbitrarily on $x$ before $A$ is given.

**Claim.** For $`0\lt\eta\le1`$, write $`\ell=\log_2(1/\eta)`$. The minimum $K$ needed to cover any fixed positive fraction of all arrays, or even every array, is

```math
  \Theta\left(P\left(\log_2(2g)+\frac{\min\{n,\ell\}}{k}\right)\right).          \qquad (2)
```

Here $`P=\Theta(D)`$ and $`L=g=\Theta(n/k)`$ tends to infinity. Zero loss has the same order with $`\ell=+\infty`$. The lower bounds allow fractional lists. Binary lists attain the upper bound.

## 2. The cost even at unit tolerance

Let $`r=2^{\lfloor(\log_2 g)/3\rfloor}`$ and $`w=N/r`$. For each selector take $r$ queries. In each bank independently permute the $r$ intervals of $w$ consecutive integers and take one uniform representative in each, in that order. For a fixed query index the banks are independent uniform integers. Different queries can be dependent.

Choose one successful description per covered array. Its expected sum of best losses on the sampled grid is at most $`pr\eta`$. By Markov's inequality and averaging, fix a single grid on which at least half the covered arrays have sum at most $`2pr\eta`$. For each of those arrays send the description and the $pr$ list indices of the best predictions. Round the predictions at one half by a fixed rule.

Call an entry $`(j,a,i)`$ bad if some rounded bit there is wrong when $`|q_i-A_{jai}|\ge w`$. Then $`|c_{ji}|\ge (2w-1)/(2N)\ge1/(2r)`$, and the loss on this bit is at least $`1/(4r)`$. Distinct bad entries can charge distinct summands of the grid loss. Hence at most $`8pr^2\eta=o(P)`$ entries are bad.

Send their positions in $P$ bits. At a good entry, two thresholds compatible with the transcript differ by less than $`4w`$. Otherwise the interval from the smaller plus $w$ to the larger minus $w$ contains a full grid interval. Its sampled query requires opposite rounded predictions. Thus at most $`4w`$ thresholds are possible per good entry. For $`r\ge4`$ the covered fraction is at most

```math
  2^{1+K+P}m^{pr}(4/r)^{P-8pr^2\eta}.                                      \qquad (3)
```

Since $`pr\log_2 m/P\le r/(2g)`$ and $`\log_2 r=\Theta(\log g)`$, this forces $`K=\Omega(P\log g)`$ at constant coverage.

## 3. The extra cost of precision

Choose $`H=2^v\le N/4`$ equal bins of bank values, each of width $`4w'=N/H`$. Suppose

```math
                      \eta\lt\frac{1}{32H(2H)^k}.                             \qquad (4)
```

For each covered array fix a description and a subset of $`p'=\lceil p/2\rceil`$ selectors on which its conditional mean loss is at most $`2\eta`$. Such a subset exists by averaging. Fix those two choices, one selected $a$ and one $j$. Consider all tuples of the $t$ threshold bin indices at $`(j,a)`$ among arrays in this class. Split them by the parity of each index, costing at most $`2^t`$ classes.

Within a parity class, encode each tuple by the set of queries $`(i,b)`$ answered yes to “is the threshold bin of bank $i$ strictly below bin $b$?” Use only opposite-parity bins $b$ intervening between allowed indices. This is injective, and a shattered set contains at most one query per bank by monotonicity.

Suppose $k$ such queries are shattered. Select one representative array for each of the $`2^k`$ patterns. In the designated banks restrict $`q_i`$ to the middle half of the intervening bin, omitting $`w'`$ integers from each end. The joint event has probability $`(2H)^{-k}`$ conditional on the selector. Throughout this event the correct bits on the queried positions are precisely those patterns. Each corresponding coefficient has magnitude at least $`2w'/(2N)=1/(4H)`$.

At each word, the rounded list hits at most $`m\le2^{k-1}`$ patterns. Every missed pattern incurs loss at least $`1/(8H)`$ even on its best fractional prediction. Averaging over representatives and words gives mean loss at least $`1/(16H(2H)^k)`$, contradicting (4). This averaging permits different exceptional words for every representative.

The number of tuples is at most the number of shattered subsets, by the [Sandwich Theorem, Moran and Rashtchian, v3, Theorem 2.6](https://arxiv.org/pdf/1511.08245v3#page=6), with a short induction in [Exact records, §3](2026-12-30-170002-conditional-masks.md#3-even-lists-with-unrestricted-selection-must-carry-information). In each parity class this is at most $`\sum_{i=0}^{k-1}\binom ti H^i\le 2^tH^{k-1}`$. Restore parities and the at most $`(N/H)^t`$ choices inside the bins. Bound the full family by the product of these projection counts over $`gp'`$ cells, leaving all other entries free. Summing over descriptions and selector subsets gives covered fraction at most

```math
                   2^{K+p-gp'((t-k+1)v-2t)}.                               \qquad (5)
```

For $`\ell\ge 40k`$ take $`v=\min\{L-2,\lfloor(\ell-k-6)/(k+1)\rfloor\}`$. Then (4) holds and, for large $n$, $`v\ge8`$ and $`v=\Theta(\min\{n,\ell\}/k)`$. This proves the precision term of (2). For smaller $\ell$ the first bound suffices. At zero loss use $`v=L-2`$.

## 4. Matching control with clustered thresholds

An exact description costs $PL$ bits. For the shorter description when $`\eta\gt0`$, set

```math
 b_0=\lceil\log_2(8g)\rceil,\qquad
 \theta=1+\left\lceil\frac{\log_2(gt/\eta)}{\log_2(m+1)}\right\rceil .
```

For each selector $a$ and bank $i$, order the $g$ thresholds by value, breaking ties by group index. Store this permutation. Partition the integer range into dyadic intervals recursively. At depth $d$ an interval covers fraction $`2^{-d}`$ of the range. An interval holding $s$ thresholds stops if empty, at depth $L$, or when

```math
                         2^d\ge 2^{b_0}(1+s)^\theta.                         \qquad (6)
```

Store the tree, marking empty leaves, with counts for nonempty leaves. The permutation assigns each label to its interval. At most $g$ internal nodes occur per depth. In the $`\theta`$ depths starting at $`b_0+j\theta`$ for integer $`j\ge1`$, every internal node has $`s\ge2^j`$ by failure of (6), so at most $`g/2^j`$ internal nodes occur per depth. Summing gives at most $`g(b_0+2\theta)`$ internal nodes per tree. A binary tree with that many branches has one more leaf than internal nodes. A fixed number of flags per node suffices, and at most $g$ counts require $`O(g\log(2g))`$ bits in total. Including the permutation, this uses $`O(g(b_0+\theta))`$ bits per tree. Fixed worst-case padding is allowed.

At a query, count the thresholds in intervals wholly at or below $`q_i`$. These bits are one. All bits in intervals strictly above are zero. At most one leaf straddles the cut in a bank. Write $`s_i`$ for its count, zero if none. Within it the correct answers are a prefix in the stored order, even with ties. Thus at most $`1+s_i`$ choices cover that bank. A leaf at depth $L$ never straddles. The other nonempty leaves give, by (6),

```math
   \mathbb E(1+s_i)^\theta
      \le 1+\sum_{\text{nonempty leaves of depth }d\lt L}2^{-d}(1+s)^\theta
      \le 1+g\,2^{-b_0}\le 9/8.
```

Use the product list if $`V=\prod_i(1+s_i)\le m`$, and just one arbitrary binary answer otherwise. For each selector the banks are independent. Since $`t=2k\le4\log_2(m+1)`$ and $`(9/8)^4\lt2`$,

```math
    \Pr[V\gt m]\le\frac{\mathbb E V^\theta}{(m+1)^\theta}
            \le\frac{(9/8)^t}{(m+1)^\theta}\le\frac{\eta}{gt}.
```

The maximum loss is at most $gt$, and a nonoverflowing list contains the exact answer. This proves the mean guarantee for every array. Total storage is $`O(P(\log(2g)+\ell/k))`$ since $`\log_2 t=O(k)`$ and $`\log_2(m+1)=\Theta(k)`$. Taking the cheaper of this and exact storage proves (2).

**Why store different lengths?** If many thresholds coincide in a single coarse interval, a uniform precision bound gives up to $`g+1`$ answers in that bank. Here that interval is refined further but its common prefix is recorded only once. The high moment pays for the product of the remaining numbers of choices.

## 5. Consequences and limits for the two costs

Use [the record interpretation, §1](2026-12-30-170002-conditional-masks.md#1-what-is-allowed-to-count-as-a-record) at `43fd0c256250a5a01daaf2c365fff58451f816a0`. For each outside word choose a primary supported on outside singles and pairs exposing exactly that outside word on the target. All free bits vary. Keep all possible ties in the other term of $`C_n+Q=R`$, with arbitrary nonempty real polytopes and arbitrary redesign. The primary list on $R$ consists of the corresponding sums. At (1), the loss within this list is the sum of the two conditional losses. The first is exactly $`\Delta`$ on the target marginals, including convex combinations, and the second is nonnegative. Thus a record giving a fixed feasible point on this list can only lose more. For a sum with several decompositions fix any one admissible decomposition before the secondary price.

* In the exact common nonnegative slack table, a binary subset of the $B$ slots can retain all columns vanishing there. A fixed selection from any nonempty retained part of the primary list suffices. This includes real lifts with equations free, affine output and unbounded fibers. Taking the support of the row for a sufficiently large primary multiple plus the secondary price yields zero loss.
* In a signed support graph use one bit per physical maximum, $B$ in total, arbitrary real affine operations, depth, skips and fan-out. For uniform bounded absolute error on all real prices first take the homogeneous limit. A coherent full-dimensional branch incident to the combined price fixes a maximizing gradient. This gives zero loss, including for the target alone with $`Q=\{0\}`$. Infeasible branch choices do not provide this guarantee.

Allow instead **any** fixed decoding at each word into fractional predictions. Discard invalid records and pad empty lists arbitrarily. If a constant fraction of arrays each admit a set of $m$ binary records giving mean loss at most $`\eta`$, transmit those records once in $`K=Bm`$ bits. Therefore

```math
           Bm=\Omega\left(D\left(\log(2g)+\min\{n,\ell\}/k\right)\right).
```

For binary rows of real rank at most $r$ one may send a basis in $`Br`$ bits with zero padding. The span contains at most $`2^r`$ binary rows by projection to independent coordinates. Apply (2) with $`m=2^r`$ and $`k=r+1=o(n)`$ on the corresponding test. The bit count concerns sets of records, never the precision of the real coefficients of the representation.

**Adverse case and bottleneck.** The lists in §4 need no common slack table or graph. Conversely a small graph can have many different records, as the [product of stars, §5](2026-12-30-170002-conditional-masks.md#5-why-the-cost-question-remains-open) illustrates on the restricted readings. One needs an upper bound on the description length and list size induced by physical reuse, for the same price and the same feasible points. At $`B=O(D\log D)`$ a fixed constant number of records per price would fail for mean error below every fixed inverse polynomial, but the models impose no such restriction here. There is no unconditional improvement over counting for either cost.

## 6. Comparison and verification

The threshold banks come from [COVER](../tickets/outside-switches/switches.md). Its [negative average](../tickets/outside-switches/averages.md) concerns the support excess of one outer polytope after removing the target contributions. Here the prediction loss includes the target contribution and is averaged over words. No step invokes that excess bound or the pending independent verdict. [Dense mixtures](../tickets/dense-mixtures/mean.md) measures payments at ties with per-pair translations. Here even the target predictions can be fractional, and the positive control is a description bound. The [previous exact list argument](2026-12-30-170002-conditional-masks.md) used simultaneous correctness at every word. The middle intervals and the sampled grid handle different errors for different arrays, and the adaptive tree gives the reverse bound. The classical shattered-set estimate is prior. No novelty determination.

[ConditionalLoss.lean](ConditionalLoss.lean) verifies eight local steps, including the middle interval, loss after rounding, the pointwise and summed inequalities on representatives, an intervening grid interval and the numerical moment bound. Lean 4.19, trust zero and warnings fatal. The reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. [conditional_loss.py](conditional_loss.py) checks 3,824 gap instances, 20,901 fractional lists, 65,595 set families, 15,028 sorted banks, 1,264,960 interval readings, 278,528 joint queries including 5,565 overflows, 9,294 grid separations and 9,252 moment budgets. The sampling, full counting argument, storage and transfers are hand proofs.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/conditional_loss.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/ConditionalLoss.lean")
```

## 7. Alignment on the two retained approaches

All 111 closed tickets match their main publications. The active REUSE, COVER and CHECK assignments have owner-matched first checkpoints. All 17 review pins still match, including all 16 files of the new parent after the reviewer froze the prior exposure and first test. The same reviewer had 16 earlier assignments. The new verdicts are pending.

* **Signed reuse.** [Equal chains](../tickets/consistent-lengths/result.md) at `39e7b003d02bd383d19466fd383fd2566da6a902` gives the adverse counting-size graph for the prescribed crossed tests. REUSE now tests price references chosen after the graph, including dense interactions. Require exactness in the claimed region, actual physical cost and all ties.
* **Numerical slack.** [Outside switches](../tickets/outside-switches/result.md) is an author candidate. CHECK examines only the simultaneous loss bound and outer approximation of the negative average, as separate claims. The [box construction](../tickets/outside-switches/absorption.md) for separated columns uses one fixed outside set. COVER tests a single table as labels exchange sides across a growing family of balanced splits. Neither author result supplies the missing implication for the other.

The prior [matching boundary](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-185116-startup.md) and [face transfer](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/result.md) identify a model change and an exposed copy. [Depth on supplied terms](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/result.md) and [varying the selector](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/result.md) leave the cost after redesign open. [The matching witness control](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/redesign-control/scope.md) changes the witness cost under redesign and [the marked lift test](../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/lift-invariance/result.md) changes integral relations at fixed scores. None of the six supplies a bound on the descriptions used by a redesigned representation. No dependency added.

Keep the two author probes through the hour-eight comparison at 17:45 UTC. Require scaling, a bottleneck lemma and an adverse case. The handoff is due before the 19:30:22 UTC budget pause. Preserve the evidence for explicit resumption.
