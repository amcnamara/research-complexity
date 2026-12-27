# Replaying a prefix and using earlier selectors

Use the [inside-block format](inside.md). The following upper bounds use a cutoff $`0\le q=q(k)\le p`$ computable from the header in polynomial time in $`\log(k+2)`$ on one tape. This includes $`q=\lfloor\lambda p\rfloor`$ for any fixed rational $`\lambda`$, in particular $`q=p`$. No computability assumption on $`\lambda`$ was used for the lower bound.

## Interruption at any bundle boundary

From blank, predict zero initially and the previous selector subsequently. If $`E`$ predictions are wrong there is an exact algorithm taking

```math
O(kpk+Eqp)=O(p^2+Eqp) \qquad (4)
```

steps at this format, including ordinary holds and the work after the marker. Any other fixed-control prediction rule with the same access costs works too.

Use [the grouped scans](../tape-reuse-budget/layout.md#rotating-flags-inside-a-group) at `246b67851ecfad4019ede5a162c1198b5893edb8` and [their parity version](../tape-reuse-forecast/controls.md#early-bits-from-blank) at `e5da0303f588d310cf959c39d30d8ff097eec194`. Count the unary header in binary, check $`p=k^2`$, $`k\ge2`$, and compute $`q`$. Maintain a marked list of $`k`$ block positions at home. Use two adjacent arrays of $`p`$ cells, reinitializing for each block. Each array has $`k`$ groups of length $`k`$. In orientation zero group $`j`$ by column and index $`\ell`$ by row. In orientation one group by row and index by column.

For a bundle keep its raw five bits at $`(j,\ell)`$ and put the selected bits on three tracks at local positions $`\ell,\ell+2j,\ell+2j+1`$ modulo $`k`$. Three flags in each group start at $`0,2j,2j+1`$ and advance cyclically per visit. The first flag always gives the local index because the input visits a group in increasing local order. Maintain an active group mark. At zero advance to the next group on every visit with paid returns on wrap. At one change groups only at a wrap of the local index. One local update uses a constant number of group sweeps, with scratch flags handling coincidences. A full stream costs $`O(pk)`$, including at most $`k`$ returns of length $`O(p)`$. When reading the target array by the same schedule, use the field XOR at the first flag multiplied by the current bit. The fields are each written exactly once before this pass. Sum modulo two in finite control throughout.

For $`q\gt 0`$ mark the raw position of bundle $`q-1`$ using its row and column. Initialize both orientations, including this mark, by moving a fixed number of binary counters on scratch tracks, polynomial time in $`\log(k+2)`$ per cell and hence $`O(pk)`$ per block. Start the predicted array and read the selector after reaching that bundle. At $`q=0`$ read the selector first.

* On agreement continue the scan directly. The same flags are live even if the interruption was inside a row.
* On disagreement pause input. Use a separate read track in the predicted array, initially at the start of its group order, to read back just the $`q`$ raw bundles in input order. Each time carry one tuple in control to the opposite array and perform its next update. The marked group and flags in both arrays allow the head to find the suspended scans on returns from either end. A constant number of full traversals per tuple costs $`O(p)`$, including movement of the read and write marks. Stop on the marked raw cell. At $`q=0`$ there is no replay. Resume the unconsumed suffix directly into this second array, which now has exactly the flags and fields it would have had with the correct orientation from the start.

All blocks share the same bounded tracks. The header and block count are covered by (4). A missing bit, invalid header or extra symbol rejects and only one answer is given. In particular the same fixed machine is correct on words whose selectors do change.

## Where the cost disappears

* If the whole selector list is before all data, retain it at home with a moving mark and use the right array for each block, in $`O(p^2)`$ total time. If each bit is placed immediately before its own block, $`q=0`$ and the same bound holds. Guessing one bit per block and rejecting its branch at a mismatch also gives $`O(p^2)`$ on every branch. Exactly one branch checks all selectors on a well-formed word, giving an unambiguous recognizer of parity one. For these fast versions, allocating a block only upon reaching it bounds setup and data processing on a word of length $`N`$ by $`O((1+N/p)pk)`$ after a valid header. The header itself costs $`O((1+N)\log(N+2))`$, so malformed inputs stay within $`O((1+N)^{3/2})`$.
* For $`q=o(p)`$, using $`E\le k`$ gives $`o(kp^2)`$ even in the worst case at the prescribed size. For instance $`q=k`$ permits $`O(p^2)`$. When the prefix is $`R`$ complete rows with even $`R\to\infty`$, $`R=o(k)`$, the top and bottom halves of the strip give a direct failure of the large-cut method. The horizontal arcs stay within rows. The two vertical maps have at most $`2(R^2+1)`$ internal edges in all by the row difference count. Adding unit neighbors and the input path contributes only $`O(k)`$ to this cut. Thus the cut is $`o(Rk)`$. There is no uniform extension of the fixed-fraction charge down to vanishing fractions.
* If the same unknown bit controls every block and is repeated at each disclosure, $`E\le1`$. Exact answers cost $`O(p^2)`$ even when $`q=p`$. Holding that common bit back until after all data gives [the previous accuracy threshold](../tape-reuse-forecast/controls.md#the-threshold-with-one-fair-selector) of $`3/4`$. The repeated-bit law by itself fails the exponential guessing cap.
* Length-specific free control states storing the full history would answer without work motion. The fixed-control hypothesis is essential.

## A counterexample to retaining a fixed center

Even **under the guessing cap**, replacing the tree term $`B_r`$ in (2) by the expected best posterior mass $`G_r`$ of an ordinary radius-$`r`$ Hamming ball fails. Use $`q=p`$. With probability $`\omega=2^{-\epsilon k}`$ the preparation has a flag and $`b`$ is one of the two constant vectors with equal probability. Otherwise the flag is off and $`b`$ is uniform. The flag is the only information beyond fixed length setup. All data are jointly independent of this pair. Eventually

```math
G_0=\omega/2+(1-\omega)2^{-k}\le2^{-\epsilon k}.
```

For $`1\le r\lt k/2`$ the constant vectors cannot share a fixed ball, but the previous-bit predictor makes at most one error on either. Writing $`V(k,r)=\sum_{j=0}^r\binom{k}{j}`$, every deterministic tree has exactly $`V(k,r)`$ words within its error budget by successive decoding. Consequently

```math
G_r=\omega/2+(1-\omega)2^{-k}V(k,r),\qquad
B_r=\omega+(1-\omega)2^{-k}V(k,r).
```

On the flagged law compute exactly by (4). Otherwise output an independent fair bit. Every supported execution uses $`O(p^2)`$ movement. For $`r=\lfloor\xi k\rfloor`$ with $`0\lt \xi\lt 1/2`$ and $`H_2(\xi)\lt 1-\epsilon`$, all these paths are eventually below **any** fixed positive multiple of $`dp^2/L`$ as defined in (2). Their signed mass is $`\omega`$, whereas $`G_r=\omega/2+o(\omega)`$ and $`2^{-\beta dp}=o(\omega)`$ for any fixed $`\beta\gt 0`$. The stronger fixed-center bound is therefore false. The advantage in this example vanishes and is consistent with the claimed expected-movement theorem.

## Finite controls

Run `python3 -B replay.py`. Indexed arrays execute both group orders, save the interruption mark and re-read from a fresh scan of the predicted array on disagreement. They match the direct formula in 105,416 cases, including every source and target basis pair, every insertion boundary and both predictions and selectors for sides two through four. Dense examples include mid-row cuts through side seventeen. The probability test at $`\epsilon=1/2`$ and radius one checks that the uniform component still covers the gap at $`k=8`$. At $`k=10,12`$ the fixed-ball term is already smaller than the attained mass. This finite check only compares posterior terms. The failure at the asymptotic movement scale uses a fractional radius as above.
