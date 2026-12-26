# How many occupied runs must disappear on a graph face?

**Alignment result · [family and compare](../../../../../OBLIGATIONS.md).** A small K3 circuit must lose runs that it actually uses when the trees are fixed suitably. The restriction keeps every graph input free. The same tree words work for all draws of a randomized circuit in an expectation bound with a cap on the credit per draw. At lower error one can also bound the runs of every retained draw. The proof combines [the two branches](ballot-links.md), [SYNTH's alternating laws](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) and the [simulation team's run count](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-115218-hour-02.md#supervisor-test-using-the-occupied-runs).

## Statement

Use the [fixed padded K3 family](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md), all logs binary. Let $`L=\log n`$, $`\ell=\log L`$, $`v=\lfloor\sqrt{n/8}\rfloor`$, $`Q=\binom v2`$, $m$ the least prime at least $`L^2\ell^3`$, $`j=\lfloor\log(Q/m)\rfloor`$ and $`t=2(2^j-1)`$. The answer is the majority of the left branch, ceiling HALF-CLIQUE on $Q$ edges, and the right branch. Each disjoint branch is a tree of three-input majorities with $`t/2`$ occurrences of the same $m$-bit seed $h$. Count all $n$ inputs. Fix ignored positions to zero when taking a face.

Fix $`A\ge1`$. Use nonuniform single-output DAGs of size at most $`n^A`$, binary AND and OR and unary NOT charged once, input NOTs included, free wires, constants and fan-out, arbitrary depth, sharing and redesign. Each draw $C$ of a finite input-independent law meets the price and NOT cap $q$. Assume error at most $`\epsilon`$ on **each** input.

For a draw, order all **distinct attained** keys consisting of the NOT inputs in a fixed topological order followed by the actual output bit $f$, lexicographically. Use one order per draw before any restriction. Write $`J(C)`$ for one plus the number of adjacent drops from output one to output zero. Thus $`J\le2^q`$. Write $`M(C,x,y)`$ for this count on the subsequence attained with the left tree fixed to $x$ and the right to $y$. Retain the original gates and order.

Let $u$ be the least width of an integer rank $`0\le r\le u`$ on the seed such that every threshold of $`2r+h`$ has a positive circuit of size at most $`n^{A+32}`$ on the whole cube. Different thresholds can have different designs. Allow $`u=\infty`$. Set

```math
a=\min\{m,u\},\qquad d=(t/2)a,\qquad D=2d.
```

For all sufficiently large lengths there are fixed words $`x,y`$ with left answer zero and right answer one such that the restricted law still answers HC with the given pointwise success, and

```math
\mathbb E_C\min\{D,J(C)-M(C,x,y)\}
\ \ge\ (1-2\epsilon)D-2d^2n^{-3}. \qquad (1)
```

In fact (1) holds on average for one distribution of faces independent of the circuit law. This counts occupied runs lost even if a circuit left many binary addresses unused to begin with. It is a statement about restrictions of the given implementations. [The prior interval extraction](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/sum.md#extracting-the-intervals) gives widths for exact computation and permits clipping a restricted rank. Here $M$ is measured directly on the original subsequence.

By the [reviewed odd-cut bound](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-rise/review.md), $`a=\Omega_A(\ell^{3/2})`$. Indeed even cuts force monotonicity, subtracting the minimum preserves available thresholds, and the log price rounded up is eventually at most half the seed degree cutoff. The seed parameters and margin are those in [the previous calculation](ballot-links.md#the-claim). Thus $`D=\Omega_A(n/(L^2\ell^{3/2}))`$. No graph hardness premise is used.

## Obtaining the two lists

The case $`a=0`$ is immediate. Otherwise take $a$ pairs of alternating yes and no laws for $h$ with every successive directed gap below $`\delta=n^{-3}`$ against positive size $`s=\lfloor n^A\rfloor`$. These exist by the contrapositive of [SYNTH (1)](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md#finite-statement). There are $`2a-1`$ transitions. With $`b=n^3`$ the price there is $`Rs+2R^2+2a-1`$, where $`R=64(2ma+1)b^4`$. This is at most $`n^{A+32}`$ eventually since $`a\le m=n^{o(1)}`$. Failure to obtain the laws would give width at most $`a-1`$ at that price.

Use [quota composition](ballot-links.md#joining-the-lists) separately in each tree. Other children supply one yes and one no during an active child's list. The intervening transitions admit upward couplings and contribute no loss. This gives $d$ pairs per branch with the same directed error bound. A link from $P$ to $Z$ means $`\mathbb E_P G\le\mathbb E_Z G+\delta`$ for every allowed positive $G$. All intermediate marginals are shared. Fixing the other data or averaging over an independent common context preserves each bound.

## Truncate at the step number

For each draw put $R$ equal to the number of drops up through the current full key, starting at zero. Both $R$ and $`R+f`$ are nondecreasing along the ordered keys, including across a drop. Each of their thresholds is a suffix, hence a positive circuit of at most the original total size. To test a fixed first key of a suffix, freeze the NOT outputs at the complements of its address bits. Begin with the frozen answer if the final key bit is one and with one otherwise. Fold the NOT input tests backwards, using OR for a zero address bit and AND for a one. The first discrepancy decides the comparison. Each fold spends one removed gate. See [the address construction](https://github.com/amcnamara/research-complexity/blob/a41fa83254bc5a9965294b5462e5204320a6b954/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md). Empty and full suffixes are constants.

Consider $d$ forward pairs $`P_i,Z_i`$ starting with a yes law, with bridges from $`Z_i`$ to $`P_{i+1}`$. Write $`[r]_i=\min(r,i)`$. On the $i$-th forward pair sum only the first $i$ thresholds of $`R+f`$. Since

```math
[R]_{i-1}+f\ \le\ [R+f]_i\ \le\ [R]_i+f,
```

averaging over inputs and draws gives

```math
\mathbb E_{Z_i}[R]_i
\ \ge\ \mathbb E_{P_i}[R]_{i-1}+1-2\epsilon-i\delta .
```

On the preceding bridge the first $`i-1`$ thresholds of $R$ lose at most $`(i-1)\delta`$. Summing the odd numbers yields $`\mathbb E_{Z_d}[R]_d\ge d(1-2\epsilon)-d^2\delta`$. The loss is independent of the full rank range. These inequalities use pointwise correctness only after averaging over draws.

In reverse order, interchange yes and no, replace $R$ by $`J-1-R`$ and $f$ by $`1-f`$. The reversed thresholds are complements of ordinary suffixes because the new sum is $`J-(R+f)`$. The gap inequality for a complement in the reversed direction is precisely the original inequality. No NOT is purchased for these analytical complements. The new end law is the original $`P_1`$.

## One choice of the two tree words

Draw $x$ from the last no law of the left list and $y$ independently from the first yes law of the right list. Both are independent of the circuit draw.

* Run the forward calculation on the left list with right context $y$ and all graph edges zero. The correct answer is the left ballot. Its final rank is $`l=R(x,0,y)`$.
* Run the reversed calculation on the right list with left context $x$ and all edges one. The correct original answer is the right ballot. Write $`h'=R(x,1,y)`$, so the final reversed rank is $`J-1-h'`$.

The joint laws of the two fixed words agree at both endpoints. As the rank thresholds are positive, all graph keys on this face have ranks between $l$ and $`h'`$. Each drop on their subsequence crosses at least one full drop, and these intervals are disjoint in their transitions. Thus $`M\le h'-l+1`$, and

```math
[l]_d+[J-1-h']_d\le\min\{2d,J-M\}.
```

Add the two estimates and fix one pair of words by averaging. Both choices of context exposed the appropriate true branch without assuming that every draw is correct. On the resulting face every graph word still has its original pointwise success guarantee.

## Consequences and limits

* **Exact circuits.** Since $`D\le n`$, the loss $`2d^2n^{-3}`$ is less than one. For a single exact circuit a face has $`M\le J-D`$ by integrality. Even a prescribed collection of $n$ exact circuits at this price admits a common such face. Each has expected nonnegative integer shortfall at most $`1/(2n)`$ under the same face law. A union bound suffices.
* **Pointwise two thirds.** At $`\epsilon=1/3`$ a fixed face loses at least $`D/3-o(1)`$ runs in capped expectation. The cap prevents a tiny fraction of very large losses from providing all the credit.
* **Per-draw saving at higher success.** If $`\epsilon\le1/6`$, the probability on the fixed face of $`J-M\lt D/4`$ is at most $`4/9+o(1)`$ by applying Markov to $`D-\min(D,J-M)`$. Condition on its complement, an input-independent event. Error at any graph input is at most $`(1/6)/(5/9-o(1))\lt1/3`$. Every surviving draw now has $`M\le2^q-\lceil D/4\rceil`$. If this number is at most $`2^{q-1}`$ with $`q\ge1`$, the [occupied-run decoder](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-115218-hour-02.md#supervisor-test-using-the-occupied-runs) uses at most $`q-1`$ NOTs per draw, at polynomial price when $`q=O(L)`$. One can also buy all suffixes separately and use binary search on the drop count.
* **Why the initial error matters.** Take majority of three bits, with the middle bit a graph surrogate and one extra free graph bit. Choose one of the three projections uniformly. In the middle draw consume a NOT of the extra bit by AND with zero and OR with the middle bit. Its two runs both remain when the outside bits are fixed to zero and one. Each outside draw negates the other outside bit and uses the same zero wrapper. Both outside draws go from two runs to one. Full success is at least two thirds, yet conditioning on losing a run leaves success only one half. This tests the conditioning inference alone.
* **Matched comparison.** The [peer sufficient condition](https://github.com/amcnamara/research-complexity/blob/f06690c3066698cd0bfc0a2a250d3b5961efda41/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-115218-hour-02.md#supervisor-test-using-the-occupied-runs) charges the width of a particular positive seed construction to an independently supplied graph implementation. Equation (1) gives necessary room on a restriction of the actual K3 circuit, at a different seed price. It leaves the unknown minimum seed width and the full asymptotic NOT comparison open.

[FaceRuns.lean](FaceRuns.lean) checks truncation, telescoping after clearing denominators, the interval inequality and reversal arithmetic. [face_runs.py](face_runs.py) checks 592,410 subsequences, 47,988 paired rows and the conditioning example. The distributional assembly, circuit interpretation and asymptotics are hand arguments. No independent verdict on this combination or claim of priority.
