# The graph on individual ports

In [the counterexample](counterexample.md), identifying all port words at each vertex can turn an easy set of tests into a graph of linear carving width. Keeping their names distinct gives a necessary bound for **every** seed and a matching criterion for the three-data seed. Here $L$ is any simple graph of maximum degree at most the fixed $`\Delta\ge1`$. Use all the ports in the question, including ports at isolated vertices.

Let $`\mathcal S`$ be any collection of inconsistent port pairs. They may include disagreements at one vertex. Let $J$ have all **raw port names** as vertices and the pairs of $`\mathcal S`$ as edges. Its maximum degree is at most $`d=(\Delta+1)2^\Delta`$. In the bank $`F=t(PM\lor Q)h(X\lor Qa)`$ consider any exact one-NOT redesign. Let $`A',D'`$ be its positive low and high cofactors, $`G'`$ its positive guard, $`B_*`$ its binary count and $`w_*\ge1`$ its maximum individual default rectangle price, rounded up to one if needed.

On a fraction $`\alpha\gt0`$ of the uniform consistent orientations let $`A'`$ miss some true point at $`t=M=1`$. For each pair in $`\mathcal S`$ assume that at just those ports, $`t=1,X=0`$ and some bank subset of a fixed $T$, the high cofactor is falsely one. Then

```math
\mathrm{cw}(J)\le O_\Delta\left(1+|T|+\log_2\frac{1+B_* w_*}{\alpha}\right). \qquad (6)
```

The sufficient test is actually just high guard at the specified ports with $`t=1,a=T,X=0`$. A false positive forces high guard on the smaller word by exactness, so positivity gives this test. No restrictions on the rest of the redesign are used.

## Proving (6) without occupancy of splices

