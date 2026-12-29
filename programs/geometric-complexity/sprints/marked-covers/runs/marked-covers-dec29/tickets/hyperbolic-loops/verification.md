# Checks and an adverse tour

Run these from the repository root. Use the repository toolchain selected inside `lean/`.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/hyperbolic-loops
python3 -B "$ticket/check.py"
(cd lean && lean "../$ticket/Slope.lean")
node graph/github_math.cjs "$ticket"/*.md
```

## A test that distinguishes the directions

[The test](check.py) constructs both barycentric subdivisions explicitly. It uses the face links to compute the oriented circuits, adds the signed boundaries of the flag triangles over the integers and checks equality to the sum of the oriented half-edges. Every tree switch must preserve this directed edge set. The final successor permutation must be a single cycle, tested taking available tree edges in both ascending and descending order.

| Source | Subdivided tetrahedra | Flags | Disks | Tour edges |
|---|---:|---:|---:|---:|
| Boundary of a 4-simplex | 2,880 | 11,520 | 780 | 5,760 |
| Boundary of a 4-cross-polytope | 9,216 | 36,864 | 2,464 | 18,432 |
| Circle times a tetrahedral sphere | 20,736 | 82,944 | 5,520 | 41,472 |

The last example has three slabs of twelve tetrahedra, obtained by ordering the vertices in each triangular prism. The final layer is identified to the first by identity. A dual edge crosses the chosen sphere fiber exactly when its endpoints lie in the last and first slabs. Count the passage from last to first as $+1$ and its reverse as $-1$. The integer sum is the degree after projection to the circle, because the crossed faces subdivide that fiber and the rest of the dual edges avoid it.

The disk-oriented tour gives **zero**. Starting at tetrahedron zero and taking the smallest unused neighbor in the undirected Hierholzer algorithm in the file gives $-14$ on the very same edges. This is a finite obstruction to inferring null-homology from the single-curve condition in Myers. The fixed tangle substitutions are homotopies of paths inside balls and cannot change this winding. The example tests the general ambient-manifold claim. In a homology sphere winding in integral first homology is automatically zero, and the extra issue is the cost of a preferred parallel.

### A second description of the contracting disk

One can also see the null-homotopy in [the transfer](transfer.md) with linear multiplicity. Start with the **disjoint abstract domains** of the dual disks, with their maps into the manifold. Each tree contact uses a small boundary interval on each of two domains, mapping through the common zero-ball center between the port cuts. These intervals are pairwise disjoint on the domains because a disk visits its incident tetrahedron just once. Attach a rectangular band along the two intervals, respecting orientation so that each free side runs from one incoming port to the other outgoing port. Each band joins distinct components. Induction gives an oriented disk. Map the two free sides along the switched radial paths and extend over the band by coning the polygonal boundary inside that ball. On the resulting boundary, replace each remaining radial path by the actual tangle string by gluing a disk along that path and coning the resulting polygonal loop in the ball. Here each visit, switched or unswitched, gets its own attached disk. The boundary now parameterizes the actual knot.

This realizes a singular disk with boundedly many triangles mapped into each tetrahedron of the colored subdivision. The original disks cost $4T$ flags, a tetrahedron receives at most one band and two end replacements, and every cone uses a fixed number of pieces. Edge subdivisions at the cuts are bounded. This supplies another local chain and a direct proof of contraction. It says nothing about the fundamental group of a neighborhood of the **image** of the disk. The framing computation in [framing.md](framing.md) suffices without printing this domain.

## Cap and signed lattices

[The same script](check.py) builds the disk triangulations and the full three-slab mapping tori at $q=9,60$ and $m=1,2,3,7,31,128$. It checks the seam triangulation, distinct tetrahedra, face multiplicities, exact boundary faces, edge incidences on that surface, vertex link Euler characteristics and vertex stars. Counts were $9qm$ tetrahedra and $6qm$ boundary triangles in all twelve cases. The maximum star was $4q$ in these samples. For $q=60,m=128$ there were 69,120 tetrahedra and 46,080 side triangles. The largest star at a boundary vertex over the tests had size 25.

Four charge lists per pair give 48 integer checks of the lattice periods, local slopes and equal spacing of the strip boundaries at unit cuts. They include $k=3m$ and $k=-4m$. Using forward rotation with the printed chart breaks the seam condition. Omitting the shear changes the homology coefficient whenever $`k\ne0`$. These are synthetic inputs to the cap. The test does not compute a tangle's own signed crossings or build the final overlay.

## Formal boundary

[Slope.lean](Slope.lean) built with Lean 4.19.0, commit `6caaee842e94`, and `Std`. For arbitrary integers $q,k,m$, `periods` establishes the lift increments for every combination of the two source generators, assuming the stated shear period. It uses integer samples with vertical height multiplied by $qm$. The two inverse lemmas prove bijectivity on the entire period lattice. The lemma `gluing` verifies the attaching determinant $-1$ and the signed distance determinant $q$. The lemmas `corrected` and `omitted` compute the meridional coefficient with and without correction, using $`[\lambda_0]=k[\mu]`$ in the definition of that coefficient.

The `#print axioms` output gave `[propext, Quot.sound]` for `periods`, `leftInverse`, `rightInverse` and `corrected`, `[propext, Classical.choice, Quot.sound]` for `gluing` and `[propext]` for `omitted`. No proof holes. The continuous chart, geometric meaning of the periods, PL topology, hyperbolicity, homomorphism dictionary and sparse input are outside these Lean statements. The tests and proofs here are author checks. No independent verdict or executable end-to-end manifold printer is claimed.
