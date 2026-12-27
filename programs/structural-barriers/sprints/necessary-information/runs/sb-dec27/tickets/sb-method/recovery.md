# Giving the method every fixed raw recovery test

**Stronger version of the [probe barrier](barrier.md).** One might rescue a bound by checking whether a fixed set of wires identifies all positives, or by using the sizes of product sets of continuations on the work-tape side. Here is a test against those specific ideas. It keeps the probe prices in (1), grants the entire yes/no answer for **every** subset of raw coordinates as an extra free observation, and bounds what the published one-record travel inequality can certify for either verdict, on every residual and every law. The latter is a separate ceiling on that inequality. We do not grant a method the numerical box statistic for all laws.

## The added tests

For a set $S$ of physical input positions give one bit saying whether the map restricting an accepted word to $S$ is injective. The decoder may be arbitrary and free. Retain all the [previous observations](barrier.md#observation-rule-and-costs), using the same independent maps from the two ends. The new bits have **actual common coordinate names**. In particular, they could in principle detect our toggles. Indeed they can distinguish the old zero table from some other tables by omitting two signed row positions. A construction keeping only the minimum number of taps would be insufficient for this test.

For the tape test use the precise $`D_h`$, $U$ and fast-mass bound of [tape-reuse, equation (1)](https://github.com/amcnamara/research-complexity/blob/0f8e761ee84675de94cf8b64d84a50d9cb20b12d/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse/motion.md). Ask whether some choice of law, prefix, answer, partition scale and crossing budget in one application can certify the large cost.

## Public address checks

Let $`m=b^2`$, $`b\ge4`$. Keep the $m$-bit payload, row field of length $`2m`$ and both reverse copies. Use $`3b`$ base columns, hence a column field of length $`6b`$ and total length $`5m+12b`$. Base row $`i=ub+v`$ has $`0\le u,v\lt b`$. Call the three consecutive groups of columns $U,V,W$, each indexed from zero. Set

```math
\begin{aligned}
B_{(u,v),U_j}&=[u=j], & B_{(u,v),V_j}&=[v=j],\\[0pt]
B_{(0,v),W_j}&=[v=j], & B_{(1,v),W_j}&=0,\\[0pt]
B_{(u,v),W_j}&=A_{(u,v),j} &&(u\ge2).
\end{aligned}
```

Use (2) with $B$ as the table. There are $`N'=(m-2b)b`$ independently variable entries of $A$. The toggles between two completions use just their difference on these entries. The sign argument for all the labelled projections through $`m+1`$ applies unchanged.

Every pair of distinct base rows differs and agrees somewhere, since their first two groups of indicators differ and both have many zeros in common. The same holds for each pair of distinct base columns. Within or between $U,V$ use their indicators. Two $W$ columns differ at $`u=0`$ and agree at $`u=1`$. At $`u=0`$ a $W$ column varies with $v$ and every $U$ column is constant. At $`u=1`$ a $W$ column is constant and every $V$ column varies. This argument permits **any** free entries.

### Complete description of raw recovery

A signed address position is seen if it or its copy is selected. Let $a,d$ count the unseen signed row and column positions respectively. Let $e$ count the missing payload bits.

| Case | Exactly when recovery succeeds |
|---|---|
| $`e\ge2`$ | Never. Flip two unobserved payload bits. |
| $`e=1`$ | $`a\le1`$ and $`d\le1`$. The addresses must be unique because any choice can complete the missing bit. |
| $`e=0`$ | Either both counts are at most one, or one count is two, those two positions are the two signs of one base index, and the other count is at most one. |

For the last line, observing a one-hot word singles out each seen position and leaves the unseen positions in one class. With the two fields, each resulting product class must be separated by the single required parity. A class of size above two is impossible. In a pair from one field, opposite signs of the same base index always prescribe distinct parities. For two different base indices there is another field value giving equal prescribed parities, by both agreement and disagreement in the base table. Fix that other signed address and choose a payload of the common parity to obtain an actual collision. This proves all the entries including necessity on unrestricted decoders.

Consequently the full raw recovery profile is identical. The minimum number of raw taps is
```math
3m+6b-3.
```
For example omit one signed position from each field and one payload bit, tapping each retained address position only once. With all payload bits at most three address positions can be omitted. If only raw signals are available initially and $R$ new unary or binary gates supply $D$ fixed outputs to a free decoder, the minimum of $`R+D`$ is the same. Expand every new gate at most once from the outputs. Each expansion adds at most one to the boundary size. The resulting raw set must pass its recovery test. Equality uses just the raw taps.

With unrestricted additional computation counted separately, the information minimum is $`m-1+\lceil\log_2(12mb)\rceil`$ bits by counting positives. It is attainable with $O(m)$ gates. Take all but one payload bit and encode the signed pair by its mixed-radix rank. Encode the two indices by the OR trees in the [witness test](barrier.md#boundary-of-the-method), then use ordinary shift and add in $`O(\log^2 m)`$ gates for the rank. The decoder knows $B$. Thus even a short identification code can pass the computational work to the free decoder.

### Both prices still hold

For any $s$ free entries disclosed, include the first two entire $W$ row groups among the prescriptions. There are at most $`s+2m`$ prescriptions. Apply (3) to $W$ alone. Compute $U,V$ by pooling the row indicators once by $u$ and once by $v$ and testing the corresponding column indicators. This adds $O(m)$ gates. The three groups use disjoint column selectors. All ordinary validity tests still cost $O(m)$.

On the tape, end a group of coefficient records early whenever $u$ changes. This adds at most $b$ headers of length $O(b)$. Before each run of $b$ rows with common $u$, include a separate length-$b$ strip carrying its indicator, another $`b^2`$ cells altogether. Use distinct boundary marks. Read and mark the row pair as before. After finding the selected run, process the three consecutive parts of $J$ as follows.

1. Save the $U$ pairs along the indicator strip, testing for a selected bit at the indicated position.
2. Save the $V$ pairs one per row delimiter in this run. Test for coincidence with the selected row.
3. Find the selected record again from the end of the run. Save the $W$ pairs on its group header. Only if the selection occurs in $W$ perform the coefficient shuttles.

Check one-hot validity across the three parts together. Use the enabled base bit and the two signs. After the payload sweep, check the $W,V,U$ pairs in that reverse order by returning to their marked regions with a constant number of sweeps. Check the row copy as before. The one shuttle loop still traverses $O(b)$ cells per coefficient at most $`2b`$ times. The total is $O(m+s)$. These calculations charge every copy of the shared word and use just one head.

For the lower bounds, disclose the free $W$ entries row by row. In (4) take $`r=\lceil s/b\rceil`$ free rows and use the same $b$ variable columns. Query only the $W$ part, signs zero, with zero payload or a single 1 at the pivot. All positions in $U,V$ are zero on these queries. The active position count remains $`2r+2b+1`$ among $`5m+12b`$ positions. The previous list and circuit counts follow exactly for $`m\le s\le N'`$. The linear baselines still hold. Taking all free entries zero gives linear costs. Typical entries force $`\Theta(N'/\log m)`$ gates and $`\Theta(N')`$ moves. The positive-law strengthening now concerns the free $W$ addresses. Those addresses occupy a fraction $`(m-2b)/(3m)`$ of all positives.

## What the one-record inequality can certify

Fix **any** order and prefix, and a remaining length $`l\ge1`$. Restrict to either answer and any probability law supported on its nonempty residual. A box permits an arbitrary partition into parts of size at most $h$, and is a product of pattern sets on those parts. For $`1\le h\le l`$ put $`p=\lfloor l/h\rfloor`$. In fact **no** choice of parameters gives a strictly subunit upper bound in the cited equation (1), even for zero moves. This applies to both the original and the augmented family.

To see why, cover the residual by at most
```math
(5p+7)(l+1)2^p
```
boxes, all contained in that answer set. A box can fix arbitrary individual bits, impose any joint test on one part and completely ignore other positions. Different boxes can partition the positions differently.

**Valid outer fields.** Work with signed addresses. Each field has at most $`l+1`$ possible selections. If a fixed 1 forces a particular selection this is immediate. With two or more possible selections both positions of every candidate, original and copy, must be free. Otherwise it is either forced or excluded.

Fix one possible row selection, including all its remaining bits and copies. Divide possible column selections into at most $`2(p+1)`$ groups as follows.

* A unique selection can simply be fixed. If $`h=1`$, use singletons since $`l=p`$.
* Otherwise each candidate uses two free positions. Put up to $`\lfloor h/2\rfloor`$ candidates per group. The group count is at most $`\lceil l/(2\lfloor h/2\rfloor)\rceil\le2\lceil l/h\rceil\le2(p+1)`$.

For one group, fix the remaining column positions outside it to zero. Use **one part** to require one selection with proper copy inside it, allowing an arbitrary subset of that group's candidates. In the singleton case just fix the whole address, even when $`h=1`$. Partition the remaining payload into at most $`\lceil l/h\rceil\le p+1`$ chunks. For each assignment of their parities restrict each chunk to its prescribed parity. This includes the unique empty assignment when no payload remains. The total payload parity is now known. Allow exactly the candidates in this group giving the desired verdict. Each set just formed is a box. This covers the valid portion with at most $`4(p+1)(l+1)2^p`$ boxes.

**Invalid outer fields.** Only rejection needs these. A fully fixed mismatch or two fixed ones in a field already give a single box covering everything. Otherwise there are at most $l$ matched pairs with at least one free position. A mismatch on one pair costs at most two boxes by fixing its bits. A first-copy field with zero ones uses one box each for the two fields. To witness two ones when one is fixed, take any one additional free position and set it to 1. When none is fixed, set a free position to 1 and require a 1 somewhere in one chunk of the remaining free positions in this field. At most $`\lceil l/h\rceil\le p+1`$ chunks suffice for each choice of the first position. The two fields together have at most $l$ free first-copy positions. In all we use at most $`2l+2+l(p+1)\le(p+3)(l+1)`$ boxes. Wrong lengths are constant. Adding the two covers gives the displayed bound.

In the cited inequality, $`D_h`$ is the negative binary log of the heaviest allowed box under the chosen law. By the cover, $`2^{D_h}\le(5p+7)(l+1)2^p`$. A tile width $`w\ge1`$ and crossing allowance $`c\ge0`$ use $`r=c+p`$. For state count $`q\ge1`$ and alphabet size $`g\ge2`$ the record factor satisfies
```math
U=w(r+1)\binom{l+r}{r}(15q)^r(wg^w)^p
\ge(l+1)15^p 2^p\gt2^{D_h}.
```
Here $`p\ge1`$, so $`15^p\gt5p+7`$. The upper bound $`U2^{-D_h}`$ on the probability of at most $wc$ moves thus exceeds 1. This holds after arbitrary common preprocessing and even for laws concentrated on a specially selected subset of inputs. The containing boxes may include other words giving the same answer. The full positive catalogue has $`12mb\,2^{m-1}`$ words in the augmented family, so a sparse-catalogue argument alone would miss this failure.

The result limits one numerical inequality. No charge has been summed over overlapping suffixes. A joint analysis of several local records or dependence on how the machine arrived at its position can use more information. The actual displacement lower bound instead uses the many different possible orientations across decisions, with the common initial tape charged by the interval reached on a run.

## First extra comparison

The cut grouping $J,K$ against everything else now has $`6b`$ distinct nonempty rows on **both** decisions. Even so, one new matrix exposes a difference. For each pair of these rows take their Hamming distance across columns. It equals $`2\cdot2^m`$ times the distance between their underlying signed columns of $B$, by varying the signed row and the payload. Invalid row-copy pairs contribute zero. With all free bits zero, two $W$ columns differ at only two base rows. With uniformly chosen free bits every distance involving a $W$ column and a different base column, allowing either sign, is at least $`(m-2b)/4`$ except with exponentially small probability in $m$. Indeed each such pair differs on independent fair bits on the free rows. For $d$ differences on $t$ such rows, $`\mathbb E[2^{-d}]=(3/4)^t`$, hence the lower-tail probability is at most $`(2^{1/4}3/4)^t`$ before the polynomial union. Opposite signs of the same column differ everywhere. Distances among the $U,V$ columns with signs are at least $`2b-2`$ for large $b$, attained between different groups with equal signs. This condition can be imposed in the same counting choice. Thus the minimum positive distance on this one additional cut distinguishes the pair. That statistic is outside the allowed observations. No assertion that it certifies the full cost follows.

The strengthened profile concerns the input wires. The [pinning argument](https://github.com/amcnamara/research-complexity/blob/0f8e761ee84675de94cf8b64d84a50d9cb20b12d/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-prune/pinning.md) also sees **internal** gate functions of a supplied circuit. Our construction imposes no such circuit. Its raw-boundary count cannot be substituted for a theorem about the internal wires of arbitrary minimizers.
