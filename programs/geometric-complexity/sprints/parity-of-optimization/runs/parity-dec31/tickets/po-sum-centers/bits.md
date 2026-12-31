# How many bits can a missed price need?

For a fixed graph the [bounded-price obstruction](rays.md) has a complementary limit. Let $N$ be the price dimension and $a$ the number of physical **addition** gates. If the graph misses the all-wire rank at any generic relative interior price of a signed face, it misses at such an **integer** price of the same face with

```math
              \lVert w\rVert_\infty\le N\,2^a\max\{(N-1)!,\,2^{N-1}\}.              \qquad (1)
```

The same holds for the smaller simple apex walls. The bit bound is additive in $a$ and $`N\log N`$, regardless of depth or reconvergence. At fixed dimension the coefficient one on $a$ in the logarithm is sharp up to a dimension-dependent additive term. These are existence statements about counterexamples to a rank inference. They provide no unrestricted size lower bound.

## A shared determinant estimate

Freeze a coherent trace at a missed price. Every maximum now contributes one chosen child's reference slope to the reference pool, even if bypassed or tied. A physical addition inserts one sum of previously available rows. Fix an arbitrary set of $J$ coordinate columns. For a determinant of order $J$, keep $`J-q`$ rows fixed with entries of magnitude at most one and allow the other $q$ rows to be arbitrary members of this pool restricted to the chosen columns.

Initially each movable row is zero or a coordinate vector. The absolute determinant is at most $`(J-q)!`$ by expanding in these rows, with a repeated coordinate giving zero. **One physical sum insertion at most doubles the bound for the entire pool.** If no new row is used there is no cost. Two occurrences give zero. For one occurrence, expand that row into its two summands by linearity. Both resulting determinants involve only the earlier pool. This covers repeated inputs and unbounded reuse, including references whose expansions traverse the same earlier gate. Thus the bound after all insertions is $`2^a(J-q)!`$.

For $q$ comparison constraints use differences of two pool rows. Expanding those differences gives the bound

```math
                    2^a 2^q(J-q)!\ \le\ 2^a\max\{J!,2^J\}.
```

If $`J-q\ge1`$, each of the last $q$ factors in $`J!`$ is at least two. Otherwise use $`2^J`$. Unlike bounding every entry separately, this counts sharing inside the whole minor.

## Retaining the failing face

Impose the zero word gaps of the prescribed face as equalities, and every strictly positive word gap as at least one. Here a word gap is the apex price minus the linear price of that word. Impose every comparison tie as equality of the two frozen reference values and every strict winner-minus-loser gap as at least one. For each price coordinate keep zero as an equality or its signed magnitude at least one with the old sign. All rows are raw bounded rows or differences of two coherent reference slopes.

This finite system is feasible by scaling the original price. Any solution gives the same sets of winning formal terms on every wire, by induction in gate order with both children retained at ties. It keeps the same tested direction spaces, genericity in the sense of [the signed-face report](../../reports/shared-face.md) and the same strict exclusions. In particular no perturbation of two occurrences of a shared predecessor is made separately.

The coordinate conditions exclude lines. A feasible vertex exists, for instance by minimizing the sum of signed coordinates on a nonempty compact sublevel and taking a vertex of the minimizing face. Use $N$ independent active rows there. The right-hand entries are zero or one. In Cramer's rule expand each numerator down the replaced column. At most $N$ terms occur and each cofactor has the preceding bound with $`J=N-1`$. Clearing the nonzero integral denominator by its absolute value preserves all equalities and strict signs. This proves (1).

## A narrow missing patch at each sign

Fix a dimension with the [assigned partition](sections.md#quantitative-statement) and a supplied full rank witness. Such a finite measurement is always available at fixed dimension by comparing the positive and negative parts of each of finitely many prescribed linear equations spanning the signed spaces. No small witness is assumed.

Use the [strict scan and pair representation](contributors.md#disjoint-physical-witnesses-in-one-graph). In block one take $T$ the pair price of positions one and two and $U$ that of two and three. Take $`K=100(d+1)^4`$. Form $h$ by comparing successively from $`K|T|`$ against both signs of every price coordinate. For a budget $`B\ge0`$ put

```math
               J=2^{B+2},\qquad D=|JU-T|,\qquad
               H=2h+16K(2D-|T|).
```

Substitute $`\max(w_i+H,0)-\max(H,0)`$ for each input of the supplied graph, by the two slots. On every nonzero integer price up to $`2^B`$ in absolute coordinates, $`D\ge|T|`$. This is immediate for $`U=0`$, and otherwise $`|JU|\ge4\cdot2^B`$. Thus $`H\gt\lVert w\rVert_\infty`$ and the graph retains all old directions on a neighborhood of every such point. At zero every prescribed direction persists by taking a limit along any preserved ray of its face. The unperturbed star prices have $`U=0`$ and give such rays.

Start at the unit signed star of [the pinned report](../../reports/shared-face.md#adverse-test-on-one-patch-per-sign). Here $`|T|=2`$ and $`U=0`$. Add a signed weight on the nontree relation of positions two and three so that $`U=9T/(8J)`$, adjusting the two singleton fields and the apex as for the corresponding penalty. The absolute weight is $`|U|/2\lt1`$, so every wrong assignment still loses and all intended words tie. We have $`0\lt D=|T|/8`$ and $`K|T|\gt\lVert w\rVert_\infty`$. The scan is strict, $`H\lt-h`$ and the other auxiliary comparison producing $D$ is strict. The represented inputs have zero slot differences with zero slopes. All inherited exposed directions vanish by the inactive-copy argument. This failure persists on a relative neighborhood with dense generic prices. The same saturated graph works across signs.

At fixed dimension and fixed initial witness the only dependence on $B$ in the physical cost is $`B+2`$ doublings of the **raw** $U$ before forming $D$. All other cost is fixed, including an optional doubled sum. Thus $`a=B+O_d(1)`$ for a fixed dimension-dependent witness. Every failed integral test has magnitude larger than $`2^B`$, proving the claimed bit sharpness. In growing dimension this construction uses a supplied witness and does not replace [the polynomial finite-budget control](rays.md).

## Comparison and verification

The [anchor integer certificate](../../reports/anchor.md#an-integer-certificate-for-a-missed-patch) at `2de14f5184095ff3a06eb16240f82d47e2ebc864` uses slope magnitude and minors for a different wall test. The gain here is the global shared-row estimate. The alternating cancellation in a determinant of path counts is classical, compare Gessel and Viennot, [section 1](https://doi.org/10.1016/0001-8708(85)90121-5). The row argument above is direct. The [same snapshot](contributors.md#controls-comparison-and-coverage) was searched for acyclic path determinants and the Lindström–Gessel–Viennot lemma. The 1985 article DOI did not resolve in local citation or reference queries, and no preprint edition was identified. Priority and independent review remain open.

[Lean](Minors.lean) proves the shared determinant step with arbitrary fixed rows, its iteration over sum insertions, the factorial estimate and both saturation margins. Axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The trace application, vertex and Cramer argument and geometric perturbations are written proofs. [Exact replay](minors.py) checks 6,054 minors in repeated and reconverging sums and the two mask regimes, with all eight signs in the small fixture through $`B=200`$.

```sh
D=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers
python3 -B "$D/minors.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Minors.lean")
node graph/github_math.cjs "$D/bits.md"
```
