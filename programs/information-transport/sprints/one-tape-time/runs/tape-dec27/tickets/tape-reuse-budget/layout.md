# From blank with a limited number of guesses

For the [grid conjunction](prediction.md) there is a fixed one-work-tape recognizer that uses $`k`$ checked binary choices and $`O(p^2)`$ **total time** on every branch on inputs of the prescribed length. This includes the header, all repositioning and the only answer. Each well-formed word has exactly one branch that passes the selector checks. It returns the correct decision even on arbitrary data.

More generally, let $`0\le B=B(k)\le k`$ be computable from the header in $`\mathrm{poly}(\log(k+2))`$ steps on one tape, for example a fixed rational fraction rounded down. Guess only the first $`B`$ orientations and use default zero on the rest. Let $`r`$ be the number of ones among the remaining $`k-B`$ selectors. The same construction with a correction step takes

```math
O\big((1+r)p^2\big) \qquad (7)
```

on each path. No budget advice is needed. The lower bound itself allows arbitrary integer caps at each length.

## Rotating flags inside a group

This implements the [two orders](../../reports/2026-12-27-094544-grid.md#a-control-language) at `7d7078d5a8d367c260c9db44b08891918620f642` with a constant number of tracks at each vertex. At predicted orientation zero let group $`j`$ be the column and local position $`\ell`$ the row. At one let $`j`$ be the row and $`\ell`$ the column. In both cases the three selected ports for $`(j,\ell)`$ belong at positions

```math
\ell,\qquad \ell+2j,\qquad \ell+2j+1\pmod k
```

in the same group. Store one block in $`p`$ consecutive cells arranged first by $`j`$, then by $`\ell`$. Give each group first and last flags. Use separate tracks for three moving flags, initially at $`0,2j,2j+1`$ modulo $`k`$. Flags can coincide.

The input visits local positions in increasing order within each group. At zero it goes through all groups for each fixed local position, and at one it finishes a group before changing groups. For each bundle read its five bits into finite control. Sweep the current group to write the raw bundle at the first moving flag and the three predicted bits into separate target tracks at their flags. Advance all three flags cyclically by one, using scratch flags and a constant number of local sweeps. Every field receives exactly one bit because the target maps are permutations. The first moving flag starts each bundle at its actual local position and wraps just after the last position.

Take groups in input order. The forward move to the next group is within a constant number of group lengths. In orientation zero each return from last group to first costs $`O(p)`$ and occurs at most $`k`$ times. The wrap of the first flag at the last group tells when to finish. In orientation one change groups at the flag wrap. Once the bundles finish all flags are back at their initial positions. Read $`y`$ by the same group schedule, using the first moving flag to compare the three target fields, and store $`y`$ at that cell. Keep one pass or fail bit per block. Retain the raw bits even for a failed prediction.

This costs $`O(pk)`$ steps per block. Group and endpoint flags suffice during these scans. No row index has to travel with the head at each step.

## Keeping all data for one late decision

Count the unary header with a binary counter and test $`p=k^2`$, $`k\ge2`$, by binary arithmetic. Reject malformed headers. Set up the groups as needed, paying at most $`\mathrm{poly}(\log(k+2))`$ steps per cell. For example, carry block, group and position counters in a scratch band on separate tracks, compare the local counter to each initial mark position, and shift the band one cell by local sweeps. This cost per cell is $`O(k)`$ uniformly. A bounded number of copies of the counters can be retained near the guards. Move the block counter to the next guard on a sweep if necessary. Initialization is included in $`O(pk)`$ per block. Fields and flags have fixed alphabet size, independent of $`k`$.

Use adjacent arrays, with a guard storing the prediction, whether it was guessed and its check result. Before each of the first $`B`$ blocks make exactly one binary choice, retained on its guard. The others involve no choice. After all data, return to the first guard and process selectors in order, sweeping past each block once outside of corrections. Mismatched guesses fail the branch. Use the saved equality result on a match. For a mismatched default use the result of the correction below, even if the original check failed. Accumulate the conjunction in finite control. Demand the marker immediately after the last selector and issue only one answer. A guess checked against the actual input cannot certify a false decision.

For $`B=k`$ all costs are $`O(kpk)=O(p^2)`$. A missing bit rejects at the marker and extra input may be drained. Setup can start when each block is reached. With actual input length $`N`$, at most $`1+N/(6p)`$ blocks require setup or data scans. Thus even on malformed inputs the full-guess version costs $`O((1+N)^{3/2})`$ since $`p\le N`$ after a valid header. Invalid headers cost $`O(1+N\log(2+N))`$ using a binary counter with ordinary carry scans and a binary square test. A truncated selector list in the correction version pays only for actual corrections.

## Correcting a default

For the opposite orientation, the two nonidentity target positions of source $`(j,\ell)`$ in the stored layout are

```math
(j+2\ell,\ell),\qquad (j+2\ell+1,\ell) \pmod k .
```

Fix $`\ell`$. Mark position $`\ell`$ in every group. Mark the first source group and target groups $`2\ell,2\ell+1`$ modulo $`k`$, on three independent tracks. This preparation takes $`O(p\,\mathrm{poly}(\log(k+2)))`$ steps by a counter sweep. Compare the raw zeroth port to local $`y`$ and the two opposite ports to $`y`$ on the indicated marks. For each source use a constant number of complete array sweeps, carrying the bounded tuple of bits in control as needed, returning before comparing if the target precedes the source. Move all three marks forward cyclically to the next marked local position among groups. Stop on wrap of the source. The $`p`$ sources cost $`O(p^2)`$ steps. All $`k`$ preparations cost $`O(kp\,\mathrm{poly}(\log(k+2)))=O(p^2)`$ as well. The other blocks remain unchanged. The input may pause during any of these steps. This proves (7).

## Consequences

* If $`k-B=o(k)`$, all words of the specified length cost $`o(kp^2)`$ on every path. Along with (2) this locates the transition for a vanishing fraction of the $`kp^2`$ scale.
* On every common seed, the fraction of selectors with a successful path using at most $`r_0`$ corrections is precisely $`2^{B-k}V(k-B,r_0)`$. In particular $`2^{B-k}`$ have an $`O(p^2)`$ path. This matches the leading exponential rate of (2) for subscale budgets that include this cost. The constant-cost comparison and a tight arbitrary-radius tradeoff remain separate questions.
* There is at most one accepting path per full word, even when $`B=k`$. Capping just that multiplicity would give a false lower bound. Likewise an uncharged transition table naming every complete input history would answer with no tape travel.

Run `python3 -B layout.py`. It checks 1,454 block computations through side 32 with both orientations and single-bit changes, 1,528 selector and budget cases through side six, and 300 format cases. Indexed arrays test flag positions, target uniqueness, endpoint distances and correction logic. The uniform implementation, costs of local sweeps and statement for all $`k`$ are hand proofs.
