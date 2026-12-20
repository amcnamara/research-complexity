# A fixed-TV separation uniform over all site permutations

RANK · `j20-rank-free-order` · 20 December 2026 · start `5aaebf441`. Candidate hand proof. Independent verification of the order extension and priority open.

## Claim and price of order freedom

For an unbounded sequence of lengths $N$ there are binary probability laws $`P_N`$ with **bounded real local purification bond** in their supplied order for which

```math
 \inf_{\pi,\phi}\mathrm{TV}\bigl(P_N,|\phi\circ\pi|^2\bigr)
 \longrightarrow 1,\qquad
 \mathrm{bond}(\phi)\le 2^{a(\log_2 N)^{1/6}}
 \qquad (1)
```

for some absolute $`a\gt0`$. The infimum allows every permutation of the labelled bits and every normalized open-boundary complex scalar tensor train in that order. In particular the lower bound holds at fixed whole-word TV $`1/8`$. The order and cores may depend on the law and horizon, with arbitrary precision and phases. The order is chosen once for the law. It cannot depend on the emitted bits or on a free external random label. The source's visible selectors count as binary sites, and all internal coordinates spanning sites count toward its bond. A discarded local flag denotes a sum of squares over that flag.

This changes the order guarantee of [the repeated local flag result](j20-rank-fixed-puri.md) `a4489ee50`, [independently checked](j20-check-fixed-puri.md) `49fb89823`. It uses a different source with a polynomial increase of each block's length and a larger **constant** bond. It does not assert permutation robustness of the unmodified source.

The obstruction is that a competing order can interleave two long runs. It can separate only a few adjacent pairs at each of its cuts while an interval in the source has many fragments in the competing order. We test adjacency first. If this test is too weak by itself, a choice of intervals from a polynomial number of slots exposes a hard subproblem. The source randomizes this choice independently of the proposal. We account for its small probability, including when the proposed train gives the choice zero mass.

## Exact premise from the ordered result

