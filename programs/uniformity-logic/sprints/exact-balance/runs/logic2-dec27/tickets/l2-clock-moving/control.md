# A moving pair missed by a single shell mean

CLOCK · [Windows and losses](prefix.md#local-conditions) · [Finite positions](prefix.py)

**Scope.** The following controls distinguish accuracy properties of **given** estimators. They do not separate the existence of algorithms. In particular we have no proof that merely vanishing unweighted shell mean cannot be turned into the stronger condition by some other method.

## A waiter next to an illegal move

Use the [literal syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Take two states, two tapes and any alphabet size at least three. On the first tape in state zero read each of the two letters, writing it unchanged, continuing right in the same state. On blank write blank, stay and enter state one, the accepting halt. The second tape reads and writes blank and stays on both continuing rows. On the last row compare the two possible triples

```math
 (0,0,1)\ \longleftrightarrow\ 0010,\qquad
 (0,1,0)\ \longleftrightarrow\ 0100 .
```

The first keeps that tape still, the second tries to go left at zero. Thus the first table accepts **every** word of length $r$ at tick $`r+1`$ and the second never succeeds. Their descriptions have equal width and differ as integers by exactly two. The intervening literal ends in one and is invalid. Let $`k_0`$ be the common width with alphabet size three. Increase the alphabet header to obtain each larger width. We can recognize all these tables and compute the individual truth bits by arithmetic.

For every sufficiently large $`N=2^n`$, take just this pair of width $`k=k_0+\lfloor\sqrt n\rfloor`$ for every $`r\in I_N`$. Mark the terms at exponent $`a=n+1`$. The deadline $`2N`$ includes the last word length's final tick. They are residual, since $`(k+1)2N\gt\ell=2k+2r+a+2`$. They fit every fixed positive local exponent eventually. The marked bands are strictly increasing in $r$, including across seams. Each fixed table is used on only finitely many shells.

## Starting with just vanishing mean

Suppose any unary polynomial batch achieves

```math
 M^{-1}\sum_{h\in I_M}z_h^1=o(1)
 \qquad (22)
```

in [the model (13)](prefix.md#image-and-batch). One may first obtain a consistent sequence on valid indices with exact short contributions. The following fit also establishes this assertion if no consistency at all was assumed in (22).

Use [the earlier common-sequence margins](https://github.com/amcnamara/research-complexity/blob/f6126d63a72b1ac54edfea2bc8b57ad1cc112eb2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-repeats/bands.md#computing-the-record-without-the-true-counts) at the canonical horizon $`h=p\ell+h_0`$. Fit the entire count on $`[S(J),S(3J))`$. Allow an initial integer offset in $`[0,J]`$ and any local increments on $`[J,2J)`$ that are bits on legal frame positions, zero at other positions, with the short part fixed exactly. Here a legal frame means syntactically valid. Extend the local count constantly over the right margin. The true offset and bits are admissible, since both $`[J,3J/2)`$ and $`[2J,3J)`$ have first bit zero after the sentinel, impossible for a positive table length.

Minimize the sum of absolute deviations from the given array with deterministic ties. An unrestricted list of candidate strings would be too large. Instead at each physical position retain for each current count from zero to $`2J`$ the least cost ending there, recording a preceding minimizer. At allowed jumps take the minimum from the same count and its predecessor, at forced jumps use only the prescribed predecessor. Add the absolute deviation there. This recurrence is exact by splitting paths at the preceding position. Backtracking from the best final count yields one optimal fit. Computing all short bits, processing $`O(J)`$ states at each of $`O(J^p)`$ positions and even repeated sequential scans take $`2^{O(\ell+1)}`$ time including arithmetic on the given output lengths.

The fitted and true cumulative arrays including offsets differ in total by at most twice the given whole-horizon absolute error, hence by $`O(J^p W_\ell z_h^1)`$. Each margin has length $`\Theta(J^p)`$. Thus the initial offset discrepancy and the final discrepancy are both $`O(W_\ell z_h^1)`$. Discard the fitted offset. The local total error still has that last bound and the local sum of absolute errors is $`O(J^p W_\ell z_h^1)`$. Use the same recovered bits for all horizons. At any later cut $`2^{h'}`$ meeting the band, the uncompensated mean error from this band is $`O(W_\ell z_h^1)`$ by dividing the local sum by $`2^{h'}\ge J^p`$ and allowing the final error everywhere after the band. For the normalized error use [the summable delay bound](prefix.md#a-consistent-prefix-construction). The canonical $h$ are distinct and $`O(M)`$ for bands contributing in $`I_M`$. Their losses sum to $`o(M)`$ by summing (22) on dyadic shells, treating any fixed initial segment separately. Hence (22) is preserved with no known rate, including cuts before the end of the fitted interval.

Now delete **all** predicted residual jumps of the first table in each marked band. By capacity (20) their count is at most $`W_\ell 2^{-k}\sqrt{k+1}=o(W_\ell)`$, so even carrying the whole deletion forward preserves (22) by the same summation. The first table's individual windows now give zero on the marked terms. Its mixed total falls short by at least $`2^r`$ since its short part is exact. For each kind of window (16) is at least one **at every marked length**, by the triangle inequality. Thus neither local condition is guaranteed for the returned estimates, at any fixed positive exponent.

## Even with the total restored in each band

For a stronger example assume the premise of [the construction (18)](prefix.md#a-consistent-prefix-construction). Begin with that very sequence taking both easy families exactly at **all** terms, which preserves its bound (19). In each marked band move just the $`2^r`$ predicted jumps of the marked term from the positive bin to the corresponding syntactically valid positions in the negative bin. Every source position was occupied and every destination was free. Leave every other prediction unchanged.

This modification is uniform and consistent for all horizons. It is a change of the **estimates**. The actual graph truth is unchanged. The net change after the second bin is zero, and no other valid table's windows touch the changed interval, even at the last offset of a neighboring pair. The windows of the first table still lose exactly $`2^r`$ in their differences on the chosen term for either test. Its other terms in that band are unchanged. Thus even the individual late-offset error cannot be made small on both ends. Each fixed table's local guarantee eventually survives.

The normalized global supremum loss due to the swap at this band is at most $`O(2^{-k})`$ at every intersecting horizon, since $`2^r/W_\ell=2^{-k-1}\sqrt{\ell/2^a}`$ and $`\ell=\Theta(N)`$. This tends to zero and the entire error vanishes past the swap. Thus (22) still holds. A **single unweighted average over eligible tables** of their losses in (17) also still tends to zero, for any fixed $`0\lt\sigma\lt2\delta/3`$ where $`\delta=\tau/60`$ in (18). Indeed, at a tested length $`s\in I_B`$ only widths in a bounded list can be affected. Coincidence of bands at the affected width gives

```math
 2r+n+1=2s+a',\qquad a'\le a_\sigma(s).
```

Hence $`r=s+O(\log B)`$, $`n=\log_2 B+O(1)`$ and $`2^{r-s}=O(B^{\sigma/2})`$. Only constantly many marked tables are possible in this entire shell. The additional loss on any one of their tests is at most $`2\cdot 2^{r-s}`$ since the height never exceeds $`2^r`$. By the [waiting spelling count](https://github.com/amcnamara/research-complexity/blob/f6126d63a72b1ac54edfea2bc8b57ad1cc112eb2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-repeats/windows.md#counting-full-and-partial-spellings) there are at least $`B^{\mu\sigma-o(1)}`$ eligible literals, $`\mu\gt1/2`$. Thus averaging over them loses the affected tables. Taking the maximum as in (17) detects them.

The swap also illustrates why a power in (22) would change the calculation. Throughout the intervening invalid bin, of physical length at least $`DJ^{p-1}`$, the displacement has height $`2^r`$. On the canonical horizon its normalized **mean** absolute size is therefore $`\Omega(2^{-3k})`$. The canonical horizons for the $N$ marked bands lie in a bounded number of comparable dyadic shells. Summing the reverse triangle inequality and subtracting the original $`O(N^{1-\delta})`$ total shows that on at least one of those shells the new mean is $`\Omega(2^{-3k})`$. Since $`k=k_0+\lfloor\sqrt n\rfloor`$, the modified sequence has no positive power saving for (22). This is fully compatible with the existence of the original better sequence.

[The exact checks](prefix.py) include both spare-tape endings, all other data lengths in a mixed bin, hypothetical jumps immediately outside an individual term, and cuts before and after the moved population. These controls concern estimation. On the easier spectrum consisting of every $`2c(t+1)^2`$ with $`t\ge0`$, the prefix through $x$ is $`\lfloor\sqrt{x/(2c)}\rfloor`$. Arithmetic gives exact answers despite any such edits. Likewise the two easy machines can be recognized directly. None of the edits is an obstruction to unrestricted size decision.
