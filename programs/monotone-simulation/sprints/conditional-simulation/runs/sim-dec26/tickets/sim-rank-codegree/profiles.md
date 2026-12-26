# Raw pair comparisons with the added blocks

Use [the graph in (1)–(4)](blocks.md). Write $a,b$ for the main endpoints removed from adjacency, and $X,Y$ for the same intact and heavier inputs throughout a step. This note deals with the raw comparison used in the identity case of (4).

## Profiles before labelling

At an observed pair the data consist of the edge bit, the three full-degree multisets of common and two exclusive neighbor sets, and the multiset of minima of full endpoint degrees over all edges inside the common set. The observers are excluded from the sets. An allowed map increases on edge inclusion on the whole graph cube. Therefore any two profiles at that labelled pair realized by nested graphs give the corresponding inequality. The realizations can be different for different pairs. As in [the preceding comparison](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#local-comparisons), it suffices to dominate the old profile by that of **some subgraph of the one $Y$** at each unaffected pair.

Let $U$ be the profile at a fresh crossing deletion and $V$ that at a fresh central matching insertion before the step. Use [the reference table and (6)–(8)](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#matching-the-reference-pairs) with these changes.

1. Shift every old active degree there by $`\delta=1920d`$. No supply label occurs in those rows. Replace the full degree of each member of $S$ by $`s-1+8104d`$. Apply the same changes to both ends before computing each minimum. No block is common. These rules preserve equality of **all** common data.
2. Add the corresponding eight side blocks to each exclusive list. They give the same multiset on either side of either pair, by (2) and the symmetry of the side block degrees. In particular the profiles remain symmetric in their two rows. They depend on the schedule position, before the history or the labelling.
3. With $`D=256d+86d+3+17r`$ and $`D'=D+\delta`$, each exclusive list of $V$ still has just one extra entry of full degree $`s+D'`$ compared with $U$. The bit changes from one to zero.

### Direct comparison and partner payment

For deletion take $`X-ab+ax+by`$ with a new cyclic helper at each end. These are exclusive additions of residual degree $`D'+1`$. The result dominates $V$ by raising the two extra exclusives via spare edges. For a chosen fresh insertion $ij$ use $`X-ab+ij\subseteq Y`$. The deletion is invisible at this pair since neither matching row contains either main. Inserting the edge alone changes only the bit there. This profile dominates $U$. In a realization of $U$, remove one supply incidence from each matching single private vertex, then add one of these vertices to each main row. The two lower degree changes are invisible in $U$ since neither the single labels nor the supplies are in those rows. Adding the two incidences supplies the two extra exclusives at residual degree $`D'`$. The two realizations can be relabelled to any specified pair.

Thus for any labelled postprocessing map $f$, the loss at a deletion is at most the positive part of $`f(U)-f(V)`$. The gain at a chosen insertion is at least that positive part for its own map, using inclusion for the zero lower bound at the insertion.

## Observers disjoint from the deletion

The [old proof for disjoint observers](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#local-comparisons) uses two candidate properties. A candidate is a new neighbor from one of the 17 helper incidences of a main advance. All start at residual degree $`D'`$.

* An observer missing $b$ misses at least three candidates at $a$ different from itself. Each new block misses at least four prefix candidates, independently of which main it sees. This leaves the old avoidance argument intact.
* No new observer sees both $a$ and $b$. For two observers seeing both, the old common candidate and the old choice of a candidate outside the common set when one observer is active are unchanged.

Indeed choose $`G=X-ab+ax+by`$ with $x,y$ avoiding both observers. If neither endpoint is common there is no changed internal edge. If only $a$ is common take $x$ noncommon. If both are common and some observer is active, after a possible interchange take $x$ common and $y$ noncommon. Here one internal edge of minimum $`s+D'`$ replaces another. The observed rows stay fixed. In each case adding spare edges at $x,y$ above $X$ gives the profile of $G$.

When both observers lie in $S$, use [the degree-preserving switch (9)](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#local-comparisons). Its cyclic vertices and unadvanced main still have equal degree $`D'`$ residually, and its supply neighbor has strictly larger degree since it also sees all twenty blocks. The changed edges on either side of the upper comparison still give three minima $`s+D'`$ and one $`s+D'+1`$. Every edge to the blocks has identical degrees on both realizations being matched.

## Incident observers

Observe $a,z$ with $`z\ne b`$. If $z$ misses $b$, choose $x$ missing $z$ and $y$ cyclic and different from $z$. Then in $`X-ab+ax+by`$ the lost exclusive $b$ is replaced by $x$ of one larger degree and $y$ stays outside the common set. Raising $b,y$ using spare edges above $X$ realizes this profile.

Suppose $z$ sees $b$. Use [the incident construction (10)–(11)](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#incident-pairs). Write $L$ for the old active common set of $a,z$ excluding $b$, now including any common block labels. Take an independent set $T$ of $k$ candidates of $a$ seen by $z$, and $y$ a cyclic candidate of $b$ different from $z$. Use

```math
G=X-ab+by+\sum_{u\in T}au .
\qquad (5)
```

The first of $k$ allocated rows must reproduce the number of old incidences from $b$ into $L$. After promotion the rows together must reproduce the two totals from $T$ into the columns of $L$ of residual degrees $`D'`$ and strictly above $`D'`$. For block columns we will match each individual column total, so even a different degree range for those columns causes no difficulty.

### Old observers and new columns

For an old observer keep the earlier choice of $T$ and its split on the old columns, all relevant old degrees shifted by $`\delta`$. No supply label is in $L$. Private low neighbors of $a$ still see neither $b$ nor the chosen candidates. The candidates for a remainder or prefix observer are taken from the first eight cyclic lists, using lists $g$ and $`g+4`$ in each of three visible groups.

Each extra column belongs to a block on the side of $a$. It misses $b$ and sees **strictly fewer than** $k$ members of $T$.

| Observer | Why a candidate is missed |
| --- | --- |
| Main on the side of $a$ | Its four visible prefix boundaries have one common direction by the slopes of the two segment lengths. The block alternates directions across groups. |
| Opposite main, core cyclic helper or member of $S$ | Among eight boundaries the block sees only one per group. |
| Remainder or prefix helper | Each chosen cyclic pair has opposite $`\beta`$ bits. |
| Low private label of $b$ | Of the two boundaries in its group the block sees only one. |

Give the first row zero in each such column. Its remaining total fits among the other $`k-1`$ rows. These choices preserve the minima after promotion even if the new labels have residual degree below $`D'`$.

### New observers

Only a side block of $b$ can give a new $z$ seeing $b$. There are no block columns in $L$ because distinct blocks are disjoint with no joins, and the block of $z$ misses $a$. Select one visible prefix boundary of $a$ in each of the four groups. They are independent. For each column $u$ of $L$ put $`p(u)=|N_X(u)\cap T|`$. Then

```math
[bu\in X]\le p(u)\le 3+[bu\in X].
\qquad (6)
```

The other mains of the side of $b$ see every chosen boundary and see $b$. The visible remainder labels see three and see $b$. Each visible prefix of the side of $a$ belongs to the list of the chosen boundary in that group, so sees it and sees $b$. A prefix on the side of $b$ sees the chosen boundary of its group only. Private low neighbors of $a$ see neither. There are no mains or cyclic labels of the side of $a$ visible to $z$, and $a$ sees no cyclic label on the other side. These cases exhaust $L$. Assign the first row its actual $b$ incidences, then place the remaining totals column by column in the three other rows.

### Capacity and realization

Keep the observed rows, $S$ and its joins, and the graph on $L$. Allocate the first row to $b$, the others to $`T\setminus\{t_1\}`$ for any $`t_1\in T`$, with no edges among allocated rows. Drop other unspecified active edges.

* Each old column has at least ten available incidences. For a main on the side of $a$ the [nine cyclic differences and the observing vertex](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md#incident-pairs) are still outside $L$. Other old columns have at most $`180d+\delta`$ internal neighbors and target at least $`346d+\delta`$. Each block column has the entire old supply biclique outside $L$ as neighbors, giving more than ten units of room. Eight allocated and two observation incidences suffice.
* Each allocated row can use at most $`116d+\delta`$ columns and two active observation links because it never needs a link to the private low neighbors of $a$. Rows outside this assignment and $L$ need only their observed links. Pad all required residual degrees to their original targets with edges to isolated spare labels. There are more spares than active labels, and distinct active labels may use the same spare. Allow one extra incidence for the upper realization.

In the lower realization $b$ is common at degree $`D'`$ residually. Its old incidences into non-block columns all have minimum $`s+D'`$, and it has no links to block columns. This gives the old profile. Insert the links from $a$ to the other allocated rows and raise $b,y$ by one with spare edges. Now all allocated rows have residual degree $`D'+1`$. Interchange the roles of $b$ and $`t_1`$ in the profile of (5). The remaining exclusive has degree $`D'`$ residually, and all common row counts agree. The two old column totals and the individual block totals give every induced minimum. All joined-clique contributions agree as well. This proves the comparison at every incident pair.
