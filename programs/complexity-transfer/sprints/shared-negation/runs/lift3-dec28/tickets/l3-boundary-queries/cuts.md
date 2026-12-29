# What a physical cut has to expose

**Candidate comparison for arbitrary redesign.** Use [the same full model](boundary.md#fixed-model-and-query-rows). On $d$ marked edges allow every common choice of the two endpoint bits, with no other dependence on the pattern. Thus $2^d$ matches are positive and every off-diagonal pairing is negative. Both tests on the [shared-NOT construction](boundary.md) can be comparable without a paid fall. Across a cut of the physical gates the right comparison instead orders **all forward values upwards and all return values downwards**. This gives an alternative between sign falls and many distinct signals. Even the raw gate partition is a choice, so the conclusion must hold on every partition.

## A comparison that accounts for feedback

Consider two positive matches $P_0,P_1$. Let $X$ be the crossed negative using side $A$ of match one and side $B$ of match zero. Assign each variable input to the side supplying its value, including any extra varying raw port. Assign every other input, constant and gate to one of the two sides, arbitrarily but once. On a family of matches fix this partition before varying the patterns. Denote by $D_i$ the tuple on $P_i$ of

* actual values of the distinct sources from $A$ used on $B$,
* then **complements** of actual values of distinct sources from $B$ used on $A$.

The order reversal is for comparison only. No new gates are free. Include input wires, NOT outputs and their producers if they cross. A source sent many times counts once. There are at most $P+s$ nonconstant sources, where $s$ is the physical gate count. Fix any topological order of the $k$ actual NOTs throughout. Write the integer $T(P_i)=a_i+b_i$ by retaining just the digits of NOTs assigned to $A$ for $a_i$ and those on $B$ for $b_i$, with their original place values.

**Claim.** For this partition,

```math
 D_0\le D_1\quad\Longrightarrow\quad T(X)\gt a_1+b_0. \qquad (1)
```

In a proof evaluation only, cut each NOT output to the complement of its proposed digit from $a_1+b_0$. The reference execution of each gate on $A$ is $P_1$, that of each gate on $B$ is $P_0$. Every cut signal on $X$ dominates its value at its own reference. Raw values are correct, cut NOT outputs agree with their reference, and a crossing source's reference dominates the value expected by its consumer by the displayed order on $D$. Positive gates propagate domination. This is a single induction through the whole DAG regardless of how often signals travel back and forth.

In particular the cut answer is one and all proposed one digits have high producers. A first differing actual NOT input can only increase the proposal. If there is no difference, the circuit accepts $X$. This proves (1). Both raw bypasses and NOTs whose input producer is on the other side are covered by the same induction.

The right side of (1) need not be attained at a positive. It cannot automatically be counted as a transition of the required sign. If

```math
 T(X)\le\min(T(P_0),T(P_1)),
```

then (1) implies $a_1\lt a_0$ **and** $b_0\lt b_1$. If either fails, the lower of the two actual positive words is below $T(X)$. This charges the half-open interval from that positive word, excluded, to the negative word, included. If the two positives have identical word $w$, (1) directly gives $T(X)\gt w$.

## Counting only the forced transitions

For any fixed test inputs count falls in the increasing list of attained $2T+C$, where $C$ is the required sign. A rise from a positive to a strictly higher negative requires a fall. Disjoint half-open intervals of such rises require different falls. Conversely adjacent falls in this list give disjoint intervals, allowing a shared endpoint because of the order of the two signs at one word. Thus the number of falls is exactly the maximum packing of these intervals **when all positive-negative pairs on the test are allowed**. A subset of certified pairs gives only a lower bound. The same minimum number of integer thresholds hits the intervals by choosing the smallest remaining right endpoint and discarding the intervals it hits. See the [ordered-sign calculation](../../reports/2026-12-28-ordered-signs.md) and the [earlier interval method](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-support/rank.md) at `015a464f8935aa45d34778848a2e6b083213a95c`. Here only rises from an actual positive to an actual negative enter. A decrease on a blanked negative gives no such charge.

One useful consequence needs no terminal restriction. Let $f$ count the crossing sources varying on the $2^d$ matches. Let $k_A,k_B$ count the NOTs on the two sides. Suppose there is no positive-to-higher-negative pair on this set of matches and crosses. All $D$ are distinct. Indeed if two coincide, (1) applies in both directions, contradicting the two required strict orders on the $a$ contributions. Along any increasing chain of these records the $a$ contributions decrease strictly and the $b$ contributions increase strictly. Thus the height is at most $`h=2^{\min(k_A,k_B)}`$. It follows that

```math
 2^d\le\min\left(2^f,\ h\binom f{\lfloor f/2\rfloor}\right). \qquad (2)
```

Indeed a uniform permutation of the $f$ positions gives a maximal subset chain. Each record of weight $w$ occurs with probability $`1/\binom{f}{w}`$ while a chain contains at most $h$ records. Averaging proves (2), by the classical [Lubell count](https://doi.org/10.1016/S0021-9800(66)80035-2). The same calculation permits using the sum of the largest $h$ layers as the upper bound by filling the cheapest weights first.

With $d=\Theta(P)$ and $2^k=o(P)$, (2) implies

```math
 f\ge d+\tfrac12\log_2(d/2^k)-O(1).
```

Use $h\le\sqrt{2^k}$ and the central binomial estimate $`\binom f{\lfloor f/2\rfloor}=O(2^f/\sqrt f)`$. In particular the excess over $d$ diverges. This lower bound concerns distinct physical signals, which can include raw wires. There is room for it even at linear gate cost. At a succession of disjoint regions below a common open word, failure of (2) supplies a paid fall. Retain the actual lower-word match and test the next still-open region inside it. Word monotonicity ensures that intervals from these steps do not overlap. Different cuts on the same single step cannot be added.

## The stronger alternative on one common restriction

For a family of $M$ disjoint regions of the indicated kind, use a common compatible exterior, for instance all other rows full. Let $K=2^k$ and choose $r\ge1$. From all regions open, match at most $r$ as yet open regions at a time whenever this lowers the word. Retain all earlier matches. The process ends at a single positive $W$ with at least $M-r(K-1)$ regions still open. Indeed $T$ is nondecreasing on the input cube by its first differing digit. Every further choice on at most $r$ open regions has the word of $W$. Every crossed negative is below $W$.

Fix any such bundle and its exterior. Now (1) excludes **every** ordered pair of distinct records in either direction, since the proposed splice equals $T(W)$. Thus (2) holds with $h=1$ regardless of the distribution of NOTs or the original choice of circuit. All bundles use one $W$. For example if $K=o(P)$, choose the [owner sets](boundary.md#full-boundaries-of-growing-connected-regions) of size $t$ with $t\to\infty$ and $t=o(P/K)$. Then $M=\Theta(P/t)$ and $`r=\lfloor M/(2K)\rfloor`$ grows. Any $r$ surviving regions expose the bound with $d=\Theta(P/K)$.

## A consequence for binary producers

On a stable bundle define $b(d)$ as the least $f$ with $`\binom f{\lfloor f/2\rfloor}\ge2^d`$. There are at least $b(d)$ paths between the two sets of varying input ports in the following **undirected** incidence graph, disjoint in signal vertices. Create an operation vertex for every input and gate. For each source varying on the matches make just one signal vertex. Join it to its producing operation and every consuming operation, regardless of fan-out. Set the two terminal sets to the varying raw inputs on the two sides.

Deleting a set of signal vertices separating the terminals leaves components assignable to sides with no conflicting terminal requirements. This gives a cut of the whole physical circuit whose varying crossing sources all lie in the deleted set. All nonvarying crossings agree automatically on the matches. By the antichain result the set has size at least $b(d)$.

For completeness, split each signal vertex into an entrance and exit joined by a unit arc. Route each incidence into its entrance and from its exit using arcs of capacity larger than the total number of signals. Add a common source and sink attached to the terminal sets at this large capacity. Augment by unit paths using unused forward capacity and cancellable reverse flow until no path remains. The reachable set then has all outgoing arcs full and no incoming positive flow, so its cut equals the integral value. Cutting every unit arc suffices. Hence a minimum cut uses only unit arcs and gives a signal separator. Removing cycles and tracing the flow gives the asserted paths. This is the integral [flow and cut argument](https://www.cs.yale.edu/homes/lans/readings/routing/ford-max_flow-1956.pdf#page=1).

Each path uses a distinct physical binary gate mixing the two input sides. Some operation must have varying input ancestors on both sides, since consecutive operations share a varying signal and therefore some varying raw ancestor. Take the last such operation in a topological order among those on the path. Both incident path signals must be inputs. A path edge to its output would reach a later consumer on the path with both types of ancestors. Hence it has two distinct inputs, ruling out a NOT. Two paths could not select that same binary gate without sharing an input signal. This charges one physical gate per path **on the given bundle**. No directed paths, specified pairings or additive claims across overlapping bundles follow.

## Why the splice alone is insufficient

Consider two sets of addresses with membership bits $a_0,a_1$ and $b_0,b_1$. Test intersection by computing $z=\neg(a_0\land b_0)$ on the first side and $w=\neg(a_1\land b_1)$ on the second. Return $\neg(z\land w)$ on the second side. The two products, the conjunction and all three NOTs cost six. On the two singleton matches the forward values $a_1,z$ increase and the return value $b_0$ decreases. In the indicated NOT order the match words are binary $100$ and $010$, and both crosses have $001$. Formula (1) holds from the proposed $000$, below either actual positive. There is no paid fall on this square. Even without a fall the directional order can be strict. The common-word hypothesis of the antichain claim matters.

[Splice.lean](Splice.lean) checks the induction from wire and gate inequalities, strictness at the first differing digit and the opposite inequalities in the no-rise case. [cuts.py](cuts.py) checks exact local intersection circuits and every partition of their gates with raw inputs assigned to the two sides. It covers 22,728 partitions on six circuits, including the six-gate example, 904 ordered comparisons and both kinds of rise in (1). The circuit-to-induction correspondence, chain count, construction of the restriction and disjoint gate argument are hand proofs.
