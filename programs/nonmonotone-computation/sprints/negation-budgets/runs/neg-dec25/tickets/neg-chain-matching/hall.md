# Hidden Hall imbalance and the cost of certifying acceptance

Consider the [matching interface](interface.md#rules-and-costs). With all restricted nullities and total edge count available, even **one** level of nullity forces exponentially many different positive certificates in the experiment below. This rules out a polynomial union of local tests, or even a polynomial DNF of their answers, for logarithmic mask budgets. A polynomial shared positive decoder works on this same family.

## Resources and statement

A circuit has $q$ sites in a fixed order. Filters may use any positive functions of earlier site **answers**, besides the cycle and count data. Raw edge bits enter only as specified in the interface. Use any number of schedules with at most $k$ parity guesses on each path, adaptive to the preceding guesses. Each schedule branches on both possible right sides and unions domains over successful branches. Sites may intersect these unions over schedules and repeat the procedure on the remaining domains, including vertex support. Before starting a fresh budget, merge the branches by the stated union and drop their local checks. Any mask that stays in force counts toward the path budget. The site returns one pass bit. The decoder is positive in the site answers and the cycle and count data. Sites and gates can have any fan-out.

At a given graph, a **certificate** is a subset $I$ of the sites. Set all earlier answers in the filter wiring to their indicator bits in $I$. Require that every site in $I$ passes on its resulting filtered graph and that the decoder accepts the vector $`\mathbf1_I`$ at the given cycle and count data. All passing sites of an actual accepting computation give one such certificate. Conversely any certificate implies acceptance by induction through the sites. Indeed local support is monotone in the domains for a fixed choice of schedules, and conjunction, union and repetition preserve this. A shared site appears at most once in $I$.

Let $L$ count a collection of distinct certificates sufficient to cover all accepted inputs among our designated yes graphs. One may choose any one valid certificate per such input. For static filters and a positive DNF decoder use the site sets of its terms. With feedback, the cost also includes any earlier sites needed for certification of these terms. In all cases $`L\le 2^q`$ if all subsets are allowed.

Use integers $`k,\ell\ge0`$, $`m=8(k+4)`$ and set

```math
B=4m+2\ell m^2,\qquad b=\left\lfloor\frac{n}{8B}\right\rfloor,\qquad
a=\left\lfloor\frac{n^2}{8}\right\rfloor .
```

Take $`b\ge1`$. For deterministic exact decision of perfect matching at nullity $a$,

```math
L \ \ge\ \left(\frac{m}{2(k+3)}\right)^b\ >\ 4^b .
```

For an input-independent distribution with pointwise error at most $`\epsilon<1/2`$, write $L$ for the number in a draw. For every $`0<\eta<1-2\epsilon`$,

```math
\mathbb E L\ \ge
(1-2\epsilon-\eta)
\left(1-\frac{m-k-3}{m^2}\right)^{-\eta b}.
```

At fixed error below one half this gives $`\exp(\Omega(b/m))`$. With $`k=O(\log n)`$, both bounds are superpolynomial even with the balanced chains of length three ($`\ell=1`$), or any polylogarithmic length. Direct edges ($`\ell=0`$) give $`b=\Theta(n/(k+1))`$. Any interval including the level inherits the bounds.

For example, with polynomially many sites, some accepted yes graph in the exact case requires $`\Omega(b/\log n)`$ sites in every certificate. Indeed there are at most $`(q+1)^s`$ subsets of size at most $s$ by recording indices with padding. An OR of static sites needs exponentially many sites. A general decoder may implicitly have exponentially many terms while using few gates. These statements concern **distinct accepting sets**, with no charge for masks or shared local computations.

## Balanced blocks

A block contains two copies of a complete $`m\times m`$ bipartite graph. Keep labels $1$ through $m$ for rows and for columns in the first copy. Reverse shores in the second copy so that the mate $`u'`$ of each original vertex $u$ lies on the other shore.

Replace each original edge in each copy by its own path of length $`2\ell+1`$, using $`\ell`$ fresh pairs of internal vertices. In a matching each path is either selected, with edge word $`101\ldots1`$, or unused, with word $`010\ldots0`$. Unused means the all-zero word of length one when $`\ell=0`$. Exactly-one at the internal vertices forces these two alternatives, also by propagation from either end. Each unused path covers just its internal vertices.

For each of the $2m$ mate pairs add private vertices $`p,p'`$ on the opposite shores from $`u,u'`$ respectively. Always add $up$. Add just one more edge according to the state of that label.

| State | Other edge | Forced matching edges | Original vertices left for the core |
|---|---|---|---|
| Inactive | $`u'p'`$ | $`up,u'p'`$ | Neither |
| Active | $`pp'`$ | $`pp'`$ | Both |

In the active state $`p'`$ forces $`pp'`$ and excludes $up$. In particular this switch creates no cycle. In either state exactly two edges occur. The block uses $B$ pairs. The complete list of simple cycles is fixed, and the nullity is $`2(m-1)^2`$, unchanged by subdivisions and pendant trees. Therefore **every** restricted nullity is fixed, even for restrictions cutting through paths. The block has a matching exactly when the numbers of active row and column labels coincide. Otherwise one of the two shores in the first copy has too few available partners, with the opposite defect in the second.

Take $b$ disjoint blocks. For padding let $`r=\lfloor(n-bB)/2\rfloor`$. Use an $`r\times r`$ spanning tree plus $`a-2b(m-1)^2`$ chords and give every one of these vertices a private leaf. Fill the remaining pairs by disjoint edges. The leaves force the entire padding matching regardless of the chords. The number of chords is feasible since $`m\le n/32`$, $`2bm^2\le nm/16`$, $`r\ge 7n/16-1`$ and $`n\ge1024`$. Thus it lies between zero and $`(r-1)^2`$. This also permits starts $`n^2/8+o(n^2)`$ rounded to integers for large $n$. Every input has the same weight and exactly the prescribed nullity.

The designated yes graphs have **one** active row and **one** active column in each block. There are $`m^{2b}`$ independent choices. Each has a unique matching. A passing site on any such graph must retain **every edge** of that matching. To see this, first force the private leaves in the switches and padding. This fixes inactive endpoints, hence all the paths incident to them, starting with a zero. The remaining two endpoints per copy force their connecting path. A missing required one leaves no support during this process. Extra checks only narrow the domains.

## What survives parity guesses

Use the following sufficient condition for a site to pass. Some of its retained paths, viewed as **logical edges** before subdivision, form one or more disjoint cores of minimum degree at least $`k+3`$. Every position on each of these paths permits both values. All other positions admit a fixed word covering every vertex exactly once outside these subdivided cores, with no fixed one incident to any core vertex. Extra retained edges may be set to zero. This condition makes no assumption that the cores have perfect matchings.

Keep the fixed values outside and both permissions on the stated paths. These domains support every vertex check. To see that the domains persist through a schedule, fix a permission to preserve. Choose either the empty set or a single logical edge as a partial matching, so the corresponding path words realize the desired value. Every other path takes the unused word. In particular the empty set suffices for a requested fixed value outside the cores. Denote this complete word by $z$. It need not cover all vertices.

Follow the branch prescribed by the parities of $z$, giving a list of at most $k$ masks. If a logical edge was selected, fix all paths incident to either of its endpoints according to $z$. This covers those endpoints. Each remaining original vertex loses at most one neighbor since the graph is simple and bipartite. Thus its degree among still free paths is at least $`k+2`$.

Whenever a mask sees just one free **position**, fix that position's entire path to its unused word. That mask can never see a free position again. At most $k$ paths are fixed this way. Every remaining original vertex has at least two free incident positions. Each internal vertex of a free path has exactly two. At all these vertices fixed incident positions are zero, so either value of any free position extends to an exactly-one tuple. All other vertices are correctly covered by fixed values. A mask with no free positions is satisfied by $z$. In a mask with at least two, any permitted value can be supported by adjusting another free bit. These supported subdomains survive every round along the branch, including rounds before all masks are added.

The union over successful branches therefore retains the requested permission. Applying this separately to each permission proves containment of the original domains after union, hence after intersection over schedules and any finite repetition. The argument works for any schedule choices, including choices informed by the input, so long as they use the stated branch and union rule. It does not assume that combining values supported by different branches gives a witness.

## Transferring one certificate

Fix a circuit and group accepted designated yes inputs by a chosen certificate $I$. Assume the group is nonempty. At the indicators of $I$ every site's retention bits are **constant across all graphs in this experiment**, since only the raw presence bits vary. For a block $j$ let $`P_j\subseteq[m]\times[m]`$ be the pairs chosen there by at least one member of the group. No independence across blocks is needed.

Suppose some $`P_j`$ contains a subgraph with row set $R$, column set $C$, unequal shore sizes and minimum degree at least $`k+3`$. Starting from any member of the group replace just block $j$ by the graph with exactly $`R,C`$ active. This graph fails matching. Nevertheless every site in $I$, evaluated at the indicators of $I$, retains enough edges to pass.

* The unchanged portion retains its full matching by the forced-edge argument.
* Each active label in the new block was active in some member, so its forced private edge is retained. Each inactive label was inactive in some member since more than one row and column occur in $`P_j`$. Hence both its private matching edges are retained too.
* For every logical edge of the subgraph in either copy, the site must keep all positions with a one in the selected word, since some member uses this edge. For **every** path it also keeps the ones of the unused word, because some member uses a different pair. Thus both copies of the subgraph have entirely free paths. Set the other paths to their unused words.

The sufficient condition applies with no other free positions needed. The decoder at this same certificate still accepts. This proves false acceptance. In particular earlier positive answers outside $I$ switching on cannot prevent the transfer. Even if schedule choices are allowed to depend on the input, the transfer uses the sufficient condition anew at the actual larger filters, by induction through $I$. Under such an extension one can always use full positive traces for the grouping, even without assuming monotonicity of schedule choice.

## Counting for exact and randomized decisions

In the exact case $`|P_j|>2m(k+3)`$ is impossible. Repeatedly peel vertices of degree at most $`k+3`$. At most $`2m(k+3)`$ edges can be lost, so a nonempty graph remains of minimum degree at least $`k+4`$. If the shores are equal, remove one vertex. Either way the required imbalanced subgraph exists. Each group thus covers at most $`(2m(k+3))^b`$ of the $`m^{2b}`$ designated inputs. Division proves the exact bound.

For error it matters that a false graph chosen after seeing the circuit need not have a small error probability. Independently of the draw take a uniform designated input $H$ and a uniform block $J$. Form $T$ by making every row and all columns except the last active there. It is always a no input.

For a fixed draw and group call a block sparse if its projection omits at least $`m-k-3`$ pairs. At every other block each vertex has degree at least $`k+4`$ in the projection, so deleting the last column gives the required subgraph for this **same** replacement. If $H$ is accepted and $T$ rejected, then $J$ must be sparse for the group of $H$. The probability of this event is at least $`1-2\epsilon`$ with the same draw used for both inputs. The contribution from groups with fewer than $`\eta b`$ sparse blocks is at most $`\eta`$ by uniform choice of $J$.

Each remaining group is contained in the product of its projections. Its fraction of the designated inputs is therefore at most

```math
\left(1-\frac{m-k-3}{m^2}\right)^{\eta b}.
```

Multiply by $L$, average over the draws and divide to obtain the stated expectation bound. The exponent loses a factor of order $m$ compared with the exact argument.

## What a positive decoder can do

The same family, including **arbitrary** active sets, has a small exact positive circuit. Use the [one-edge sites](interface.md#the-one-edge-test) on $`pp'`$ and $`u'p'`$ for each label. A passing site gives true evidence for the indicated state by presence. On every matchable graph the site for the actual state passes since its edge is forced in every matching. On a false graph both sites may fail, but they cannot both pass.

For a shore and a candidate count $t$, require at least $t$ active signals and at least $`m-t`$ inactive signals. If both hold, all signals for this shore are accounted for, and its true active count equals $t$. For a block OR over $`0\le t\le m`$ of the conjunction of the two shore tests at the same $t$. AND over blocks. The two count tables per shore use $`O(m^2)`$ shared binary gates by prefix thresholds. The $4mb$ unmasked sites and decoder together cost $`O(n^5)`$ gates since $`mb=O(n)`$. They use fixed filters and no rank queries. With feedback one last site can gate every edge by this answer and report it.

Thus input information about the switches is already accessible through the site bits. Giving arbitrary raw bits directly to filter logic would invalidate constancy at $I$. On this experiment a single such filter can count the two states from the two alternative edges themselves and gate the whole input by the answer. In general, a raw positive filter may likewise gate the input by any paid ordinary positive decision circuit. Neither this observation nor the certificate lower bound settles the size of a shared decoder on the whole promised level or band.
