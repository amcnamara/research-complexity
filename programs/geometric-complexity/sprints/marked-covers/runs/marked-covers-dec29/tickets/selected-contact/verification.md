# Verification and scope

From the repository root run the following commands with assertions enabled.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/selected-contact
python3 -B "$ticket/check.py"
python3 -B "$ticket/readings.py"
(cd lean && ~/.elan/bin/lean "../$ticket/Selected.lean")
node graph/github_math.cjs "$ticket"/*.md
```

## Replaying the selection

[selector.py](selector.py) is the constructive step on the actual simplicial mesh $W$ after padding. It also works on a closed input mesh to test routing alone. Supply its tetrahedron list, one spanning tree including the retained parts of the marks, an old root and weights on chosen chords. The commands below test the boundary of the 4-simplex with the triangle on labels $0,1,2$ selected.

```sh
python3 -c 'from itertools import combinations; import json; print(json.dumps({"tetrahedra":list(combinations(range(5),4)), "tree":[[0,v] for v in range(1,5)], "root":0,"weights":[[1,2,1]]}))' |
  python3 -B "$ticket/selector.py" |
  python3 -c 'import json,sys; d=json.load(sys.stdin); print(len(d["switches"]), len(d["reserved"]), [r for r in d["reserved"] if r[-1]])'
```

The output is `779 6 [[1, 2, 192, 1, -1]]`. The selector numbers balls from zero in tetrahedron-list order, then by permutations of its four labels in supplied order, then by permutations of the four prefixes of each flag in increasing length order. The root disk is the left flag with its endpoint and incident edge. Switch at the reported tree indices. Each reserved record gives the two old endpoints in ascending order, ball index, direction and signed linking. Direction is $+1$ for travel from the left disk to the right along the path from the smaller old endpoint to the larger. Use zero at every other non-tree ball. The optional `gap` chooses which of the eight steps to omit, starting at zero. The script assumes a valid manifold and bounded weight alphabet. It prints the selection, leaving the PL replacement to the written construction.

## A separate sheet computation

[check.py](check.py) imports the [lifted-linking replay](../lifted-linking/check.py) as published at `21c26e61f65d1b2c364d557607267a3864726192`. This builds subdivision vertices by simplex sets and successive integer labels independently of the selector's nested flags. It links faces, walks disk boundaries, applies the actual reported switches and traces the entire resulting tour from every initial sheet. In each ball the two visits give an observed contact permutation.

Independently, assign old-edge transports by crossing the circle cut in each summand. The face convention crosses between slabs two and zero. The old-edge convention charges traversal of a slab-two edge ending on the level zero slice. These describe the same cover with vertex labels taken on the outgoing side of the cut. Compute all rooted chord words on the old edges and require **one permutation** intertwining them with the reported contacts in their indicated directions. No independent change of labels at a mark is permitted. Two tree orders test routing both avoiding and using cut edges. Compare the entire matrix obtained by counting the two ordered hits per moving ball against the signed old-word sum under that common permutation.

The product $`S^1\times S^2`$ uses 36 tetrahedra, 37 chords and 41472 visits. The connected sum of two copies uses 70 tetrahedra, 71 chords and 80640 visits. The marked circles at vertex three in the respective sphere factors avoid the punctures. The following table uses $q=30$. The two last columns use both marked loops, with signs as indicated.

| Generators at the two cuts | Sheets | Deck order | Both positive | First positive, second negative |
|---|---:|---:|---:|---:|
| $(12),(23)$ | 3 | 1 | 11041 | 10799 |
| $(12),(123)$ | 3 | 1 | 19201 | 2759 |
| $(12345),(12)(45)$ | 5 | 1 | 140064841 | 3883561 |

Both trees give these values. The different basing with two identical transpositions instead gives 241 in the first positive test. The product double cover tests all eight gap locations, giving orders 121 and 119 for the opposite signs. All 14 tours passed. Six choices per tour include zero, both single signs, the two displayed choices and mixed weights on the full chord set. The tests exercise the contacts of these meshes without padding, using the chosen mixed linkings as inputs. They do not certify the tangle geometry, manifold recognition or hyperbolicity.

## Algebra and adverse controls

[readings.py](readings.py) compares exact elimination with the cycle recurrence for both signs, lengths one through twenty and fourteen denominators from nine to 210, giving 560 comparisons. It checks all 8349 partitions of 32 for each denominator in the positive case. The orders are distinct at each denominator. Padding by fixed points includes the smaller degrees. At $q=2$ outside the range, $(6,1)$ and $(3,2,2)$ have the same order 3969. The proof handles $q=15$ even though its six-cycle factor has no new prime.

The second test uses a six-cycle with one opposite chord, all 64 supports and three signed coefficient patterns. All 192 matrices and determinants agree with the common double-transposition reduction. The face pattern gives trivial kernel at exactly the 17 independent supports. This tests the algebra after the common-basing argument.

[Selected.lean](Selected.lean) imports `Std` with Lean 4.19.0. `gap_transport` verifies the rooted transport with a gap at any step, including the reverse suffix in the return path. `reverse_lap` and `all_chords` verify reversal, the linking sign and summation under one common relabeling, assuming each entire routed path has the prescribed transport in those labels. `reduction` checks the three elementary operations on a transposition block. `signed_size` checks injectivity of $`|1+4qh|`$ for $`q\ne0`$. The first `#print axioms` reports no axioms and the other four report `propext` and `Quot.sound` only.

The flag embedding, validity of those transport hypotheses, surgery and covering arguments, size bounds, primitive divisor application and sparse basings are author proofs awaiting independent review.
