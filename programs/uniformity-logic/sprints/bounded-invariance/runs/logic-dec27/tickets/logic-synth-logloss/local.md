# Local rules for the logarithmic loss

Use the constants $`R,k,D,A`$ and the fixed mask table of [the transition bound](entropy.md). Let $c$ be a multiple of $R$ at least $`2^{40}R+2`$. We may choose it arbitrarily large after fixing the machine and the mask table. Write $`C=2^c`$.

We describe tests at **sites** with finite letters and named permutations. A test reads letters and compares endpoints along a fixed finite list of walks, with inverse steps allowed. For a graph that fails to encode a whole system, each generator is only a partial injection on the checked sites, and a required walk must exist including all prefixes. The number of checked sites is $m$. A good site passes the tests below. Count all remaining checked sites in $d$. No votes come from these failures. Different tests use separate generators and fields. They share the sites and the specified status bits.

## Clock sites and auxiliary graphs

Every site is a time site or a filler. Time sites have two independent bits for start and end. Call an end a terminal. Let $X$ be all time sites, including failed ones. We want to apply the [transition bound](entropy.md#statement-on-an-arbitrary-finite-set) on $X$.

Use a permutation $T$ between consecutive times. The used arrows go from a time site that is not terminal (a source) to a time site that is not a start (a target). Require both tests, from sources for $T$ and from targets for its inverse. There is no insistence on reaching a start, reaching an end, or having ordered levels.

At a time site give the auxiliary graph $D$ ports. Require each to reach a time site with the same start and end bits and to have a matching reverse port there. Require identity loops at starts. These are constant-size local tables in the sense of being independent of $m$. For instance, for each ordered pair of port numbers use a permutation from a site with the first port to a site with the second. Store the reverse index for each port and require both directions of the rotation to agree. Each prescribed partial map can be completed in an intended finite system since it is injective. To define $Q$ even in a damaged system, keep all reciprocally specified pairs between compatible time sites and turn unmatched ports into fixed ports. Do this with the start restriction, regardless of what the damaged letters assert. The resulting symmetric stochastic matrix has the prescribed rows at sites passing the incidence tests.

**Clouds at sources.** Use another permutation to cycle through $k$ distinct colors in order, with one full turn returning to the same point. Require the entire cycle to consist of sources. Call these $k$ sites a cloud, identified by its position of color zero. Require the old rotation to preserve colors and be identical on every copy. In detail, for a given port the endpoints at all colors must be the corresponding colors of one common destination cloud and have the same reverse index. Require the reverse rotation to return to the original cloud, port by port. No constancy of start bits across different colors is needed. These tests make sense using only walks from one source. All $k$ positions and all port numbers are a fixed part of the description.

**Required new edges.** At the targets reached by $T$ from one cloud require exactly the rotation of the zig-zag graph in the bound. From a target go back to its source, use the first mask on the color, read the color as the port for an eight-step lazy walk in the old graph of clouds, take the reversed port index at the destination, apply the second mask and go to the target at that color. Compare this point and the reverse mask pair with the specified target port. Require the indicated rotations and all the cloud identifications along the walks, including reciprocal endpoint checks. A target can check the same rule by beginning with $`T^{-1}`$. This uses the current auxiliary graph, with identity at starts, as input to the next rotation. A source that is itself a target must obey both tests.

### Retaining whole clouds

Here is a precise way to use redundant local checks. It prevents an error factor of $k$ or $D$ in the transition bound.

* Define the basic source-cloud test to consist of the cycle, all source and target statuses and their $T$ links, the one-step old rotation checks and the new edge checks just given. For neighboring clouds needed by the old rotation check, verify the cyclic identification and the port pairs being used. The checks at the end of any walk are checks of names and incidences. There is no recursive call to the basic test. At the current source cloud test **all** its members.
* At a good source require this basic test. At a good target require it at its inverse cloud **and at every cloud reached by up to eight old steps from that cloud**, with all walks defined. Also require ordinary reciprocal incidence and time status tests at the current site. This is still a finite list of walks.
* In the counting argument retain every cloud passing just the basic test. Let $U$ consist of its source positions over all retained clouds, and put $`V=T(U)`$. These are unions of whole clouds with disjoint positions on each side, by the unique cycles and the injection. Every good source belongs to $U$ and every good target to $V$.

Define the model old graph on $U$ by retaining all specified old rotations between retained clouds, using fixed ports on exits. This gives $k$ identical copies of one rotation. To ensure agreement of its rows with $Q$ at good sources, include in the good-source test the basic test at the one-step destination clouds as well. At good targets the new model rotation agrees with $Q$ because no eight-step walk from the inverse cloud can use a cut port. The stronger tests are used only for deciding who may vote. A retained cloud need not pass the stronger tests.

Consequently the old and new model rows on $U,V$ respectively can differ from $Q$ only at failed sites. This is at most $d$ rows on each side regardless of the number of walks or the length of a cycle. Outside $V$ every good time site is a start. With $`u=|U|=|V|`$, $`r=|X|-u`$ and $a$ the number of good terminals we have

```math
 a\le r\le a+d,\qquad
 Ru\le r\log r + 32 A Ld
```

whenever $`L\ge\max(2^{40}R,\log m)`$, using the bound on arbitrary subsets. The first inequality holds because $U$ contains all good sources and no terminal.

**Realizing an intact sequence.** For $`h\ge1`$ use $`r=k^h`$ sites in each of $`h+1`$ disjoint layers. At first there are $r$ copies of the one-point rotation. Whenever there are $k$ copies of one graph, identify corresponding points across the copies as clouds, and on the next layer take the specified new rotation. Each step reduces the number of copies by a factor $k$. Link matching positions by $T$ and complete unused permutation values arbitrarily. Mark only the first layer as starts and the last as terminals. There are $r$ terminals. The construction uses $`r(h+1)`$ time sites.

## The smaller logarithm from a binary forest

We also need to account for the ratio of all sites to terminals. On the same sites, using independent fields, let every terminal be a dummy parent and only terminals have this role. All other positions in this forest are tree nodes or unused. A dummy must send an arrow to one first node, itself in a singleton horizontal cycle and marked. Each tree node expands into two children or stops. Nodes have a mark bit and a horizontal successor. Status (expand or stop) agrees along horizontal edges. At an expanding node $x$ with horizontal successor $y$, require the following.

1. Its two children have slots zero and one, respectively. The first inherits the mark, the second is unmarked.
2. The horizontal successor of its first child is its second child, whose successor is the first child of $y$.

Use one child permutation for each slot and one more for the dummy step. Give first nodes their own slot distinct from the other two. The required child and sibling links are tests at fixed walks. Each node, including every marked one, must check its prescribed parent by the inverse slot, including status and mark rules. A good parent requires the appropriate slot and mark on each output even when that output fails other tests. Thus children of good parents have unique generating slots by injectivity and their own letters, also at failed checked children. A good marked node has either a dummy parent or a marked parent. A failed site can be such a parent to at most one good marked child, by its role and injectivity. Fields can be taken disjoint by role even at failed sites.

Call a good terminal clean if all of its forest descendants are good. A path out of a good dummy cannot repeat before a failure. Reading the slots backwards would make a dummy a child. The same argument gives disjoint descendants from different good dummies through their first failures. Thus the number $p$ of clean terminals satisfies $`a-d\le p\le a`$.

Under a clean terminal the horizontal equations double a single cycle at every expansion, starting at size one. At each level there is one marked node. Finiteness and constant status on the cycle imply stopping after some positive number $t$ of node levels. Including the dummy, the site count there is $`1+1+2+\cdots+2^{t-1}=2^t`$. For the $p$ clean terminals, disjointness and concavity of the logarithm give at most $`p\log(m/p)`$ marked nodes in total, taken as zero for $`p=0`$.

**Damaged trees or components without a dummy.** We bound their number of good marked nodes. This step cannot assume a forest globally. Let $`j=\lfloor\log m\rfloor`$. At a good marked node with a failed descendant reached through good parents, the nearest one is within $`j+1`$ steps. Indeed until the first failure, descendants at a fixed depth form a horizontal interval by the child links and have constant status. Distinct paths of the same length give distinct positions by their reversed slots. If a later failure were possible, a full level of $`2^{j+1}\gt m`$ good sites would already be present. This proof allows repetitions **between** different depths. By the same argument, if all descendants are good, every downward path has at most $`j+1`$ nodes including the starting node.

The first kind of marked node therefore accounts for at most $`(j+1)d`$ positions by charging an ancestor at each possible distance from a failed site. For the others, follow only the first-child links on good marked nodes. These form chains or cycles because of the unique parents. All-good descendant sets persist down a chain, forming a final segment of length at most $`j+1`$. No cycle has such a segment. Apart from clean terminals, chains can start below at most $d$ damaged good terminals or immediately after a failed parent, at most $d$ more. This bounds the remaining marked nodes by $`2(j+1)d`$. In particular if $s$ counts **all** checked sites labeled as marked tree nodes, including failures,

```math
 s\le p\log(m/p)+(3(j+1)+1)d
 \le r\log(m/r)+ 12 Ld .
```

For the last step use $`0\le r-p\le2d`$ and the derivative of $`x\log(m/x)`$, at least $`-1/\ln 2\gt-2`$ on $`0\lt x\le m`$. The continuous value at zero is zero.

## Charging fillers

Fillers have two types. Write $`z=m-|X|`$ for the total. Each good filler must show one of these receipts.

* Type one uses an inverse of one of $`c/R-1`$ permutations leading to a terminal. Existence of a slot suffices. Each terminal can pay for at most $`c/R-1`$ such sites.
* Type two uses $R$ inverse permutations, one for each slot, each leading to a marked forest node labeled for that slot. A marked node carries just one such slot number. All these charges are distinct even across different good fillers.

Thus $`z\le (c/R-1)(a+d)+s/R+d`$ since at most $d$ fillers fail. A receipt is checked at its filler, so no additional conditions on the outgoing edges of failed sites are assumed. Adding the time-site bound and using $`m=u+r+z`$ yields

```math
 \begin{aligned}
 Rm &\le r\log r+32 A Ld+cr+s+cd\\[0pt]
    &\le r(c+\log m)+64 A Ld
 \end{aligned}
```

when $`L\ge c-1`$ and $`L\ge\log m`$. This uses $`c\le 2L`$ and $`c\ge2^{40}R+2`$. All products with zero counts have their continuous values.

**Attaining the count.** Take $t$ a sufficiently large positive multiple of $R$ and put

```math
 h=2^t-(c+t)/R,\qquad r=k^h,\qquad m=r2^t .
```

Use the time construction above with $`h\ge1`$, and the $r$ terminals as dummies of full trees with $t$ levels. The trees can be assigned bijectively to the $m$ sites with the dummies prescribed, as the other fields are independent. There are $rt$ marked nodes. Use exactly $`r(c/R-1)`$ fillers of type one and $`rt/R`$ of type two. This accounts for every remaining site since $`h+1+(c/R-1)+t/R=2^t`$. Any prescribed matching of the slots to the required receipts works. Unused permutation entries can be completed by bijections on the remaining sources and targets. We get equality $`Rm=r(c+\log m)`$.
