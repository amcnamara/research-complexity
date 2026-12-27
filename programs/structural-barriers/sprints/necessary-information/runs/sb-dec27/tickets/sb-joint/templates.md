# An integer obstruction that passes separate slices and fails simultaneous pricing

**Candidate separation of tests at the assigned parameters.** Use 32 labels, four axes and binary entries. For every integer $d\ge1$ put

```math
h=148+774d,\qquad k=70+366d,\qquad \alpha=61/129.
```

I give a **prescribed family on one axis** with optimum normalized width $\alpha$ and integer width $k$. Every list at width $k$ forces an extra bit on this axis. In the [parent notation](../sb-faces/replacement.md), $\alpha h+\eta=k\lt U(h)$ for all sufficiently large $d$. Seven labels are tied on the full face. This realizes the integer obstruction *locally* in the requested interval.

Every permitted type can serve as a slice with its own three-axis completion of width $k$. Even the same 15-label test type meets all permitted types in at least seven. Nevertheless there is **no common completion** of the family below normalized width $19/39$. The displayed width-winning local lists themselves carry the certificate, even after deleting any two of the 75 specified occurrences per block. Thus this example excludes a route to inferring joint compatibility from local arithmetic and separate slice optima. It supplies no unrestricted counterexample.

## Family and prices

Let $C$ consist of the six unordered pairs on vertices $0,1,2,3$ and a second copy of $01$. Call the three incident edges at a vertex, including repeats when present, its star. The four stars each contain and miss at least three labels and are incomparable. Split the other 25 labels into $H,L,R,N$ of sizes $4,4,4,13$. Give them prices $5,3,4,4$ per label respectively. Give each pair tag $29/6$, split equally over its copies. Total price is 129. All individual prices exceed two.

Use the types in the two explicit templates below and their supersets. Ordinary types contain all of $C$ or none, cost 61 and have either zero or three labels of $R$. Exceptional types contain one star and outside counts $(1,2,1,8)$ in the given order. Their cost is $47+29/2=61+1/2$. Every proper enlargement adds more than two to the cost of a generating type.

The template of length 774 contains only ordinary types, with load 366 on every label. It proves the fractional upper bound. The price certificate gives the matching lower bound. Equality requires all labels tight and only ordinary types used. The seven labels of $C$ agree throughout the optimal face. The 774-column template distinguishes every other pair of groups, as checked by [the replay](templates.py). Thus the only nonsingleton group is $C$.

## Why the residue forces the four stars

Concatenate one template of length 148 and $d$ copies of the longer template. All loads are $k$ and

```math
129k-61h=2,\qquad k\equiv1\bmod3 .
```

The price bound makes $k=\lceil\alpha h\rceil$ optimal. For **any** list of length $h$ at this price there are at most four exceptional columns. There can be no proper enlargement of a generating type and no slack of even one occurrence at any label, since either would spend more than two units.

