# Re-pairing away from seven- and eight-cycles

LOCAL · [rank-five profiles](reduction.md) · [local packing lemma](packing.md) · [checks](regions.py) · candidate

Use the original class at girth at least seven, with isolates and minimum live degree two. In the live graph take the spanning subgraph consisting of all edges on simple seven- or eight-cycles. Call its components **regions**, including singletons. Keep the true degree of each vertex as auxiliary data.

Here are two consequences for **all** fixed ordinary two-variable votes through rank five.

* Bound per region of order greater than 46 the count of the three profiles `NP-GS`, `PQ-GS` and `Q-GS` **outside** the cubic configurations specified below. Then exact-half existence has a computable component bound and is effectively ultimately periodic within this class. Even an affine bound of slope strictly below $1/34$ works. The [weighted version](regions.md#the-budget-and-the-decision) can allow much more.
* In the unrestricted class the component bound needed for any balanced graph is at most linear in one plus the **total** count of those exceptional occurrences in large regions. Here it suffices to count only occurrences voting against `N-G`. In particular, one can have arbitrarily many degree-two vertices, short cycles and small regions per component at no cost to this parameter.

The second statement is a witness bound conditional on the input population. It leaves unrestricted periodicity open.

## All profiles are intrinsic to the regions

A single region with its degree data can be tested in isolation. Attach one fresh nine-cycle by a bridge for each missing incidence. Call the resulting extra parts caps. The cap sites all have profile `N-G`. Evaluate in the fixed environment of [the reduction](reduction.md#the-profile), including external padding for the live threshold.

The profile of every old site is unchanged. Here is a verification that also applies to arbitrary re-pairings of missing incidences that create no new cycle of length at most eight.

* The tree through layer three keeps every path using retained edges. A lateral edge between two third sites is exactly the closing edge of a seven-cycle through the mark. All its paths and degrees are retained.
* Each coincidence of two outward arrivals into the fourth layer gives an eight-cycle through the mark. Indeed an earlier common branch would give a cycle of length at most six. Thus the paths, their common endpoint, all further arrivals there and its degree are retained. If a nonbacktracking fourth step leads to an earlier layer it must be lateral, already accounted for. These observations work in both directions. In particular an eight-cycle whose opposite site is at distance three cannot silently change that comparison.
* Each branch leaving by a missing incidence during the first three steps supplies at least one third site, by the minimum degree. All its third sites have letter $N$ and supply ordinary fourth contacts $G$, since there is no lateral edge or multiple arrival there. For a fourth step using a missing incidence the same conclusion about $G$ applies. A single arrival always misses a third site and has a spare edge. Lowercase letters and full contacts are also determined. Any branch with such an early departure gives a third site absent from every retained comparison, and a new full contact or a new lateral neighbour covering the whole remainder would require a new short cycle.

For the cubic test below, if every third site has a lateral edge, every path through layer three lies on a seven-cycle. All those degrees and all saturated endpoints are then intrinsic too.

## A bounded component construction at exactly the old order

Suppose all regions have order at most $W$. Regard missing incidences as ports. Closed regions stay as they are. Set

```math
 A=3\cdot 2^8-2,\qquad M=16A.
```

If there are fewer than $M$ ports in total, keep their original pairing. Otherwise bundle odd-port regions in pairs, keeping even-port regions singly. Gather consecutive bundles until reaching at least $M$ ports, repeat and merge the last undersized tail into the last complete group. Each group has even total and at most $2M+2$ regions since each has at least one port and a final bundle adds at most two regions. This also covers a region with many ports.

Use the [distance switch](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#3-re-pairing-a-bounded-degree-multigraph) inside each group. Add pairs whose endpoints have current distance at least eight, including infinite distance. If stuck with ports left at $x,y$ (possibly equal), there are at most $3A$ free ports since all are within eight of $x$. More than $6A$ previously added pairs exist. At most $6A$ pairs meet the union of the two radius-eight balls at $x,y$. Choose an added pair $uv$ missing both balls, delete it, and insert $xv,uy$. No short cycle uses just one new edge. A cycle using both must cross the distance gap again or use an old remaining path from $u$ to $v$, of length at least eight by the invariant on added edges. This also proves simplicity. Each step consumes two ports.

The output preserves every degree, region and profile on the same sites, including the isolates. Its component bound is $`(2M+2)W`$. This step preserves all votes simultaneously.

## Which sites in a large region can dissent?

Use the orientation giving `N-G` score $+1$ in the chosen isolate stratum. Suppose the nine [majority rows](reduction.md#nine-strict-majorities) all have that answer. Work in a region of order $n$ greater than 46. Call a profile **tiny** if it contains a lowercase letter, $U$ or $V$. Every other profile present has $G$, by the four-ball bound. Write

```math
 H=\{\texttt{NP-GS},\texttt{PQ-GS},\texttt{Q-GS}\}.
```

Let $R$ consist of sites cubic through distance **three** with all third sites incident to lateral edges and some **cubic** fourth site having all neighbours in the third layer. These sites are in $H$. Let $B$ be their closed one-neighbourhood. Every incident edge at a site of $R$ lies in the region. We have

```math
 17|R|\le 8|B|.
```

Indeed the [local proof](packing.md#finite-proof-of-the-local-step) needs only cubic degrees through layer three and the chosen saturated triple at each tested centre. Other fourth-layer blocks of size one or two were allowed to have arbitrarily available spare ports up to degree three, so a true degree of two only removes possibilities. A presentation with every recorded vertex already cubic would close the whole component. The first and second neighbour tests require a triple at the new centre too, exactly as before. Vertices of $R$ within two steps belong to the same region by the first-edge observation at **both** ends. Sum the [one-ball moments](packing.md#a-packing-lemma) over $B$ alone since all other multiplicities vanish. This gives the bound.

A site of $H$ outside $R$ has an actual degree-two obstruction. For `NP-GS` some seven-cycle through it has a degree-two site. Otherwise all lateral sites have lateral degree two, hence form cycles. A nine-cycle is impossible by the [sibling argument](reduction.md#first-uncovered-cases), valid with at most two second sites per branch. A twelve-cycle leaves no $N$. For the other two profiles every path through layer three lies on a seven-cycle. Thus either some such cycle contains a degree-two site or the saturated fourth sites have degree two. This explains why a bound on these occurrences contains the cubic case.

## Tiny sites cost less than half

At a tiny site all neighbours and second neighbours have degree two, by the [one-per-branch argument](reduction.md#removing-all-exceptional-profiles-from-the-projection-problem). The site lies on a seven- or eight-cycle. We specify disjoint sets of reserved vertices inside the region and outside $B$.

1. For a degree-two tiny site take the whole maximal string of degree-two vertices containing it, once per string. It has at least five vertices. The short cycle must use the entire string. A purely degree-two cycle or just one cubic site on that cycle gives a region of order at most eight, since no other short cycle can use the one remaining port. Hence the two cubic ends are distinct and the string has length $t$ equal to five or six, counting internal vertices. At most $`t-4`$ positions can be tiny, at most one third of the string. On a seven-cycle the two third sites are cubic, giving `q-G`. On an eight-cycle at least one third site is cubic and the opposite point is a full contact, giving `N-GU` or `N-GV`. No spare arrival can coincide across the short side of the cycle, by girth.
2. For a cubic tiny site reserve itself and its three neighbours. With a lowercase letter one third site is cubic and touches both other third sites. The two remaining arms therefore reach it in four steps, the first in three. If either of the two other third sites has degree two, this configuration has at most one exit and the region is small. Otherwise both are cubic, giving `Qp-G`. With a full fourth contact it must be cubic and the three arms reach it in four steps. At least one third site has an extra port since the region is large. No two can have a further common neighbour or lateral edge by girth. The profile is `N-GV`. In either configuration the initial arms run to cubic vertices within four steps, so the reserved neighbours are outside the long strings. Different such reservations are disjoint since every second neighbour of a cubic tiny site has degree two.

All reservations are on the indicated short cycles. Each reserved site is within one step of degree two, excluding membership in $B$. Write $D_0$ for their union, and $O$ for the rest outside $`B\cup D_0`$. The three sets are intrinsic. In particular a string used above is on a retained cycle, as are all the arms of a cubic tiny site.

Thus at most four tiny profiles occur in large regions. Put $`b=|B|`$, $`d=|D_0|`$, $`o=|O|`$ and let $h$ count the marks in $H$ outside $R$. For the negative count $w$ in this region,

```math
 w\le 8b/17+d/3+h,\qquad
 n-2w\ge b/17+d/3+o-2h. \qquad (1)
```

This bound is valid even counting only the dissenting marks among the $h$ sites. The declarations `AllVotes.region` and `AllVotes.regionSum` in [the arithmetic checks](Packing.lean) verify the weighted inequality and its summed consequence below using propositional extensionality and quotient soundness. The packing and reservations are hypotheses there.

## Small corrections in every stratum

The three following cases compute the gcd of the number of negative live sites whenever a strict negative graph is available. All correction pieces have regions of order at most 46. Run `python3 -B regions.py` with assertions enabled. Use the notation $`J(n;t)`$ and $`P(n,k)`$ of the [two tables](packing.md#cubic-populations). Capping a list of sites means attaching one fresh nine-cycle by a bridge at each. Let $A_1,A_2$ be

```math
 J(28;14,0,9,0,-9,-6,6),\qquad
 J(32;16,9,-9,-6,0,6,-7,7).
```

* If one of the eight other majority profiles dissents, the gcd is one. Take the two majority tables, omit any graph using letters outside the nine profiles, and add the following six pieces. Cap sites $0,2$ of a seven-cycle, cap $0,1,3$ of a seven-cycle and separately of an eight-cycle, delete the edge from zero to one of $`J(36;18,7,-7)`$, cap $2,7$ of $`J(25;11,-11,0,6,-6)`$, and cap $1,8,15$ of $A_1$. All six use only the nine profiles. For each nonempty subset of the eight, sum its counts within each retained piece and take the gcd across pieces. The 255 finite calculations all give one.
* Otherwise a dissent on $H$ gives gcd one by the first three rows below. In the absence of either preceding case, a dissent on a large-region tiny profile gives gcd one by the last four rows. Each indicated profile occurs exactly once. The remaining profiles are among the nine in the first three rows, and among the twelve in the last four.
* If none dissent, all negative live sites are in regions of order at most 46. Enumerate these regions with degree data, cap each individually, and take the gcd of their negative counts. This works in both directions by the intrinsic profile property and positivity on caps. The same argument tests for a negative region itself, using its score **before** capping.

Here $`\Theta(a,b,c)`$ has three internally disjoint paths of the given edge lengths between two ends. Number the ends zero and one, then internal sites from two onwards in path order, going from zero to one on each path.

| Profile | Graph before capping | Sites capped |
|---|---|---|
| `NP-GS` | $`\Theta(3,4,5)`$ | 4 |
| `PQ-GS` | $A_1$ | 1, 8 |
| `Q-GS` | $A_2$ | 4, 12, 20 |
| `q-G` | seven-cycle | 0, 1 |
| `N-GU` | eight-cycle | 0, 1, 2 |
| `N-GV` | eight-cycle | 0, 2 |
| `Qp-G` | $`\Theta(3,4,4)`$ | 6, 9 |

## The budget and the decision

For a fixed rational $`0\lt\lambda\le1`$ and fixed nonnegative rational $K$, impose only the following per-region test when $`n\gt46`$.

```math
 2h\le (1-\lambda)(b/17+d/3+o)+K. \qquad (2)
```

For example $`h\le\alpha n+L`$ with $`0\le\alpha\lt1/34`$ and nonnegative fixed $L$ implies (2) with $`\lambda=1-34\alpha`$ and $K=2L$. One may impose this affine test itself for rational parameters, or restrict further by any decidable intrinsic region property as long as all regions up to 46 are allowed. In the latter case keep (2) on the larger ones. This gives the following finite procedure within the indicated class.

Work one isolate stratum at a time. Handle small live order and the variable negative isolate case as in [the order calculation](reduction.md#a-strict-majority-at-the-prescribed-order), using only cycles of size nine through seventeen for large positive fillers. In the other cases the live score of a balanced graph is at most two.

Test every permitted region with degree labels through

```math
 W=\max\left(46,\left\lfloor17(2+K)/\lambda\right\rfloor\right).
```

Enumerate connected simple graphs whose every edge belongs to a seven- or eight-cycle and also singleton sites, with assigned live degrees two or three no smaller than internal degrees. Check girth and the stated tests. Capping verifies realizability. A negative region yields a strict negative live graph by taking $M$ copies and re-pairing all ports. The total is even and either zero or at least $M$. Here $M$ is the even replication count above, and the pairing construction needs no prior external edges in the large-port case. Closed regions can just be kept. Use the computed gcd, correction pieces, copies of the strict negative graph and positive fillers as in [the residue proof](reduction.md#a-strict-majority-at-the-prescribed-order). All of these meet the same restriction, so this branch realizes the exact eventual congruence.

Otherwise all nine majority answers agree, since their examples have only small regions. By (1) and (2) every larger untested region scores at least $`\lambda n/17-K\gt2`$. All tested ones have nonnegative score. Hence only regions through $W$ occur in a balanced graph. Apply the bounded component construction. Enumerate the resulting bounded connected pieces satisfying the class conditions, and use the actual isolate number and the fixed environment for the live counts. Nonnegative multiplicities, the live threshold, the isolate stratum, positive total order and exact half are Presburger constraints. This proves effective ultimate periodicity and a computable component bound in the class.

**Unrestricted estimate.** Instead test only through 46. A strict negative region again supplies an absolute computable bound by the same corrections. Otherwise sum (1) over all larger regions. If their total size is $N$ and their number of dissenting $H$ sites outside $R$ is $z$, then $`N\le17(2+2z)`$. Re-pair with $`W=\max(46,17(2+2z))`$. This proves the linear witness bound. It also shows that any unbounded family escaping all these bounds would need a large region in which the weighted budget is tight or exceeded. For example a uniform positive margin in (2) on just **one witness per accepted size**, with computable parameters, already suffices by applying the restricted decision.

## Adverse families

Positive density of the residual marks is possible in a single arbitrarily large region. The following tests show why the unweighted affine bound is insufficient by itself. Take a line of copies of the indicated graph and add the two edges shown from each copy to its successor. Let $A_0$ be $`J(35;17,-6,6,-17,0,0,0)`$. Let $A_3$ consist of a seven-cycle followed by $A_2$ with indices shifted by seven, adding edges from 3 to 11 and 5 to 19.

| Profile outside $R$ | Piece | Edges to next | Distances within the two pieces | Per interior copy |
|---|---|---|---|---:|
| `NP-GS` | $A_0$ | $`(4,6),(5,11)`$ | 1 and 5 | 7 of 35 |
| `PQ-GS` | $A_1$ | $`(3,17),(10,24)`$ | 3 and 3 | 4 of 28 |
| `Q-GS` | $A_3$ | $`(0,1),(2,4)`$ | 2 and 3 | 2 of 39 |

Every single piece is one region. At an interface the two edges and the shortest paths give length seven or eight and no shorter cycle using just that interface. A simple cycle spanning at least two interfaces uses both edges of each crossed cut. The four or more crossing edges are vertex-disjoint, hence at least eight edges are needed. The graph remains simple and subcubic. The [replay](regions.py) verifies all eleven positions of each eleven-copy line, comparing every profile with the separately capped region. The two end counts are eight each in the first row and equal the interior counts otherwise. These calculations extend to arbitrary longer lines by locality through four edges with degrees, since a walk of four steps can move at most four copies. All three densities exceed $1/34$. They do not demonstrate failure of (2) for every choice of parameters or failure of periodicity. In contrast, connecting a line of seven-cycles or eight-cycles by single bridges gives arbitrarily many tiny sites and only small regions.
