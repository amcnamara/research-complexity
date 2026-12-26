# Recomputed observations when the whole graph survives

Use [the graph and notation (1)–(5)](graphs.md). At each ordered pair the profile is the bit, the three multisets of full degrees among common and each of the two exclusive neighbor classes, and the multiset of minimum full degrees of the edges inside the common class. Exclude the two observed labels from the classes. The tails of the last multiset are all the requested filtered edge counts. Pair maps are nondecreasing on the full graph cube as functions of these observations. In particular **the map applied after preprocessing** has this property on the full cube. Merely requiring monotonicity on the image of preprocessing would change the hypothesis.

## Matching the reference pairs

Before step $j$, take any fresh main slots $p,q$ in $I$ on opposite sides. Let their profile be $U$. For any fresh matching slot $p$ in $I$ take $`P_p,Q_{p+r}`$ with profile $V$. Let $`c=H-2+8W`$. Here are the active classes with residual degrees. Add $s$ to each, and add $s$ common labels of full degree $`s-1+3304d`$ in both profiles.

| Class | Degree | Main $U$ | Matching $V$ |
| --- | ---: | ---: | ---: |
| Common | $M$ | $`64d`$ | $`64d`$ |
| Common | $`D+17`$ | $`30m`$ | $`30m`$ |
| Common | $D$ | $`c-64d-30m`$ | $`c-64d-30m`$ |
| Each exclusive | $`D+17`$ | $`21m`$ | $`21m`$ |
| Each exclusive | $D$ | $`B+12d-4+r-21m`$ | $`B+12d-3+r-21m`$ |

The bit is one in $U$ and zero in $V$. There are no other classes of observed neighbors. The private low sets add only $B$ exclusives per side. For the cyclic and partner counts use this observation. For any earlier center $t$ the shifted triple $`u-r,u,u+r`$ has $u=t$ on a main side or $P$, and $`u=t+r`$ on $Q$. At any eligible index $x$ on that side $`|x-u|\lt r`$. Exactly one of the triple lies in $`[x-r,x)`$ and exactly one in $`(x,x+r]`$, including when $`x=u`$. There is no wrap in these windows for eligible indices. For cyclic helpers this first window counts earlier advances with a new helper in the old interval. For earlier partners of $P$ use the first window on the $P$ triple, and for those of $Q$ use the second on the $Q$ triple.

At a fresh position each earlier spent slot contributes one of its two prefix boundaries in every group, by the opposing slopes of (3). All opposite prefixes are visible. Thus the $`6m`$ promoted mains or dummies and $`24m`$ promoted boundaries are common. Each exclusive class has $`12m`$ other promoted boundaries, then $`9m`$ promoted cyclic neighbors in the core or $`8m`$ cyclic and $m$ earlier advanced partners in the matching component. The extra single private vertex accounts for the one extra exclusive there. The two eligible sides never see any high private set.

### Edges among all common labels

With $`A_r=\binom d2+(d+r)(1+r)`$, the induced active edge count at both pairs is

```math
E_r+24m=\binom{H-2}{2}
+8\left((50d-2)W+\binom W2-A_r\right)+4W^2+24m .
\qquad (6)
```

