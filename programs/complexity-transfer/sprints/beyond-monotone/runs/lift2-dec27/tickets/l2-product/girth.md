# All odd charges on high-girth four-regular expanders

**Additional HOST candidate, conditional hand proof.** Let $G$ be a sufficiently large simple four-regular graph on $v$ vertices with fixed positive edge expansion. Write $`u=\log_2 v`$. Suppose its girth $g$ satisfies

```math
g\ \ge\ u^{2/3}.
\qquad (7)
```

In particular this covers logarithmic girth. On the [closed one-bit product promise](product.md#exact-model) with $`P=16v`$ ports, for **every** odd charge and every circuit with path count $Q$ as defined in [the extraction](product.md#extract-one-monotone-block-at-physical-cost),

```math
\log_2(2s+1)=\Omega\!\left(\log_2 v+\frac{v}{Q\log_2 v}\right).
\qquad (8)
```

The constant is independent of the charge and circuit. In particular one arbitrary NOT still costs $`2^{\Omega(v/\log_2 v)}`$. Retain the external fixed Index lifting, connected degree and minor premises from [the first proof](product.md). This **does not** remove the logarithmic loss on high-girth hosts. The construction below leaves connected exterior edges on which all charge corrections can be made. It need not leave a linear-order residual expander. The [all-one replacements](dense.md) have triangles and lie outside (7).

## An embedding with few lost edges

Fix $`0\lt\varepsilon\lt1`$. There is a constant $`a\gt0`$ such that for any simple cubic graph $D$ of order $d$ with

```math
a v/u\le d\le 4a v/u,
```

we can delete at most $`\varepsilon d`$ edges of $D$ and find in $G$ a subdivision of the remaining graph, **ignoring isolated vertices**, such that deleting all its edge paths leaves a connected spanning graph. The graph $D$ may be disconnected. Constants depend only on $`\varepsilon`$ and the prescribed expansion bound.

### The larger graph

Choose an integer $`L\ge2`$ with $`1/(2L)\le\varepsilon/4`$. Build a graph $M$ as follows.

* At each vertex of $D$ make $L$ candidate hubs. For each of its three incidences make a separate ring. It has $L$ positions for hubs and two positions for tracks, in any fixed order. Alternate these positions with $`L+2`$ filler vertices around the ring.
* Join each hub to its own position on each of the three rings by a spoke. For each edge of $D$ join its two incidence rings by two tracks, one at each matching pair of track positions. Subdivide **each spoke and each track once**.
* Make one reserve cycle with one fresh vertex for each filler and each spoke or track midpoint. Join every such filler or midpoint to its own reserve vertex.

All vertices now have degree three. The graph is simple. Per vertex of $D$ the counts are $L$ hubs, $`6(L+2)`$ ring vertices, $`3L+3`$ midpoints and $`6L+9`$ reserve vertices. Thus

```math
|V(M)|=(16L+24)d,\qquad
|V(M)|+|E(M)|=(40L+60)d.
```

Use [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with combined budget $`\gamma v/u`$ and choose $`a=\gamma/(4(40L+60))`$. Since $M$ is subcubic we obtain a subdivision as in [the branch-set argument](https://github.com/amcnamara/research-complexity/blob/a7cc520868373e0d428b4efe73a7ab5ebcced460/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-host/proof.md#every-host-edge-and-every-answer). Fix it **before** making any choices. Call the physical path for each edge of $M$ a segment. They have disjoint interiors and are edge-disjoint, with at most $`2v`$ physical edges altogether. Vertices representing vertices of $M$ are called representatives.

### The choices and the unused edges

Independently choose a uniform hub per vertex of $D$ and a uniform track per edge. Independently on each incidence ring take a fair choice between the two arcs from its chosen hub's position to its chosen track's position. Use the chosen hub's three spokes. These paths give a subdivision of $D$. The choices need only witness existence.

All unused segments are in the **same** component of the unused graph as the reserve cycle. In fact each filler and midpoint is attached there. The unused arc of each ring contains at least one filler by alternation. The interior positions of the used arc have their spoke or track unused, and that path has its own midpoint. The endpoints are on the unused arc. Unselected hubs have unused spokes. Thus **every representative except possibly a selected hub** reaches the reserve on unused edges. Every segment that can be used has at least one endpoint other than a hub. Dropping such a segment makes its entire path reachable from the reserve.

Fix a sufficiently large constant $K$, chosen below. Drop from the chosen subdivision every edge of $D$ whose route uses a segment of length greater than $`Ku`$, dropping its entire route. This costs at most $`2v/(Ku)`$ edges. One could equivalently drop just the long segments for the following component bound. No surviving long segment is needed.

### Count components outside the reserve

Let $R$ be the **fixed** spanning graph after deleting all segments of $M$, before the choices. Vertices of $R$ have degree one at representatives, two at segment interiors and four elsewhere. Each component away from the reserve after the choices and long-route deletions must be an entire component of $R$, since every restored segment connects to the reserve. In particular any representatives in it are selected hubs.

1. Components of $R$ with at least two representatives contribute at most $`d/(2L)`$ in expectation away from the reserve. A possible such component has only hub representatives and there are at most $`Ld/2`$ such components. Pick any two of its hubs. If in the same group they cannot both be selected, and otherwise the probability is $`1/L^2`$. This handles **all trees**, which have at least two leaves since $R$ has no isolated vertices.
2. There are at most $`v/(Ku)`$ components with more than $`Ku`$ vertices.
3. For the rest fix a component $C$ of size at most $`Ku`$ with at most one representative. It contains a cycle, so $`|C|\ge g`$. Let $p$ be the number of distinct segments whose interiors meet $C$. To be away from the reserve all these segments must be short and selected. For any prescribed set of $p$ segments the probability all are selected is at most

```math
2^{-p/B},\qquad B=\max(6L,2(L+2),4).
\qquad (9)
```

Indeed group spoke segments by the original vertex, track segments by original edge and ring segments by incidence. A nonempty spoke group imposes a specific hub, or is impossible. A nonempty track group likewise imposes a specific track. Each of these independent conditions costs a factor at most $`1/2`$. Conditional on all hubs and tracks, each nonempty ring group costs a further factor at most $`1/2`$ by its independent fair arc, since even one specified ring edge lies in just one of the two arcs. Each group accounts for at most $B$ segments. Permanently unused segments cannot occur in a successful event.

### Why the remaining components meet many segments

We show $`p\gt u^{1/4}`$ in case 3 whenever all its segments are short, for sufficiently large $v$. The essential fact is a local excess estimate. In a simple graph of girth at least $`g\ge6`$ and maximum degree four, any subgraph $W$ on $w$ vertices has

```math
|E(W)|-w\ \le\ \frac{6w\log_2 w}{g}\quad(w\ge1).
\qquad (10)
```

Here is the non-returning walk proof for this form of the [irregular Moore bound](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf). For positive excess repeatedly remove vertices of degree zero or one, which cannot lower the excess. Let the nonempty remainder have $n$ vertices and $m$ edges. Take a uniform directed edge and then $`l=\lfloor(g-1)/2\rfloor`$ steps, each choosing uniformly among edges other than the immediate reverse. Every directed edge stays uniform, since at its tail there are $`\deg-1`$ possible predecessors each giving conditional probability $`1/(\deg-1)`$. For a fixed initial directed edge, distinct continuations have distinct final vertices. Repetition inside one walk or two diverging paths meeting again would give a cycle of length at most $`2l\lt g`$ among the continuations. Thus the conditional entropy of the continuation is at most $`\log_2 n`$. By the chain rule and uniformity it is

```math
\frac{l}{2m}\sum_z\deg(z)\log_2(\deg(z)-1)
\ \ge\ \frac{l}{2m}\sum_z(\deg(z)-2)
=\frac{l(m-n)}{m}.
```

Now $`l\ge g/3`$ and $`m\le2w`$, proving (10).

Suppose $`p\le u^{1/4}`$. Write $`a_1,a_2,a_4`$ for the counts of degrees one, two and four in $C$. We have $`a_1\le1`$. Starting with $C$, for each of the $p$ segments add the subpath from its first to its last interior vertex in $C$, allowing a single point. These subpaths use no representatives. A segment meeting $C$ in $j$ interior vertices adds exactly $`j-1`$ to edges minus vertices, since its edges were absent, its interior meets no other segment and its endpoints in this subpath were already present. The resulting $W$ satisfies

```math
\begin{aligned}
w&\le Ku(1+p)\le 2Ku^{5/4},\\[0pt]
|E(W)|-w&=a_4-a_1/2+a_2-p
=|C|-3a_1/2-p\ \ge\ g-3/2-u^{1/4}.
\end{aligned}
```

By (7) and (10) this excess is at most $`O_K(u^{7/12}\log u)=o(u^{2/3})`$, contradicting the lower bound. Thus $`p\gt u^{1/4}`$.

### Reconnect

Consequently the expected number of remaining components in case 3 is at most $`v\,2^{-u^{1/4}/B}=o(v/u)`$. Fix a choice with the total number of components outside the reserve at most the sum of the three upper bounds. Contract the components of the unused graph in $G$. A tree joining them uses one less edge than the number of components, hence at most one physical edge per component outside the reserve. Delete the whole route of each edge of $D$ hit by this tree. The unused graph is now connected. Together with long routes the total number deleted is at most

```math
\frac{3v}{Ku}+\frac{d}{2L}+o(v/u)\le\varepsilon d
```

for $`K\ge12/(a\varepsilon)`$ and all sufficiently large $v$. Dropping additional routes only adds unused edges. This proves the embedding claim.

## From a few lost edges to many singleton blocks

We now absorb the deletions without a second minor theorem. Use the [all-even-order cubic sources](https://github.com/amcnamara/research-complexity/blob/56fc7972baa12e614ca1c629bef1fa59db01b72d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support/regular.md#cubic-graph-at-the-required-order) of fixed edge expansion $`h_0=1/4096`$, for every sufficiently large even $t$. Take $`q=2^{32784}`$ from [the fixed-alphabet degree argument](product.md#hard-singleton-blocks), $`\delta=h_0/32`$ and $`\varepsilon=\delta/(16q^3)`$. Fix the corresponding embedding constant $a$.

Set $`m=2Q`$ and

```math
t=2\left\lfloor\frac{a v}{2m q^3 u}\right\rfloor.
```

Suppose $`v/(Qu)`$ is above a sufficiently large absolute threshold depending on the host expansion. Then $t$ is sufficiently large and $`t\ge av/(2m q^3u)`$.

Take $D$ to be $m$ disjoint copies of the following cubic graph. At each source vertex make $`q^3`$ tuple vertices. For each source edge and each address use one trivalent cell tree on the $`2q^2`$ tuples at its ends with that entry. Interiors are new and tuples are shared across the three incident trees with matching entries. This is a simple cubic graph. There is **no** separate unit tree yet. Per copy there are $`tq^3`$ tuples and $`(3tq/2)(2q^2-2)`$ interiors. Consequently

```math
d=m(4tq^3-3tq),\qquad a v/u\le d\le 4a v/u.
```

Apply the embedding just proved. Whenever any edge of $D$ is lost, mark the source edge of its cell tree. There are at most $`\varepsilon d\le\delta mt/4`$ marks in total. At least $Q$ copies each have at most $`\delta t`$ marked edges. Keep that many good copies, dropping all routes of the other copies and all trees of marked edges. These deletions add exterior edges.

In each kept copy delete all marked edges of the source and take a largest remaining component $A$. It has more than half the vertices, since otherwise summing original expansion over components would require $`h_0 t\le2\delta t`$. Summing over all other components gives $`|A|\ge t-2\delta t/h_0`$. At least $`3t/2-\delta t-3(t-|A|)\gt t`$ edges remain within $A$, so it contains a cycle. Remove one edge $`e_*`$ of that cycle and charge one endpoint $r$. The surviving logical graph is connected. Any middle shore and its complement in it have size at least $`t/6`$, so its boundary is at least

```math
h_0 t/6-\delta t-1\ \ge\ h_0 t/12.
```

Use the [spare connection idea](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/positive.md#the-construction-with-one-residual-defect) as follows. In the tree of $`(e_*,0)`$ choose as anchor $o$ any interior vertex. Take as block edges all surviving logical cell trees and this single extra tree, with their subdivisions. The sets of endpoints in different copies are disjoint. In a source row pad every missing coordinate by zero, so the selected tuple of $r$ lies on the extra tree. Alice enables data paths between selected tuples as usual and the extra path from $o$ to the selected tuple at $r$. Bob uses the corresponding table entry on every data tree edge and one on all edges of the extra tree. The block charge is $`\mathbf 1_o`$. This is a one-bit product on each edge. A source with $`b'`$ remaining edges costs $`b'\log_2 q`$ address bits and $`b'q`$ table bits. By the endpoint identity and [the same rectangle pullback](product.md#hard-singleton-blocks),

```math
\log_2 D_i\gt h_0 t/(12\cdot768)-2.
```

Unused edges still span a connected graph including the anchors and every vertex of every surviving path. Hence the [partial AND projection](product.md#a-projection-to-a-partial-conjunction) works at **every** odd charge, with just the $`2v`$ physical edges and no extra gates. Inequality (2) of that proof now yields (8). Below the ratio threshold its $`v-1`$ binary gate support bound suffices. The random choices in the proof are only for existence of a packing, which can depend on $Q$ on the given host. There is no distribution of circuits or assumption that a row or column knows the other side's input.

## Scope and dependencies

This route uses the [irregular Moore estimate](https://arxiv.org/pdf/1011.1058#page=2) only through the elementary walk count proved here. [Nonseparating subdivisions of a fixed complete graph](https://arxiv.org/abs/1101.5278) concern a different scale and a different deletion condition. Here the requested cubic graph can have order proportional to $`v/\log_2 v`$, we allow a prescribed small **fraction** of lost guest edges, and it is the complement of the **used edges** that spans and is connected. Without (7), a small cyclic component could repeatedly meet just a single routing choice. The proof gives no uniform bound on that case. The lower exponent in (8) is compatible with the packing loss on high-girth hosts. The new embedding and its use for arbitrary odd charges need independent review.
