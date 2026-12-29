# Reusing the original producers when the packing is small

Keep [the fixed model and both packing conventions](packing.md). For the full-host statements the single-block converse uses exactly the original full closures. Given a circuit with $u$ binary gates and $k$ NOTs, let $b$ count distinct binary gates having a NOT ancestor and a NOT descendant. Every use of a shared producer is supplied from the same copy within its evaluation. All comparisons below are on the **original** circuit until a new circuit is explicitly constructed.

## Two conversions

Write $D$ for one of $`D_{\min},D_{\rm win}`$, $`r=\lceil\log_2(D+1)\rceil`$ and $`R=2^r`$. The decision on the same domain admits a circuit with $r$ NOTs and at most

```math
 u+rb+8(k+1)(R+r+1)+
 \begin{cases}
 (D+1)B_0 & \text{minimum},\\[0pt]
 B_0 & \text{highest or any winner}
 \end{cases}                                                    \qquad (4)
```

total physical gates. A smaller **joint** price for the positive tests replaces the last term. For an input cube already hard at $`B_0`$ there is at least one interval. The argument also handles the empty case by a single positive test whenever that is the reason the packing vanishes.

For minima choose the bins of (2). For winners cut at a minimum hitting set of (3), ignoring negatives below $`h_0`$. Each bin has every remaining negative at or below every positive. Otherwise their inversion contains a (3) within that bin. Use exactly one positive filter $T$ for the earlier negatives. This is where the strongest-winner proof uses less than one positive test per bin.

The new actual input word is the binary index of the bin of $p$, starting at zero. Pad unused leaves of the tree on the right. At each depth compare $p$ against the first label of the right child for the active node. If that child is entirely padding, use the answer zero. Negate the answer once to get the other rail and generate both child flags. The flags are one-hot by induction. In the minimum case return the gated OR of the tests (2), one per bin. In the winner case choose a pivot in each bin at least every remaining negative label and at most every positive label there. With a missing side take the appropriate endpoint. Return $T$ AND the backward guard at the active pivot. It rejects the early negatives by $T$ and ties are correct by the guard. The new decision can differ from the old one off the required domain.

## Actual lookup and replay cost

For each threshold or pivot requested by a node use two rails of each guessed digit. These are ORs over the active flags at that depth, by fixed lookup. In one pass cut the old NOTs and supply the complement rails throughout. Let $`c_i`$ be the computed producer at old position $i$ in that pass and $`v_i`$ the complemented guess. Replace the tail, in reverse order, by

```math
 (c_i\land v_i)\lor((c_i\lor v_i)\land\text{tail}).
```

On an opposite pair the tail passes. At the first equal pair the guessed and actual digits disagree, $`c_i`$ is correct and that equal pair forces the comparison independently of later values. Start the tail at one for weak comparison with a threshold, and at the cut circuit output for a pivot. Thus the dynamic lookup works even though its flags depend on earlier physical evaluations. This uses the [ordered replay](../l3-cert/shift.md#building-the-digits-and-the-final-guard) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c` with fixed bin boundaries and no second changing index.

There are $r$ digit passes and at most one final pass. Binary gates without NOT ancestors are shared once. Only the $b$ gates between old NOTs can need copies during the digit passes. Final-output computations outside these cones cost at most one copy each. Hence $u+rb$ suffices. Across all lookups at most $k(2R-1)$ flag occurrences are needed for the rails, since each node supplies exactly one polarity per digit. Real-child masks cost at most $R-1$ flag occurrences and $r$ ANDs. Folds use at most $4k(r+1)$ gates. Child flags use at most $2(R-1)$ ANDs. The bin outputs cost at most $2R+1$ gates, and $r$ physical NOTs are counted. Their sum fits the displayed allowance. All work on masks, thresholds and gates is deterministic. No circuit receives the precomputed labels of its **current** input.

## Consequence for arbitrary decisions

Take $`B_0=P^8`$ and $`k\le\lceil\ell\rceil`$, hence $`K\le 2P`$. This includes the cheapest candidates at the stated cap. At the literal cap use (4) with the true positive-test prices. Without additional room the winner conversion costs $`O(P^8\ell)`$, inside every fixed degree above eight eventually. The minimum conversion costs $`O(P^8\ell+(D+1)P^8)`$, inside every fixed degree above nine eventually. For $D=o(P)$ it fits $`P^9`$ eventually. No exponent grows with the proposed saving.

For example, write $`K_a(P)`$ for the full minimum NOT count at size $`P^a`$. For each fixed $`\epsilon\gt0`$,

```math
 2^{K_{8+\epsilon}(P)-1}\lt D_{\rm win}+1\le 2^k,\qquad
 2^{K_{9+\epsilon}(P)-1}\lt D_{\min}+1\le 2^k.                  \qquad (5)
```

Here the **lower** inequalities require the full family of tasks in [the characterization](packing.md), not merely the hard products observed in one experiment. They follow by applying (4) to the full host. The upper inequalities use only disjointness. Conversely, forcing $`D+1=\Omega(P/\sqrt\ell)`$ or $`\Omega(P)`$ on every candidate proves the respective lower target at eight. A factor $`g\to\infty`$ over $`P/\ell`$ adds $`\log_2 g`$ to the lower estimate. Any one circuit with packing $`O(P/\sqrt\ell)`$ or $`O(P/\ell)`$ on the full family instead gives the corresponding upper count $`\ell-L/2+O(1)`$ or $`\ell-L+O(1)`$ at the stated conversion price. In particular, **compressing the certified union for every possible hard task at the endpoint order would give an unrestricted upper breakthrough at a fixed degree**. The same implications hold along a subsequence. There is no unconditional improvement of either full bound here.

The distinction from the [two-count interval calculation](../l3-score-cuts/scores.md) and [the corresponding minimum](../l3-active-fraction/order.md) is the experiment that generates the intervals. Their decoder sees prescribed counts. Here the original separator can use every raw input, and we count actual hard comparisons after arbitrary changes of the product. Greedy interval hitting and the ordered-sign count themselves are prior tools.
