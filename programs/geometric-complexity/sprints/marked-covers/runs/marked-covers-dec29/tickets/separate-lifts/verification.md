# Checks and remaining dependencies

From the repository root, run the following with assertions enabled.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/separate-lifts
python3 -B "$ticket/box.py"
python3 -B "$ticket/check.py"
(cd lean && ~/.elan/bin/lean "../$ticket/Orders.lean")
node graph/github_math.cjs "$ticket"/*.md
```

## What the geometric check measures

[box.py](box.py) triangulates each rectangle and the two affine pieces of the connector, cutting all three at the narrower boundary. It checks opposite seam and internal edge cancellation, Euler characteristics and the boundary cycles of the two disks and the annulus. For the annulus it tests triangle intersections within each coordinate chart by clipping segments against closed triangles, including coplanar cases. The seam identifications between charts use the same edges. This permits the intended interior intersections of the spanning disk maps.

The script intersects the **oriented boundary** of the wider disk against the inner triangles, using exact rationals. It rejects any hit on a triangle or segment boundary. There are two proper hits at $(-2,0,0)$ and $(2,0,0)$, both negative. It also tests the two meridian checks in opposite roles of disk and boundary. The square disk meets the old knot positively and the square boundary meets the spanning disk positively at $(0,0,3/4)$. The cap columns in the provisional coordinates have determinant $`61-2\cdot30=1`$.

[check.py](check.py) uses the resulting signed events and locates both participating patches in the lifted charts. A trip through the far connector seam changes the box by the chosen permutation. Distinct solid tori get disjoint chart labels as prescribed by the construction. The script checks the resulting entries against the claimed formula and also against reversal of the core. To determine the order of a generator, it inverts the relation matrix over $`\mathbb Q`$ and takes the least common multiple of denominators in the corresponding column. This is the least positive multiple with an integral preimage. Reduction modulo $11$ and rank increments for each set of five unit vectors use separate elimination.

| Run | Observations |
|---|---|
| All $120$ five-sheet permutations | $600$ individual lifted disk and collar checks, symmetric corrected matrices with row sums one, exact orders for the $16$ even permutations moving zero or four points. All even permutations have thirtieth power one. |
| All $256$ ordered pairs from those $16$ values | Zero mixed entries, correct individual orders, additive mod-$11$ ranks, compatibility with changing the second frame while exchanging marks. |
| Omit the preferred correction | A fixed sheet in an active block gives order $59$. |
| Reverse the sign of the corrected matrix before adding the identity | A moved sheet gives order $119$. |
| One weighted block for two equal active readings | Weights $1,-1$ give trivial classes and weights $1,1$ give moved order $241$. Independent blocks give eight moved classes of order $121$. |
| Append old torsion of order $1331$ and five identity relations | The new classes retain their orders. A multiple of the old generator by $11$ has order $121$ but dies modulo $11$. The new classes together still contribute rank two for one active label. |

These tests use the two-stage presentation, including the identity relations assumed in the last control. They do not compute hyperbolicity, verify the choice of disjoint neighborhoods in an arbitrary input mesh or give an implementation of the complete triangulation algorithm.

## Formal coverage

[Orders.lean](Orders.lean) uses `import Std` and the repository toolchain `leanprover/lean4:v4.19.0`. Use a single index set of mark-sheet pairs with involution $s$ acting within each mark. The square presentation for $k=2q$ has column map

```math
(Tx)_i=x_i+k(x_i-x_{s(i)}).
```

* `SeparateLifts.image` proves that $y$ lies in this image precisely when $1+2k$ divides every $`y_i-y_{s(i)}`$. The backward construction takes $`t_i=(y_i-y_{s(i)})/(1+2k)`$ and $`x_i=y_i-kt_i`$.
* `SeparateLifts.multiples` specializes to a multiple $m$ of one basis vector. It vanishes in the quotient precisely on a fixed sheet or when $1+2k$ divides $m$. `SeparateLifts.order121` gives the moved-sheet test $`121\mid m`$ at $k=60$.
* `SeparateLifts.modEleven` proves the image criterion after adding all vectors divisible by $11$ at $k=60$. The pair differences must vanish modulo $11$, and this suffices. In ordinary linear algebra each swapped pair gives one independent difference, and fixed points give none.

For all four declarations `#print axioms` reports only `[propext, Quot.sound]`. This verifies the lattice implications for the stated map. The topological derivation of the map, the source family, rank interpretation and mesh bounds are mathematical arguments outside Lean. The tests and the formalization are author checks. The [source review](../check-local/review.md) concerns the pre-surgery input. The final theorem and the use of the [zero-linking transfer](../lifted-linking/transfer.md) here still require independent review.
