# How far must the actual differences move from a fixed reference?

**PARTITION · [faces](../../../../../../OBLIGATIONS.md).** The [reviewed residual inequality](proof.md) at `f06d6b72acf956fde53a312a6ce743da235c142e` asks for double endpoint zeros on the comparison matrix. Here the reference can have **any entries at all**. In particular we may take the actual differences at another vertex. This is a separate hand argument. The [review](../sf-check-04/review.md) at `aa1f828e18dc9c4b36485966978e1d32f8fda000` covers the earlier inequality only. The [cubic decision](../../../../SPRINT.md) remains open.

## Claim

Use the full tree, arbitrary fixed preimages and $b$ physical positive rows of [the parent](proof.md#statement). Use one generic exposure per prefix. For each complete history $`\sigma`$ take any terminal negative vertex $`q_\sigma`$. Take any fixed real matrix $B$ of the shape of $`F(q_\sigma)`$, independent of the chosen history. Set
```math
 r_\sigma=\mathrm{rank}\big(F(q_\sigma)-B\big),\qquad
 L=1+\lceil\log_2(bt+1)\rceil .
```
Expectations use independent fair history bits. Then
```math
 ptm\le12b+4m+(10p+2t+4mL)\,\mathbb E r_\sigma .                       \qquad (1)
```
We will separate the cost $`4mL`$ from the rank term. It only applies to new dimensions on surviving columns. The quantifiers permit choosing a different terminal vertex for each history after seeing the reference.

For $`p=t=m=\lfloor n/3\rfloor`$ on a putative sequence $`a+b=o(n^3)`$, this gives mean rank $`\Omega(n^2/\log n)`$ away from **every** fixed reference, uniformly over the choices of preimages. In particular take $`B=F(q_0)`$ at any one fixed negative vertex. The difference has zero output on every column. It measures actual changes in the physical slacks invisible at the output. The implication uses $`b=o(ptm)`$ to absorb $`12b+4m`$ and $b$ polynomial for the logarithm. There is no assumed bound on the number of negative vertices or on the dimensions of the fibers.

## One path and its new ranks

At time $h$, write $`I_{h-1}`$ for all columns $`(j,x,k)`$ whose controls agree with the earlier bits at their own label, $`I_h`$ for those agreeing through $h$, and $`J_h`$ for the positive rows newly tight on the full lifted face. Write $`J_{\lt h}`$ for the union of earlier such sets, and similarly $`J_{\le h}`$. For labels $T$ a vertical bar followed by $T$ on a column set keeps only those labels. Work initially on one path and put $`F=F(q_\sigma)`$. We need just these facts from [the fixed parent equations](proof.md#the-common-faces-and-the-parent-equations).

1. The sets $`J_h`$ are disjoint and known from the prefix through $h$.
2. $`F[J_{\le h},I_h]=0`$.
3. For each $`j,h`$ use a control matching through $`h-1`$ and opposite at $h$ with zero suffix. The $m$ columns $`O_{hj}`$ for its payload differences give rank $m$ in $`F[J_h,O_{hj}]`$.

Choose $`D_h\subseteq J_h`$ as a basis of the new rows of $B$ on $`I_h`$ modulo $`B[J_{\lt h},I_h]`$. This means the chosen rows are independent modulo the earlier span and augment it to the full current span there. Use any fixed index order to break ties. Write $`g_h=|D_h|`$ and $`G=\sum_h g_h`$. Then
```math
                            G\le r_\sigma.                              \qquad (2)
```
Indeed these rows of $`B-F`$ are independent even on the full column set. In a putative dependence take the latest represented time and restrict to its surviving columns. There $F$ is zero on the rows in question and independence modulo all earlier rows of $B$ contradicts the dependence. This is the rank increment also identified in [MIX, (3)](../sf-barycentres/directions.md#a-charge-for-nonzero-entries-on-later-matching-columns) at `439aeace4d577706d65e561d24eeba784484f50d`.

Let $`K_h`$ denote the row span of $B$ on $`J_{\lt h}\cup D_h`$, as functions on **all** columns. Use $`K_h^-`$ for the span on $`J_{\lt h}`$ alone. Its restriction to $`I_{h-1}`$ has dimension at most $`\sum_{u\lt h}g_u`$, by successive restriction and extension. Given a space $K$ and a column set $A$ let $`d(K,A)`$ be its dimension after restriction to $A$. For any fixed label set $T$, put
```math
 \ell_h(T)=d(K_h,I_{h-1}|T)-d(K_h,I_h|T).
 \qquad\text{Then}\qquad \sum_h\ell_h(T)\le G.                        \qquad (3)
```
Indeed before restriction the new rows add at most $`g_h`$ to the dimension on those labels. After restriction their span together with the old rows agrees there with the span using every row through time $h$. The losses therefore telescope from zero initial dimension.

For $`i\in J_h`$ subtract from $`B_i`$ a function $`k_i\in K_h`$ agreeing on $`I_h`$. Fix coefficients on the defining rows for these functions. Make the identical row subtractions on $F$, giving matrices $Z$ from $B$ and $`F'`$ from $F$ on the rows in the union of all $`J_h`$. Each subtraction uses the original rows. The difference $`Z-F'`$ has rank at most $`r_\sigma`$ because it is one linear row map applied to $`B-F`$. Both matrices vanish on $`J_h`$ against $`I_h`$. Thus
```math
 \sum_h \mathrm{rank}\big((Z-F')[J_h,I_{h-1}]\big)\le r_\sigma .
```
For each summand take an invertible minor of its order using the columns first departing at this time. Earlier row blocks vanish on later chosen columns, so the combined minor is invertible by successive elimination. On $`O_{hj}`$ the row subtractions from $F$ cost at most $`g_h`$ in rank, since earlier rows are zero there.

For every $`h,j`$ select a row basis in $`Z[J_h,O_{hj}]`$. Call a selected triple $`(i,h,j)`$ a pivot. There are at most $m$ per cell, and their total is at least
```math
                           ptm-pG-pr_\sigma.                            \qquad (4)
```
This follows by rank subadditivity applied to the last two changes. Fix all choices before splitting the labels.

## Learning the time from some labels

Draw $`\theta`$ uniformly on $`[1/4,1/2]`$ independently of the history. Put each label in $T$ independently with probability $`\theta`$ given this parameter. Retain the pivots with $`j\notin T`$. Their expected count is at least half the expectation of (4).

Call a row compatible with a space on a column set when its function $`B_i`$ there agrees with some element of that space. For a given row, the test at time $h$ is compatibility with $`K_h`$ on $`I_h|T`$. Once true this stays true, because the column sets shrink and the row spaces grow. We want the first success, which the training data and the disclosed $`D_h`$ will identify before revealing the other current bits. At any pivot this test succeeds by the definition of $`K_h`$.

First set aside held-out pivots where $`B_i`$ is compatible with $`K_h`$ already on $`I_{h-1}|T`$. This covers every case of earlier success. We bound their number in two parts.

* **Compatibility persists on adding $j$.** For any label set $A$ containing $j$, if a pivot row is compatible on $`I_{h-1}|A`$, its corrected function $`Z_i`$ agrees there with a member of $`K_h`$ vanishing on $`I_h|A`$. The space of possible such restrictions has dimension $`\ell_h(A)`$ by the kernel formula for restriction. Row independence on $`O_{hj}`$ bounds the number of these pivots at $`h,j`$ by $`\ell_h(A)`$. Conditionally on $`\theta`$, the probability of $`T=A\setminus\{j\}`$ is $`(1-\theta)/\theta\le3`$ times the probability of $`T=A`$. Summing and applying (3) bounds the mean count in this part by $`3p\,\mathbb E G`$.
* **Adding $j$ breaks compatibility.** For this fixed path and row at its unique time in $`J_h`$, incompatibility on $`I_{h-1}|T`$ is an increasing event of $T$. Let $`f(\theta)`$ be its probability. Its derivative is the sum over labels of the probabilities that adding that label to the other sampled labels changes the answer. Indeed give each label its own probability, differentiate the resulting multilinear polynomial one variable at a time and then set all probabilities equal. The corresponding partial derivative is the difference between the probabilities with this label present and absent. By monotonicity that difference is the probability of a change. Requiring $j$ absent in the original sample can only decrease the count. Thus averaging over $`\theta`$ bounds the expected number of such labels by $`4(f(1/2)-f(1/4))\le4`$. We used the derivative identity directly, often called the Margulis–Russo formula. Each row occurs at most once, giving at most $`4b`$ in expectation.

## Predicting held-out labels

At time $h$ reveal the held-out bits in increasing label order. At label $j$ let $P$ consist of the matching columns in $`I_h`$ on $T$ and on the already revealed held-out labels. For each of the two possible next bits of $j$, test compatibility of $`B_i`$ with $`K_h`$ on $P$ together with all parent columns of $j$ taking that bit. Call the two candidate column blocks $`C_0,C_1`$. For a pivot the correct test always succeeds. A unique answer predicts the bit.

At a cell where both answers are possible for some pivot rows, their $`Z_i`$ on $`O_{hj}`$ are restrictions of members of $`K_h`$ vanishing on $P$. In fact subtract $`k_i`$ from a witness for the wrong answer. The count of those rows is at most
```math
 d(K_h,P\cup C_{\rm wrong})-d(K_h,P)
 \le g_h+d(K_h^-,P\cup C_{\rm wrong})-d(K_h^-,P).
```
The first bound uses row independence and the second follows by adjoining at most $`g_h`$ generators. For the old space on the right, condition on the previous history, the split, the current training bits and the already revealed bits at this step. **Do not condition on the current basis selection.** The old space and both candidate blocks are known. Since the next bit is fair, the expected old-space increment with the wrong block equals that with the correct block. The latter increments telescope through the labels to at most $`d(K_h^-,I_{h-1})\le G`$ on the actual history. Thus the expected total loss to ambiguity is at most $`(p+t)\mathbb E G`$.

It remains to bound uniquely predicted pivots at first success. A single bit may have up to $m$ witnesses. To price the basis disclosure just once, independently sample each of the $b$ rows with probability $`1/m`$, giving a set $S$. At each held-out cell with $w$ remaining pivots, the probability of sampling at least one is at least $`w/(2m)`$. Indeed the union bound with the pair intersections subtracted gives $`w/m-\binom w2/m^2`$ and $`w\le m`$.

Give a reader $T$, all its words and $S$. Use the following binary message.

1. List the $G$ pairs $`(h,i)`$ with $`i\in D_h`$ in order, each preceded by a one and encoded using $`\lceil\log_2(bt+1)\rceil`$ bits. End the list by a zero.
2. For each sampled row send one bit. Set it if the row belongs to some $`J_h`$ and the training test for this row first succeeds at that time.

This code has an unambiguous end with length $`1+LG+|S|`$. Previously revealed bits determine $`J_{\lt h}`$ because the entire exposure tree was fixed by prefixes. The reader knows $`D_h`$ from the message and can detect first success from training words alone at the current time, given those earlier bits. At each new held-out bit use the first unique prediction among flagged rows at their first success, abstaining if there is none. Under the true message every issued prediction is correct, because the row then belongs to $`J_h`$. All sampled remaining pivots are eligible.

Here is the information count even for a message depending on the whole array. Condition only on $T$, its words and $S$. Append to the message exactly the held-out bits at abstentions. The reader recovers every word in order. No codeword can properly extend another, since the message parses first and decoding stops at a known number of cells. If the number of held-out bits is $N$, the $`2^N`$ equiprobable codewords of lengths $l$ have $`\sum 2^{-l}\le1`$ by counting their disjoint extensions to the maximum length. Convexity gives mean length at least $N$. The expected number of issued predictions is therefore at most the expected message length. Removing the conditioning and using the sampling estimate bounds the mean count of remaining pivots by
```math
                     2m\big(1+L\,\mathbb E G\big)+2b .
```

Combining all cases with (4) gives the more precise conclusion
```math
  ptm\le12b+4m+p\,\mathbb E r_\sigma+
                (9p+2t+4mL)\mathbb E G.                                \qquad (5)
```
Indeed the three losses before prediction have total mean at most $`4b+(4p+t)\mathbb E G`$. Now (2) gives (1).

## What this rules out and what remains

The same estimate works for any fixed comparison matrix, whether or not it comes from actual preimages. For instance, sample a second history independently and take its actual differences as $B$, then average (1) over that choice. Two independent terminal histories on a putative cheap sequence must differ in mean rank by $`\Omega(n^2/\log n)`$ on the original columns. The right side of (5) also identifies a more specific requirement. If the rank of the changes were $`o(tm)`$, then $`\mathbb E G=\Omega(pt/L)`$. A large common correction carried unchanged from earlier restrictions would be insufficient.

Conversely, an absolute bound $`p\,\mathbb E r_\sigma+(9p+2t+4mL)\mathbb E G\le ptm/2`$ would force $`b\ge ptm/24-m/3`$. This applies after any replacement, with the actual new $b$. Under [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9`, using the total comparison budget $`a+2b\le 2(a+b)`$ gives the weaker original bound $`a+b\ge ptm/48-m/6`$ if the displayed premise holds there. No original basis is presumed to survive.

**The reference estimate cannot by itself convert the physical budget to a small correction.** It uses only items 1–3 on one whole branching tree. In [RED's diagnostic](../sf-mask-test/tree.md) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f` use the terminal negative column with controls equal to the masks and each payload zero. Use as $`J_h`$ the supporting rows of the signed parent readings, omitting all positions tight throughout the preceding face. They vanish on the matching columns by the recorded zeros. Previously tight rows give zero differences on the opposite parent probes. The fixed equations on those probes give rank $m$. These choices can be made for every prefix. Thus the same calculation forces large mean rank from every fixed reference on those lists, despite their subcubic size. The [prescribed continuations](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` alone would not justify using all histories here. Neither diagnostic gives a genuine pair. The [ordered cone test](../sf-annihilator/closed.md) at `1b131cb3af034328fae1ab671f927cacddbc981d` also warns against a charge confined to one order of restrictions.

The new result controls changes in physical slacks after subtracting a single reference. It does not force an increase over the unrestricted size baseline. It does not allow different reference rows to be chosen after a history from unannounced menus. The separate [reviewed result](proof.md) covers those menus under its zero condition.

## Checks and attribution

[Reference.lean](Reference.lean) checks seven local steps including the dimension bound when a second compatible answer is available, the rank accounting and the cost arithmetic. All declarations at Lean 4.19.0 with trust zero print only subsets of `propext`, `Classical.choice` and `Quot.sound`. [reference.py](reference.py) exercises the restriction, timing and prediction cases on four abstract arrays, each with 64 histories and eight splits, using rational elimination. All four cases have positive counts in the combined test. It checks all 20 increasing events on three labels and sampling through 32 payloads. The probability proof, code, geometry and asymptotic conclusions are by hand. There is no independent verdict on this note.

For the derivative identity see [Grimmett, Theorem 3.1](https://www.statslab.cam.ac.uk/~grg1000/papers/russo3.pdf#page=3) and its reference [Russo, 1981](https://doi.org/10.1007/BF00535742). The message argument uses the elementary binary prefix bound, a special case of [the coding inequality](https://www.cs.cmu.edu/~aarti/Class/10704/lec7-kraft.pdf#page=5), Theorem 7.3. Both ingredients were derived above. The new use here concerns a random split for deciding compatibility with a changing row span and one basis disclosure shared by sampled physical rows. The [prior selector proof](../sf-partition/flag.md) at `d4c9a3ce842877664036ec14304cceef430820ff` instead withholds labels for a fixed support table.

Program, semantic and academic searches covered selector erasures, variations about a reference, matrix rigidity and the two counting ingredients. Title and citation coverage included arXiv 316 with additions through 29 December 2026, S2AG CS of 10 November with CS endpoints and citing year from 2020, and Crossref links of July 2026. No S2AG identifier resolved for Russo's DOI or Grimmett under [arXiv](https://arxiv.org/abs/1604.04849) and [DOI](https://doi.org/10.1007/s10955-016-1497-9). Two outgoing Crossref links appeared for the latter DOI. The [McMillan DOI](https://doi.org/10.1109/TIT.1956.1056818) gave 42 incoming and no outgoing S2AG results. Historical editions and cross-field coverage remain incomplete. Priority is open.
