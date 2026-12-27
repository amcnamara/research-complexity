# What a fixed reordering saves

The [probe prices](barrier.md#observation-rule-and-costs) allow any fixed order selected by the implementer. There is an important distinction between the input length as a promise and as a parameter to be **checked**. It changes the best physical cost of the control example. Use the original family with $`m=b^2`$ and $`n=5m+4b`$. The observations always refer to its original order. Charge work-head moves, with the same fixed control bounds and arbitrary common preparation. For the promise, require the right verdict on **every** $n$-bit word, including arbitrary malformed fields, with no constraint on other lengths.

| Decision and length condition | Original order | Best fixed order |
|---|---|---|
| $`F_0`$, check length | $`\Theta(m)`$ | $`\Theta(m)`$ |
| $`F_0`$, promised length | $`\Theta(m)`$ | $`\Theta(b)`$ |
| Selected $`F_A`$, either condition | $`\Theta(mb)`$ | $`\Theta(mb)`$ |

The first and third lines follow from the original proof. Its high-cost test uses only words of the same length. Even the lower bound proportional to the number $s$ of disclosed entries for $`m\le s\le mb`$ survives the promise. We do not infer its linear baseline at smaller budgets on a promised, permuted input.

## A clock supplied by preparation

Read the signed columns first. For each of the $b$ base columns, read the two bits of $J$ and the two corresponding bits of $K$ in matching order. Then for each of the $m$ base rows read the two bits of $I$, the two corresponding bits of $L$ and one payload bit. This is one permutation chosen once for the whole length.

Prepare a strip of $b$ cells and a sentinel. Use one move per four-bit group to arrive at the sentinel. Stay there throughout the five-bit groups. Finite flags check each copy and both one-hot conditions, remember signs and accumulate payload parity. The end marker must fall at a group boundary. No additional check of the number of five-bit groups is needed on this promise. This takes $b$ moves and linear input time. Appending five zeros to a positive stream in this order exhibits exactly what fails for unchecked lengths. Arbitrary wiring already lets a circuit read paired bits together, at no added size.

## Shifting a marker in a long run of zeros

Normalize the machine to drain unread input at halt with stationary work head and stored verdict. This preserves moves. Take $Q$ states after normalization, alphabet size $g$, $`R=Qg`$ and $`P=R!`$. On a run costing $T$ moves, write
```math
H=(R+1)(T+1).
```
Consider a gap of at least $H$ zero letters. Its length may be changed by any multiple of $P$ that leaves at least $H$ letters, preserving the state, work position and entire work tape at arrival just past the gap, before any step on the following letter. Input positions themselves are invisible.

Indeed, among the first $H$ advances on these zeros at most $T$ move the work head. There are at most $`T+1`$ stretches with no such movement, allowing arbitrary pauses. Since $`H\gt(T+1)R+T`$, in one stretch there are at least $`R+1`$ stationary advances. At arrivals immediately after these advances two of the first $`R+1`$ have the same state and scanned work symbol. All other work cells are unchanged in between. The intervening computation is a loop on zeros of period between 1 and $R$ in input advances. Determinism repeats it while zeros last. By time $H$ the arrival configuration is periodic with period dividing $P$. This proves the assertion, also for gaps at either endpoint. For several gaps change them successively using their original entry configurations. The net length change will be zero. This argument needs no correctness on the intermediate lengths.

## Original order

Take row $`i=\lfloor m/2\rfloor`$ and column zero, with signs $`\alpha=A_{i0}`$ and $`\beta=0`$. Set the payload to zero and take correct copies. This positive word has just four ones. Its first 1 has gaps of size at least $`m-2`$ on either side. If $`H+P\le m-2`$, shift that 1 right by $P$, lengthening its left gap and shortening the right. Acceptance persists, but the unchanged copy is now wrong. Thus every decision in the family requires $`\Omega_{Q,g}(m)`$ moves in this order on some promised input.

## All fixed orders

Number physical positions starting at zero. Write $`q=\lfloor b/2\rfloor`$ and $`D=\lfloor m/16\rfloor`$. Choose a signed column for which **both** physical copies avoid the first and last $q$ positions. At most $`2q`$ of the $`2b`$ choices are excluded. Write $`x\lt y`$ for these two positions, and $`j,\beta`$ for the base column and sign.

For each base row $i$ consider the sign $`\alpha=A_{ij}\oplus\beta`$, so a zero payload is accepted. Choose such a signed row with both copies at distance at least $D$ from both $x$ and $y$. The two forbidden neighborhoods together contain at most $`4D+2\lt m`$ positions for large $b$, each ruling out at most one candidate row. Again this positive word has only four ones.

Suppose $`H+P\le b/8`$. The following alternatives both violate exactness for sufficiently large $b$.

* If $`y-x\ge b/4`$, each gap adjacent to $x$ has at least $`b/4-1`$ zeros. Shift the marker at $x$ right by $P$. Its unchanged mate at $y$ forces the vacated position to be 1, so the new word is invalid.
* If $`y-x\lt b/4`$, the row markers lie outside this pair since $D$ exceeds its span. Shift **both** column markers together. The two exterior gaps have at least $q$ zeros each. At least one has $`D-1`$ or more. In fact an adjacent row gives this distance on its side, and there is at least one such side. Shorten that larger gap, keeping the interior gap fixed. All shifts $`tP`$ toward it for $`1\le t\le4b+1`$ are available since $`D-1-(4b+1)P\ge H`$ eventually. There are only $`4b`$ physical column positions, copies included. For one shift the first moved marker is outside all of them. The two unchanged row markers are also outside. With at most one active column position the new word is invalid.

In both cases the gap lemma would preserve acceptance on a word of the same length. Therefore $`H+P\gt b/8`$, proving $`\Omega_{Q,g}(b)`$ against **every** layout, even one depending on $A$. This completes the second line. The movement gap for the chosen pair grows to a factor $`\Theta(m)`$ in this promise variant. The test does not allow query-dependent layouts, parallel tracks on the input or free jumps of the work head.

[Finite controls](order.py) compare the reordered reader with the direct verdict and test both geometric cases. They use a fixed small period to exercise the displacement argument. Periodicity of arbitrary controls is proved above.
