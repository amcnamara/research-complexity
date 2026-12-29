# Linear communication for one remaining bit

**Candidate for compare.** Every circuit for the remaining decision has a linear communication requirement across **every** cut balanced on one fixed set of raw ports. It holds after arbitrary redesign. The chosen input square can depend on the cut. Throughout the square the two reviewed bits, **every individual regional answer**, physical weight and weight selector are fixed. Under the three Lift2 premises we can also make **any supplied polynomial bank of positive-sound monotone filters** pass everywhere on that square. Only the final bit is required. A return signal can replace forward values, so we count the actual two directions together.

A consequence below rules out conversion by $O(2^k)$ shared counters of total mass $O(P)$ at **any** growing NOT saving, even allowing sublinear extra information and raw probes on both sides. This includes the half-logarithm target. The structural conclusion for unrestricted circuits is a width requirement. It does not bound their NOT count beyond the earlier lower bound.

## Promise and budget

Use [the brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [two reviewed outputs](../l3-review-projections/review.md), [parent construction](../l3-projected-budget/budget.md) and [remaining decision](../../reports/2026-12-29-000129-remaining.md) as available at `742a003ff80d4894f57b6ccc0c96526086a40e6a`. Keep the labelled ordered split graph at each sufficiently large order $v$, including its request matching, split trees, constants and singleton charge at the first core vertex. Set $P=16v$, $\ell=\log_2 P$, $L=\log_2\ell$. A positive in $U$ contains a coherent assignment of binary addresses to edges. A negative in $V$ is covered at every row by common two-entry edge tables with local parity equal to charge. Require zero error on both full closures, with arbitrary answers in the gap. Count one per physical binary AND, OR and unary NOT, including input complements and shared producers. Raw inputs, wires, constants, fan-out and depth are free. The circuits are deterministic and nonuniform.

The reviewed pair costs $O(P^{7/2})$ gates with at most $\ell-L+O(1)$ NOTs. Its free-boundary tests ask for simultaneous feasibility of the local affine hulls on a region. Their conjunction is $F_+$. A response at vertex $a$ in a region uses a vector supported on internal edges with star in the hull at $a$ and in the direction spaces elsewhere. Requiring some response per vertex gives $F_-$. Each region has at most $H\ell$ vertices for fixed $H$. Write

```math
 Z=\{F_-=0,\ F_+=1\}.
```

The claimed obstruction applies already to $U\cap Z$ against $V\cap Z$. Consequently it applies to $F_-\lor(F_+\land G)$ with any correct remaining bit $G$, or to an unrelated full circuit. No signals other than the raw ports are supplied. The [paired replay price](../../reports/2026-12-29-000129-remaining.md#uniform-price-of-the-reduction) is a sufficient upper test when both networks are implemented. This lower argument makes no assumption of separate networks or extra space at $P^8$.

## Statement on the physical DAG

There is a fixed set of $3m$ raw inputs, $m=\Theta(P)$, arranged in triples. Consider **any** partition of all raw input vertices and physical gates into sides $A,B$ leaving at least $4m/3$ of those inputs on each side. Each raw port has a single vertex for all uses, including free bypasses. Let $D_{\to},D_{\gets}$ record the actual Boolean values sent in the two directions, counting each crossing source just once. Include NOTs, all intermediate gates and raw sources when they cross. Place constants arbitrarily. The answer may be on either side.

There is an integer $d=\Theta(P)$ and a square of physical inputs indexed by $`x,y\in\{0,1\}^d`$ with these properties.

* Only ports on $A$ depend on $x$ and only ports on $B$ depend on $y$. Each varying port is one bit of the local label or its opposite, as a specification of test inputs. There is no free complement in the circuit.
* Every input lies in $Z$. The entire required answer is $[x=y]$. The weight, all the regional answers and the balanced weight selector are fixed on this square.
* If given any fixed polynomial number of monotone AND/OR checks of polynomial size accepting every residual positive, we may additionally require **all** these bits high everywhere. This last assertion uses the lifting and degree premises in addition to the graph premise.

On the uniform diagonal $x=y$ the two records together identify $x$. If two labels had the same joint record, the computation on their cross would agree on each side with its own diagonal execution. This follows in topological order even through repeated returns, since each crossing source gives its consumer exactly the value expected by that consumer. It would accept. Thus, writing $f,b$ for the numbers of forward and return sources, respectively,

```math
 H(D_{\to},D_{\gets})=d,\qquad
 f+H_\infty(D_{\gets})\ge d,\qquad b+H_\infty(D_{\to})\ge d .\qquad (1)
```

Here $H$ in (1) is Shannon entropy in bits and $H_\infty$ is minus the base-two logarithm of the largest atom. In a class with a fixed return record there are at most $2^f$ labels. This proves the second bound and its reverse. The full record has $2^d$ equiprobable values. Conditioning on even the **entire** actual NOT word leaves average conditional entropy at least $d-k$. With $k=O(\ell)$ this is still linear. A source with many consumers is never billed per consumer. In particular $f+b\le P+s$ for $s$ physical gates after dropping constants.

## Installing the square after the partition

We give the stronger construction on which the answer initially has the form

```math
                 J(z)\ \lor\ [x=y] .\qquad (2)
```

Here $z$ consists of independent positive permission wires for a single linear-size hard piece. It is fixed only at the end. All wiring in this proof specifies legal test words on the unchanged graph.

**Two connected pieces.** Use [the induced packing and socket simulation](../l3-product/product.md#the-map-and-constants) and [the host construction](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set). For skeleton order $n=\Theta(P)$ and packing constant $\rho$, choose $T=\lfloor\rho n/3\rfloor$. We have two disjoint induced expanding sets of $T$ owners. Use all cycles and just internal links in each, omitting both halves of every other link. Their physical guest material is connected. At each socket changing one tuple coordinate leaves a cycle coordinate in common, hence a connecting cell tree. Cycle and link trees then connect all sockets and unit trees attach the anchors. Each reserved anchor has one guest incidence and three requests to distinct core vertices, different across all anchors.

On the first piece use the direct permission construction. Denote by $u$ the bit on the unit edge of the chosen anchor. Keep it free for now. Each permitted logical tuple has a binary coefficient, disabled coefficients are zero. Its nonzero star uses the retained cell incidences and also the unit incidence at the chosen socket. The zero star is always enabled. Trivalent tree interiors require even parity. Unused bits are zero. Each cell tree enforces equality of the sums of coefficients at its two ends for that cell, and the unit tree enforces sum $u$ at the chosen socket. This follows by summing the tree equations and, conversely, eliminating leaves. Let $J(z)$ mean feasibility at $u=1$. At $u=0$ zero always works.

In the second piece use a spanning tree with one root anchor. All anchors are leaves. Equality on all tree edges at each internal vertex copies a bit $t$ from the root to every other anchor. The $m=T-1$ nonroot anchors are the terminals. At each, designate the three raw ports whose stars have the tree bit one and exactly one of the three request bits one. These are the fixed triples in the statement. This choice uses no circuit information.

**The two bits share a source.** Use one request at the chosen anchor of the first piece for $u$ and one at the root of the second for $t$, imposing equality there. Join their two core endpoints by a shortest core path. It uses $O(\ell)$ vertices by constant edge expansion and degree three, since a ball of size at most half grows by a fixed factor. Attach a path with more than $H\ell$ internal vertices to a single vertex of this connection. The attachment vertex is the junction. Its three used edges, counting a request at an endpoint if necessary, obey $u+t=w$ over the binary field. The added path carries $w$ by equalities and has its far end pinned to one. The other vertices on the connection just copy the corresponding bit.

For detail, removing the first path leaves a simple path of linear length. In depth-first search on the remainder, when a third of the core has finished, all edges from finished vertices to the outside end on the stack or the removed path. Expansion and bounded degree force a linear stack. Take a segment of $2\lceil H\ell\rceil+6$ vertices there. A shortest connection from the first path to the segment has length $O(\ell)$ and no internal vertex on either. Use its longer arm in the segment. This proves the required placement, using only $O(\ell)$ core vertices in total. This adapts the [long path in the core](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees).

**Selecting the opposing queries.** On each side at least $m/6$ triples have two or more ports on the side. Indeed if $a$ triples do, this side contains at most $m+2a$ ports. No triple qualifies twice. Discard anchors with any request on the reserved core paths, losing $O(\ell)$. Choose two ports on its side at each remaining qualifying anchor. Designate the request of one of them as the comparison bit and the other as its alternative. The corresponding comparison endpoints in the core give two disjoint linear sets.

There are linearly many vertex-disjoint paths between these sets in the remaining core. To see this, write $r=\Theta(P)$ for core order and $\sigma$ for its expansion. After deleting $a=o(P)$ vertices there is a component larger than $r/2$, since otherwise $\sigma(r-a)\le3a$. The smaller components together have size at most $3a/\sigma$ by summing expansion. The same estimates work for $a\le cP$ for sufficiently small fixed $c$, leaving members of both sets in the large component. Thus any vertex separator, even allowing deletion of endpoints, has linear size. The unit-capacity argument in [the cut proof](cuts.md#a-consequence-for-binary-producers) gives the paths. Keep any sufficiently small fixed linear number $d$ of them. The matching of opposite terminals is decided by the paths.

At each used anchor enable zero and **one** of the two designated ports, according as its comparison bit is to be zero or one. Use labels $x$ and $y$ on the two sides in path order. The comparison requests are joined by their paths, with equality at all intervening vertices. The alternative requests are free at their core ends, independently of the path bits, including if such an end lies on another comparison path. Other terminals allow tree bit zero or one with requests zero. Unused incidences everywhere are fixed to zero at both ends. All permissions and other varying data outside the $2d$ terminals are common across labels. The unused ports of a split terminal do not vary.

## Full signs and the regional checks

If $J(z)=1$, use $u=1,t=0$ and the anchor zeros for every pair. If $x=y$, use $u=0,t=1$ and the designated stars. Conversely, $u+t=1$ and at $t=1$ equality on every path is required. Every list is affine, including the two choices consisting of zero and one nonzero star at a terminal. If (2) fails the affine system is inconsistent. Select binary equations summing to zero on the left and one on the right by basis extension. Summing within each vertex gives equal slope coefficients at both ends of each edge and local right sides of odd total. Their sum with the fixed charge vector is even. Eliminate leaves of a spanning tree to realize that even vector as edge offsets. Those offsets and common slopes give two-entry tables covering every enabled tuple with exactly the original charge. This proves (2) on the two required closures.

The whole family, including every $z$, belongs to $Z$. In any tested region omit one internal vertex of the long path outside the region. Set the path to one up to the omission from the pinned end, zero beyond, with all other bits zero. This satisfies all observed rows, so every free-boundary test passes. Every vertex except the pinned end has the zero response. A response at the pinned end would propagate one by equality in the direction spaces up to the first missing vertex, requiring a noninternal edge to be one. Thus every response test there fails. This also proves constancy of the individual regional answers. With $z$ fixed each used terminal contributes two enabled tuples for either bit. The selector operates on a constant physical weight.

For (1) without filters take $z$ all zero. The argument uses just the host and graph premise. A check tailored to an easy failure need not be fooled there.

## Defeating positive-sound filtering before fixing the exterior

Let a bank of polynomial-size monotone checks on raw ports accept every positive in $Z$. They may be chosen after seeing the partition and paths. Suppose every failed $z$ has some pair and some check which rejects. Take the conjunction of all checks on all $4^d$ pairs, retaining just the raw permission wires $z$. By (2) and membership in $Z$ this is a monotone circuit computing $J$. Its size is at most $4^d P^a$ for a fixed $a$ absorbing the number of checks, gates and the joining ANDs.

The [direct hard piece](../l3-product/product.md#the-map-and-constants) needs at least $2^{\gamma P}$ monotone gates for a fixed $\gamma\gt0$. Specifically its middle boundary is $\Omega(T)$ by socket rounding. For $g$ monotone gates the permission rectangles have at most $2g+1$ nodes. Fixed-alphabet Index lifting and connected rational Tseitin degree give middle boundary at most $768\lceil\log_2(2(2g+1))\rceil$. This uses exactly the [three lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). Choose $d\le\gamma P/4$ while keeping $d=\Theta(P)$. The smaller circuit is impossible eventually. Thus there is **one failed permission word** where all checks pass on the entire square. This is a counting contradiction, with no $4^d$ copies in the measured implementation. The same proof permits checks with monotone implementations of total size $2^{o(P)}$.

Discarding these constant replies in the communication test is legitimate. If any of their *internal* computations are reused, all such bypasses remain charged. The argument gives no permission to discard arbitrary signed filters or unrestricted intermediate data. See [the consequences and controls](conversion.md) for the quantitative obstruction.
