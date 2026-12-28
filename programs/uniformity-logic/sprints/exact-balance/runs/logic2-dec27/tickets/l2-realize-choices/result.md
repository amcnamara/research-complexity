# How many names must remain at one time?

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · conditional owner result · [tests and prior work](evidence.md)

**The proposed level suffices under either of two effective conditions on the physical scans. The decision count alone remains open.** The guess can be pinned in conditional mass with logarithmically many names. For an arithmetically separated initial interval, one can also read time using logarithmically many names and charge one retained name per ambiguous decision. A remaining cost is determining which letter a physical head reads after a long excursion. One bound for this cost counts competing continuations of the exposed tape prefix. A separate proof works without separation when the conversion and a small work projection pass local checks.

## Fixed experiment

Use the [specified universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), their existing exponent $d$, and [the one-isolate compiler and fixed-winner experiment](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) with the exact [row preorder](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test). Write
```math
 j\ge1,\quad s=S(j)=2(j+2)+(j+2)^d,\quad n=2cs^2,\quad
 L=2\lceil\log_2(6s+1)\rceil .
```
Take normalized nonnegative laws on all queried sets of up to $k$ names. Answers include actual named closed induced balls of the fixed radius $R$, all boundary edges, and the joint total preorder on queried checked roots. Each positive tuple must extend simultaneously as balls to a simple graph of maximum degree three. That extension may vary. Name one is the only isolate, and a queried centre wins exactly for names one through $`n/2`$. Laws restrict with the comparisons. The first rows tie at the minimum, horizontal neighbours tie, nonwrapping vertical steps are immediate increases, and wraps come from the maximum. Keep the tie and strict transport tests and their inverses. There are no numerical indices, second order, inventory or conditional population requirements.

Let $b$ bound the number of ambiguous post-setup indexed select-or-skip steps on each genuine prefix for this $j$, including failed prefixes. Use the [precise charge](application.md#data-obtainable-from-the-source), with $`b\le j`$ available. Let
```math
 B=b+1+\lceil\log_2 n\rceil,\qquad k=\min(n,CB).
```
For any fixed positive integer $A$ there is an effective integer $C$ depending only on $A$ and the fixed implementation with the following guarantee. If either condition below holds, feasibility at this level is equivalent to existence of **one balanced graph at that exact size**.

### Condition using measured time

* Bound the time of storage on all branches by $h$ as in [the application](application.md). Require $`U=6h`$, $`U+2\lt s`$ and
```math
 s\,|2^a-6^z|\gt20(U+1)\max(2^a,6^z)\qquad(1\le a\le U+1,\ 0\le z\le a).
```
* On both sides of each physical head take the tape word away from the head. At each actual pop up to storage consider the first $p$ letters on that side. Count how often that prefix occurs followed by each possible letter in the word. Include overlaps and skip words of length at most $p$. Use $M$ for the largest **second** count, zero if none. These counts can also be taken separately on fixed projections that jointly recover a letter. For some positive integer $p$ require
```math
 (m+1)(p+L+1)\le AB,\qquad
 m=\max\left(1,\ \min\left(M,\left\lceil(300 M^2 L^2)^{1/3}\right\rceil\right)\right).
```
One can instead use the sharper integer test in [words](words.md#a-test-on-the-source) with the same budget.

More generally the sufficient level in this proof, truncated at $n$, is $`O_d(b+1+(m+1)(p+L+1))`$ with an explicit [simultaneous allowance](words.md#simultaneous-allowance). In particular bounded $M$ and $`p=O(L)`$ suffice even at zero decisions. Repeated slots of a single periodic pattern and uniform tallies can cost only their ends. Using only the old marker bound gives $`O_d(b+(j+1)^{2/3}L^{17/3})`$ under the same time test. See [the quantitative bounds](application.md#a-useful-quantitative-form).

### Condition using a short register

Use the [binary conversion and work projection checks](counter.md) at width $`D\le AB`$. Each completed increment advances the data cursor once, the conversion is verifiable in the prefix through one possible overflow, and the true projected reachable states of the remaining computation are closed under the allowed observed steps, distinguishing the stored answers. An example is a single pass over the marks with a short binary register followed by a rejecting parser using only the short work prefix. The cost here is $`O_d(D+L+1)`$, counting all selected tapes of the fixed machine. This test needs no bound on phase gaps.

For clarity one may take a common conservative $C$. Let $f$ be the number of physical tapes including timers and let $`C_f`$ be the effective constant of [the earlier theorem](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#level). Take
```math
 C=C_f+10^{13}(d+f+2)^3(A+2).
```
Indeed $`L+1\le 12(1+\lceil\log_2 n\rceil)`$. The first test needs at most the level in [words](words.md#simultaneous-allowance). For the second allow the setup weighting, ten prefixes, and the [comparison allowance](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons) for up to $`100(f+d+2)`$ cells and their local checks in each of ten pairs of rows. The projected state can use the prefix paths and the listed head data. Each interior edge uses one local check at a time. A projection requiring more readings would have to charge them separately. The displayed level covers these allowances and gives a full law if $`D\ge s`$.

## Proof and limits

1. [Setup](setup.md) obtains the boundary events from the order. Formal timer progress and the exact side yield a polynomial identity. Weighting by its positive divided difference makes the conditional number of marks exactly $j$. This costs $`O_d(L+1)`$ including the previous incidence argument. No assumption on the duration of a possibly erroneous guess enters.
2. [Phase](phase.md) uses two endpoint strips to measure a digit total and a sign-zero strip to bound the time. A short directed path in a flow of observed phases gives a unique candidate. Telescoping makes its time exact. This proof avoids storing that path. The arithmetic hypothesis can be checked directly. The published logarithm estimate used there also implies that the entire setup passes for all large $j$ at every $`d\ge7`$, and that the full pre-storage sixth-power bound passes for all large $j$ if $`d\ge31`$. No change to $d$ is made.
3. [Words](words.md) transports all window counts, even frequent ones. A disputed pop only needs to test competing continuations. [Application](application.md) retains a single horizon and the ordered names of the decisions before it, with a temporary time for a disputed cut. After storage the absorbing answer suffices through the final relay. The [counter proof](counter.md) uses item 1 directly with a minimum-cost potential for overflow and an exact potential for exit. A full law in either argument immediately gives a witness. The converse always uses the true square with its own order.
4. [Controls and costs](limits.md) explain the remaining gap. The coarse horizon can exceed the separation range, and the printed time bound gives no general bound on competing continuations or on the scope of a closed work projection. Failure of these tests supplies no false positive. The earlier physical parity construction still obstructs sublinear dependence on the maximal charge on an easy infinite sequence of rejected sizes. Conditional on [COUNT's separate reduction](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/result.md#bounds-and-hypotheses), the reduced system costs $`2^{O(k)}\mathrm{poly}(\log(n+2))`$ bit operations, polynomial in unary size for logarithmic charge under these conditions. Direct branching has its own $`2^{O(b)}\mathrm{poly}(n)`$ bound.

This result does not recover a prescribed histogram or couple the laws. The [evidence](evidence.md) separates the four Lean lemmas, bounded checks, hand proofs and earlier inputs. A first independent test should try to break phase flow under a stronger conditioning or the moment transfer at overlapping windows. The unresolved structural question is whether one can force the read of a repeatedly revisited, nonperiodic work region at the decision budget, even when both continuations are frequent. On a failed time test one also needs a different short time measurement or an invariant avoiding it.