Let $s$ count ordinary columns containing $C$ and $n_i$ count stars at vertex $i$. The six equalities $s+n_i+n_j=k$ force all $n_i$ equal. Counting on $R$ gives $\sum_i n_i\equiv4k\equiv1\bmod3$. Thus all $n_i=1$ and $s=k-2$. No list of scalable columns fits. By the [signed count theorem](../sb-faces/replacement.md#signed-counts-give-the-scalable-price), $U(h)\gt k$ eventually.

All intermediate traces cost at least half a unit above 61. The four actual stars attain this price and the entire list has excess two. For any dual certificate the four-column excess in normalized units is at most $k-\alpha h$ by nonnegativity of every other excess. Therefore the [parent four-column charge](../sb-faces/replacement.md#a-four-column-lower-bound-on-any-failure) is exactly $\eta=2/129$.

The pair labels have their $k-2$ common columns and all six possible pairs of exceptional positions. If $k$ bits sufficed, fixing any common word would leave exactly four rows for the four exceptional positions, realizing all four patterns on every pair. Relative to one row, each position has exactly one other row agreeing with it. These four rows of agreement must be distinct, but there are only three available. This is the [earlier orthogonal-array obstruction](../sb-residues/restriction.md#existence-and-the-lower-bound-on-bits). Conversely the even-parity array on four positions uses three bits and projects onto every pair. For the displayed lists the other labels have singleton groups with enough separation from the repeating block. The [array lift](../sb-residues/faces.md#lifting-the-separate-arrays) with the 148-column base therefore gives exactly $k+1$ local bits eventually. The impossibility of $k$ bits holds at every displayed size.

## Explicit lists

Mark the four tags $02,03,12,13$ and the first $2,2,2,5$ labels of $H,L,R,N$, respectively. Together these 15 labels form the common test type $Y_0$. A row specifies four outside counts and how many of each are marked. For every part, allocate marked occurrences in cyclic order from its marked labels, continuing across rows. Allocate unmarked occurrences on their own cycle. Use fresh cycles for the 75-row subcollection and the remainder of a template. No demand exceeds its cycle length in one row. Multiplicities and counts describe the same ordered lists as the Python replay.

First use the following **75 ordinary columns** at the start of the longer template. Include all seven tags in each. The variables below are local to this construction. For $0\le j\lt75$ put

```math
f=1+\mathbf 1_{j\ge54},\qquad r=3\mathbf 1_{j\lt32},\qquad
v=\begin{cases}1 & f=2,\\ j\bmod2 & f=1,\end{cases}
\quad g=\begin{cases}1+(j\bmod2)& r=3,\\0&r=0.\end{cases}
```

Use outside counts $(f,f,r,8-2f-r)$ and marked counts $(v,f-v,g,3+\mathbf 1_{j\lt39}-f-g)$. These columns have size 15 and meet $Y_0$ in seven or eight. Every outside label occurs exactly 24 times. Indeed the outside totals are $(96,96,96,312)$ with marked totals $(48,48,48,120)$.

Use this table for the rest. A star row occurs once at each vertex in the short template.

| Kind | Inside | Outside counts | Marked outside | Short | Long |
|---|---|---|---|---:|---:|
| $P_1$ | full | $(1,1,0,6)$ | $(0,0,0,3)$ | 34 | 132 |
| $P_2$ | full | $(2,2,0,4)$ | $(1,1,0,1)$ | 18 | 111 |
| $P_3$ | full | $(2,2,3,1)$ | $(1,1,1,0)$ | 16 | 48 |
| $B$ | empty | $(0,3,3,10)$ | $(0,2,1,4)$ | 18 | 102 |
| $A$ | empty | $(3,2,3,7)$ | as below | 58 | 306 |
| star | one star | $(1,2,1,8)$ | $(0,1,0,4)$ | 4 | 0 |

For rows of kind $A$, let $m$ be their number in this template. Take parameters $(u,v,w,e)=(106,66,106,14)$ for the short template and $(525,321,534,33)$ for the long one. Write $b_j(t)=1+\mathbf 1_{j\lt t-m}$ for $0\le j\lt m$. Use marked counts

```math
\bigl(b_j(u),b_j(v),b_j(w),7+\mathbf 1_{j\lt e}-b_j(u)-b_j(v)-b_j(w)\bigr).
```

The resulting loads are 70 and 366. In each template the four outside totals equal the part sizes times the load and the marked totals equal the marked part sizes times that load. For the long template subtract the separately balanced 75 columns before filling the remaining cycles. The star multiplicities contribute exactly two hits per pair label in the short template. Each star contains two marked tags. These counts give an intersection of at least seven with $Y_0$ in every row, including enlarged types.

## Where simultaneous extension fails

For a single permitted type take any 15 of its labels. Use the [three-axis cyclic cover](../sb-exchange/prices.md#the-orbit-at-the-upper-endpoint) of width $\lceil7h/15\rceil\le k$ on those labels. This is a genuine completion of that slice. One can choose a different labeling for each slice.

For a common completion even the 75 indicated minimum types suffice for a contradiction. If the width fraction were below $19/39\lt1/2$, every other-axis type would have size at least 15 and meet each of those rows in at least seven by slicing. Denote its inside and outside sizes by $a,x$. Counting against the 75 gives $75a+24x\ge75\cdot7$. This is exactly the uniform case of [the common price test](imbalance.md) for seven labels. In fact even after retaining just 73 of the 75 occurrences, we have

```math
a+x\ge15,\qquad 73a+24x\ge73\cdot7
\quad\Longrightarrow\quad 2a+x\ge19 .
```

If $2a+x\le18$ then $a\le3$ and $73a+24x\le432+25a\le507\lt511$. Averaging the conclusion over one axis gives a required load fraction at least $19/(2\cdot7+25)=19/39$. This lower bound exceeds even the unrestricted 31-label upper endpoint $15/31$. In particular any replacement of columns in the displayed list that permits a completion below $19/39$ has to change at least three occurrences per disjoint 75-column certificate. This counts changed positions after any reordering.

**Scope.** The obstruction holds for the specified family, and for any profile retaining one such certificate. Other lists selected from the family might use smaller supports. Neither retaining those columns nor retaining this family is a condition of the unrestricted problem.

[Templates.lean](Templates.lean) checks the progressions, the forced star counts from four of the six pair equalities, and the 73-row implication. [templates.py](templates.py) checks both actual lists, prices, distinctions, marked intersections, the separate cyclic covers and the elementary residue counts. The array lifting and the inference from all possible simultaneous profiles to necessary conditions use hand proofs.