For the main pair this is the [slot cancellation](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/graphs.md#why-the-direct-edge-count-is-independent-of-slot). Within one group on one side, the sum of distances from $p$ to the $d$ slots plus $`L_pR_p`$ equals $`A_r`$. The old own-row overlaps for slots other than $p$ sum to $`(d-1)W-\sum_i|p-i|`$. List cliques add $`\binom W2-L_pR_p`$. There are $`48d+d-1`$ remainder and opposite main neighbors per prefix, four complete cross joins of size $`W^2`$ and $`3m`$ extra links per group and side from advances.

For matching, compare first with the same core calculation at the actual indices $`p,q=p+r`$. These slots are fresh. The comparison uses the three spent indices on each matching side, all nonzero. The algebra of (6) needs only freshness and the number of spent slots. Each dummy side omits slot zero instead of the observed index. In the first group calculation this inserts an overlap $W$ and removes $`W-p`$ on the first side, gaining $p$ edges. Similarly the other side gains $q$. The missing dummy edge loses one, and the omitted right-to-leading-left joins lose $`4(R_p+R_q)`$, counting each edge just once. Both leading sets of the added joins occur in full. The net correction is

```math
4(p+q)-1-4(1+p+r+1+q+r)+(8r+9)=0 .
\qquad (7)
```

### Edges above the lower degree

At residual cutoff strictly above $D$ through $`D+17`$ the answer on the active common set is

```math
\binom{64d}{2}+1536dm+198m^2-3m .
\qquad (8)
```

Indeed in the main calculation the $`6m`$ promoted mains see all remainder labels, and the $`24m`$ promoted boundaries see $`48d`$ each. The [count on promoted labels alone](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/bank.md#which-induced-counts-must-agree) uses $`k=3m`$ spent slots per side. In a group the links from same-side promoted mains to promoted common boundaries together with their list cliques contribute $`k^2`$, independently of the number above the observed slot. Opposite mains add $`k^2`$ per side and group, and the cross joins add $`k^2`$ per group. Adding $`\binom{2k}{2}`$ yields $`20k^2+\binom{2k}{2}=198m^2-3m`$. This argument allows either observed index as long as it is fresh. On the matching side the promoted slots have corresponding dummies, and **no correction in (7) changes an edge with two promoted or stationary ends**. Both omitted slot zero and the inserted fresh slot in the overlap comparison are low. So are the ends of the missing dummy edge and all fixed leading positions.

Above $`D+17`$ through $M$ only the complete $`64d`$ remainder or stationary labels remain. Above that the active part is empty. At each cutoff add the passing members of $S$, their clique and all their links to the active labels passing that cutoff. Thus the whole histogram agrees. In particular $U,V$ are fixed by $r,m$ before any choice of labelling or earlier history.

## Local comparisons

Let $X$ be an old yes and $Y$ the result of one step with chosen main edge $ab$ deleted. Here $b$ locally denotes a vertex. For each observed pair compare $X$ to a subgraph $G$ of $Y$ with only the necessary edits. It suffices to realize the profiles of $X,G$ by nested graphs at the same ordered pair. These auxiliary graphs may differ for each pair. Every resulting inequality concerns the **same** $X,Y$.

**Direct pair.** Use $`X-ab`$ plus one new cyclic neighbor at each end. The common data stay as in $V$, with one degree $D$ per exclusive class in $V$ replaced by $`D+1`$ in this graph. This is realized above $V$ using spare edges at two exclusives. At a fresh matching insertion $ij$ use $`X-ab+ij`$, a subgraph of $Y$. Its profile at $ij$ is identical to that of $`X+ij`$. Neither matching endpoint sees either deleted main endpoint, so removing $ab$ changes no observed degree or internal edge there. This profile dominates $U$. In an actual $U$ realization take the two single private vertices of the other component. Remove one supply edge from each in the lower realization. Their degrees and the affected supply degrees are unobserved there. Add one link to each main endpoint using one of these vertices, now giving two new exclusives of residual degree $D$. This is the insertion profile. Neither change alters the common minima. Relabel the realizations for the pair in question. If $f$ denotes its map, deletion therefore costs at most $`f(U)-f(V)`$ at its position. Insertion gains at least the corresponding difference at its own position and at least zero.

**Disjoint pairs.** Call the 17 new helpers at $a$ or $b$ its candidates. They all have old degree $D$. Use $`G=X-ab+ax+by`$ with candidates avoiding both observers. The [previous disjoint argument](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/local.md#direct-and-disjoint-pairs) applies with the following checks.

* If an observer misses $b$, at least three candidates at $a$ miss that observer and differ from it. For the old core rows this is [candidate fact 1](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#available-new-neighbors). New observers outside the core can see at most one kind of candidate, since private neighbors see at most prefixes and neither supply side sees both kinds. Interchange sides as needed.
* The active labels seeing both endpoints have not changed. Two observers seeing both endpoints see a common candidate on some side by [candidate fact 3](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/comparisons.md#available-new-neighbors). Any such active observer also misses at least three candidates on either side. A main sees at most one own boundary per group or misses all opposite cyclic helpers. A remainder misses its group. A prefix misses prefix lists in other groups.

Consequently if only $a$ is common choose $x$ noncommon. If both are common take $x$ common after interchanging sides as necessary, and $y$ noncommon whenever an observer is active. There is then either no internal edit or one edge of minimum $D$ replacing another. The observed rows are fixed and only $x,y$ increase by one. Adding spare edges at $x,y$ above $X$ gives the required upper profile.

For two observers in $S$ all active labels are common. Use cyclic $x,y$. Let $w$ be a supply neighbor of $x$ and $t$ an unadvanced main different from $a,b$. Choose a cyclic neighbor $z$ of $t$ of old degree $D$ different from $x,y$. Each list has $r$ neighbors of $t$ and at most $`3m`$ promoted entries. There are nine lists. Now $`xz,wt,xy`$ are absent. Set

```math
X'=X-xw-zt+xz+wt,\qquad G'=X'+xy .
\qquad (9)
```

All degrees and both removed minima $D$ agree between $X,X'$. Relative to unchanged edges, $G'$ has $`ab,xz,wt,xy`$ and $G$ has $`ax,by,xw,zt`$. Each contributes three minima $D$ and one $`D+1`$, and all degrees agree. This repairs the excess minimum of simply adding $`xy`$.

## Incident pairs

Observe $a,z$ with $`z\ne b`$. If $z$ misses $b$, take $x$ missing $z$ and $y$ cyclic different from $z$. In $`X-ab+ax+by`$ the former exclusive $b$ is replaced by $x$ of one higher degree. The increase at $y$ affects no common label. Supply edges to isolated spares at $b,y$ above $X$ realize this change.

Otherwise let $L$ be the old active common set excluding $b$. Choose an independent set $T$ of candidates at $a$ seen by $z$, and a cyclic candidate $y$ at $b$ different from $z$. Put

```math
G=X-ab+by+\sum_{t\in T}at .
\qquad (10)
```

Write $`L_0`$ for $L$ with the private low neighbors of $a$ removed. The removed labels see neither $b$ nor any candidate at $a$. Divide $`L_0`$ by residual degree equal to $D$ or above it, with sizes $`h_0,h_1`$. Let $q$ count links from $b$ to $`L_0`$, and $`p_i`$ links from $T$ to class $i$. Write $`k=|T|`$.

* For $z$ in the old core, helpers or $S$, the sets $`L_0`$, the degree classes and all the incidences just counted are exactly those of [the earlier split](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/local.md#splitting-the-incidences), with a common degree shift $B$. Use its same four visible prefix boundaries for a main on the side of $a$, all eight for an opposite main, cyclic observer or member of $S$, and six cyclic candidates in three visible groups for a remainder or prefix observer. The earlier bounds apply since $`d/4\le r\le d/3`$ and $`16m\le d`$.
* The only new possibility seeing $b$ is a low private neighbor of $b$. It sees both lists of one prefix group on the side of $a$. Take its two visible boundaries in that group. Here $`L=L_0`$ consists of the other eligible mains on the side of $b$ and the two prefixes of $a$ in this group. All see $b$, so $`q=h_0+h_1`$. Each eligible main there sees both candidates. Each prefix sees its own boundary. Thus $`h_i\le p_i\le2h_i`$, also when the eligible main or prefix has advanced.

In both cases the first row can have exactly $q$ links into $`L_0`$, with its contribution in each class in the interval

```math
[\max(0,p_i-(k-1)h_i),\ \min(h_i,p_i)] .
\qquad (11)
```

For the old rows this is the cited split, and for the new observer take $`h_i`$. The remaining links in each class fit into $`k-1`$ rows of width $`h_i`$.

Keep the observed rows, all of $S$ and its active links, and the original graph inside $L$. Replace links to $`L_0`$ from $b$ and $`T\setminus\{t_1\}`$ by the allocated rows, $b$ first, with no links to the removed private labels or among those rows. Here $`t_1`$ is any member of $T$. Discard all other unspecific active edges. Each label of $L$ needs room for at most eight additional row links and two active observation links.

* A same-side main in $L$ can see all $B$ private labels of $a$. The general cap of $`180d`$ asserted in the intermediate version fails here. Instead each of its nine cyclic lists gives a distinct neighbor outside $L$. In that list its original interval of length $r$ has a different start from the fresh interval of $a$, so it contains a position missed by $a$. This remains true after an advance of the other main since its interval only grows. The neighbor $a$ itself is a tenth label outside $L$. Thus this main's internal degree is at most its own residual target minus ten.
* All other labels of $L$ have internal degree at most $`116d+B/4=180d`$. There are no supply vertices in $L$. Opposite mains miss the private set of $a$, a prefix sees at most a quarter of it, and private vertices are independent. Each allocated row uses at most $`116d`$ links into $`L_0`$ and two active observation links.

Every required residual target is at least $`346d`$ and below $`3304d`$. Pad the active neighbors of the observed vertices to their old degrees with spare edges, avoiding observers. There are enough spares even if $`z\in S`$, since a spare can be used at different labels.

In this lower realization the first row is common at degree $D$, with all $q$ minima $D$. Add the links from $a$ to the other $`k-1`$ rows and increase $b,y$ by one each via spare edges. Now all $k$ rows have degree $`D+1`$. Interchanging $b$ with $`t_1`$ in the profile comparison gives exactly the class degrees of (10). Their links into $L$ contribute $`p_0`$ minima $D$ and $`p_1`$ minima $`D+1`$. All other active common edges and all joined-clique contributions match. This proves the incident comparison including every filtered tail.
