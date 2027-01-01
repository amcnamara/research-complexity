# Keeping the right bank through all the restrictions

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · 1 January 2027. Author strengthening of [the small-square proof](blocks.md) at `138796761a6b4c490d074d4c00e81ff0652a36c5`. This addresses larger deviations from the product model. The stronger scores for exact products there remain available.

Use the same notation and $`a=O(D\log D)`$. For any number of blocks, if
```math
      c+\Delta=o\left(\frac{n^2}{(\log n)^2(\log\log n)^2}\right),
```
the independent test has score at least $`\exp(\Omega(n^{1/128}))`$ on $`m=r`$ bits. For a bounded number of large blocks the denominator can be reduced to $`(\log n)(\log\log n)^2`$. Here $c$ allows changes coupling different blocks and $`\Delta`$ is the greatest projection defect of any one model block. In fact the proof only needs the following weighted condition.

Choose $`v=2\lceil8\log_2\log_2 n\rceil+1`$, $`N=v\lfloor r/(32v)\rfloor`$, $`p=N/v`$ and $`h=\lfloor N^2/256\rfloor`$. Call blocks of size above $h$ large. Put $s$ equal to **one plus their number**. Use the partition into $G$ parts from [Section 5](blocks.md#5-paying-for-all-the-stages). Let $`l_j`$ be the number of parts of large block $j$ and $`\Delta_j`$ its individual projection defect. The condition is
```math
             s v^2\left(G c+\sum_{j\ \mathrm{large}} l_j\Delta_j\right)
                             =o(n^2).                                       \qquad (10)
```
The small blocks in this statement may be **completely arbitrary**. Indeed [the rank bound for a part](blocks.md#2-what-remains-after-a-certificate) uses only $c$ on a union of whole blocks. On a large block use only its own $`\Delta_j`$, both for its transition and for each of its parts. We have $`s,G=O(\log n)`$ and $`\sum l_j\le G`$, giving the stated sufficient conditions.

## 1. The actual masks

Attempt $s$ stages. Keep the same right bank of $N$ pairs throughout. Only the left bank is drawn from unused positions. Each stage rechooses the partition and signs in **both** banks, after fixing the residual section as before. Use
```math
              b=\lfloor p/(4s)\rfloor
```
groups on the left and **all** $p$ groups on the right, for $bp$ masks. Retire the $2vb$ labels from the used left groups. The right group numbers are reused though their contents may be completely different.

Set aside one shared anchor label $`u_j`$ per right group number $j$. Let $`d=\lceil\log_2 p\rceil`$ and give the numbers distinct binary strings of length $d$. At each stage use its own marker and its own set of labels
```math
          (e,f,\alpha,\beta),\qquad e,f\in[d],\qquad \alpha,\beta\in\{0,1\}.
```
Digits $e,f$ may coincide. In addition to the two sets of active labels, each mask includes its stage marker, the anchor of its right group number $j$, and exactly those labels of its stage for which digits $e,f$ of $j$ are $`\alpha,\beta`$. This adds $`2+d^2`$ labels to $2v$. Pad to size $r$ as before using the fixed zero pool.

The total label allocation outside the padding pool is at most
```math
       4N+2vbs+p+s(1+4d^2)+4\le r
```
for all sufficiently large $n$. It includes two pins and a spare complementary pair, always outside the masks. All word probes below keep those pins on and the spare complementary, with the remaining unspecified labels off. They have at most $r$ independent bits and at least $`r+2`$ fixed zeros. All adjustments choose actual word bits. No label with signed price has been inserted into a mask.

## 2. Preserving old ties

At the beginning of a stage, use the preceding law and let all current left labels be individually free. Use just one free right label at a time and turn on all earlier stage markers. Every earlier mask hits once or twice, even if the chosen right label occurs there. Taking $2N$ such probes in (2) of [the first proof](blocks.md#1-direction-spaces-and-the-exact-premise) therefore gives
```math
                        \mathrm{rank}(PB-R)\le 2NE.                         \qquad (11)
```
At the first stage use a pin and padding for that application as before. In particular the spaces $`U_L`$ can still be fixed **before** the random partition and sign choices. All anchor and digit labels are outside the bank coordinates, so the new mask readings on $R$ are still exactly the entries of $`X^\top ZY`$ for the requested pairs. Apply [the full partition estimate](partition.md) to obtain (6) of the first proof.

At the new law it suffices to prove the two kernel inclusions in (7) of [the first proof](blocks.md#3-one-stage-on-unused-labels) up to controlled losses of dimension. Here are all the probes.

* **Left kernel.** Use one of the $`2v-1`$ slot choices on each left group in parallel, with an active complementary pair and possibly a free inactive label, just as in that proof. On the right choose one physical label free. Use the earlier stage markers. Every new mask hits one left label and possibly its free right label. Every old mask hits its marker and possibly that free label. No earlier mask uses a current left position. All these products need at most $`(2v-1)2N`$ probes.
* **Right inactive coordinate.** Use one of the $2v$ physical slots in every left group in parallel, independently free across groups. On the right turn on all shared anchors and make the chosen inactive label free. Every new mask hits an anchor and possibly a left label. Every earlier mask hits an anchor and possibly the free right label. This costs at most $`2v N`$ probes.
* **Right active difference.** With the same left choices, take one right group number $j$. Turn on all anchors except $`u_j`$. Set a chosen active label of group $j$ and its active reference in that group to complementary values. This pair hits each current mask of group $j$ exactly once, while every other current group hits its anchor. Every current mask can add at most one left hit. The earlier stages need the following correction.

In each older stage separately, the two current right labels belong among active labels to at most two of its old group numbers. Remove $j$ from this list. Choose one digit distinguishing $j$ from the first remaining number and another distinguishing $j$ from the second. Repeat a digit if needed, or use arbitrary digits for an empty list. Turn on the single label of that old stage with those digit positions and the values of $j$. Old masks with number $j$ therefore have one hit in place of their missing anchor, plus at most one from the pair. Any other old group that can meet the pair has its anchor and cannot hit the chosen digit label. Remaining groups have their anchor and at most one extra hit from that label. Even if a group contains both active labels it can receive at most one hit from them. No current mask includes an old digit label. The digit choices are fixed as the complementary bit varies.

This last family costs at most $`2v p(v-1)`$ probes. In all cases the extra fixed bits disappear in the mixed differences on the **entire layer**, including masks not used at that stage. The total cost in (7) is therefore at most $`8vNE`$ dimensions. This bound is for one winning list and uses no consistency of refined lists for the different probes.

## 3. Rank budget

Use the same generic support and residual-kernel argument with $bp$ independent evaluations. If no large block crosses its own threshold, the analog of (8) is
```math
 bp-2NE\le G\big(c+8vNE+(v+1)\eta p^2\big)
                  +\sum_{j\ \mathrm{large}}l_j\Delta_j .                   \qquad (12)
```
Take $`k=\lfloor n^{1/128}\rfloor`$ in (2), so $`E=O(n^{1/2})`$. We have $`bp\ge p^2/(8s)`$ and $`sG(v+1)\eta=o(1)`$. Also $`sG v^3NE=o(n^2)`$. With (10) the total upper allowance including $2NE$ is $`o(bp)`$, impossible. Thus one of the large blocks must cross its own threshold at each stage. Monotonicity rules this out in $s$ stages. The same repetition and charge as before prove the stated score.

The use of separate correction labels is material. For instance if an old group other than $j$ contains exactly one of the two switched labels, turning on both its anchor and a common old marker would give three hits at one value of the switch. Omitting the marker altogether can give zero hits to an old group $j$ disjoint from that pair.
