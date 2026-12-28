# Where a joint vote needs a longer comparison

LOCAL · [main theorem and notation](pair.md) · [controls](extension.py) · [formal checks](Branches.lean) · candidate

A vertex is in $F$ if it is a leaf, lies on a triangle or pentagon, or has degree two and lies on a square. Let $Y$ be the vertices lying on a **simple** seven- or eight-cycle. Put

```math
 X=Y\cap\{r:d(r,F)\le2\}.
```

Here $d$ denotes graph distance, infinite when there is no path. All graphs here are finite, simple and subcubic. Isolates are allowed.

**Extension.** Fix any nonnegative integer $K$. The joint exact-half theorem holds in the class with **at most $K$ vertices of $X$ per component**. Every accepted order has a bounded-component balanced witness inside that class, with a computable bound. Even $K=0$ admits all the inputs of [the main theorem](pair.md), all leafless graphs without triangles or pentagons whose square vertices are cubic, and all graphs with no seven- or eight-cycle. The class permits arbitrarily many defects and arbitrarily many interacting seven- and eight-cycles in one component.

**Stronger preservation for a different restriction.** On graphs with at most $K$ vertices of $Y$ per component one replacement preserves the degree, every ordinary rank-four vote and **both bits at every vertex**. The bound on $Y$ continues to hold, so this subclass itself has effectively ultimately periodic spectra. For either restriction the construction gives a component bound linear in $K+1$. The constant in the first construction includes the finite threshold of the main theorem.

## The common projection

