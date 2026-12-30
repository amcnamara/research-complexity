# All the location counts with a linear lift on a path

The [quadratic lower bound](locations.md) applies to a carefully chosen graph. Here a different layout meets even the large **counts** with an exact linear-size pair on the full projected dictionary. It does so at every parity menu. This tests a putative transfer from the counts to inequality complexity.

## Directions present at one center

Use $G$ a path on $`k=\Theta(n)`$ vertices, one copy and $`t=\Theta(n)`$ selectors, with $`r+t\le n`$. Take the reference menu of [the layout](occupied.md). Choose a failure vertex and a consistent assignment attaining full occupation with that failure. Choose a matching of $`l=\lfloor k/2\rfloor`$ edges in the path. On each such edge toggle the second bit. This never changes a reference equation. It changes the chosen label at just its two endpoints. In one slot let $`g_i`$ be the change of the full projected generator on toggling edge $i$. These are independent by disjoint supports, with entries in $`\{0,\pm1\}`$. Every subset of the toggles simultaneously realizes its sum of changes. In particular they lie in the direction space of the fully occupied winner in that slot.

Use the linear image by these columns of the following pyramid, in each slot independently.

```math
 0\le x_1\le1,\qquad 0\le x_i\le x_1\quad(2\le i\le l).
```

Let $B$ be the product of these images across slots. It costs $2lt$ inequalities, and $`w_0`$ vanishes on it. Its pyramid in each slot has the apex zero and a cube base with $`2^{l-1}`$ vertices. Every apex-to-base-vertex segment is an edge. For a specified base vertex $x$, price $`i\gt1`$ at $`2x_i-1`$ and take first coefficient $`1-\sum_i x_i`$. This ties just that vertex with the apex.

## Every center at once

Use the **negative relation only** of [the simultaneous transfer](transport.md#the-two-lifts) on $B$, with $`H\ge1`$ bounding $B$ and scale as there. Call its image in retained coordinates $A$. The proof of strict selection in (5)–(7) gives

```math
 F_A(w)=Mw+\Phi_w B
```

at every menu. At near prices the pyramid faces change by the same transformed prices as in (10). Now take the exact pair $P+A=S$ in the retained coordinates, with the [tree lift of the primary target](boundary.md#many-optimizing-points-on-a-small-exact-pair). This uses $`O(D)`$ inequalities on **each** side since the graph is a path. Thus the pair is exact even away from the selected prices. The [ambient penalty construction](boundary.md#many-optimizing-points-on-a-small-exact-pair) with the embedded $A$ instead of the cube gives one pair with containment and every required projected tie at $`L\gt\lVert w+z\rVert_1`$. It retains one lift per column. These claims use only local tree marginals, interval choices and the displayed linear relations.

At any menu these negative edges in each slot alone require $`2^{l-1-p}`$ linear spaces of dimension at most $p$ to cover their directions. Indeed in their coordinate basis an affine flat of dimension at most $p$ contains at most $`2^p`$ binary vectors by projecting injectively to a suitable subset of coordinates. Covering a line covers its indicated binary representative. There are also $`2^{\Omega(D)}`$ negative vertices at the center, all attainable as unique winners by arbitrarily small retained perturbations. Covering these vertices by $J$ unrelated affine spaces of dimension at most $p$ likewise requires $`\log_2 J+p=\Omega(D)`$, by the same argument on the product. More generally, fixing a vertex of the outside slots leaves the same conclusion on any linear fraction of slots.

Reserve half of the slots as in [the location statement](locations.md#a-stronger-location-statement). In the centered target tie maximize total occupation on just the reserved slots. This keeps exactly the full reserved face $E$. Every point of the current negative face ties, since each toggle preserves occupation within its slot. The direction space of $E$ contains all the transported reserved pyramid directions and is zero in the outside slots. Consequently the negative image modulo this space has a different vertex for every choice of a pyramid vertex in each outside slot. Refine the occupation price slightly on the outside slots to select any such tuple uniquely there. The target still exposes $E$, the entire reserved product remains, and all fibers are disjoint. This proves the full count and large dimensions for the same target winner. In particular the counts persist even though the physical inequalities realizing them are shared.

This uses the same elementary pyramid phenomenon as [shallow-image, adverse tests](../shallow-image/tests.md#a-small-lift-that-violates-the-edge-cover-hypothesis) at `37233857fb2b6042156a4a0c83043bba41fc68e9`. Here the directions are inside the actual fully occupied winners, and one linear lift handles the entire price family after the mask transport. It does not realize the hard graph from (14). The first missing implication is a cost of simultaneously carrying its **particular residual identities**, beyond the counts these identities force.

## Checks

Run `python3 -B counts.py` here. The small controls give 624 signed displacement examples, 20,736 conditional comparisons including 2,072 ties at the global maximum, six feasible support pairs for an offset and two unrelated directions, 126 apex edges and 729 quotient locations. They also check the numerical constants in the probabilistic construction. The smaller summation example substitutes a tiny explicit family for the asymptotic incidence choices. One check exhibits a vector of support one in the real span of even-parity strings, to distinguish the real hypothesis from a binary distance condition.

[Locations.lean](Locations.lean) uses the [same pinned command](boundary.md#reproducible-checks) with the filename changed. It checks the isolated occurrence implication for arbitrary real place-value equations, conditional maximization, the total forced coordinate calculation, the support test and the linear keep-or-zero identity. All five Lean 4.19.0 axiom lists use only `propext`, `Classical.choice` and `Quot.sound`. Neither finite checks nor these lemmas verify the whole argument. The uniform random-row step, exposed faces and projections, extremal row and support counts, rank input and asymptotics require the written proofs.
