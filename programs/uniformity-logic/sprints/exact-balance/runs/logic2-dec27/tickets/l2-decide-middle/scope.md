# Precision and decision consequences

DECIDE · [Main theorem](clock.md) · [Old questions](cluster.md) · [Decision register](../../../../../../OBLIGATIONS.md) · candidate for review

## How much of the middle has to be sparse

One can keep exactly the description and call budgets of (8)–(9) while requiring sparsity only **near the high endpoint**. Fix a rational $`0\lt\delta\lt1/16`$. In this version put

```math
 Z=2^{\lceil\delta n\rceil},\qquad c_j=2/3-j/Z\quad(0\le j\le3),
 \qquad T_*=192nZ^2 . \qquad (28)
```

Keep $`H=\{i:p_i\ge c_0\}`$ and take $A,B,S$ at the strict cuts $`c_1,c_2,c_3`$ respectively. Only require $`|S|\le N^\kappa`$ for this last cut. Use the successive high and low endpoints $`(c_{j-1},c_j)`$ for names, flags and residuals respectively. Use the midpoint times $`T_*`$ as the minimum count in each case. These are integers.

**Claim.** On every large qualifying block the output obeys

```math
 \{i:p_i\ge2/3\}\subseteq O\subseteq\{i:p_i\gt2/3-3/Z\}. \qquad (29)
```

Indeed the deviation at either forced end is $`1/(2Z)`$ in fraction. In [the same count calculation](clock.md#amplifying-three-comparisons-on-the-same-word) the independent error is at most $`e^{-T_*/(16Z^2)}=e^{-12n}`$. The dependent-count correction is

```math
 O(T_*^8/N^2)=O(n^8N^{16\delta-2})=o(1/N) . \qquad (30)
```

For the walk parameters with $`T_*`$ in place of $`T_0`$, we have $`B_0^2=O(n^2N^{4\delta})=o(N)`$. The stride range is integral eventually and the seed bill still fits $`4N`$. All counters have $`O(n)`$ bits and $\delta$ is fixed. The replay term in (19) now costs $`N^{9/8+2\delta}(\log N)^{O(1)}=o(N^{3/2})`$. Every other term in (13)–(19) is unchanged. Only a fixed routine computing (28) replaces the previous threshold routine. No additional table or observation of the source is given to the outer procedure.

Thus the common event (11) still holds and the finite proof gives (29) for every legal filling of unforced replies. Eventually $`c_3\ge1/3`$, so this also covers the original promise. For instance one may have a linear number of fractions at one half and still apply (29). Those fractions alone would violate the original sparsity cap. This is a sufficient precision range. The estimate (30) loses its power margin at equality. A block with too many high labels or too many labels immediately below the high endpoint remains outside this assertion.

## Short lists and the receiving decision

**Prior recorded before the comparison.** I expected short lists on their own to fail with diffuse backgrounds. There are two different questions here.

* For a fixed number $k$ of independent samples, the [short-list condition](https://github.com/amcnamara/research-complexity/blob/71dfafd4de829a96d902fc59f9016a7254531b32/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/lists.md#a-sufficient-condition-directly-on-independent-draws) asks for a positive chance of a bounded list. Even with $`S=\varnothing`$ in (1) this need not hold. In the [earlier independent-bit control](https://github.com/amcnamara/research-complexity/blob/71dfafd4de829a96d902fc59f9016a7254531b32/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/lists.md), replace a single fair bit by testing that the last two prefix bits are both zero. At every even length these pairs are disjoint across lengths on a common word. Every fraction is $`1/4`$, yet the number passing even unanimity on the even lengths has law $`\mathrm{Bin}(N/2,4^{-k})`$. For fixed $k$ it exceeds any fixed cap with probability tending to one, by variance. Counting to the first blank and remembering two letters is a fixed linear-time source. Here the growing trial count in (10) suppresses all such low labels together.
* **MODIFY** the prior for a cap on the actual number above the low endpoint. **RETAIN** the [decreasing markers in the supervisor alignment](https://github.com/amcnamara/research-complexity/blob/0e3d7020e0f907e9dfc1036e0691dde3f173a055/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/2026-12-28-042607-alignment.md#what-changed) at the finite level for SYNTH. At cap $K$, a last positive at $t$ and the next negative squeeze the count to exactly $t$ throughout the indicated intervening band. For the last marker use the original cap, and in the absence of any positive use the first negative to exclude highs. This differs from assuming a short empirical list for fixed samples. The next test for that route is the paid joint witness and uniform guarantee over moving tables. The present proof uses the simultaneous premise and tests at most two lengths per alternative. It does not supply a transfer from per-table vanishing error.

## What the graph decision would require

The [exact image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) and [its independent review](https://github.com/amcnamara/research-complexity/blob/71dfafd4de829a96d902fc59f9016a7254531b32/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) concern one graph at one positive size, degree at most three and exactly half its singleton markings successful. Under the stated compiler, an integer with canonical binary numeral $1y$ gives an index $j$ whose proposed graph size is

```math
 X(j)=2c(2j+4+(j+2)^r)^2 \quad (j\ge1) . \qquad (31)
```

Here $c,r$ are fixed positive compiler and timer constants. A yes answer at this size requires a legal accepting computation for the **particular** decoded input $y$, with invalid encodings rejected. A promised fraction at a length does not specify which words accept. Even a single accepted word can lie in a low fraction. The [prefix-to-shell implication](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) also charges an exponent loss. Its existential choice of positive exponents alone does not give the numerical simultaneous premise (8).

Two controls keep the result separate from a necessary cost of graph decision.

1. On the arithmetic support $`2c(t+1)^2`$ for all integers $`t\ge0`$, test divisibility by $`2c`$ and whether the quotient is a positive square. Reject zero. This costs polynomial unary time, without a graph. As a length predicate on words it can count to the end and use integer arithmetic in $`O(i(\log(i+2))^{O(1)})`$ ticks. It fits the source clock eventually and has only $`O(\sqrt N)`$ yes lengths in the block.
2. Even the [two sources that confuse the old questions](cluster.md#realizability-and-the-single-simultaneous-procedure) are easy on their own part of the complete image. Invert (31) by binary search on positive indices through the supplied size, testing equality and retaining leading payload zeros when stripping the initial one. Check the literal frame. On the restricted family of those deterministic tables, execute their length arithmetic and prefix comparison, respecting the decoded transition bound. Equivalently run that fixed deterministic table until it stops or reaches the bound. The construction halts in polynomial time in the word length even without a deadline. Counting the smaller number of transitions against the given binary clock has polynomial cost in the payload length. These inputs thus admit direct decisions in polynomial time in the binary size length, apart from reading a unary presentation when one is supplied.

The representation by old reports loses a decision bit even on this easy family. The three calibrated levels remove that particular loss in the sparse gap problem. No cost lower bound for arbitrary deciders or polynomial unary algorithm for the entire complete spectrum follows. The decision obligation remains open.
