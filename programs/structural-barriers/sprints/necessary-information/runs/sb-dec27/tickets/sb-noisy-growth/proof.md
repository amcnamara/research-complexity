# Two short messages with a noisy second bit

**Yes. Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** At second error $3/10$, both fixed maximum lengths can be $`O(\sqrt{w\log_2(w+2)})`$. This order is necessary in the worst case. The key is to ask whether a **single randomized report** can answer whole lists of questions. Its feasibility can be tested to constant accuracy using witnesses of at most 100 questions, even for very long lists.

## Scope and quantitative claim

Take a finite Boolean task with nonempty domain exactly $`P(x,z)\land Q(y,z)`$. Let $w$ minimize the total nonnegative weight on complete rectangles inside $P$ covering each pair of $P$ to weight at least one. Assume the separate codes

* $`D_1(a(x),y,z)`$ with two bits at pointwise error at most $1/3$,
* $`D_2(b(x,y),z)`$ with one bit at pointwise error at most $e$.

All randomness is public and independent of the fixed inputs. Only the displayed arguments and public randomness are available. Local work and descriptions are free. Put

```math
E=(3+\sqrt2)/14,\qquad \delta=E-e .
```

For $`0\le e\lt E`$, both lengths $p,q$ in a chain $`D(B(A(x),y),z)`$ with pointwise error at most $1/3$ are bounded by

```math
O\left(\sqrt{w\log_2(w+2)}+\log_2(1/\delta)\right) .
\qquad (1)
```

The constant is absolute. All padding and control count. In particular $`3/10\lt E`$ and the first term is sublinear in $w$. We give the uniform dependence since the proof uses the error gap in just one test. The statement concerns redesigned chains and allows arbitrary new codes on both boundaries.

## Why the two linear constructions can be combined more cheaply

