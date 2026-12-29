# A single signed search for a grid of windows

The [rectangular bound](rectangle.md) counts only $`O(P/\ell)`$ changes, but the circuit can use a quadratic number of different cells. Here is the missing selector for that grid. The argument uses an order on the **whole grid** computed from signed data. A small number of changes on an unknown input path alone would not give this construction.

At each of $J$ selected detector weights, give the following guarantees in addition to all reviewed agreements. One raw-input decision is correct on the two closures where **any** of these tests decides. All the tests are internal.

* The tree or [balanced short record](balanced.md#what-the-observer-and-a-signed-selector-receive) decides, including when its two bounds agree without the distance hypothesis.
* The [rectangle](rectangle.md#the-terminal-and-induction) decides. In particular this covers all individually independent masks under its two generalized support conditions. A separate instance with the second side empty covers the corresponding one-space condition.
* The [activated short record](routing.md#a-common-escape-at-the-logarithmic-scale) decides at its one matched internal count, including **every** payload mask of the hidden hard ranks. No estimate on their probability is required.

For $`1\le J=O(\sqrt\ell)`$ the cost for the restricted decision, or for a pair of bounds detecting the remaining residual, is

```math
 \ell-L+\log_2 J+O(1)\ \text{NOTs},\qquad O(P^{31/4})\ \text{total gates}.
```

This gives an unbounded saving at a fixed degree, at the endpoint for bounded $J$ and at least halfway for $`J=O(\sqrt\ell)`$, on the indicated restriction at every sufficiently large order. It leaves slack at the literal eighth power. In particular an attack via the **whole** hidden rank family at a common data weight would fail even against actual shared NOT producers. The simultaneous height bound across arbitrary detector data in [the full observer](routing.md#a-common-escape-at-the-logarithmic-scale) remains a different conclusion.

## Height on every path of rank pairs

Work at signed data for one detector weight. Fix those data for now. Use the live gate of the rectangle circuit. With live lists, the two counts $`r_1,r_2`$ of pairs increase. Form the grid from zero up to both side lengths, including combinations that might never arise from common input ports. At each point use its cell label in the [schedule](rectangle.md#schedule).

* If a slack has fallen below $`-1`$, use one final overflow cell with no coverage.
* For small total slack use just the exact total rank. For large total slack use the total level and the two side window labels at that level. Distinguish different types of cells.

On **any** increasing path of unit steps in this whole grid the cell changes $`O(P/\ell)`$ times. Indeed until overflow all slacks are at least $`-1`$. The [level count](rectangle.md#charging-changes-along-one-path) uses only their numerical decrements. For clarity, a step on side $i$ lowers $`\min(s_i,s)`$ by one, and a step on the other side never increases it. Thus at level $`b_i=j`$ at most $`P/2^j+1`$ such steps occur. The level changes on both sides together and in total number $`O(1+\log\ell)`$. In one segment of fixed levels each group of $`x_i`$ steps on side $i$ crosses $`O(1+x_i(j+12)/\ell)`$ windows there, irrespective of intervening steps on the other side. Sum the convergent series of $`(j+12)/2^j`$. The side and total small ranges each add $`O(1+P/\ell)`$ steps and overflow adds at most one change. This proof uses neither support condition and never presumes that every prefix set is independent.

For each grid point $v$ let $`c(v)`$ be the largest number of changes on a path from the origin to $v$. Set $`c(0)=0`$ and compute by taking the maximum, over immediate predecessors, of their counts plus the flag that the cell changed. This is a signed computation **on the recovered detector data alone**. In particular for $`v\le z`$,

```math
 c(v)\le c(z),\qquad
 c(v)=c(z)\ \Longrightarrow\ \mathrm{cell}(v)=\mathrm{cell}(z).
 \qquad (1)
```

Append any path from $v$ to $z$ to a maximizing path. Different endpoint cells would cost at least one change. The count need not be constant throughout a cell.

## Recovering all answer flags

For a cell $R$ use a fixed constant number $a$ of positive bits $`A_{R,i}`$ computed by the rectangle circuit. They include the lower and upper answers for its at most two local questions and any exterior guard bits required. On overflow or a disabled data branch use zeros, with coverage separately denied. Use the **same wires** at every point of a cell, for example both anchor ORs of that cell. The exact-total case uses the entire fixed-rank calculation. These are positive functions of the lists with signed data; we trust their semantics only on the matching cell.

Let $z$ be the actual grid point. Give unary thresholds of

```math
 Y=(a+1)c(z)+\sum_{i=1}^a A_{\mathrm{cell}(z),i}.
 \qquad (2)
```

For a threshold, OR over the whole grid, requiring $`z\ge v`$ by two positive count thresholds and requiring that (2) evaluated with the label and count at $v$ reaches the desired value. Use the actual list wires for the answer bits even on an incorrect guess. If $`c(v)\lt c(z)`$, these bits cannot overcome the radix. If equal, (1) gives precisely the actual wires. The actual point occurs in the OR. Thus all thresholds are positive and exact at once. On a nonlive input mask all thresholds to zero and report the live bit separately.

Given equality to $Y$ and live input, use the quotient in (2) to identify the cell. OR the gates $`[z\ge v]`$ over points of a requested label having that quotient. Again (1) proves this exact even for nonrectangular intersections with a total level. An OR over other labels supplies the opposite test. Route the $a$ answer bits for this label. The remainder of $Y$ gives their sum, so omitted-bit thresholds give their other signs. The label tells when to declare overflow. All operations following equality use positive gates and constants.

Computing all counts, comparisons and cell labels by ordinary tables costs at most $`O(P^5)`$ gates per detector slice. For example there are $`O(P^2)`$ points, at most $`O(P^2)`$ labels and $`O(P)`$ count thresholds. Each predecessor comparison uses the cell data, independent of the actual pair counts. The answer circuits are shared, including every terminal decision, and their total across all detector weights already fits [the rectangular price](rectangle.md#one-joint-cost).

## One total and a residual

At each selected weight use the two bracketing detector bits and the following short lists, each of length $`O(1+P/\ell)`$. Clip each internal bit to this detector weight as in [the data construction](../l3-dependent-switches/laws.md#implementation-and-scope). All selections by data use their recovered two signs at equality.

1. Give the rectangle thresholds and live flag, also for the extra empty-side instance applied directly to the initial binary projection. Empty projections or dead lists have definite negative answers. If the data do not supply a binary projection or the particular test is inapplicable, the corresponding slot declares no coverage, unless a separate exact guard already decides.
2. Give the [packed short record](balanced.md#what-the-observer-and-a-signed-selector-receive) and the tree guard where applicable. Include no long fallback vectors.
3. For the hidden-rank test give the live bit, the two brackets on the chosen internal count of pairs in encoded blocks and the packed short record clipped to this count and live input. The signs of all the encoded lists on a live match are available **before** the search by omitted-flag counts at their given total size. The decoded data there specify the new decomposition and its slot packing. They can be used again after the search. On a live mismatch give no coverage from this test. This costs one extra balanced circuit per slice and needs none of the replicated old payload masks of the full observation.

Include the reviewed raw weight quotient thresholds **once**, as in [the common selector](../l3-dependent-switches/refine.md#one-monotone-score) at `ffaa5b465627671d3302e976da40e021897242e5`. There are $`O((1+J)P/\ell)`$ monotone bits altogether. Search their sum by one complement of the aggregate next comparison per level. The indicators of the total give both signs of every stored bit by counting all other bits. Recover the original pair and the applicable tests. Positive gates using the recovered signs can check the joint part-bit space, read all guards and detect disagreements. An exact answer from any applicable test is valid on the two closures. Use a fixed priority in case of ties. All omitted counts and final signed-data operations fit within the stated cost. This includes computing both signs by dual gates wherever both signs of inputs were already supplied.

Let $A$ indicate covered acceptance, $E$ absence of any coverage and use the reviewed outputs $`F_-,F_+`$. Output the two bits

```math
 F'_-= F_-\lor(F_+\land A),\qquad
 F'_+= F_+\land(A\lor E).
```

Either decides on every promised input outside $`Z\cap E`$. A raw circuit $G$ correct there completes the answer by $`F'_-\lor(F'_+\land G)`$. With $u$ binary gates and $`k\le\lceil\ell\rceil`$ NOTs of $G$, take $h$ the maximum of $k$ and the selector depth. By [the reviewed scan](../l3-review-residual/review.md#a-forward-scan-and-a-count-by-layer) through `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` and [the substitution argument](../l3-dependent-switches/refine.md#one-monotone-score), this costs

```math
 h+3\ \text{NOTs},\qquad
 (2\lceil\log_2(h+1)\rceil+3)u+O(P^{31/4})\ \text{gates}.
```

The scan needs only the positive thresholds of a score below $`2^h=O(P)`$ and its final equality indicators. The new data selectors are downstream of those equalities or already charged independent positive circuits. Thus $`u=o(P^8/L)`$ still suffices. This application of the scan is a derivation here. The review addressed the original quotient. The raw circuit for the remaining disagreements is still missing.
