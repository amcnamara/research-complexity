# Replay and limits

Run from the checkout root with assertions enabled. The commands use the pinned Lean toolchain from `lean/lean-toolchain` and the Python standard library.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/lifted-linking
python3 -B "$ticket/check.py"
(cd lean && ~/.elan/bin/lean "../$ticket/Contacts.lean")
node graph/github_math.cjs "$ticket"/*.md
```

## Trace the lifted knot before computing a matrix

[check.py](check.py) uses the staircase subdivision of the boundary of a tetrahedron times a three-edge circle. The single product has 36 tetrahedra. For the connected sum of two copies remove one open tetrahedron in the middle slab from each, and glue the boundaries by exchanging two vertices. There are 70 tetrahedra. The cut sphere in each copy is the level between slabs two and zero, disjoint from the closed puncture. Crossing it in the positive direction applies the indicated permutation. Reverse crossings apply the inverse. Transitions across the gluing sphere are identities. An early version of this test wrongly required the neighbors of every puncture face to lie in the middle slab. A face of the removed tetrahedron can border the next slab. The actual disjointness test is that the puncture has no vertex on the cut sphere.

Take two barycentric subdivisions, direct each selected edge link and check its closing sheet transport. Form two trees by processing contacts in forward and reverse order. After the switches, start at one directed edge and follow the actual knot, propagating the permutation along every crossed face. Check that it returns with identity transport, visits all directed edges, and that the visit labels also propagate consistently along **unswitched** disks. The two visits at a tree ball have identical labels.

In each remaining ball and each local sheet the trace now identifies which two starting sheets supply the two strands. Count the ordered off-diagonal hits directly there and recover the diagonal by row sums. Compare with the sum of permutation matrices in [equation (1)](matrix.md), for weights all zero, all negative one, a single twist of either sign at one moving contact, and a mixture from $-2$ through $2$. A separate check projects two polygonal strands making one turn in either direction. Their two crossing determinants give the corresponding signed change of one in mixed linking. This is a local check of the correction, with the external arcs unchanged.

## Results

The product has $20736$ balls, $5520$ disks and $41472$ directed edges. The sum has $40320$ balls, $10720$ disks and $80640$ directed edges. All six traces closed on every sheet. A moving contact has nonidentity sheet permutation. The last column uses uniform linking $-1$ and $q=30$. All six matrices at zero linking were zero.

| Monodromy generators | Tree order | Moving contacts | Deck group order | Determinant |
|---|---|---:|---:|---:|
| $(12)$ | Forward | 472 | 2 | 56641 |
| $(12)$ | Reverse | 304 | 2 | 36481 |
| $(12),(23)$ | Forward | 944 | 1 | 2406180481 |
| $(12),(23)$ | Reverse | 608 | 1 | 998165761 |
| $(12),(123)$ | Forward | 944 | 1 | 4210759201 |
| $(12),(123)$ | Reverse | 608 | 1 | 1746753601 |

For the three-sheet covers the generated permutation group has order six and its centralizer is trivial. The last example checks that some contact differs from its inverse. Its forward matrix is

```math
\begin{pmatrix}
1888&-1416&-472\\[0pt]
-1416&1888&-472\\[0pt]
-472&-472&944
\end{pmatrix}.
```

The script checks the energy identity and zero set on $`\{-1,0,1\}^d`$, the positive lower bound and determinant congruence at $q=9,30,101$, and the double-cover formula including its factor of two. These are checks of the drilling on two ambient meshes. They omit padding and do not reconstruct Myers's diagram, find Seifert surfaces, triangulate the whole replacement or certify hyperbolicity. In particular the tabulated numbers are for these meshes. The number of contacts can change after padding.

## Formal coverage

[Contacts.lean](Contacts.lean) imports `Std` under Lean 4.19.0. A contact in the Lean list represents one **lifted** non-tree ball. Separate list entries retain parallel balls. The two endpoint functions return its two component labels, and the integer weight is the mixed linking. The formal matrix adds the following entry per contact with labels $u,v$ and weight $w$.

```math
w(\delta_{iu}-\delta_{iv})(\delta_{jv}-\delta_{ju}).
```

* `reconstruct` derives that matrix from the two ordered mixed contributions off the diagonal and the zero row sums. `normalized` proves zero for all weights zero.
* `energy` evaluates the integer quadratic form at weights $-1$ as the sum of edge squares. `constant_of_zero` proves constancy of every zero-energy integer vector under the stated walk connectivity.
* `double_det` proves the two-sheet determinant identity from the entries.

Each of the five `#print axioms` commands reports only `propext` and `Quot.sound`. The topology, assignment of geometric signs, real positive definiteness and general determinant bound, universal chain comparison, resource bounds and applications remain written arguments. These are author checks. Independent review should recover the seam framing after the change of ball identification and recompute the diagonal using the lifted downstairs parallel, including a nonnormal action.
