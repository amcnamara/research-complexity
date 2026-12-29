# A common circuit for all law pairs and all marks

**PRODUCT · circuit · candidate.** We price [the block construction](blocks.md) with every input permission and both signs required. In the notation there, one common producer and a menu of residual tests have costs

```math
 \begin{aligned}
     B_{\rm common}&\le n^{7/2}2^{3g/2+O(u/\log_2 u)},\\[0pt]
     b_{\rm private}&\le n2^{g+O(\sqrt u)} .                           \qquad (7)
 \end{aligned}
```

The producer depends only on the fixed matrix and interval. For every fixed mark $v$, one distribution of tests on that producer has error below $`1/4`$ on **each** mask in the interval. The distribution on test indices can even be the same for all marks. Thus for every pair of laws on the two signs one test has success-minus-failure advantage at least $`\delta=1/2`$. The choice is made once for the laws, before a mask arrives. Every partial computation in the producer is paid even if the chosen test ignores its result. Constants defining a mark can be fixed after the producer, before evaluating the circuit. There is no mark input on the mask problem.

## Fixing the producer

Use $`F=\lceil K n/s\rceil`$ independent outer trials of [the scan](blocks.md#parameters-and-random-choices), with $`K=128(C+2)`$. Each trial ends **before** any terminal mark query. For a fixed mask and mark the probability that at least $`F/16`$ trials miss the mathematical conditions is at most

```math
                        2^F 2^{-sF/32}\le 2^{-sF/64}
```

eventually, by (3). A union over at most $`2^{(1+C)n}`$ choices fixes a family with fewer than $`F/16`$ failures on every pair. These failures are counted relative to the specified mark because the proof uses injectivity also on the enlarged space. There is no single condition that the projection be injective simultaneously on the span of **all** marks. In a good trial fewer than $s$ of its $p$ versions are bad. A uniform trial and uniform version therefore miss one of the guarantees with probability below $`1/8`$. This bound permits correlated outputs within a trial.

## Retain linear measurements at the terminal

In each version encode $`(Z_{J_r},z)`$ of each complete terminal row by a fixed linear binary code of dimension $`D_0=2\Lambda+d`$, length $`16D_0`$ and distance at least $`2D_0`$, using the same elementary ball bound as in [the product code](../l3-shared-amplification/codes.md#a-positive-decoder-with-missing-flags). Do this directly with both value flags at cost $`O(s^2)`$ per row. Keep the label and presence and the two flags of each encoded bit. In a good map this projection satisfies both invariants, since the label identifies the full pair. Its cost belongs to the common producer.

For a fixed mark, draw one trial and version as above. Sample $`64u`$ code positions uniformly with replacement. For each active terminal slot, list and label map, use the [affine sum operation](blocks.md#the-invariant-at-a-position) on those short observations to form the table at $`R=C_0v`$ from the units, starting at zero. Only the selected positions are used. Require presence at the label of $`((C_0v)_{J_r},0)`$ and all sampled bits matching its codeword at that label. Take majority over maps, then OR across lists and active slots.

* Suppose $`v\in W_n`$. In a good version of a good trial the true state and an onto list supply the exact solution $`(v,0)`$ for every good map. Every sample accepts.
* Suppose $`v\notin W_n`$. For a good map there is at most one pair in (2) at the prescribed label. If none, a subrecord cannot accept. Otherwise its observation $`(Z_{J_r},z)`$ differs from $`((C_0v)_{J_r},0)`$. Equality would give $`z=0`$, then agreement through $`r+\Lambda`$ by inverse bandwidth, then $`Y=v`$ by common injectivity, a contradiction. This possible wrong pair is fixed **before the sample**. Each sampled bit of a sum is bounded by its genuine projection, so the false pass probability is at most $`(7/8)^{64u}`$ even if the subrecord itself varies with the sample. Union over the $`u^{O(1)}`$ slots, lists and maps costs less than $`1/16`$ eventually. On the complementary event every good map rejects and the votes reject.

This proves the claimed error, including the possible choice of a bad trial or version. Arbitrary mixtures of laws obey the same bound by averaging. The proof deals with full assigned masks, including any weight displacement between the two signs. With just one nonempty sign the corresponding constant also suffices.

**Private price.** For each fixed trial, version, rank and position, target labels and target code bits are constants. OR ranks yielding each flag on the active one-hot rank vector, at most $`O(n)`$ work per bit. Add the $`O(n)`$ selected unit or zero tables at $`C_0v`$ with $`O(u)`$ data bits. Compare each possible label on both flags and use its presence. Including activation and votes costs $`u^{O(1)} n2^q`$ in all, giving (7). No gate of this private circuit computes an entire long table or tries all ranks separately. Constants are fixed by the requested mark and do not depend on a mask. If one instead supplies a *computed* mark by genuine opposite wires, one may compute $`C_0v`$ and all rank alternatives for its bits before selection in $`O(n^2)`$ additional gates per sample. There are $`O(n)`$ ranks each using $`O(su)`$ gates besides the one dense application of $`C_0`$. This optional variant gives no permission signs for free.

## Physical price of the producer

We spell out the terms whose scaling changes from [the original count](../l3-shared-amplification/price.md#gate-count-for-one-position-of-one-outer-trial). Suppress $`u^{O(1)}`$ throughout this count. These factors include count and rank **slots**, list and label map choices, basis votes, threshold tables on short arrays and all short binary indices. Denote the long data length bound by

```math
                        L_0=2\Lambda+d+N/s+s=O(n/s).
```

All label tables have $`2^q`$ rows. A row's linear observations, its complete-presence guard and a protected move of its key have total cost $`O(L_0)`$ up to the suppressed factors. Affine addition costs $`O(L_0 2^q)`$ per table with the same convention.

**One permission of one trial.** For each version there are $`O(n)`$ names. A dense right side, including each correction for a choice of $`c,\lambda`$, takes $`O(n)`$ additions **shared across names**. Adding that correction to each name takes $`O(n)`$ more. New labels and the equation test are linear forms on $`O(s+d)`$ bits. The price over all versions is

```math
                            O(p n L_0 2^{q+d}).                       \qquad (8)
```

This covers the membership test, copies, initial tables once, both stages of votes, coverage, rank and count routing. Select the active row of $`P_j`$, incoming column boundary with lookahead, and dense list columns for all offsets using the rank flags for $`O(ns)`$ per version. For **all** unit names together, an offset is one at just one rank for each name and zero on the two outside ranges. Use shared prefix and suffix ORs of the rank flags for those ranges, with active constants for impossible indices. This takes $`O(ns+n)`$, also when the window is shifted for the new rank. The encoded portions of fixed columns and all coefficients for additions of dense constants are wiring choices. No individual name runs a dense matrix multiplication.

**One refresh of one trial.** The selector and the length of a sender answer are both consequential.

1. For each sending slot get one-hot group flags and the initial offset by grouping the rank flags. Select the two relevant encoded bits of each stored row on both signs, gating by original completeness. This takes $`O(p n L_0 2^q)`$ including the guards. The two projected tables per name now each have just one data bit.
2. Select the table for every relative boundary unit by rank, using the zero name for padded positions. Across all senders this costs $`O(p n s2^q)`$ because the tables being selected are already projected. For each ordered pair of versions construct the sender's projected tables for the receiving list columns using $`O(n)`$ additions per column. Rank and count equality and all these tables fit $`O(p^2 n2^q)`$.
3. For each of $`O(n2^q)`$ rows per receiver, each sender evaluates (5) with $`O(s)`$ short additions on the one-bit tables, including the two coefficient flags of every term and the zero choice. Computing (6), selecting the requested label, voting across maps and lists and gating the result fit the same price. Across ordered pairs this is $`O(p^2 n s 2^{2q})`$. One exponential counts **all** receiving labels, including bad ones. The other charges each sender's entire table, now with the affine transform.
4. Decode the two groups at $`hp2^{O(b)}`$ gates per receiving row. Align the $s$ desired outputs on both flags by shifting the two groups using the binary offset bits. Each controlled shift takes $`O(s)`$ gates and each offset flag is an OR over appropriate one-hot values. There are $`O(\log s)`$ stages. This avoids a quadratic selector per row. Thus the whole refresh fits

```math
               2^{O(\sqrt u)}\left(p n L_0 2^q+p^2 n s 2^{2q}\right). \qquad (9)
```

**Total.** There are $n$ positions and $`\lceil n/s\rceil`$ refreshes per trial. Include $`O(n^2)`$ for the shared count guards and $`O(Fp n 2^q s^2)`$ up to the suppressed factors for the final code evaluations. Since $`s^2\le n`$, this last term is absorbed. Equations (8) and (9), $`Fp=n2^{O(u/\log_2 u)}`$ and $`q+d=g+O(\sqrt u)`$ give

```math
 B_{\rm common}\le
 2^{O(u/\log_2 u)}
          \left(\frac{n^4} s\,2^g+n^3 s\,2^{2g}\right).              \qquad (10)
```

Take the largest power of $b$ at most $`\max(u^3,\sqrt{n/2^g})`$. It is at least $`u^2`$ and at most $`\sqrt n`$ eventually. The rounding and the floor at the polylogarithmic scale lose at most polynomial factors in $u$, since $`2^g\le n`$. This proves (7).

## One decision

The standard distribution argument is particularly simple here because we already have a pointwise distribution. Choose odd $H$ at least $`64(C+2)n`$ and less than $`64(C+2)n+2`$. The chance that the majority is wrong at a fixed mask and mark is at most $`(\sqrt 3/2)^H`$ by applying Markov's inequality to three to the number of errors. The mean of that power is at most $`(3/2)^H`$. Union over all mask-mark pairs fixes one list of indices before the choice of any mark. No advice selects a test on a live mask. For a given mark, hardwire its constants. A positive bitonic sorting network with constant padding extracts the middle bit using $`O(H\log^2(2H))`$ binary gates. Thus $`H=O(n/\delta^2)`$ and

```math
     B_{\rm common}+H b_{\rm private}+O(H\log^2(2H))
        \le n^{7/2}2^{3g/2+O(u/\log_2 u)} .                          \qquad (11)
```

This prices the actual fan-in cones after sharing. The extra cost for each further mark on the **same** matrix and interval is only $`n^2 2^{g+O(\sqrt u)}`$, by the same list. For example at $`g\le c\log_2 n`$ and fixed $`c\lt1/3`$, even $`n^\beta`$ such answers for any fixed $`\beta\lt2-c`$ cost strictly below degree four together. The common producer is unchanged. A small private price gives no corresponding bound on a circuit with the common producer removed.

## Evidence at the first exchange

[Read.lean](Read.lean) proves the certified one-bit read, a fixed forbidden set for all terminal samples even with sample-dependent partial flags, and window containment and alignment. Run [reads.py](reads.py) with `python3 -B`. For one early coordinate, two boundary bits and one auxiliary bit it exercises all nonzero second equation rows on the boundary, all auxiliary lists of length one and every separating two-bit map. All 36,864 full reads agree. Ignoring the label admits a wrong reply in 25,344 cases. Conversely, a mark outside a graph of the tested linear observation passes a label-only membership test in all 36,864 examples. The membership check in the proof is essential. In 65,536 partial additions the transform enlarged 8,192 sums and never left the true fiber. Across 67,578 updates the alignment check includes both copies and increments. These finite tests diagnose the two distinct uses of a label. They check neither the large random choices nor the degree calculation. The proofs of those and the assembly into one circuit are on paper.