Keep inputs with fewer than 23 live sites. Otherwise process the live components separately, retaining the global isolate stratum. Contract the [unions of cubic twin stars](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/boundary.md#a-bounded-quotient-handling-identical-neighbourhoods) and simplify. Twins are cubic vertices with the same open neighbourhood. The disjoint patches have at most six vertices, at most three exits, and at least two internal neighbours per vertex. In arbitrary graphs common neighbours can have degree two, which only reduces the exits. Apply the [reviewed projection](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#checking-the-contractions) to the simple quotient. Each old edge maps to a reversible walk of length at most $L$ on a bounded-degree multigraph of blocks with at most $`B_0`$ old slots per block. These bounds are computable. Two routes with the same endpoints are equivalent when the image of their comparison reduces to empty by deleting inverse edge pairs.

We use the following properties from the [arbitrary-graph patch argument](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/density.md#keeping-ordinary-votes-at-all-defects).

* Old returns through five cancel. All [required contacts for ordinary rank four](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md#what-must-cancel) still compare after the initial patch contractions. In particular this includes a disconnected pair exhausting the partial active class at a cubic terminal. For this last case a six-cycle meeting a patch shortens. For one avoiding all patches the two-ball stays on singleton vertices. Indeed, both first neighbours on the cycle are singletons. If a third first neighbour were in a patch, its two internal neighbours would be extra partial active second neighbours. They each miss at least one of those first two singletons and have a further internal neighbour outside the first layer. This contradicts exhaustion. Once the entire first layer is singleton, each other second neighbour either has all neighbours in the first layer or touches both first neighbours on the cycle. Neither case allows two internal neighbours in a patch. Thus the pair still exhausts the same class after simplification.
* Routes of length at most three from a common start to a common endpoint, collectively using every last incidence, are equivalent. When the distance is at most two compare each with a shortest path. Otherwise this is the saturated contact at distance three. The same test works after contraction. A contracted endpoint has an internal last incidence, providing a route of length at most two. A singleton endpoint still uses every quotient incidence.

Use [restoration through eight](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/balance.md#the-projection-with-one-extra-test). For clarity, give distinct vertices within distance eight different colours, add the old membership bit in $F$ to the slot data and preserve the decorated port trees through $8L$ block steps. The colours and membership bits are auxiliary and are removed at the end. Group the blocks by the [balanced incidence calculation](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#a-single-restoration-with-an-absolute-bound), with at most $a$ blocks per group, before pairing. The constant $a$ is computable for this enlarged finite vocabulary by the same minimal-solution argument. No group crosses an original component.

Restoration retains old degrees, the [ordinary theories](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#which-coincidences-must-survive), and through length eight it keeps every old return with cancelling image and introduces no new return. The last assertion compares walks from the same starting slot using both departure and arrival ports. A new return ends in the starting colour, so the old endpoint was identical by the distance colouring. Inside a longer trace through eight, a subwalk with cancelling old block word and identical endpoint slots also returns. The recorded block ports preserve each inverse pair deletion, even if the new subwalk starts in a different copy of its block type.

## No new positives and no new sites in the bound

For a lateral edge take the two three-step routes to its ends and include that edge. The resulting seven-step return in the new graph gives an old return. Each old three-step endpoint is at distance three. A shorter old path to it would give a comparison of length at most five, hence also a shorter new path. Thus the old edge was lateral. In the forward direction it suffices to keep one such seven-step return, since a shorter new distance would imply a shorter old one.

For saturation use [one path through each neighbour](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md#one-witness-including-overlaps) of a fourth-layer witness. Comparing those paths takes at most eight steps. In the reverse direction the terminal ports still exhaust the old degree and the penultimate vertices still have distance three by the same length-five test. Thus the old endpoint has distance four. Conversely, keeping these paths together keeps the success. This also works for a single incoming port.

Every new simple cycle of length at most eight through $r$ describes an old **simple** cycle of the same length through $r$. Indeed the old walk closes and is cyclically nonbacktracking by the port pairs. If two of its positions before the end coincide, the two arcs between the repetitions have length at least three each, hence at most five each. Take the non-wrapping arc. It would also close in the new trace by the subwalk property, impossible for a simple cycle. For lengths at most five the converse holds too by cancellation and the same nonbacktracking test. It follows that $F$ stays fixed and $Y$ can only shrink. The trace decorations through two steps imply that any new site within distance two of $F$ was already that close. Hence $X$ can only shrink as well. Processing components separately preserves each asserted per-component bound.

## Where both positives are automatic

First suppose $r$ is **off $Y$**. Consider shortest paths from $r$ to the two ends of a lateral edge, or to one saturation witness via each of its distinct neighbours. Write the paths up to layer three as

```math
 r,a_j,b_j,z_j .
```

The $`z_j`$ are distinct. If two paths differ at both the first and second steps, they have disjoint interiors through these layers. Joining by the lateral edge gives a simple seven-cycle, or joining through the common fourth-layer endpoint gives a simple eight-cycle. Both are excluded through this mark. So every pair agrees at the first or second step. Fix any $i$. Every $`b_j`$ is adjacent to $`a_i`$, by the edge on path $i$ if $`b_j=b_i`$ and by that on path $j$ otherwise. Thus all paths can be taken through the **same first neighbour**. This includes a cubic witness with three arrivals.

After that first step, the lateral comparison has length five and cancels. The saturation comparison uses paths of length three with all last incidences and cancels by the endpoint property above. This proves both protections, including on the ordinary theories $`H,J`$.

Next let $r$ have a **cubic twin**. Every first step contracts. This again reduces the lateral comparison to length at most five. For saturation the quotient routes have length at most three and either a last step also contracts or all quotient incidences are used. This protects both positives even for a twin near $F$.

Finally let $r$ be live, farther than two from $F$, without a cubic twin. Write $`A,B,C`$ for its first three layers. The [local calculation](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/clusters.md#which-local-walks-to-fix) gives independent $`A,B`$, mutual contacts and misses, with all members of $B$ active. In detail, a second-layer edge would put a triangle through a first neighbour or a pentagon through $r$. No leaf occurs through layer two. A point of $B$ touching every first neighbour would give a square through a degree-two root or a cubic twin. A point of $B$ without a neighbour in $C$ would itself have degree two on a square or be a cubic twin. Each first neighbour touches $B$. To cover $B$ it would need $`|B|\le2`$. With a degree-two root there is no shared child, so this cannot happen. With a cubic root, sharing forces two cubic parents and at least five incidences into $B$, impossible with at most two children each missing a parent. Without sharing at least three children are needed.

* A lateral edge $xy$ prohibits any $c$ in $C$ covering $B$. With parents $`b,b'`$ of $`x,y`$ the walk $`c,b,x,y,b',c`$ would be a pentagon through $b$, or a triangle through $b$ or $`b'`$ if $`b=b'`$ or $c$ is an endpoint. This contradicts the distance to $F$. Since the edge supplies a spare incidence, the ordinary theory is $H$ or $J$.
* A saturation witness also supplies a spare incidence in $C$. Unless the theory is $H$ or $J$, some $c$ in $C$ must cover $B$. Use the [covering rerouting](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/boundary.md#moving-the-start-of-a-fourth-layer-comparison). In each path $`r,a,b,z,y`$ insert the retracing $`b,c,b`$ at $b$. The prefixes to $c$ compare by the ordinary covering or saturated contact, since every member of $B$ is partial active. The suffixes $`c,b,z,y`$ use every last incidence and compare by the endpoint property. This permits $c=z$.

Thus away from $X$ only the two common ordinary theories may need a change of a bit. Away from $Y$ neither bit need change.

## Paying for the remaining sites once

For the first theorem, if any stratum has nonconstant answers on the [eight columns](pair.md#one-graph-of-every-sufficiently-large-even-order), use those pieces at even orders from 4100 on and retain smaller witnesses. They have $F$ empty. Otherwise bit changes on $`H,J`$ cannot affect the given formula. Select all sites of $X$ for protection. For the stronger theorem select all sites of $Y$ and skip the eight-column test entirely.

At each selected mark choose one lateral comparison when true and one complete set of saturation paths when true. These use at most $`7+12=19`$ original steps altogether, all accessible from the mark. Unite the groups touching these walks in each old component, and retain the original block pairings traversed by any chosen walk. A fixed edge consumes one incidence of each sign of its class once, even if many walks traverse it. The remaining incidences balance, so finish the restoration. Each selected walk retains the actual visited blocks and endpoint slot. The resulting component order is bounded by

```math
 aB_0\bigl(1+(1+19L)K\bigr).
```

This single construction protects every required success at the original order. Both host restrictions are decidable on components and closed under disjoint union. The [finite multiplicity argument](pair.md#when-all-eight-answers-agree) applies unchanged.

## Controls and scope

Run `python3 -B extension.py`. The 199 graphs include the following tests.

* Two cubic twins have three common neighbours. From two of those neighbours step once more to sites joined by paths of lengths three and four. Connect the third common neighbour by a bridge to a nine-cycle. Both twins have **both** bits, outside $`H,J`$, with $F$ empty. Deleting the lateral bit everywhere would fail as a pointwise rule here.
* A leaf leads into a pentagon at one corner. Join an extra vertex to both ends of the opposite edge. Both bits are true at the leaf with no seven- or eight-cycle. The shared first step protects them.
* Join pentagons in a chain by bridges. Connect its end by a three-edge path to a chain of $`T(3,4,4)`$ pieces joined by bridges using the two internal short-path sites. Then $X$ is empty. With eight of each piece the script checks 40 defects, 80 vertices on seven-cycles and 48 simultaneous successes.
* In $`T(3,4,4)`$ attach one leaf to the first internal vertex of a long path and mark that attachment site. It is outside $`H,J`$ and has both bits. Take two copies. Switch one edge between copies on the short, other long, or marked long path. The mark in each copy now has respectively $`01,10,00`$ in lateral-first order. The full ordinary supports match at **every** site after common padding in each isolate stratum. Thus preserving only the ordinary comparisons does not force either bit at such a site.

With the [same Lean command](pair.md#verification) on `Branches.lean`, `PairVotes.common_branch` has no axioms. `PairVotes.short_piece` checks the split length using propositional extensionality, classical choice and quotient soundness. The graph, port and periodicity implications remain hand proofs.

**Residual gap.** On arbitrary graphs the number of sites charged in a component can be unbounded. The argument gives no uniform way to restore all needed positives in that situation for combinations constant on the eight columns. Even the [obstruction for saturation alone](https://github.com/amcnamara/research-complexity/blob/d16574f2493e8873f6d3a450a6a03eba5684c6a9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-saturation/torus.md#why-bounded-projections-fail) concerns only cancellation by this method. It does not force large components in every balanced witness.
