# Simulating adaptive direct probes by a bounded number of cuts

[Record construction](records.md) · [Serial contests](contests.md) · [Exact test](check_online.py) · [Transition lemmas](Online.lean)

A single record block can have very high probability of output zero. To make its remaining possibilities matter for average prediction, take the XOR of many independent blocks. There is a timing issue. Showing that the information at a leaf lies on a few cuts would not explain how to choose those cuts before reaching that leaf. The following simulation requests a cut at the first time its scan is fully marked in a particular block.

## Claim

Fix the [parameters and records](records.md) at `99e0e7293a63c77a61f6f11156c34ae5957594ad`. There are $`l=|E|\ge1`$ edges, each block has $M$ bits, and its output is zero or a unit vector on $E$. Use $B$ independent uniform blocks and let $Y$ be the XOR of their outputs. Denote by $A_D$ the optimal success of predicting any fixed function $g$ of **independent uniform** edge bits, using at most $D$ adaptive cuts. Allow arbitrary computation and independent randomness in both experiments. Put
```math
r=\left\lfloor \frac{B}{16l}\right\rfloor\ge2,\qquad
\delta=l(1-2^{1-M})^{r-1}.
```
Any rule reading at most $`t\le BM/80`$ actual bits adaptively has
```math
\Pr[\text{correct }g(Y)]
\le \frac{128\eta}{3}+2 A_D+2(2t+1)\delta .\qquad (1)
```
At fixed graph and block parameters the last term tends to zero as $B$ grows, even taking the maximum allowed $t$. All orders of growth matter in this statement.

## Remaining witnesses and the monitored block

Fix the rule's coins first. A prefix specifies a partial assignment, since the rule has access only through actual bit probes. In particular the blocks are still conditionally independent. Call a block available for edge $e$ at the prefix if it has fewer than half its bins marked and $e$ is outside every cut whose scan is completely marked in this block. Both marking conditions in [the construction](records.md#what-remains-possible-at-an-adaptive-prefix) are determined from the prefix. Availability is nonincreasing along a path. One more bit changes availability in at most one block for each edge.

Call an edge scarce once fewer than $r$ blocks are available for it. Choose one block uniformly at the start, independently of the entire direct experiment. At every prefix, including the initial and final ones, perform the following diagnostic before proceeding.

1. Abort if at least half the monitored block's bins are marked.
2. Request the cuts with newly fully marked scans there. Abort if any scarce edge is outside the union of all requested cuts.