The [two protocols at a3b30ecee](https://github.com/amcnamara/research-complexity/blob/a3b30ecee3a1a5b961558d9802e52027c95cb3e3/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/profile_threshold.md#two-protocols-on-the-same-sample) sample $n$ tiles. One sends a membership bit per tile to the observer. The other sends a presence bit and an answer bit per tile to the reader. We retain the idea of testing disagreement on overlaps. To save on both boundaries we use these two intermediate steps.

1. [Whole lists](forecast.md). With short auxiliary communication the supplier and observer agree on predictions for every tile and every possible observer. On true tiles, each choice of at most 100 questions in any column has one common supplier realizing those predictions. At the actual observer the true lists are correct in full on successful trials.
2. [Joint reports](reports.md). In the shared table each of those small tests admits one report function on the second tape. A block of sampled bits can test many disjoint obstructions in a column. After $`O(n/t)`$ forward bits, every column has a default report covering all but $`O(t)`$ surviving tiles. A designated true tile survives with high probability.

The second step works before the supplier learns which column matters. The observer corrects for overlap only at the actual column. No descriptions of questions, distributions or profiles go to the reader.

## Fixing the tiles and the test distribution

Fix $`n\ge1`$ nonempty tiles $`L_i\times R_i\subseteq P`$, allowing repeats. Require the answer on all legal triples whose $`(x,z)`$ belongs to their union. If there are none, use defaults. Otherwise fix an arbitrary distribution on these triples. Use its $`X,Y`$ marginal in the [forecast construction](forecast.md), with notation $`S(x),Z_i(y')`$ as there. Use signs for bits.

For any $i,y'$ the matrix on $`L_i\times Z_i(y')`$ is total. It has a one-bit protocol with error at most $e$ by restricting the second code to $y'$. Thus by the [unit-weight profile count](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/rate.md#a-polynomial-bound-for-the-number-of-profiles) one can take

```math
B_0=\left(2\left\lfloor\frac{1}{(3-\sqrt2)\delta}\right\rfloor\right)^8
\qquad (2)
```

as the bound $B$ there, also for the empty question set. The count uses the [supporting line for one-bit equality](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/proof.md#the-cost-of-a-star-of-profiles) and a depth-eight mistake tree bound. It does not assume that a tape works simultaneously on a whole profile.

Use the predicted lists $`(z,M_i(y',z))`$ for $`z\in Z_i(y')`$. On proceeding outside the forecast bad event, take any at most 100 occurrences on true rows of a single column $y'$. By conclusion 2 there, one $`x_*`$ gives them all. The original second bit $`b_r(x_*,y')`$ as a function of its own tape $r$ is a feasible vector for these tests. Indeed all indicated triples are legal at this endpoint and each correlation is at least

```math
1-2e\gt1-2E\gt7/20 .
```

This uses the second procedure as a public family of maps. We use fresh samples of its marginal tape law, regardless of any coupling to the first procedure.

Apply the [joint report lemma](reports.md) for $`1\le t\le n`$. The supplier generates its message from its predictions and $`S(X)`$ on independent public trials. It can use arbitrary bits when the feasibility premise fails on its own table. On good proceeding paths the observer reconstructs the same survivors $J$. In its column $Y$ it gets the exceptional subset $`T\subseteq J`$, $`|T|\lt100t`$, and can choose a default vector of correlation at least $1/20$ on all lists in $`J\setminus T`$. No premise requires the observer to know which of those rows are true. Unused cases are completed by defaults.

## Overlaps and the final bit

In column $Y$, keep the active survivors (those with nonempty lists) whose predicted list is a profile actually realized in $L_i$. For each such row choose a representative $`x_i\in L_i`$ realizing its list. True active survivors pass by conclusion 3 of the forecast step.

For each pair of kept rows whose predictions disagree at some common question, choose one such disagreement. The supplier includes a single extra block of independent first labels. Use these to vote at all chosen disagreements, discarding simultaneously every row contradicted by any incident vote. The same vote is used at both ends. Take the least odd repetition count $`R_1\ge18\ln(10^5 n^2)`$. At any fixed legal test the error is at most $`\exp(-R_1/18)`$ by the bounded sum inequality. The choice of tests is independent of these labels. Thus with failure probability at most $`10^{-5}`$ all legal tests are accurate, even conditional on the choices so far.

All true active survivors pass these tests on success. Any surviving pair agrees **everywhere** on its overlap, since otherwise both would have been tested at a disagreement and at least one would have been discarded, even for an illegal vote. Let $J'$ denote the final rows. Use the default already chosen, which remains valid on $`J'\setminus T`$.

The observer sends a mode bit, one default bit and a padded list of the names of $`J'\cap T`$ with one bit each. On abstention or an empty final set the mode selects a fresh fair reader answer. Otherwise use a fresh public second tape $r$. Sample the default bit with the prescribed conditional mean as in [equation (1) of the lemma](reports.md), using additional independent coins. For each listed row send $`b_r(x_i,Y)`$. The reader takes the first listed bit with $`z\in R_i`$, or the default bit on no hit. It outputs $`D_{2,r}`$ on this bit and $z$. No test of $`Q(Y,z)`$ by the reader is needed.

For each required triple designate a true covering row $k$ before any trials. On a good proceeding path the conditional probability it is removed during joint testing is below $`10^{-6}`$, with conditioning only on the fixed triple and the forecast data. If it survives and the legal votes are accurate, $`k\in J'`$. Check the reader rule.

* On a listed hit, $`Q(Y,z)`$ implies the chosen row has $z$ in its list. That row agrees with $k$ there, so the representative gives the correct target. The original second decoder errs with probability at most $e$.
* On no listed hit, $`k\in J'\setminus T`$. The default has correlation at least $1/20$ at the required question, thus success at least $`1/2+1/40`$.

Selection depends on the names and $z$ alone, independently of the fresh report samples. This prices every hit, including a false row chosen before a true one.

## Lengths and pointwise success

The forecast step proceeds with probability at least $1/36$. Its bad mass, the loss of the designated tile on good proceeding paths and the legal vote failures together cost less than $`2\cdot10^{-5}+10^{-6}+10^{-5}\lt10^{-4}`$. Giving up all success on that mass, the average success is at least

```math
1/2+\frac{1}{36\cdot40}-10^{-4}\gt1/2+1/2000 .
\qquad (3)
```

Let $`\ell=\lceil\log_2(n+1)\rceil`$, including a blank name. With $R$ the absolute bound on reverse bits in the auxiliary transcript, tabulate every forward continuation for **each** padded reverse string. The supplier computes it from $x$, that string and public data, including the forecasts, 37 names and the capped joint testing block. It does this regardless of the proceeding decision. Reachable transcript prefixes use the same continuation up to the next reply. Fill impossible cases locally by defaults. The observer uses $y$ to follow the prescribed deterministic replies. No actual reverse communication occurs. The independent vote labels appear once. With arbitrary malformed paths defaulted within these caps,

```math
p=O\left(2^R\big(\log_2(nB_0+1)+n/t\big)\right),\qquad
q\le2+100t(\ell+1).
\qquad (4)
```

Take $`t=\lceil\sqrt{n/\ell}\rceil`$, using $`1\le\ell\le n`$. Both lengths are $`O(\sqrt{n\ell}+\log_2(1/\delta))`$.

For each law fix the remaining randomness by averaging. Finite minimax on the required triples and all deterministic chains of these fixed lengths gives (3) pointwise under a single mixture. Approximate its weights by dyadics retaining advantage $1/4000$ and take a sufficiently large absolute odd number of independent copies to reduce error to $1/8$ by majority. Concatenate the first messages and then the reports. This only changes the constants.

Finally take $`n=\lceil8w\rceil`$. Sample tiles independently by public coins with probabilities at least half the normalized optimal cover weights. Such dyadic probabilities exist by rounding up from half at sufficiently fine precision and distributing slack over the finite support. Nonemptiness gives $`w\ge1`$. A fixed legal pair is missed with probability at most $`(1-1/(2w))^n\le\exp(-4)`$. Use the chain for this list on fresh coins. The error is at most $`\exp(-4)+1/8\lt1/3`$ and (4) gives (1).

## Sharpness and scope

For weight **at most** $`W\ge1`$ and second error at most $`e\lt E`$, the supremum of the optimal larger length has order

```math
\Theta\left(\sqrt{W\log_2(W+2)}+\log_2(1/\delta)\right).
```

The two lower bounds may use different families. The [placement family](https://github.com/amcnamara/research-complexity/blob/e6c00dea45b7aeeb1b3a686f4c10ca4665133210/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale/proof.md) has exact second bit, weights $`4a\,4^a`$ for positive integers $a$ with successive ratio at most eight, and gives the first term for large $W$. The [unit-weight family](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/rate.md#finite-improvement-on-the-star) gives the second term near the boundary. Sending one arbitrary supplier bit to a reader with no other input requires at least one bit for bounded error, covering bounded parameter ranges. The larger of the two terms controls their sum up to a factor two. At $`e\ge E`$ the [endpoint obstruction](https://github.com/amcnamara/research-complexity/blob/8694b9a54be6af9001dc86414812f9cea306fa02/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error/proof.md#unbounded-cost-for-arbitrary-redesign-at-the-endpoint) is unbounded already at unit weight.

These are structural communication bounds with uncharged computation. This argument gives no efficient implementation or unrestricted computational lower bound. Independent verification of the combined conversion is open.