This adapts [the union-of-supports proof of (1)](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/cuts.md#a-cut-bound-for-every-redesign) to random edge reports. A high proof selects one tagged child at an OR and both ordered children at an AND after the NOT is replaced everywhere by one. It passes if the guard vanishes at its raw support. Every passing support is true, by evaluating the high cofactor there. A physical gate's cover is over all subproofs versus all single-hole contexts, so we can splice even at shared gates. Pull back any deduplicated rows and columns.

Put $`p=2^{-\Delta}`$. Any $s$ specified port names contain at least $`s/d`$ names based at distinct pairwise nonadjacent vertices of $L$. Greedily retaining one name removes at most $d$ candidates. The corresponding events that a random orientation uses those ports are independent, each of probability at least $p$. Thus the probability of avoiding all the specified names is at most $`e^{-ps/d}`$. For $Y$ the number of them used,

```math
\mathbb E\,2^{-Y}\le(1-p/2)^{s/d},\qquad
\Pr[Y\lt ps/(4d)]\le e^{-ps/(4d)}. \qquad (7)
```

Let $`R\le B_*w_*`$ be the sum of cover counts on binary gates. Set $`b=|T|`$ and

```math
K=\left\lceil(16d/p)\ln\big(4\cdot 2^b(R+1)/\alpha\big)\right\rceil .
```

For **any** set $W$ of $`s\ge K`$ port names, a fraction at least $`\alpha/2`$ of all orientations have both the low error and $`Y\ge ps/(4d)\gt3`$. Choose one missed true input per such orientation. The guard is low and some high proof is enabled. Its support is a true subset of the chosen word by positivity of the guard and exactness. There is no conflict in this subset. Hence it still contains every prescribed port and all bank bits. This use of occupancy is confined to the original witnesses.

Weight each proof occurrence by the number of **distinct** names from $W$ in it. Descend from the root along the chosen OR child or the heavier AND child, stopping at the first weight at most $`2Y/3`$. It exceeds $`Y/3`$ by subadditivity. This occurrence is binary. Group the orientations by physical gate, a covering rectangle containing the chosen incidence and the inside subset of $T$. There are at most $`2^b R`$ groups with $`R\ge1`$. Some group has mass at least $`\alpha/(2^{b+1}R)`$ under the original distribution.

Every splice within this group passes. Every marker of $T$ absent inside must occur in each exterior. Also $t$ is globally mandatory on every true support. Let $I,O$ be the unions of port names appearing respectively inside and outside in this group. No edge of $J$ goes from $I$ to $O$. Such a pair in a splice would force high guard by the test. In particular, names in $`I\cap O`$ have no neighbors in $`I\cup O`$. The set $Z$ of all other names, outside $`I\cup O`$, is avoided by the group, so

```math
|Z|\le(d/p)\ln(2^{b+1}R/\alpha)\le K.
```

Put $`I\setminus O`$ inside, $`O\setminus I`$ outside and assign the overlap to agree with one reference occurrence, putting its repeated names inside. Others can go anywhere. At least $`Y/3`$ reference names from $W$ occur inside and at least $`Y/3`$ do not occur inside but do occur outside. Thus both sides have at least $`\rho s`$ names from $W$, with $`\rho=p/(12d)`$. At most $`dK`$ edges of $J$ cross, since every crossing touches $Z$. There was no need to give **vertices of the original graph** a common side.

### Turning the cuts into a single tree

For later use, consider any graph of maximum degree $D\ge1$ with such ambient cuts. Suppose every set $W$ of size at least $K$ has a cut costing at most $DK$ and placing at least $`\rho|W|`$ elements on either side. To split a current part with $e$ edges leaving it, let $W$ be the vertices of that part incident to these edges. If $`|W|\lt K`$, split off any singleton unless the part is already a leaf. Both child boundaries have size at most $`e+D\le DK`$. Otherwise intersect the part with the ambient cut. Both children are nonempty. Each loses at least $`\rho|W|\ge\rho e/D`$ old boundary edges and gains at most $DK$ new ones. The child boundary is at most $`(1-\rho/D)e+DK`$, keeping it at most $`D^2K/\rho`$ starting from zero. Apply this with $D=d$ to prove (6).

## Attaining the dependence on the graph of names

Use the fixed seed in [(2)](counterexample.md#exact-circuit-and-both-cofactors), any set $`\mathcal S`$ and its graph $J$. Take $S$ to be the OR of these conflict products and $U$ the OR of the others. An empty OR is zero. Keep (4) except for one change. Replace $R$ by the positive threshold

```math
R=[\text{at least }m\text{ distinct raw ports are on}]. \qquad (8)
```

With $`Q=0`$ at most one port per vertex can be present, so again $`R=P`$. This is the only hypothesis about $R$ used for (5). Spurious proofs with several ports at one vertex are safe because on a conflict $M$ fills $Y$ in the other branches. Thus (5) holds on the full cube and the selected pairs have the required errors at $`T=\{y\}`$. All other isolated conflicting pairs are correct. As before $`\alpha=1`$.

Put $`k=\mathrm{cw}(J)`$ and $`l=|V(J)|\le 2^\Delta m`$. Use a binary carving tree of width $k$ on the port names. At every node with leaf set $V$ compute all counts from zero through $`\min(m,|V|)`$. A count $i$ asks for at least $i$ present ports there. Count zero has the single proof one. At a leaf count one uses the raw bit. At an internal node the alternatives for $i$ are ANDs for every split $`i=j+(i-j)`$ into available child counts. Use a private binary OR tree per count and allow all counts to share the child states. Every proof selects exactly $i$ distinct ports in $V$, and every such subset has a proof. Output count $m$.

A join of tree parts of sizes $a,b$ costs at most $`2(ab+a+b)\le6ab`$ binary gates. Each unordered leaf pair contributes at its lowest common ancestor exactly once. Thus the threshold costs at most $`6\binom{l}{2}`$ and the remaining work costs $`O_\Delta(m)`$.

A complete proof through the threshold contains the entire bank. By (4) it passes exactly if $y$ is absent and the selected port set contains no edge of $J$. Take any internal count gate, split AND or partial OR for a node $V$. Its interior uses names of $V$ only. No exterior of that gate supplies any name of $V$, since the path to the root only adjoins siblings of ancestor subtrees, with a single choice at each OR. This holds over **all** its uses. Omit internally conflicting rows and classify the remaining rows by the presence of the inside endpoint of each crossing edge at $V$. The at most $`2^k`$ classes are constant against every column. The column tests $y$, its own conflicts and compatibility across those edges. This gives one rectangle per class.

At the product adjoining $M$ the whole threshold is inside. Inside $M$ there is one proof per node. Inside $`H(X,z)`$ exclude exteriors with a threshold conflict and use the old $y$ test. The other branch and collection gates retain the [earlier bounds](counterexample.md#gate-and-matrix-prices). Altogether

```math
B_*=O_\Delta(m^2),\qquad w_*\le 2^k . \qquad (9)
```

One can alternatively enforce independence of the chosen names **in the producer**. For each count at $V$ keep a state per exact subset of present inside endpoints on the boundary, with at most $`2^k`$ states. At a join combine two states only if they contain no endpoints of a common edge crossing between them. The parent boundary subset is read off from the child subsets. This enumerates exactly the independent choices by induction. With $`Q=0`$ all present ports are independent, so the replacement still equals $P$ there. Every proof now avoids $S$. The matrix proof of (1) gives

```math
B_*=O_\Delta(m^2 4^k),\qquad w_*=1 . \qquad (10)
```

Each pair of child states and counts gives at most one product and is collected into just one parent state. This prices the entire DAG, including multiple uses. Impossible states can be omitted.

## Consequences for the same bank

For bounded-degree families with this seed, the given pairs can be kept as high errors with polynomial size, $`2^{o(m)}`$ rectangles and $`\alpha\ge2^{-o(m)}`$ **if and only if** $`\mathrm{cw}(J)=o(m)`$. For polynomial covers and inverse-polynomial $`\alpha`$, the threshold is $`O(\log m)`$ and even width one suffices. Necessity is (6) with a singleton marker set. Sufficiency is (9) or (10).

For a control on exactly the graph of (1), orient each edge arbitrarily. Choose **one** word at each vertex reporting zero on outgoing edges and one on incoming edges. Use those same words at all incident tests. The graph on these names is a copy of $L$, with all other names isolated. Deleting unused leaves cannot increase carving width, so (6) forces exponentially many rectangles at polynomial size and $`\alpha\ge2^{-o(m)}`$. Both this and (1) use one false positive per edge, the same bank, the same singleton test and the same underlying total function. Only the port prescription changes.

## Audits

[Names.lean](Names.lean) checks the decomposition of independence into the two child conditions and the cross test, equality of replies under replacement by a row with the same boundary, and the fact that a parent boundary label is visible at its child. It assumes the stated inside and outside regions. For the lower argument the [marker and overlap lemmas](https://github.com/amcnamara/research-complexity/blob/2cd15270232809382058eff4122183ca420b9e77/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-read-once/Roles.lean) apply with individual port names as vertices. The induction on the count producer and the probability and carving estimates are by hand.

[counts.py](counts.py) builds both binary count recurrences on a fixed tree over the 16 ports from [check.py](check.py), without optimizing the tree. It compares their proof supports against all $`\binom{16}{4}=1820`$ four-element subsets, checks disjointness of the exterior at each cut, and verifies replies against each exterior support for the boundary classes. These are tests of the threshold subcircuit, using the guard condition on its full proof. The counts exclude the surrounding data and selector gates.

| Tests | Passing sets | Binary gates in (9) | Binary gates in (10) | Visits to binary gates in (10) |
|---|---:|---:|---:|---:|
| One selected pair per edge from (1) | 1,474 | 152 | 462 | 53,541 |
| One common word per vertex | 1,507 | 152 | 320 | 48,481 |
| All conflicts, including within vertices | 16 | 152 | 380 | 311 |

The unfiltered counts in (9) give 41,292 binary visits in each case. A visit is a gate occurrence in a complete count proof and is not charged as a new gate.
