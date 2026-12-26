# Connected examples surviving all the pin rules at linear gate cost in the input length

**GLOBAL · restricted obstruction.** For every fixed $`r\ge2`$ and $`C\gt0`$, there are infinitely many pairs as in [the model](height.md) with **both** graphs connected, all degrees on **both** sides in $`\{r,r+1\}`$, and $`d=\Theta(\log n)`$ within the required range. The two degree classes both have linear size on both sides. Here $`g=2d`$. No relabelling of the first graph is contained in the second.

For some positive constants $`\alpha,\beta,\gamma`$, the same collection of states satisfies all of [the pin conditions (20)–(21)](https://github.com/amcnamara/research-complexity/blob/934548d010ba43b48457859966305c9cad52d0c5/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-lift/pins.md#states-and-conclusion) **and** the [new condition (4)](height.md#a-stronger-condition-on-the-common-collection-of-pins), meaning the strict reverse of the deletion inequality, for

```math
k=\lfloor\alpha\log_2 n\rfloor,\quad s=\lfloor\beta N\rfloor,\quad
H=J=\lfloor n^{\gamma\log_2 n}\rfloor,\quad N=\binom n2 . \qquad (7)
```

Specifically the collection contains the empty state, is closed under restrictions, preserves all forward edges, has fewer than $d$ gains on pinned pairs, and admits extension bijections. With two free pins there are linearly many possible gains in **each** direction. With one free pin there are linearly many possible promotions to high vertices. At **every** retained state the anchored price is greater than $s$. Each example nevertheless has an unconditional polynomial positive separator. Thus (7) tests an actual price cutoff, while leaving the question at arbitrarily high polynomial cutoffs open.

## Why many input wires are needed

Here is a general observation. Suppose $A$ has maximum degree at most $D$, fixed. Suppose a family of partial bijections up through $`\delta n`$ matched vertices, for some fixed $`0\lt\delta\le 1/2`$, preserves all forward edges, is closed under restriction and admits extension bijections. This means that at each state of size below $`\lfloor\delta n\rfloor`$ there is a bijection of all free vertices under which every one-pair extension belongs to the family. Allow arbitrary extra upper edges. For any state of size at most $`\delta n/4`$, every separating positive circuit needs $`\Omega_{\delta,D}(n^2)`$ distinct edge inputs.

Indeed prescribe physical positions for that state. Let $W$ be the graph of input positions read by the circuit. Take $`\tau=1/(16(D+1))`$. If

```math
|W|\le \delta\tau n^2/(16(D+1)), \qquad (8)
```

there are at most $`\delta n/(8(D+1))`$ labels of $W$-degree greater than $`\tau n`$. At all such labels still free, assign arbitrary unused lower vertices and extend the matching along an offered bijection at each step. Also pin all still free neighbours in $A$ of the lower vertices at high $W$-degree labels, including those high labels already in the original state. Place them in arbitrary unused positions. The number of additional matches is at most $`\delta n/8`$. All edges among these pinned positions are ordered. No free vertex can be adjacent in $A$ to one at a high $W$-degree position.

Complete the lower placement so as to minimize the number of lower edges in $W$ with at least one free endpoint. Suppose there is such an edge and take a free endpoint $u$. Exchange its position with that of a free vertex $w$, excluding $u$ and its neighbours. At most $`D\tau n`$ choices put the new position of $u$ into conflict with a neighbour, since each neighbour occupies a label of small $W$-degree. At most $`\tau nD`$ choices move $w$ into conflict, since the old position of $u$ has small $W$-degree and each corresponding position holds a vertex with at most $D$ neighbours. Together with the $`D+1`$ exclusions this leaves a choice among the more than $`n/2`$ free vertices for large $n$. The exchange removes at least one conflict and creates none. This contradicts minimality. Compare the [Sauer–Spencer packing bound as stated by Kaul and Kostochka](https://kostochk.web.illinois.edu/docs/2008/cpc07k.pdf#page=1). The purpose of the earlier extensions was to handle arbitrary large $W$-degrees and the prescribed pins first.

Complete the upper placement arbitrarily respecting all the pins. On the inspected coordinates the lower input is now below the upper. A positive circuit on those coordinates cannot separate. Each binary gate has two incoming wires, so more than a constant times $N$ gates are needed too, including with unlimited sharing. This argument will use the extension rule past $k$, without imposing a gain bound past $k$.

## The cubic graphs used at one end

We use the Cai–Fürer–Immerman construction. See [section 6, Lemmas 6.1–6.2, Theorem 6.4 and Corollary 6.5](https://vlsicad.eecs.umich.edu/BK/SAUCY/papers/opt.pdf#page=16). We give the details needed for uncoloured graphs, a prescribed attachment and a **single bijection before each new vertex is named**.

### A supply of bases

There are arbitrarily large simple connected cubic graphs $T$ in which deleting any set of at most $`\epsilon |T|`$ vertices leaves a component with more than half the original vertices, for an absolute $`\epsilon\gt0`$. Here $`|T|`$ denotes the order. For a short direct proof take two sides of $M$ vertices each and use three independent uniform perfect matchings. Put $`z=\lfloor M/1000\rfloor`$. If removal of at most $z$ vertices leaves no component larger than $M$, there is a union of remaining components of size between $`M/2`$ and $M$. Take one such component if possible, otherwise accumulate smaller ones. Write $U,V$ for the two parts of that union. Under each matching, the image of $U$ differs from $V$ in at most $z$ positions, since all mismatches use removed vertices. In particular $`M/5\le |U|\le4M/5`$ for large $M$.

Condition on the first matching. For each $U$ there are at most $`S=\sum_{i=0}^z\binom Mi`$ choices of $V$. Each further matching succeeds with probability at most $`S/\binom M{|U|}`$. Thus failure of the component condition has probability at most

```math
\sum_{M/5\le j\le4M/5} S^3/\binom Mj = 2^{-\Omega(M)} .
```

Indeed $`S\le(z+1)(\mathrm e M/z)^z\le 2^{M/40}`$ eventually, and the denominators are at least $`2^{\lfloor M/5\rfloor}`$. Simplicity has probability at least inverse polynomial. For each of the last two matchings avoid the at most two previous entries per row and column. While $m$ columns remain with $`m\ge5`$, the conditional chance of avoiding them in the next row is at least $`(m-2)/m`$. At order four the allowed matrix has minimum degree at least two on both sides and hence a perfect matching by Hall's theorem. Its probability is at least $`1/24`$. The products telescope. Fix a simple outcome satisfying the component condition. Its component of order above $M$ has the desired property with, for example, $`\epsilon=1/4000`$. Deleting vertices inside it cannot make another component that large.

### Replacing each base vertex

At a vertex of $T$ put six ports in three pairs indexed by its incident edges. Each pair has a zero and a one. Put four middle vertices indexed by the even binary triples. Join each to the three ports it specifies. This is a subdivided complete graph on four vertices, with port pairs corresponding to opposite edges. For each base edge join its endpoint port pairs by the two equal-bit links. The second graph crosses those links on one base edge. Write $X,Y$ for the resulting graphs. They are connected cubic graphs of order $`m=10|T|`$. Every edge lies on a cycle. This holds also for the links by using the other link on the same base edge and internal paths.

Precisely the edges within gadgets lie on six-cycles. A cycle using just two links must go out and back on the same base edge by simplicity. The two opposite ports at either end have internal distance four. A cycle with three or more links uses at least two internal edges between successive links. The girth is therefore six. The gadgets, middle vertices and port pairs are recoverable without colours. Under any proposed isomorphism the local port permutations, after permuting the three coordinates, must flip an even number of pairs by the image of the zero triple. Summing over base vertices gives even parity. Summing over base edges gives odd parity because of the single crossing. Thus the graphs are nonisomorphic.

Use maps that keep each base location fixed, translating triples and ports by even flips at each location. They preserve internal edges. Start with identity, so the only failure to match the link pattern lies on one base edge. Flipping the two port pairs corresponding to two incident base edges moves this discrepancy from one to the other when it was on the first. In a connected region one can move the discrepancy to any edge of the region using changes only there.

Retain a partial matching if it agrees with such a translation having exactly one discrepant base edge inside the component of size above half left after deleting all occupied base locations. Such matchings preserve adjacency and nonadjacency on pins. Restriction keeps the property because the large component can only grow. For any prospective next location, the large component after also deleting it lies inside the previous one. Move the discrepancy to an edge there within the old large component. No old pin changes. Use that translation **at the prospective location only** when assembling the offered bijection. Do this separately at every location, using unchanged local maps at already occupied locations. The assembled map is bijective because each local map permutes that gadget. Each single extension has its own witnessing translation, as required. This works through $`\lfloor\epsilon |T|\rfloor`$ pins.

Permanently match both ends of one edge of $X$ by two such moves, choosing the edge of $Y$ accordingly. Subdivide these edges once, matching the new vertices. The game continues with the two original endpoints reserved, since the adjacency removed and the two newly introduced adjacencies correspond. Each subdivided graph still has every edge on a cycle. They remain nonisomorphic since suppressing the unique degree-two vertex would recover $X,Y$.

## Many possible gains on a connected graph

First work at $`r=2`$. Choose $`L=\lfloor c\log_2 m\rfloor`$ for a fixed small positive $c$. Attach a path of $`2L`$ new vertices at the subdivision vertex by a single edge. At each path vertex attach one complete rooted binary tree by an edge to its root. Give each tree $M$ leaves with $M$ a power of two between $`m/(2L)`$ and $`m/L`$. At each leaf attach by one edge a fresh eight-cycle, at its vertex numbered zero. An optional chord joins vertices one and five of the cycle. The attachment edges outside the subdivided graph and cycles are bridges, as are the tree and path edges.

In the first $L$ trees the lower graph has every chord except the one at a distinguished leaf of each tree. The upper has every chord there. In the last $L$ trees the lower has none and the upper has just one in each tree. The cycles carry no labels as part of the promise. Rooted tree symmetries move any one leaf to any other, separately in each tree. Hence all the indicated choices still give just **one** orbit per side. Each vertex has degree two or three, and both classes occur linearly often. The order is $`m+1+2L(10M)`$ and there are $`2L`$ extra edges. The base graphs still have girth at least five.

The subdivided cubic part is the only connected component of order above eight in the graph of edges lying on cycles. Any spanning containment must map its edges inside the corresponding part, hence bijectively on that part by equal order and edge count. This contradicts the nonisomorphism. There is a direct polynomial positive separator. Detect an edge on a cycle by its presence and an alternative path, using positive reachability. On the resulting graph mark vertices in components of order above eight by reachability and threshold gates. There are always $`m+1`$ marked vertices. Both signs of a fixed-count list are positive on its slice by testing for the full count away from each position. Route the induced graph on the marked vertices in increasing label order, using both signs of the marks and positive edge bits. Its edge count too is fixed. Use the same slice operation and ordinary bounded-degree recognition as in [the degree test](height.md).

For $`r\ge2`$ put $`q=r-1`$ and take the Cartesian product on both sides with a clique of order $q$. Each old vertex is replaced by a clique, called its fibre, and each old edge by a matching of equal indices. The degrees are now $r$ and $`r+1`$. The order $n$ is multiplied by $q$, hence still $`\Theta_r(m)`$, and $`d=2qL`$. Take $`c=\min(1,C/(4q))`$, ensuring the logarithmic bound for large $m$.

For $`q\ge3`$ an edge within a fibre is detected by being in a triangle. No other edge is in a triangle since the base has none. For $`q=2`$ an edge within a fibre is in at least two four-cycles, one per base neighbour. An edge between fibres is in exactly one, since the base has no four-cycle and a square using a change of index must change it back. These are positive tests. A containment must preserve the fibres since all their edges pass the test, so would imply a base containment. For separation recover both signs of the fibre edge indicators by their fixed total. Sort fibres by minimum label and OR the edge bits between each pair using the signed membership data for routing. This reduces to the base test. For $`q=1`$ use it directly.

## The simultaneous test

On the subdivided graphs use the strategy above. Along the path use identity. For each tree require the current matches there to be restrictions of a single rooted tree symmetry, extended to cycles by the fixed numbering and carrying all present lower chords to present upper chords. All tree symmetries are eligible in either kind of tree. For a product require equal indices and that the projected matches form a partial bijection of the indicated kind on the base. These requirements are closed under restriction. A base extension bijection lifts index by index. It extends the projected matches on their whole fibres, so it is valid even when just some indices of an old fibre have been matched.

This family preserves forward edges through $`\lfloor\epsilon |T|\rfloor-2`$ pins, enough for a fixed positive fraction of $n$. The [input argument](#why-many-input-wires-are-needed) therefore applies to every state with up to $k$ pins, taking $`k=\lfloor L/3\rfloor`$. This gives (7) with $`\alpha=c/3`$ up to additive constants in $k$. For the exact convention in (7) use $`\alpha=c/4`$ and restrict to those smaller sizes. Fix $`\beta\gt0`$ below the resulting price constant.

The only possible pinned gains are lifts of extra chords in the trees. For any witnesses to the current matches they form a matching, since the corresponding upper endpoints are all distinct. Thus the number $l$ of pinned gains obeys $`2l\le k`$ and the number $p$ of promotions is at most $k$. The upper and lower have the same two degree levels, so $`g=2d`$. In particular

```math
d-l=\Theta(\log n),\qquad g-p=\Theta(\log n).
```

With two pins free, consider the untouched trees of the first kind. In any one of them every upper chord at any leaf, at every product index, can be matched with the lower missing chord by choosing a suitable tree symmetry. The resulting two-pair extension still belongs to the family. Conversely in untouched trees of the second kind, every lower vacant chord position can be matched with the sole upper chord of that tree at the chosen index. Each direction gives at least $`(L-k)Mq=\Omega(n)`$ possible positions. With just one pin free the first kind also supplies at least this many possible promotion targets, by taking one endpoint. The elementary bound $`\binom uv\ge(u/v)^v`$ now gives the strict subset inequalities for some common $`\gamma\gt0`$ in (7). In particular these choices coexist with the extension bijections and the same lower bound on **every anchored price**.

At the budgets (7) no state of this collection is lost during the indicated deletion rules. Induct on the first such deletion and note that having more states available can only increase the sets of possible positions. This proves the restricted obstruction. The price proof used the number of distinct inputs. Once all $N$ inputs can be read that argument gives no additional gate lower bound. Indeed at a sufficiently large polynomial price the positive core test deletes even the empty state.

## Checks

[Footprint.lean](Footprint.lean) checks existence of an exchange outside both families of forbidden positions given the cardinality bounds, evenness of the sum of two even triples, and the count of positions in untouched branches. These three declarations pass at trust zero with printed assumptions contained in `propext`, `Classical.choice` and `Quot.sound`. The exchange interpretation, base existence, graph arguments, prices and asymptotics are hand proofs.

[footprint.py](footprint.py) checks a cubic base on four vertices, with 65 partial twist patterns and 164 restriction or extension checks. It also checks 124 branch placements, classifies 1,717 product edges, and verifies 1,420 strictly improving exchanges over 500 initial support graphs, keeping the prescribed placements. These small checks illustrate local identities. They do not certify the large-base estimates. The core method is prior work. The proposed application combines the same anchored price bound on all states with large sets of both kinds of gains.