Use the parameters and block of [equations (2)–(5) there](j20-rank-fixed-puri.md#binary-block-tolerance-and-repetition),

```math
 \begin{aligned}
 T&=100000,\quad m=2^{k^4},\quad C=10^7 k((T+1)k+2),\\[0pt]
 b&=C k^4,\quad L=36b,\quad d=2^{k-2},\quad\epsilon=m^{-C}.
 \end{aligned}
 \qquad (2)
```

A rotation occupies $L$ bits. There are $k$ layers. In each layer the original order comprises one probe rotation $G$, then $`T+1`$ rotations $`g_T,\ldots,g_0`$. The ordered law on these coordinates is called $`P_{\rm rot}`$. It has a real purified train of width at most 72 with binary flags. A **segment** is the list of all bits of $`g_j,\ldots,g_0`$ of a single layer for $`0\le j\le T`$.

We need the following version of its block assertion.

> If every segment is a contiguous interval of a proposed order, then a width-$`d`$ train with a terminal vector in $`\mathbb C^d`$ cannot give a normalized squared-norm law within TV $`\epsilon`$ of $`P_{\rm rot}`$ once $k$ is sufficiently large.

For clarity, the impossibility holds for each sufficiently large $k$, uniformly over such orders. To verify the premise, the only amplitude restriction used after (6) in [the interpolation proof](j20-rank-fixed-puri.md#simultaneous-interpolation-on-good-inputs) is dimension at most $`d^2`$ for the span of functions on all complementary inputs **and the output coordinate** as the segment inputs vary. For a contiguous segment expand its two bounding bond indices, using the terminal index if it touches the right end, and a scalar at the left boundary if needed. This gives that bound for every required segment. Permuting bits inside a rotation merely permutes the indexing of these functions. The determinant bases interpolate the actual vectors as functions of all remaining sites. Restricting a basis function at the next rotation uses containment of consecutive segments, irrespective of which side is extended. The good-input tests, smooth moments, probes and simultaneous replacement in (6)–(15) there refer to the original **labels** and the same error on the full vector norm. They require no other train factorization or order property. In particular a reversal of an entire rotation list, arbitrary interlayer order and an independently located $G$ are permitted. The cross Gram test from [SYNTH](j20-synth-path-stability.md) `cf7d43b6d` is unchanged.

## A copy with three choices

Let
```math
 H=2k,\qquad q=(T+1)^2,\qquad R=H q,\qquad
 M=2H(4k+1)R^2 .
 \qquad (3)
```

Use $H$ ordered groups, a probe group and a list group in each layer. Each group has $M$ slots of $L$ payload bits each. Put a visible selection bit immediately before each slot. There are also two initial visible bits encoding one of three choices of equal probability. The initial bits and selection bits are called controls. Number the $`HML`$ payload positions alone in original order.

* In the signal choice, uniformly and independently per group select one slot in each probe group and $`T+1`$ slots in each list group. Mark the selected slots by ones, the rest by zeros. Put $`P_{\rm rot}`$ on the selected slots in their original order. Unselected payload bits are zero.
* In the first check choice, set all selection bits to zero. At the adjacent payload pairs starting at odd positions, independently place two copies of a fair bit. Any unpaired bit is zero.
* The second check choice has the same rule starting at even positions.

Together the checks include every adjacent payload pair. Repeat independent copies $`J=m^{6C}`$ times, in order. Thus

```math
 N=J\big(2+HM(L+1)\big),\qquad
 \log_2 N=6Ck^4+O(\log k)=\Theta(k^6).
 \qquad (4)
```

**Source cost.** For the signal branch keep the bond of the original train, the selected count in the current group up to $`T+1`$ and a bit recording whether the current slot was selected. At the selection site increment the count on one, discarding invalid counts, and set the bit. On selected payload sites apply the original core indexed by that count and the position within the slot. Otherwise require zero, use the identity and set any local flag to a fixed value. Enforce the final count and reset at group boundaries. The count and bit are determined by the visible word, so amplitudes for a fixed word use just that sequence of counter states. A group factor $`\binom Mj^{-1/2}`$ with required count $j$ gives the stated uniform selection law, since the selected train has squared norm one for every valid pattern. The convention for selecting the next core uses only the visible count and the supplied clock. Each check can keep one binary bond for an unfinished pair across any intervening selection sites, with amplitude $`1/\sqrt2`$ at each fair draw and equality required at its partner. Direct sum gated by the two initial bits with amplitude factor $`1/\sqrt3`$ gives the mixture. For example a bound of $`144(T+2)+8`$ covers the signal, both checks and the initial bit positions. Copies join by scalar boundaries. No uncharged choices are retained.

## Two affinity bounds

Write $`\mathcal A(P,Q)=\sum_w\sqrt{P(w)Q(w)}`$. TV is at least $`1-\mathcal A`$ and at most $`\sqrt{1-\mathcal A^2}`$ by the minimum and by Cauchy–Schwarz respectively. On fixing any exterior coordinates $c$,

```math
 \mathcal A(P,Q)^2
 \le\mathbb E_{c\sim P}\big[\mathcal A(P(\cdot\mid c),Q(\cdot\mid c))^2\big].
 \qquad (5)
```

This follows by splitting the sum by exterior word and applying Cauchy–Schwarz with the square roots of the candidate exterior masses. Take the integrand zero on missing candidate cells. Fixing a word on any sites under the scalar train leaves, after normalization, a scalar train of the same width in induced order by contraction of the fixed matrices. In particular conditioning in (5) need not be on an initial prefix.

At a cut, let $B$ be the matrix of entrywise square roots of the target probabilities, and $A$ the matrix of normalized candidate amplitudes. A terminal-vector index, if present, is grouped into the columns of $A$. Write $j$ for the column word, $`\eta`$ for that index. If the rank is at most $d$, take a singular value expansion with left and right unit vectors $`u_l,v_l`$. Then

```math
 \mathcal A(P,Q)
 =\sum_{i,j} B_{ij}\|A_{i,j,\cdot}\|_2
 \le\sum_l s_l\sum_{i,j}B_{ij}|u_l(i)|\,\|v_l(j,\cdot)\|_2
 \le\sqrt d\|B\|_{\mathrm{op}} .
 \qquad (6)
```

Here $`\sum_l s_l^2=1`$ and taking the block norms of a unit vector gives a unit vector. Each independent fair copied pair crossing this cut contributes a factor $`1/\sqrt2`$ to $`\|B\|_{\mathrm{op}}`$, since its matrix is $`I/\sqrt2`$ and independent factors tensorize up to permutations. The remaining normalized factor has operator norm at most one by its Frobenius norm. This does not require a rank bound on the entrywise modulus of $A$.


## Every internal order has a test of adequate probability

Fix any order of one copy's payload bits. For a prefix of this order count the adjacent pairs in the **original** payload sequence with exactly one member in the prefix.

If some count exceeds $`4k`$, one check puts more than $`2k`$ independent fair copied pairs across this cut. For that control choice the squared affinity of any width-$`d`$ proposal with a terminal vector of size at most $d$ is at most $`d2^{-2k}\le 1-\epsilon^2`$ by (6).

Otherwise take the closed interval from first to last payload bit of each slot in the proposed order. At most $`4k`$ such intervals can meet any gap between letters. Each slot meeting it contains both visited and unvisited bits and hence has a distinct internal adjacency split by the gap. The interval intersection graph has at most $`HM(4k+1)`$ edges. Charge a pair to its later left endpoint. All earlier intersecting intervals meet the gap just before that endpoint since endpoints of distinct slots are distinct.

Choose $R$ distinct slots uniformly per group, independently across groups. For each pair the probability both were chosen is at most $`(R/M)^2`$, including pairs in the same group. The expected number of intersecting chosen intervals is at most

```math
 HM(4k+1)(R/M)^2=1/2 .
```

Thus there are $R$ slots from each group, all pairwise disjoint as intervals in the proposal order.

Scan these intervals left to right until one group reaches $q$ occurrences. Retain those $q$ and delete this whole scanned prefix and all remaining occurrences of that group. Repeat with the remaining groups. Any unchosen group loses at most $`q-1`$ occurrences per scan, so it has at least $`R-(H-1)(q-1)\ge q`$ when needed. Consequently after deleting unused slots we have one consecutive run of $q$ slots per group, in some order of the groups.

Take any one such slot for each probe. For each list group, the sequence of original slot indices across its run contains a monotone subsequence of length $`T+1`$. Indeed, if there is none then the lengths of the longest increasing and decreasing subsequences ending at a position give distinct ordered pairs in $`\{1,\ldots,T\}^2`$, fewer than $q$. Use those $`T+1`$ slots as the selected list, with labels assigned in original order. Now every segment in the block assertion is contiguous in the induced order on selected slots. Monotonicity covers both orientations. Disjointness of the intervals keeps even the internally scrambled bits of one slot together after the deletions.

This specific signal mask is one of the target control outcomes. Its unselected bits are deterministic under the target. We can condition on their zero values by (5), preserving the width and the terminal dimension. The block assertion then bounds the original conditional squared affinity by $`1-\epsilon^2`$. In either case, at least the following probability of the controls gives this bound against **every** admissible terminal-vector law in the fixed payload order,

```math
 p=\frac{1}{3 M^k \binom{M}{T+1}^{k}}
 \ge \frac{1}{3}M^{-(T+2)k}.
 \qquad (7)
```

Call those controls successful. The particular control test depends on the proposed order only. The source includes every possible test in advance.

## Across copies

Fix the proposed permutation of **all** bits. First condition on all controls by (5). The target payload law for fixed controls is a product over copies and the conditional candidate is still scalar in the induced order. The latter order is fixed independently of the controls. Take the span interval of each copy's payload in this order. Either at least $`\sqrt J`$ copy intervals are disjoint, or some cut splits at least $`\sqrt J`$ copies. Indeed greedily select the earliest finishing interval and remove all remaining intervals containing its right endpoint. They cross the gap just before it, since each contains at least two letters and all endpoints are distinct. This is the dichotomy used in [the earlier fixed-width check](j20-rank-born-tv.md#allowing-the-proposal-to-permute-all-sites).

**Many split copies.** At the chosen cut, in each split copy at least one original adjacency crosses. Independently with probability at least $`1/3`$ the controls select a check that puts a fair copied pair there. If $`B_*`$ checks succeed, (6) bounds squared conditional affinity by $`d\,2^{-B_*}`$. The remaining factors, including entire signal copies, have operator norm at most one. Equations (5) and independence therefore bound squared full affinity by

```math
 d(5/6)^{\sqrt J}.
 \qquad (8)
```

**Many disjoint copies.** Keep a predetermined disjoint subcollection of size at least $`\sqrt J`$. For fixed controls use (5) once more to fix all payloads outside it. Under the target the retained payloads are independent and unchanged. The scalar proposal now runs through the retained copies consecutively. Given a preceding history of positive proposal mass, each remaining copy's conditional law after summing out future copies has a width-$`d`$ representation with a terminal vector of dimension at most $d$. The incoming vector is fixed. For the outgoing vector $v$ the summed probability is proportional to $`v^*Ev`$ for a positive semidefinite matrix $E$ obtained by contracting all future words. Absorb its positive square root and a scalar normalization at the last site, also when $E$ is singular.

If $`S_*`$ controls in the retained copies are successful in the sense of (7), summing the affinity from the last retained copy backwards bounds squared conditional affinity by $`(1-\epsilon^2)^{S_*}`$. The estimate holds for every exterior word and null histories contribute zero. It is uniform in the prefix, so it survives summing over earlier histories. Averaging (5) over the independent controls gives

```math
 \mathcal A(P_N,Q)^2\le(1-p\epsilon^2)^{\sqrt J}
 \le\exp(-p\,m^C).
 \qquad (9)
```

This accounts for the small chance of a particular signal mask without a lower bound on its candidate probability. Since $`-\log p=O_T(k\log k)`$ while $`\log(m^C)=\Theta(k^6)`$, both (8) and (9) tend to zero uniformly. Equations (2) and (4) give (1).


## Scope, reuse and checks

**Why direct inversion fails.** With $`2n`$ payloads, an order alternating the first and second halves, in increasing order within each, has at most three split adjacencies at any prefix. The first half alone occupies $n$ fragments in that order. The extraction only asks for a scarce subset of complete rotation slots. It does not treat the two directions of the cutwidth bound as interchangeable. Testing only one global header would yield just a constant contraction by this argument. Here using independent controls per copy makes the affinity bound uniform and vanishing.

**Comparison.** [Glasser et al., extended NeurIPS 2019 version, Table 3 and Section 4](https://arxiv.org/pdf/1907.03741v2#page=7) compare widths of tensor representations and ask about approximation. Equation (1) lets the competing scalar model optimize its order at no charge. [Florido-Llinàs et al., arXiv v2 Definition 1](https://arxiv.org/pdf/2410.19541v2#page=3) ask for MPS approximations to a supplied pure state under every permutation. [Their Proposition 2](https://arxiv.org/pdf/2410.19541v2#page=5) addresses translationally invariant families with a fixed normal tensor. Here even **one** successful order for the probability law would violate the conclusion, and every word phase may be chosen by the competitor. The source is time dependent. The [earlier arbitrary-order obstruction](j20-check-born-tv.md) `46b49598f` excludes fixed width, using a fixed gap on every split of an offending block. The present split test uses independent fair copied pairs instead, without needing a quantitative lower bound on the dependence of every original bit. The result does not cover adaptive ordering or mixtures of proposals using an external list of permutations. No priority claim is made.

**Exposure and verification.** At assignment I knew the ordered result, the earlier arbitrary-order check and the adjacent-pair suggestion. The adverse interleaving, slot selection and conditional tests were recorded on the ticket. [Python](j20-rank-free-order.py) checks all 40320 orders of four two-letter intervals, six slot extractions on 132192 positions including reversal, batch shuffling and eight-way interleaving, a high-crossing control, 45 complex terminal-vector bounds and eight exact averages over the headers. Replay with `python3.13 -B metrics/information-dec20b/j20-rank-free-order.py` using NumPy. [Lean](j20-rank-free-order.lean) checks the internal adjacency lemma, sampling without replacement inequality after clearing denominators, remaining quota and one-pair discount. Use Lean 4.19.0 and the repository Mathlib path with `--trust=0 -DwarningAsError=true`. The four printed declarations use standard axioms. The reduction to the prior block, slot construction, interval extraction and affinity argument are by hand. The estimates are asymptotic with very large absolute constants, with no claim of a polynomial lower bound.
