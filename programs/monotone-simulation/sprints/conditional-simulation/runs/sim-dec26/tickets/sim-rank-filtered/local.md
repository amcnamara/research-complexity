# Simultaneous comparison at every cutoff

Use the [modified bank](bank.md) and [the unchanged core and helper rules](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md#core-and-helpers). At a labelled pair record the central bit and three multisets of full degrees among common and the two exclusive classes, excluding the observed endpoints. Also record the following multiset for edges with both ends common,

```math
\left\{\,\min(d_i,d_j):\ ij\text{ is an edge inside the common set}\,\right\},
\qquad (6)
```

where degrees here are full. Its size is the unfiltered count. Its tails are the requested counts at **all** full-degree cutoffs. In particular, the argument permits a different cutoff at every pair of every test. Below, degrees within the active set are residual unless otherwise indicated.

A map of this profile must be increasing under additions on the full graph cube. It can distinguish any attainable profiles consistent with that condition. To compare the old graph $X$ with the heavier no $Y$ from one step, choose a subgraph $G$ of $Y$ for the observed pair. It suffices to exhibit two auxiliary graphs $`X'\subseteq G'`$ with the profiles of $X$ and $G$ at that **same labelled pair**. The auxiliary graphs may depend on the observation. They need no clique property. The inequality obtained is always between the original $X$ and the single $Y$.

Let $ab$ be the deleted edge, now using $b$ locally for a vertex. Call the seventeen helpers used in the advance of each endpoint its candidates. All start at degree $D$. We will frequently use the fact that any increase of a degree without further observed row or common edge changes can be supplied by edges to the isolated spare labels, avoiding the observers.

## Direct and disjoint pairs

**Direct payment.** Call the old main and matching profiles $U,V$. Both have the same common data including (6) by [equations (1)–(5)](bank.md). The exclusive data differ by one extra $D$ on each side for $V$, as in the [reference table](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#reference-profiles). On deleting $ab$ add only one cyclic candidate at either end. This keeps the common data and adds one degree $`D+1`$ exclusive per side. It dominates $V$ by adding a spare edge to one exclusive of residual degree $D$ per side of an actual $V$ realization. On inserting a matching edge alone the new profile dominates $U$ by adding two extra exclusives to an actual $U$ realization. Use active labels formerly isolated within the active set, already joined to $S$, and supply $`D-1`$ more edges to spare labels per exclusive. Neither operation changes (6). Any profile can be put at the required ordered pair by relabelling.

**Disjoint observation.** At $u,v$ disjoint from $a,b$, select candidates $x,y$ at $a,b$ avoiding $u,v$. Use

```math
G=X-ab+ax+by .
\qquad (7)
```

Both endpoint degrees are restored to $D$. Only $x,y$ increase, each to $`D+1`$, and the observed rows stay fixed. For this paragraph common means seen by both $u,v$.

* If neither endpoint is common, no changed edge is internal. If only $a$ is common, choose $x$ outside the common set using an observer missing $b$. At least three choices miss that observer by [candidate fact 1](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#available-new-neighbors). The other case follows by interchange.
* If both endpoints are common, one side has a common candidate, say $x$, by [candidate fact 3](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#available-new-neighbors). If either observer is outside $S$, take $y$ noncommon. Indeed that observer is a main, a remainder or a prefix helper. An opposite main misses all cyclic candidates. A same-side main sees at most one boundary in each group, since the two lengths have opposite slopes and the slot is distinct, even after its own advance. A remainder misses both prefix candidates and at least two cyclic candidates in its group. A prefix helper misses the prefix candidates in other groups. This leaves a choice after excluding both observers. Thus $ax$ replaces $ab$ with the same minimum $D$.

In these cases use $X$ with spare edges at $x,y$ as the upper realization. All surviving edges have the same two degrees there as in (7), and the changed internal edges just accounted for have the same minimum multiset. The joined clique contributes identically.

**Both observers in the joined clique.** All active labels are now common. A plain extra edge $xy$ would have minimum $`D+1`$, whereas the net change in (7) from the three edited edges is one minimum $D$. Choose cyclic $x,y$ and another cyclic vertex $z$ of degree $D$ distinct from them. There are $`18d`$ cyclic labels and at most $`54m`$ have advanced. Choose a remainder neighbor $w$ of $x$ and a cyclic-support neighbor $t$ of $z$. The latter exists since the original residual neighbors of a cyclic vertex without support number at most $`81d\lt D`$. The vertex $t$ has degree at most $`18d`$.

Take $`X'=X-xw-zt+xz+wt`$. Both inserted edges were absent. Degrees are unchanged, and the two minima are still $D$ and the degree of $t$. Now use $`G'=X'+xy`$. In comparing this to (7), the old edge $xw$ would have had minimum $`D+1`$ after the rise at $x$, while $xz$ now has minimum $D$. The edge with endpoint $t$ still has the same minimum. This compensates exactly for the extra unit at $xy$. Equivalently, after omitting unchanged edges the two lists of minima in $G'$ and $G$ are each $`D,D,D+1,\deg(t)`$, counting $ab$ on the former side and $ax,by$ on the latter. This is an equality for the whole of (6).

## Incident observation

Observe $a,z$ with $`z\ne b`$. If $z$ misses $b$, in (7) take $x$ missing $z$ and $y$ cyclic, avoiding $z$. The former exclusive $b$ is replaced by $x$ of one higher degree, and $y$ lies outside the common set. Adding spare edges to $b,y$ above $X$ realizes the new profile. No minimum in (6) changes.

Suppose instead that $z$ sees $b$. Let $L$ be the old active common set excluding $b$. Write $`l=|L|`$ and $`q=|N_X(b)\cap L|`$. Choose an independent set $T$ of $k$ candidates at $a$ seen by $z$, as follows.

| Observer $z$ | Set $T$ | Size |
| --- | --- | ---: |
| Main on the side of $a$ | The one visible boundary per group | 4 |
| Opposite main, cyclic helper or member of $S$ | All prefix candidates | 8 |
| Remainder or prefix helper | Two cyclic candidates per group in three visible groups | 6 |

A same-side main sees exactly the boundary indicated by its slot order. For a remainder use the three groups other than its own. A prefix helper sees all cyclic candidates. Different prefix candidates on a fixed side belong to different lists with no edges between them. Select a cyclic candidate $y$ at $b$ other than $z$, and use

```math
G=X-ab+by+\sum_{t\in T}at .
\qquad (8)
```

This notation inserts the indicated edges. The row of $z$ stays fixed. The old common $b$ becomes exclusive to $z$ with degree $D$. The $k$ old exclusives in $T$ become common with degree $`D+1`$. The vertex $y$ cannot be seen by $a$ and remains outside the common set.

### Splitting the incidences

Partition $L$ into high labels of degree at least $`D+1`$ and low labels of degree $D$. Write $h_1,h_0$ for their numbers and $p_1,p_0$ for the corresponding total numbers of edges from $T$ in $X$. All labels of $L$ are in the core or are helpers. We want a first row with exactly $q$ neighbors in $L$. The other $`k-1`$ rows will receive the remaining incidences. This is possible if

```math
\sum_{i=0}^1\max(0,p_i-(k-1)h_i)\le q\le
\sum_{i=0}^1\min(p_i,h_i).
\qquad (9)
```

Indeed each summand describes one endpoint of the allowed integer interval for the first row in that class. Both intervals are nonempty since $`p_i\le kh_i`$. Choose integers in them summing to $q$. Each leftover total fits in a rectangle of $`k-1`$ rows and $`h_i`$ columns. No column sums are prescribed.

We have $`l+1\le D\le93d`$. At least $`48d-1`$ remainder vertices are in $L$. The opposite endpoint $b$ sees them all, and it sees every core vertex of $L$. In particular

```math
q\ge48d-1,\qquad q\ge l-(27d+1),\qquad h_0\le45d+1 .
```

Every candidate sees at least $`32d-1`$ remainder labels in $L$, so $`p_1\ge h_1`$. At least two candidates each miss $`16d-1`$ or more of these labels, since $z$ omits at most one group or is itself a remainder vertex. Thus the first lower summand for the high class is at most $`\max(0,h_1-32d+2)`$. If it vanishes the other is at most $`h_0\le q`$. Otherwise their sum is at most $`l-32d+2\le q`$.

For the upper bound in (9) it remains to show $`p_0\ge q-h_1`$. Let $P$ be the number of low prefix helpers in $L$. The vertex $b$ misses every cyclic helper seen by $a$, so $`q-h_1\le 2d+P`$. In all there have been only $`48m`$ promoted prefix helpers, at most $`24m`$ on either side.

1. With eight prefix candidates every prefix in $L$ is seen at least once. Those on the opposite side are seen twice. There are at least $`4W-24m\ge2d`$ low opposite prefixes, since an opposite main sees its own four prefixes and the other cases see the whole opposite side. Thus $`p_0\ge P+2d`$.
2. With six cyclic candidates every prefix in $L$ is seen six times. For a remainder $z$ there are at least $`12d-24m`$ low opposite prefixes. A prefix helper on the side of $a$ sees all $`4d`$ opposite helpers in its group. One on the other side sees the entire own-side prefix of $a$ in its group, of length $W$. In fact at most $`3m`$ promoted boundaries of that prefix are present, one per earlier advance on that side. Thus in all cases $`5P\ge2d`$.
3. With four candidates, $b$ and $a$ have just $`8W`$ common prefix helpers, so $`q-h_1\le2d+8W`$. The four candidates collectively see all $`16d`$ opposite prefixes, also seen by $z$. Each sees every opposite main. Hence $`p_0\ge16d-24m+4(d-1-3m)\ge2d+8W`$ by $`16m\le d`$, $`r\le d/3`$ and $`d\ge24`$.

### Capacity inside the old common set

Keep the graph on $L$ except for balancing internal degrees among **low** vertices. We may arrange that every low internal degree is at most $`D-10`$. This is immediate if $`l-1\le D-10`$. Otherwise $z$ cannot be a helper since it would miss $`16d`$ remainder labels from the row of $a$. There are at least $`l-H-102m\ge16d`$ low helpers in $L$, subtracting even all promoted helpers. Each misses at least $`16d-1`$ remainder labels there. The average internal degree on the low class is at most

```math
l-1-\frac{16d(16d-1)}{h_0}\le D-10
\qquad (10)
```

by $`h_0\le93d`$. Move an edge from a low vertex with larger internal degree to one with smaller internal degree while the difference exceeds one. A neighbor missed by the latter and distinct from it exists by comparing rows after excluding their mutual edge. The sum of squared low internal degrees falls. Each move replaces one edge of minimum $D$ by another, and preserves all high internal degrees. Here minima refer to the **target** degrees after padding. This proves the cap.

Now use (9) for the $k$ rows, labelling the first by $b$ and the others by $`T\setminus\{t_1\}`$ for any $`t_1\in T`$. Set no internal edges among the rows. In $X'$ retain the observed rows of $X$, the balanced graph on $L$ and the allocated incidences. A low label in $L$ can take even $k$ more edges and both active observation edges. A high label has degree at least $`D+17`$, enough for $`l-1+k+2`$. The first row can take $q$ links since $b$ originally did. All other rows use at most $`l\le D-1`$ links plus at most one active observation edge. Keep all edges of $S$ to the active set and within $S$. Supply remaining required active degrees by edges to isolated labels as in [the original padding argument](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#two-nested-realizations). The $`386d`$ spares suffice even if $`z\in S`$ and every active label is observed. All targets are at most $`256d`$ and the same spare can serve different labels. The labels outside the observation have no degree requirement.

In $X'$ the first row is common with degree $D$ and all its $q$ links into $L$ have minimum $D$. This gives exactly the old profile. For $G'$ insert the links from $a$ to the other $`k-1`$ rows and increase $b,y$ by one degree each via spare edges. After interchanging the roles of $b$ and $`t_1`$, the classes and degrees match (8). All $k$ rows now have degree $`D+1`$. Their links into $L$ have $`p_1`$ minima $`D+1`$ and $`p_0`$ minima $D$, exactly as in (8). The unchanged common labels in $S$ see all active common labels in both realizations. Thus (6) agrees in full. This proves the last local comparison.
