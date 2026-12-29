# Reproduction and coverage

Run in the checkout root with standard Python 3 and the pinned Lean toolchain.

```sh
ticket=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/uniform-slope
python3 -B "$ticket/check.py"
python3 -B "$ticket/degree.py"
(cd lean && lean "../$ticket/Collar.lean")
node graph/github_math.cjs "$ticket"/*.md
```

## Tetrahedra and meridian check

[cap.py](cap.py) prints the triangulation in [the attachment lemma](collar.md), including the full narrowing collar, every twist block, and the fixed core. Arguments are $m,q,k$ in that order. For example `python3 -B "$ticket/cap.py" 11 9 -4` writes JSON with a boundary vertex table indexed by column then row, and a list of 3,088 tetrahedra. The interface is the **provisional** mesh. The extra straight layer of [the map proof](transfer.md) and the conversion from a particular drilled tube to this mesh belong to the exterior side.

[check.py](check.py) tests the same generator retaining the grouping by levels and block centers. For each sample it checks distinct vertices within each tetrahedron, distinct tetrahedra, all face multiplicities in $`\{1,2\}`$, the exact list of boundary faces, vertex link Euler characteristics, maximum star size and the tetrahedron formula. It also constructs an integral 1-cocycle on the printed edges. The routine `recover` gets the blocks and width. It receives no word, expected periods or slope.

1. Give the core circle period one by counting crossings of the last of its four slabs.
2. In the next layer out, integrate the already assigned labels around each inner square. Each outer vertex uses one common inner vertex among all incident blocks as its anchor. Set its local potential to that of the anchor. Choose a potential for the private center.
3. Take differences of potentials on **all six edges** of each tetrahedron. Check consistency on every previously assigned edge. This proves the triangle relations on the tested data. Repeat outward and sum on every row and column circle.

In a solid torus the cochain with period one on the oriented core represents a generator of first cohomology. Its measured periods should be $(1-qk,-q)$, so the primitive meridian lies in its kernel and the stated parallel maps to one. There were 13 passing instances, including both signs of both parameters, widths four through nine, and growing widths and charges. The largest observed star was 40. A selection follows.

| $m$ | $q$ | $k$ | Tetrahedra | Maximum star | Periods |
|---:|---:|---:|---:|---:|---|
| 4 | 0 | 0 | 48 | 12 | $(1,0)$ |
| 9 | 17 | $-10$ | 5,504 | 40 | $(171,-17)$ |
| 31 | 60 | 93 | 31,104 | 40 | $(-5579,-60)$ |
| 64 | 64 | $-192$ | 53,040 | 38 | $(12289,-64)$ |
| 129 | 131 | 129 | 57,920 | 40 | $(-16898,-131)$ |
| 4 | 256 | 0 | 49,200 | 36 | $(1,-256)$ |

At $(m,q,k)=(9,11,-5)$ the correct pair is $(56,-11)$. Reversing the word order or omitting the framing step gave $(1,-11)$, both rejected. The script also checks the mesh estimate for $`4\le m\le100000`$, the Euclidean step count for every primitive vector in $`[-80,80]^2`$ and the [lens quotient sum](cost.md) for $`9\le q\le201`$ and $`-503\le k\le503`$.

## Degree test

[degree.py](degree.py) with one integer argument prints the maximal degree and chosen denominator at the given numerical budget. Without arguments it compared the [closed formula](degrees.md) to the least common multiple of orders over all 107,894 even permutation cycle types across degrees five through forty, obtained from integer partitions. It also checked the budget and the preceding integer at each applicable threshold. A budget of 420 gives degree eight and denominator 420. A budget of one million gives degree sixteen and denominator 360,360. These are checks on the sufficient arithmetic test. They make no claim about which peripheral labels occur for a given exterior.

## Formal coverage

[Collar.lean](Collar.lean) built using `Std` in Lean 4.19.0, commit `6caaee842e94`. The definition `meshCost` is the actual width recurrence including the 48-tetrahedron core. The proof `meshBound` uses strong induction. The theorem `blockAct` proves that the list of signed unit letters realizes the full power. The lemma `totalBound` charges the length of the actual word, `columns` computes its action after the core swap, and `periods` and `inverse` prove the two recovery identities for arbitrary integers.

The `#print axioms` results were `[propext]` for `blockAct`, `[propext, Classical.choice, Quot.sound]` for `periods` and `[propext, Quot.sound]` for the other four. No proof holes. Lean assumes the assigned costs and the correspondence between a block and its linear action. The triangulated topology, marked lens comparison, prime number estimates and general transfer are outside the formal proof. The scripts implement the relative cap and degree selector. The full manifold construction and map are given as mathematical algorithms. All checks here are by the author.
