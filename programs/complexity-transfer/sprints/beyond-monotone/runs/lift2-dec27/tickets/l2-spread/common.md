# One common fiber with independent groups

**ESCAPE · candidate necessary condition for unrestricted separators.** The [many-group estimate](stages.md) puts the exterior groups at particular endpoints when it tests one group. It might appear that the resulting difficult laws have nothing in common. In fact there is a **single product law**, at one fixed vector of group scores, on which predicting the actual NOT inputs is difficult even when all but one surviving group are revealed. The same law works whichever group is withheld. Here the hypothesis is a hard window, at the explicit price below. The converse gives a test for the growing-window implication.

## Statement

Use the same [tuple-first family, singleton charge, gate accounting and promise](spread.md#exact-scope). Keep the three [lower premises](spread.md#other-choices-and-the-remaining-gap). Fix one separator with $`P=16v`$, size $s$, $k$ NOTs and $`M=2^k`$. Use an arbitrary valid wiring of the [joint experiment](stages.md#one-program-and-several-local-scores), **unchanged throughout**. Write $`W_j=|I_j|`$, $`W=\sum_j W_j`$, $`K=R-1`$. Take true and false laws giving monotone tests of size at most $s$ advantage at most $`\delta\le1/M`$. Fix integer $`b\ge1`$ and put
```math
 \eta=\frac bR+\frac{Kb\delta}{R},\qquad
 C=\frac{Kd(M-1)}R,\qquad \tau=2\eta+\frac{4C}{W}.
 \qquad (1)
```
Then there are a set $A$ of groups with $`\sum_{j\in A} W_j\ge W/4`$, one fixed score $`w_j\in I_j`$ in each, and fixed positive settings in every remaining group, giving the following experiment.

Independently in each $`j\in A`$ draw a uniform stage and its samples at $`w_j`$, always with the original laws and padding order. All resulting words are positive. The scores are fixed, so the old aggregate observations are constant when using the simultaneous bank. For **every** $`j\in A`$, a predictor given every port outside $j$ succeeds with probability at most $`\tau`$ with a list of $b$ transcript values. It can know the full law and choose a different list for each realization of everything revealed. Success is averaged over the joint product draw. There is no assertion that every individual exterior realization is difficult.

The proof uses the endpoint equality in [the earlier calculation](stages.md#bound-for-arbitrary-producers), based on the supervisor's [one-step estimate](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-184842-hour-four.md#how-much-probability-can-a-short-transcript-list-carry). The additional steps here put the tests on a common distribution.

## Turn a sweep into simultaneous predictions

Given the exterior $y$ of group $j$ and a score $w$, let $`q_j(y,w)`$ be the sum of the $b$ largest atom masses of the actual transcript when sampling just that group at $w$. Put $`\bar q_j(y)`$ for the uniform average over $`I_j`$. The tests in (2) of [the proof](stages.md#bound-for-arbitrary-producers) only require positive exteriors. Thus for any subset $S$ of groups, in any order, fix all other groups to arbitrary positive settings and pass through the groups of $S$ in order. At group $`j\in S`$ put earlier members of $S$ at their ends and later members at their starts, drawing independently. Call this exterior $`Y_j`$. By (1) there, clearing the weight denominator and using $`1-M\delta\ge0`$,
```math
 \sum_{j\in S} W_j\,\mathbb E\bar q_j(Y_j)\le
 \eta\sum_{j\in S}W_j+C .
 \qquad (2)
```
The same holds for the empty set. The sum over $S$ has **one** charge $C$.

Take independent fair membership bits for a random set $A$, and a uniform ordering of all groups together with a marker. Put $S$ equal to the complement of $A$. Sample the groups in $A$ independently at independent uniform scores. For the actual proposed product law, freeze groups in $S$ before the marker at independent ends and those after it at independent starts. For a group $`j\in A`$ its exterior $`Z_j`$ consists of these frozen values and the samples of the other groups of $A$.

For the comparison only, sweep $S$ in the chosen order with the sampled groups of $A$ fixed. Use (2). Then
```math
 \mathbb E\sum_{j\in A} W_j q_j(Z_j,w_j)
 =\mathbb E\sum_{j\in S} W_j\bar q_j(Y_j)
 \le \eta W/2+C .
 \qquad (3)
```
To see equality, fix $j$. Toggle its membership and interchange its position with the marker. This is a probability-preserving involution. When $j$ was in $A$, all other memberships and all other groups' positions relative to the old marker are now exactly those relative to $j$ in the sweep. Thus the entire exterior has the same law, including the sampled active groups. The independent score of $j$ averages to the bar on the right. There is no requirement that two different $j$ use the same interchange. Sum the individual identities. Neither the program nor a gate is permuted.

## Freeze scores and remove poor choices

Fix a state consisting of the active set $A$, the scores of its groups and all frozen settings outside it. No draw within an active group has yet been fixed. Let $`p_j`$ be the expected optimal hit mass for $j$ with all other ports revealed in this state. Use the potential
```math
 V=\sum_{j\in A}W_j(\tau-p_j).
```
Since the expected active weight is $`W/2`$, (3) and the choice of $`\tau`$ give $`\mathbb EV\ge \tau W/4`$. Fix a state with at least this much potential.

If $`p_j\gt\tau`$, freeze that group's draw and remove it from $A$. For any other $`i\in A`$, the expected value of the new $`p_i`$, averaging this freeze, is exactly the old $`p_i`$. Indeed the optimal list for $i$ already sees the draw being fixed. Independence leaves all surviving local laws unchanged. Hence expected potential **increases** by $`W_j(p_j-\tau)`$. Choose a freeze at least as good as this average. After finitely many steps every surviving $`p_j\le\tau`$, and $`V\le\tau\sum_{j\in A} W_j`$ proves the weight guarantee. Every removed setting still has local answer one.

## Allow adaptive revelation

Suppose a predictor decides which entire group to inspect next from what it has already seen. It may stop and give a list when at least a fraction $`\lambda\gt0`$ of the surviving weight is still unread. Its success is at most $`\tau/\lambda`$.

Indeed, for each $j$ simulate the procedure knowing all groups other than $j$. Give up if it requests $j$. Success while skipping $j$ therefore has probability at most $`\tau`$. Multiply by $`W_j`$ and sum. On every successful path the left side counts at least $`\lambda\sum_{j\in A}W_j`$ weight. The proof also allows independent coins and partial probes, charging a whole group the first time a bit of it is inspected. Another observation with at most $B$ possible values can be allowed at the price of dividing list length by $B$, by taking the union of the lists. This last statement uses the observation to choose a list **after** the probes, or takes the union with all other groups given in the single missing group experiment.

## Scale at a fixed exponent

For $`0\lt\epsilon\lt1`$, let $`b=O(v^{1-\epsilon})`$. Suppose $`M=o(v)`$ and take
```math
 G=\lfloor v^{\epsilon/4}\rfloor,\quad R=\lfloor v^{1-\epsilon/2}\rfloor,\quad
 n=\left\lfloor c v^{\epsilon/8}/\sqrt{\log_2 v}\right\rfloor,\quad
 d=\min(n+1,\lfloor\sqrt{v/M}\rfloor).
```
Allocate the bank as evenly as possible, including pads. The [routing price](stages.md#one-program-and-several-local-scores) fits for sufficiently small $`c\gt0`$. Indeed $`GR=O(v^{1-\epsilon/4})`$, $`GRn^2/\log_2(2n)=O(c^2 v/\log_2^2 v)`$ for fixed $`\epsilon`$ and the other term is lower order. Thus $`W_j=\Theta(v/G)`$, $`W=\Theta(v)`$, $d$ grows and $`dM=o(v)`$.

Set $`\delta=1/v`$, $`T=2n(4v^2-2)`$. If even one question on this interval exceeds $`Ts+T(T+1)`$ in monotone size, take the [resulting hard laws](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#convert-the-gap-into-a-deterministic-decision). They work for every placement. Then $`\tau=o(1)`$. On one common fiber there are $`\Omega(G)`$ independently sampled groups and short lists fail even after all but any one of these groups are revealed. In particular any adaptive method inspecting a sufficiently small constant times $G$ physical ports beyond the fixed observations has success $`o(1)`$ there. A general circuit can inspect all groups. This is a limitation on prediction.

Conversely, it suffices for every question and such pair of laws to choose a wiring for which **on every** product experiment of the stated weight, some surviving group with all others revealed permits constant positive list mass. Alternatively, allow an adaptive predictor leaving a fixed fraction of the weight unread. Either hypothesis excludes the high price. For all large orders use
```math
 v=\lceil C'(n^2\log_2(2n))^{4/\epsilon}\rceil
```
with $`C'`$ sufficiently large in place of the rounded choice of $n$. At $`s\le P^8`$ the resulting bound on growing windows is
```math
 H(n,d)\le O(nv^{10})
  =O\left(n^{1+80/\epsilon}\log_2^{40/\epsilon}(2n)\right).
```
At $`P^a`$ it is $`O(nv^{a+2}+n^2v^4)`$. A subsequence of host orders alone gives only the corresponding rounded input lengths. This comparison spends a larger degree than [the one for classes](stages.md#a-growing-number-of-classes) to have many surviving groups and permit the choice of which group to withhold **after** fixing all scores and exterior constants. There is no proof that unrestricted optimization supplies either predictor.

## Small checks

[Common.lean](Common.lean) checks finite summation under an involution, termination with the required weight given the potential improvement, and the last weighted inequality for skipped queries. [The replay](common.py) checks 123,508 marker interchanges with up to five groups. Separately it computes the conditional optimal lists for four independent finite variables, with capped interactions and unequal weights. Among 182 states meeting the starting potential bound it checked 144 freezes and 4,986 leaves of adaptive probes. For two independent uniform values in $`\{0,\ldots,4\}`$, the product has optimal one-guess mass $`9/25`$ given the other input, averaged over it, yet is certain when the revealed input is zero. This tests why the quantifier on exterior realizations matters. These checks cover parts of the finite argument. They do not supply a hard span predicate.