The real rule ignores the diagnostic and the returned edges. For comparing probabilities imagine its entire path first, whether or not an abort occurs. By [the final mark bound](records.md#how-many-bins-can-be-marked), except on paths of probability at most $`128\eta/3`$, at least $9/16$ of the blocks stay below half marks. For each edge ever becoming scarce, consider just its **first** such prefix. Fewer than $r$ blocks are available for it then. The union of these excluded sets over all edges removes at most a $`lr/B\le1/16`$ fraction of blocks. Every remaining choice among the original $9/16$ passes the diagnostic throughout. Indeed it must have a completed scan covering each scarce edge by its first scarce prefix, since its mark count was below half. The union of requests is monotone. By (1) of [the scan construction](records.md#scan-sets) at most $D$ cuts are requested in total on any continuing path. This is the reason for monitoring a random block instead of choosing a convenient cover at the end.

Consequently, if $p$ is real success, the probability of real success **and** no abort is at least $`(p-128\eta/3)/2`$. No independence of successful prediction and the exceptional paths is assumed.

## Conditional distribution of the unrequested bits

At a continuing prefix, let $C$ be the edges already obtained. For each $`e\notin C`$ there are at least $r$ available blocks and after any next response there are still at least $r-1$, using the **old** $C$. In each such block the conditional output distribution assigns at least $`2^{-M}`$ to zero and at least $`2^{-M}`$ to the unit at $e$. That is a mixture with weight $`2^{1-M}`$ on a fair flip of that unit. Use independent mixture choices across blocks for this one edge. When at least one fair flip occurs, the XOR law is invariant under toggling $e$. Thus its distance in **sum of absolute masses** from its average with the toggled law is at most $`(1-2^{1-M})^{r-1}`$. The bound uses that the distance from a law to its average with any other law is at most one.

For the full conditional law average over toggles of every edge outside $C$, one at a time. The averaging operators commute and do not increase distances. A telescoping sum thus costs at most $\delta$, with no simultaneous coupling of the different fair flips required. The result retains the conditional marginal on $C$ and replaces all the other edges by independent fair bits independent of $C$. The same estimate holds both at this prefix and at each of its children before requesting any new cuts. At the empty history all bins are unmarked, all edges have witnesses, and the original $Y$ law is within $\delta$ of the uniform law.

This argument is about the specified direct probes under independent bits. Compare the rectangular conditional laws and scalar XOR estimates of [Drucker, v2, Lemma 3.2 and Theorem 1.3](https://arxiv.org/pdf/1005.0644v2#page=21). Here the subset to be replaced can vary from prefix to prefix. We give the comparison for the whole vector and track the available observations in time.

## Simulation and its error

Give the simulator a uniform edge vector accessible by cuts. Choose the same distribution of monitored block and run the diagnostic on simulated probe answers. At a continuing prefix request all cuts due now. Generate the next probe answer from the **real** conditional law of that answer given the direct prefix and the values on $C$, using the oracle's values on $C$. This rule needs no further edges. The real conditional laws can be computed by exhaustive counting. Use arbitrary continuations at null conditions, retaining the diagnostic and call cap. Stop and fail on abort. Finish with the direct rule's prediction on the simulated history.

Here is the error calculation explicitly. At one continuing real prefix, write $P$ for the law of $Y$ and $R$ for the joint law of $Y$ and the next bit. Let $K$ be the stated kernel from edge vectors to next bits. Replace edges outside $C$ by independent fair bits, obtaining $U$ from $P$ and $V$ from $R$, keeping any next bit. We have
```math
\|P-U\|_1\le\delta,\qquad
\|R-V\|_1\le\delta,\qquad
V(y,j)=U(y)K(j\mid y_C).
```
For the second inequality average the child estimates with the real next-bit probabilities. For the equality, replacement preserves exactly the joint law of the next bit and $`Y_C`$, and all other edge values are now independent of them. In particular no estimate conditional on an unlikely value of $`Y_C`$ was used.

Measure discrepancy on the joint histories and **whole** edge vector, leaving aborts in absorbing states. Requesting an already specified function of the vector and history cannot increase it. Applying $K$ to both current laws cannot increase it either. For the real law, the distance from using the true next joint law to using $K$ is at most $2\delta$ at each prefix by the preceding display. Multiply by the real history mass and sum. Aborted branches cost nothing more. The diagnostic and the cut choices in the real comparison depend only on the prefix and monitored index. They do not condition that prefix on a new outcome about $Y$. If keeping the exposed values in the history, add them deterministically to the joint state after this calculation.

Starting within $\delta$, the two joint laws finish within $`(2t+1)\delta`$ in sum of absolute differences. Shorter runs can be padded by deterministic steps. Success with no abort depends only on this joint state. Its simulated probability is at most $A_D$. Combining with real survival proves (1), also after averaging any independent rule coins.

## A choice of contests

Take $`h=2^D+1`$, $`E_h=\binom h2`$ and $`D 2^{E_h}`$ disjoint contests of size $h$. Use their union as the graph with
```math
H=hD2^{E_h},\qquad l=E_h D2^{E_h}.
```
Let $g$ ask for every serial winner. The [cut adversary and repetition](contests.md#counting-correct-predictions) at `be6ee60b3ab186832999ebfef57270c5cd61d0db` give
```math
A_D\le (1-2^{-E_h})^{D2^{E_h}}\le\exp(-D).
```
The oracle permits choosing the colouring separately in every contest. Use the corresponding $m,\eta,L,s$ in that order as in [the records](records.md), then take $B$ large enough that the last term in (1) is at most $1/D$. This remains true for all sufficiently large $B$. The probability of correctly predicting all winners from a $1/80$ fraction of actual direct bits now tends to zero. Yet any **one cut** can be read exactly on every word in $`BQ=o(BM)`$ probes by evaluating it on each block and taking the XOR. This is an information comparison for synthetic instances.

## Checks

[Online.lean](Online.lean) proves preservation of the sum of absolute differences when appending a common kernel, the two-error step from the uniformized law, the half-distance identity, monitoring arithmetic and the final inequality. Trust-zero pinned Lean with warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound`. The conditional support, simultaneous cuts in one block, replacement by fair toggles, kernel identity, adaptation and limiting argument are hand deductions.

[check_online.py](check_online.py) uses eight independent two-bit blocks with three possible output values, two monitored edges, threshold four, and nine adaptive observations. It recomputes real posteriors and simulated masses exactly. Among 7,608 visited history nodes it tests 1,248 aborts, 1,517 surviving nodes with nonuniform conditional tails and 4,892 biased kernel entries. The real and simulated successes including survival are $185/1024$ and $`3044165327627/17502079795200`$, respectively. It also checks 512 convolutions with different numbers of available blocks per edge. These test the transition accounting, including examples where the two distributions differ.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-control-prediction/check_online.py
```
