# A family where even changing the entire local list fails

Here the choice of a special subcollection in [the first example](templates.md) can be avoided. The family is still prescribed on **one** axis. All other axes are unrestricted. On this local family the same residue equations force both a decoder obstruction and the precise incidences that prevent it extending to an optimum of the four-coordinate problem.

**Candidate separation.** For every integer $d\ge0$ let

```math
h=1696+3225d,\qquad k=802+1525d,\qquad \alpha=61/129 .
```

The family has 32 labels, normalized optimum $\alpha$ and integer optimum $k$. It forces four exceptional stars on every local width minimizer. In the parent notation $\alpha h+\eta=k\lt U(h)$ eventually. No such minimizer admits any simultaneous completion with all three remaining widths below $h/2$. More robustly, **any** list from the family, of any length $h$, that admits three other widths below $19h/39$ must itself have width $M$ satisfying

```math
\frac{M}{h}\ge \frac{8113}{17149} \gt \frac{61}{129}.
\qquad (1)
```

The distinct roles of $h/2$ and $19h/39$ matter. The stronger exclusion of completions applies at the exact local residue. The quantitative bound permits moving away from the local optimum.

## Types

Use the seven tags $C$ on four vertices and their prices as in [the preceding example](templates.md#family-and-prices), with the edge $01$ doubled. Index the other 25 labels in three disjoint sets $A,B,D$ of sizes $8,8,9$ with indices starting at zero. All have price four except the three labels $B_2,B_3,B_4$ of price five and $B_5,B_6,B_7$ of price three. Call these last two triples high and low. Again the total is 129. Use the following generators and their supersets.

1. Eleven types consisting of $C$ together with $A$, $B$, or any eight of $D$. Call these full types. Each has 15 labels and costs 61.
2. Any type avoiding $C$ of size 15 or 16, costing 61 and satisfying the copy conditions below.
3. Four exceptions consisting of a star in $C$ together with the same outside set $J$. Each costs $61+1/2$.

On every generator in items 2 and 3 require the following equalities of incidence bits.

```math
A_i=D_i\quad(0\le i\le7),\qquad A_0=B_0,\qquad A_1=D_8 .
\qquad (2)
```

For $J$ take the four pairs $A_i,D_i$ for $2\le i\le5$ and $B_1,B_2,B_5,B_6$. These twelve labels cost 47. A proper enlargement of a generator adds more than two price units. An individual slice of any generator can again be covered in the other three axes at width $\lceil7h/15\rceil\le k$ on the displayed progression.

## The two lists

The following construction gives actual load $k$ everywhere by concatenating the short list and $d$ copies of the block. It also proves the normalized optimum because the block attains the lower bound from the prices.

| Quantity | Short | Block |
|---|---:|---:|
| Length | 1696 | 3225 |
| Width | 802 | 1525 |
| $m$ | 32 | 61 |
| Number of exceptions | 4, one of each | 0 |
| Full on $A$ and full on $B$, each | $8m$ | $8m$ |
| Full on each eight-subset of $D$ | $m$ | $m$ |
| Avoiding the tags | 892 | 1700 |

To specify the rows avoiding $C$, write $a,b,t$ for the bits on $A_0,A_1,B_1$. The bits fixed by $a,b$ contribute $3(a+b)$ labels. Choose $z$ of the six pairs indexed by $2,\ldots,7$ in (2). Let $u,v$ be the counts from the high and low triples. Fill by this table in order.

| Size $l$ | $(a,b,t)$ | Short | Block |
|---|---|---:|---:|
| 16 | $(1,1,1)$ | 222 | 425 |
| 15 | $(1,1,0)$ | 164 | 306 |
| 15 | $(1,0,1)$ | 160 | 306 |
| 15 | $(0,1,1)$ | 160 | 306 |
| 15 | $(0,0,0)$ | 186 | 357 |

Use $(u,v)=(0,3)$ for size 16. In the size-15 part use $(3,2)$ for the first 294 or 561 rows respectively, and $(2,1)$ for the rest. Put $z=(l-3(a+b)-t-u-v)/2$, always an integer between zero and six. These counts give price 61 throughout.

Use consecutive choices continuing cyclically in each of the six-pair list, the high triple and the low triple, independently. In the short list make two explicit adjustments **before** distributing the remaining choices by those cycles.

* At the first four occurrences of $z=2$ take the pairs indexed by six and seven without advancing their cycle.
* At the first four occurrences of $(u,v)=(2,1)$ take $B_3,B_4,B_7$ without advancing the high or low cycles.

After these adjustments each cyclic allocation divides evenly. In the short list, among the 892 rows avoiding the tags each outside label occurs 546 times except those in $J$, which occur 542 times. The four stars equalize the outside counts at 546. For the block the corresponding count is 1037 everywhere. Full types contribute $8m$ more per outside label. The tags see $25m$ full types and two additional occurrences each in the short list. This proves the stated loads. [The replay](forced.py) also checks that the ordinary block distinguishes all 25 outside labels individually and has only the one group $C$ of size seven. Equal average price forces every label tight and every scalable type ordinary, so the block identifies the full-face groups.

## All local width minimizers have the same forced support on the group

We have $129k-61h=2$ and $k\equiv2\bmod25$. Exactly as [before](templates.md#why-the-residue-forces-the-four-stars), every load equals $k$ at a local optimum. No enlargement occurs and at most four exceptional columns are possible. Their counts per vertex agree by the equal tag loads. Let this common count be $j$, so $j=0$ or $1$.

Write $p_A,p_B$ for the counts of full types using $A,B$, and $m_i$ for those using $D$ except $D_i$. Put $s=\sum_i m_i$. By (2) the part of the list outside the full types contributes equal loads to each indicated pair. Therefore

```math
p_A=p_B,\qquad s-m_i=p_A\quad(0\le i\le8).
```

Thus all $m_i=m$, $p_A=p_B=8m$, and $25m=k-2j$. The residue forces $j=1$ and $m=32+61d$. Every full pattern has positive multiplicity in every minimizer. No scalable-only list attains the width. The same charge calculation gives $\eta=2/129$, and the same pair-fiber argument forces at least $k+1$ bits on the prescribed first axis. The repeating block distinguishes all outside labels, so three bits on four exceptional positions together with the [parent array lift](../sb-residues/faces.md#lifting-the-separate-arrays) attain $k+1$ local bits for large $d$.

Suppose the other three axes have widths below $h/2$. Each type there has size at least 15 and meets every actual first-axis type in at least seven. If one such type has size 15 with $x$ labels outside $C$, the full types imply

```math
25(15-x)+8x\ge25\cdot7,\qquad x\le11 .
```

But the total number of rows avoiding the tags is $892+1700d$. On those rows each outside label occurs at most $546+1037d$ times, since the full types already use it $8m$ times. We would need

```math
7(892+1700d)\le x(546+1037d)\le11(546+1037d),
```

which is false. Each other axis must contain a size-15 type by averaging below 16. This contradiction uses the **actual support** in both classes and no hypotheses on the ordering or symmetries of the other axes.

## A positive margin for arbitrary changes to the local list

Take any list of length $h$ from the family at width $M$. Assume $M\lt h/2$ since (1) is immediate otherwise. Choose one generating subset per occurrence. Let $P$ count generators of full type and $r$ count exceptions. Write $s=129M-61h$ and let $d_i$ be the slack from $M$ after shrinking to generators. Then

```math
\sum_i w_i d_i=s-r/2,\qquad
29(M-P-r/2)\le s-r/2,\qquad M-P\le s .
```

The middle bound counts the slack on the tags alone. The last uses $r/2\le s$. Actual occurrences remain enlarged for every covering test.

On a remaining axis with all three widths below $19h/39$, there must be a type with $x+2a\le18$ by averaging, where $a$ is its number of tags and $x$ its number of outside labels. The size bound $x+a\ge15$ still holds. Denote its outside set by $T$. Take the centered vector $q_i=\mathbf 1_{i\in T}-x/25$ on the outside. We can change it away from the full types, as in [the joint inequality](joint.md#keeping-the-price-of-the-four-specified-occurrences). Define

```math
\begin{aligned}
g_{D_i}&=q_{D_i},&g_{B_0}&=\sum_{i\in B}q_i,& g_{B_j}&=0\quad(j\ne0),\\[0pt]
g_{A_i}&=-q_{D_i}-\mathbf 1_{i=0}g_{B_0}-\mathbf 1_{i=1}q_{D_8},
&g_i&=0\quad(i\in C).
\end{aligned}
```

This score vanishes on every generator satisfying (2), including all exceptions. It agrees with $q$ on every full generator, since the sums on $A,B,D$ agree and the individual $D$ entries agree. Its sum vanishes. The bound $1+\max(0,-g_i)\le(5/2)w_i$ follows from the absolute bound nine on $A_i,B_0$, which cost four each, and the bound one elsewhere.

For a full generator with $e$ added labels, the actual intersection must be at least seven. The score of that generator is therefore at least $7-a-8x/25-e\ge4/25-e$ by the [seven-label inequality](imbalance.md#simultaneous-pricing). The sum of generator scores is $-\sum_i g_i d_i$. The additions cost at most $\sum_i d_i$ in number. It follows that

```math
\frac4{25}(M-s)\le \frac4{25}P
\le \sum_i (1+\max(0,-g_i))d_i
\le\frac52(s-r/2)\le\frac52s .
```

Consequently $8M\le133s$, which is (1). This argument also works with real masses after rescaling. All generators were fixed on just one axis. A width minimizer of the unrestricted problem can abandon the family entirely.

## Verification

[forced.py](forced.py) imports the pair tags from [templates.py](templates.py) and checks the two fixed templates on individual labels. [Forced.lean](Forced.lean) checks the progression, copy equations, contradictory size bounds, and width margin. The simultaneous covering deductions and signed-array lift remain hand arguments.
