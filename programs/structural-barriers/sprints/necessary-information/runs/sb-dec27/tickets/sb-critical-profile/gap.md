# A smaller gap survives the same observations

At the order in the question there is a single full profile with two members whose optimal movements are $`\Theta(m)`$ and $`\Theta(m\log a)`$. Both have paid gate complexity $`\Theta(m)`$. Thus the [upper bound](kernel.md) rules out the proposed order-$`ma`$ separation, while an unbounded ratio is possible.

More generally take $`m=2^a`$, $`w=a^2`$, $`k=\lfloor a/2-\Delta\rfloor`$ and
```math
 \sqrt{a\log_2 a}\le\Delta\le(1/2-\kappa)a,
 \qquad r=\lfloor\Delta^2/a\rfloor
```
for any fixed $`0\lt\kappa\lt1/2`$. The larger optimum in this construction is $`\Theta(mr)`$. Every fixed deterministic control is subject to the lower bound eventually, with constants allowed to depend on its alphabet. As in the [fixed-fraction comparison](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md), take sufficiently large constant bounds on control and work alphabet when minimizing separately at each size. The layout and common preparation can vary freely with the decision.

## How much can still vary

Use $`b=3\lceil\log_2 a\rceil`$ high address digits, $`\ell=a-b`$ low digits and $`h=2^\ell`$ rows in each of $`2^b`$ blocks. The first $r$ data columns are active. Use indicators of distinct whole blocks as the other $`w-r`$ data columns. There are enough blocks. In each block start with every binary array of $h$ rows and $r$ active columns. Disallow a constant or any equality up to complement among active columns or with a low digit. The excluded fraction is at most
```math
 2^{1-h}\left(r(\ell+1)+\binom r2\right)=o(1).
```
This also separates active columns from high digits and indicators, constant within each block. The indicators are distinct up to complement and separate from digits and the zero column.

Write $`p=\ell+r`$. Classify the local arrays by counts of simultaneous ones on subsets of up to $k$ low digits and active columns. There are
```math
 D=\sum_{i=0}^k\binom pi
   =2^p\Pr\{\mathrm{Bin}(p,1/2)\le k\}
```
counts. At a fixed positive active fraction the old small-count argument fails here when $`\Delta=o(a)`$. Indeed for $`r\sim\lambda a`$ with fixed $`\lambda\gt0`$, even $`\binom pk`$ has binary log $`((1+\lambda)H_2(1/(2+2\lambda))+o(1))a`$ by Stirling, where $`H_2`$ is binary entropy. The coefficient exceeds one, since the function $`vH_2(1/(2v))`$ equals one at $`v=1`$ and its derivative is $`-\log_2(1-1/(2v))\gt0`$. This only diagnoses a loss in a counting estimate.

For our chosen $r$ the deviation $`p/2-k`$ is at least $`\Delta-b/2`$ and $`p\le5a/4`$. The fair binomial bound gives, uniformly for large $a$,
```math
 \begin{aligned}
 D/h&\le2^r\exp(-2(p/2-k)^2/p)\\[0pt]
 &\le\exp\big((\ln 2-3/2)\Delta^2/a\big)
 \le a^{1-3/(2\ln 2)}=o(1/a).
 \end{aligned}
```
For the middle inequality $`b/\Delta=o(1)`$ and $`2/(5/4)\gt3/2`$. For the last use $`3/2\gt2\ln 2`$. The first line follows by applying the exponential Markov bound to a sum of $p$ fair signs at threshold $`p-2k`$, using $`\cosh z\le\exp(z^2/2)`$ by series comparison and $`z=(p-2k)/p`$.

Choose a largest class. All its pattern counts agree by inclusion-exclusion, including patterns with zeros. Form a family $`\mathcal F`$ by choosing a class member independently in each block. High digits and the other data columns merely select blocks. The named counts therefore agree globally. The unchanged structural observations follow by the [pinned model argument](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile). Complements rename patterns and flipped copies add complementary counts. The same address-dependent payload pivot aligns the logical cuts, residual graph with that label removed and per-address tables. Invalid selectors or mirrors cannot accept. Free signs and free payload positions give the labelled balances, and digit, zero and column distinctness give the same recovery bits.

Each local count has at most $`h+1`$ values. Consequently
```math
 \log_2|\mathcal F|
 \ge2^b(hr-1-D\log_2(h+1))=mr-o(m). \qquad (1)
```
Different arrays give different decisions on a valid query at a differing entry with the corresponding payload. At the assigned deviation, (1) gives $`\Omega(m\log a)`$ bits within one profile, versus the universal $`O(m(\log a)^3)`$ storage bound with a fixed reference.

## Prices of the witnesses

**Paid gates.** Every member costs $`\Theta(m)`$ binary AND, OR, unary NOT or constant gates, with free wires and fan-out. OR the two signs at each row. From these indicators a complete OR tree and ORs of right children at each level give the digits and all high-block indicators in linear total gates. Validate both one-hot selections, signs, mirrors and parity in linear cost. From the active column selections build their subset ORs by deleting one element at a time, one gate per nonsingleton subset. There are $`2^r\le m`$ subsets. Wire each row to the subset giving its one entries and combine by its indicator. Combine the other column tests directly in $`O(a+w)`$ gates. Every payload bit is essential, forcing at least $`m-1`$ fan-in-two gates by connectivity.

**Easy reader.** Repeat a single array from the class in all blocks. Use consecutive signed pairs with the two mirror slots of each signed name adjacent. Read the columns first, then rows in increasing address order, then payload. Check every pair matches, that exactly one signed name per selector is hit, the parity equation and the exact marker. The column name and sign can be obtained with polynomial work in $a$. A stationary binary countdown over the $m$ row names recovers the selected address by saving the remaining count at a hit. Both signs are checked per name. Compute digits, zero and block indicators locally. For active data only the low digits matter. A table of $hr$ bits can be scanned once carrying an $`O(a)`$-bit register by one sweep and return per site. This costs $`O(ahr)=O(m)`$. Return to the local counters and check the payload. Decrement by flipping trailing zeros and clearing the first one, retaining a highest-one mark. The total outward steps for a countdown from $m$ are bounded by $`\sum_{i\ge1}\lfloor m/2^i\rfloor\le m`$. Return steps cost the same and copying at the unique hit costs polynomial work only once. Reject immediately on a detected fault.

Any exact reader on a positive must reach the marker to exclude extensions. In a run of fresh input positions without a work move, the state and work symbol on arrival cannot repeat before the marker. Repeating the intervening input would give a longer accepted word, since no other work cell changes and there is no position readout. With fixed control and alphabet this proves the linear lower bound.

**A reader for every member.** In the column part put the $r$ active names first. Prepare $r$ successive strips, each containing the $m$ data bits of one active column in row order. Give each strip local headers at its ends with lengths and space for counters. Start at the first strip. At a column name check the two signs and their mates. For an all-zero active name walk to the next strip by following its end mark with the input paused. For a selected active name stay at its strip and use its header to check that the remaining column slots are zero. Only the sign is needed. Consume the paired rows while traversing this one strip, one bit of prepared data for each base address. Check for a unique signed row and save the selected bit and sign. Finish with parity and length at the end header.

If all active names were zero, a terminal header supports the residual column scan and the stationary row and payload procedure from the easy reader. The answers needed there depend only on the address and the fixed indicator list. In either branch an early marker or surplus bit rejects. The prepared length fields and polynomial scratch at each end add $`\mathrm{poly}(a)`$ total cells and work. The scans cost $`O(mr)`$ through halt even on errors. No column index travels the length of the data.

## Why every layout must sometimes travel

Use the [mask decoder](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#what-a-short-part-of-the-tape-determines) with fixed signs zero, all payload zero except a possible pivot and no missing positive answers. For an exact implementation with at most $a$ states and alphabet size $`2\le g\le a`$, put $`J=\lfloor mr/(8\log_2 g)\rfloor`$. Suppose all positive probes for the digits and active columns stay within work radius $J$ of the initial head through halt. Describe the implementation for this test by

* the two physical masks of the sign-zero row slots and their mirrors,
* the two positions of each sign-zero digit and active column selector, the pivot position, the finite control, state and alphabet,
* the initial symbols within this radius, centered at the head.

These use $`O(m)+\mathrm{poly}(a)+(2J+1)\log_2 g\le mr/4+O(m)`$ bits after rounding the symbol string as a whole. In particular one need not specify the row permutation. For each marked front slot and each named probe column try every marked mirror and both payload pivot values, setting just the two row bits and the column pair to one besides the pivot. Simulate to halt, exit or a repeated configuration inside the specified interval. The latter test includes the input position, capped at the permanent marker, and makes decoding finite on fictitious descriptions. Count only acceptances through halt inside the interval.

Exactness forces the unique correct mirror. The accepted pivot reveals the entry, and by hypothesis this acceptance is seen. The digit answers name the row, so all active entries of the named table are now determined. Thus each such description identifies at most one family member, regardless of the physical permutation. Because $`r\to\infty`$, (1) exceeds the description length by a diverging margin. Choose one omitted member per size. For every fixed control eventually, every exact implementation of that member must leave its interval even on one of these positive tests. This is $`\Omega(mr)`$ work movement for any fixed alphabet and matches the strip reader. The choice is existential.

At $`\Delta=\sqrt{a\log_2 a}`$ this gives $`r=\lfloor\log_2 a\rfloor`$. For a fixed positive fractional deficit it gives $`r=\Theta(a)`$, recovering the earlier scale. Between the two regimes the example prices an achievable gap. It does not bound the largest gap from above.
