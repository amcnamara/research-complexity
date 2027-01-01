# Small gap errors still force the prefix lower bound

**RADON · Author candidate on pin.** Both quantitative questions have affirmative answers. With the stated exact anchors, the worst unit-sphere support error is of order $`n\varepsilon`$. For each fixed $`\gamma\gt0`$, tolerance $`\varepsilon=O(n^{-1-\gamma})`$ still forces $`\Omega(D\log D)`$ inequalities. The old tied faces themselves can all disappear at the original prices. These results extend the range of errors covered by a necessary price test. The growth question above the exact baseline remains open.

## Statement for review

Use the [ordered domains and anchors](walls.md#model) from [gaps](../cv-radon/gaps.md) and [coverage](../cv-radon/coverage.md) at `9676285ff9568f8a63d7e8e373fd780b59b74c6f`. Let $`n\ge2`$ and $`D=n(n+1)/2`$. Take one pair of compact nonempty polytope images $R,Q$ before all signed real directions, including every tie. The cost is the sum of both lifts’ inequalities with free affine equations, real coefficients and arbitrary fibers. Allow complete redesign. Let $`f=h_R-h_Q`$, $`g_f(x,y)=f(x)+f(y)-f(x+y)`$. Use deterministic error throughout.

For every ordered pair of distinct binary labels, take **all** $x,y$ on the closed cone where the first label is a maximizer and the second is a minimizer on $`C_n`$. Require $`|g_f(x,y)|\le\varepsilon(\lVert x\rVert_2+\lVert y\rVert_2)`$. Require unit positive axis values and the exact forward and reverse gaps zero and one at the specified two-bit calibration. No premise bounds the images’ radii or individual supports.

| Conclusion | Where to check |
|---|---|
| At every unit price the error from $`h_{C_n}`$ is at most $`2^{30}n\varepsilon`$. The order in $n$ is sharp even retaining widths and both signed axis values. | [Local wall estimate (3)](walls.md), [global bound (7) and adverse example](stability.md) |
| Write $`t=\lfloor n/2\rfloor`$, $m=n-t$ and $b$ for the positive row count. For $`n\ge8`$ and $`\varepsilon\le2^{-31}n^{-5}`$, $`2^b\ge(m!)^t`$. | [Real slice count (13)–(16)](faces.md), then [common price cancellation (17)–(19)](centered.md) |
| At $`\varepsilon=O(n^{-3})`$ one still has $`b\ge\tfrac14 n^2\log_2 n-O(n^2)`$. For $`\varepsilon=O(n^{-2})`$ the coefficient guaranteed here is $1/8$. | [Equation (18)](centered.md) at exponents two and one |
| For the combined row count the scale can be the larger absolute calibration gap. When positive, use the error relative to it. The same order holds without coordinate anchors. | [Equations (20)–(21)](centered.md#which-anchors-matter) with two fixed rows of test prices |

The constants are sufficient. Sharpness concerns the dimension dependence of the located support estimate, with no claim of a sharp row tolerance.

## The decisive comparisons

**Small errors at a wall.** Differentiating the gap inequality at a fixed price would leave an uncontrolled quotient. A [stretched two-cut box](stability.md#two-different-failures-of-slope-or-face-persistence) concentrates that failure arbitrarily close to a three-label tie. Instead use two prices on the wall supported on at most four bits. The signed comparisons are stable under triangles and rectangles of labels. Directions on at most three bits are thereby controlled after including the calibration bits. Disjoint bit sets permit an orthogonal sum estimate. When the extrema differ on few bits, fixing a small set of their shared bits gives a second domain tied at the modified price. This removes a logarithmic loss without a bound on the widths.

**Why the old counting argument needs a change.** The [exact independent review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` counts the distinct target faces preserved in an exact sum. Even arbitrarily small positive error allows one extra point to be the same unique winner at all those prices. We count faces at vertices of the positive body's price regions intersected with a **common bounded box**. On each region the positive support is affine. Convexity gives the correct sign for the negative support in (15), however large the common addition. At some such vertex the mean prefix deficit must be small. Two arrays sharing the record pay for their prefix disagreements through the union and intersection inequality. Centering the error at one common selector price improves the allowable gap tolerance by an additional factor of order $n$.

**Earlier finite results.** The [grid-faces comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/result.md) at `b37d31479d0fbc27503e867c00a34bcfa20c00ab` also charges prefix losses and affine cells. It permits errors on an integer grid with no promise in between and gives $`3^b\ge(m!)^t`$ for a positive lift in that setting. Our assumption covers all real prices including cell vertices. This lets the record consist of one positive face and box status, with no separate vertex choice.

The [finite-diameter stability test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/finite-diameter/stability.md) at `cd5afc0ab8d590a131131b0a3ce87bf9fac01395` concerns exact contacts on finite nets at one fixed size. A finite collection of reduced multiplier spaces and maps suffices there for the existence of bounded-radius choices even with varying right sides. Its step (15) extends a zero of a nonnegative linear form from a representative to its coordinate face. A small value alone does not extend that way. On the nonnegative quadrant the first coordinate is arbitrarily small at a strictly positive point of unit coordinate sum yet attains one elsewhere on that same normalized face. Here the error is in a signed support comparison, the dimensions vary, and there is no finite-list or conditioning hypothesis. This argument needs no coefficient conversion or diameter compactness.

## Scope of the sources

The [sprint literature](../../../../LITERATURE.md#tomography-and-reconstruction), [search record](../../../../SEARCH.md) and [six-point control](../../../../../../GLN.md#a-six-point-control-against-reconstruction-by-spectra) were the starting points. The same descriptions must work across all prices. Comparing separate pointwise statistics would not give (15).

* [Schapira, Theorem 3.1](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/TomoLN.pdf#page=5) is an exact incidence formula with properness and a global term. The [earlier audit](../cv-radon/audit.md) explains the located endpoints. No estimate here assumes a stability property of that transform. [Curry, Mukherjee and Turner v3, Theorem 7.14](https://arxiv.org/pdf/1805.09782v3#page=34) uses visibility and local complexity parameters for a different directional data model.
* The local comparison uses a standard approximate affinity argument. Compare [Dilworth, Howard and Roberts, author copy, Theorem 1](https://ralph-howard.com/Papers/Reprints/ulam-hyers.pdf#page=1) on convex approximation and [Cabello Sánchez, Castillo and Papini, Proposition 3](https://matematicas.unex.es/~fcabello/files/printable/43pub.pdf#page=8) on separation. The numbering in the [former preprint](https://arxiv.org/pdf/math/0011239v1#page=4) differs. [Padrol and Poullot v5, Lemmas 2.1.2 and 2.1.4](https://arxiv.org/pdf/2512.05307v5#page=6) give the edge dependence and cycle framework. The present wall proof permits signed coefficients, bounds the residuals and controls the long list of labels by short cycles. The exact decomposition polyhedron of [Brandenburg, Grillo and Hertrich v2, Proposition 4.2](https://arxiv.org/pdf/2410.04907v2#page=13) concerns decompositions on a prescribed complex. Here the two lift fans are unrestricted.
* [Peña, Vera and Zuluaga v2, Proposition 1](https://arxiv.org/pdf/1905.02894v2#page=5) bounds a linear-system error by a constant depending on its matrix. There is no fixed lift matrix here. [Braun, Fiorini, Pokutta and Steurer v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) concerns a pair of nested polyhedra and a slack factorization. Our signed error has neither the requisite containment for the target nor a prescribed common slack table. Neither comparison supplies (7) or (17).
* The [odd-component control, Black, Hertrich, Kober and Loho v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) has exponential ordinary and polynomial virtual size. Its binary parallelograms already break the chord test as explained in [the exact result](../cv-radon/result.md#why-this-settles-the-diagnostic-question). The proofs here do not convert the positive lift into an ordinary lift of the target.

## Audit and disposition

**Hand proof.** The geometric claims and row counts are author arguments. The sources above provide comparisons. The needed estimates are derived in the linked notes. A useful adverse review would check the sign in the second family of (5), the two domain changes at (11), the uniqueness of a section vertex given the positive face and box status, and the sign of the reflected term in (21). None of these claims has an independent verdict here.

**Lean and finite tests.** The [pinned toolchain](walls.md#verification-boundary) passed all thirteen reported declarations in [Walls](Walls.lean), [Sums](Sums.lean), [Faces](Faces.lean) and [Centered](Centered.lean) with only `propext`, `Classical.choice` and `Quot.sound`. They check the indicated inequalities, orthogonal-tree induction and weighted cell arguments under their premises. Geometry, existence of the comparison forms and vertices, grouping, realization of the prefix tests and counting are outside the formal coverage. The [wall](walls.py), [sparse](sums.py) and [prefix](faces.py) tests check only prescribed identities and examples. The [sprint controls](../../../../controls.py) also passed their $2166$ planar and $1125$ interval comparisons and chord checks through $n=7$. Replay from the repository root with adjacent Mathlib at the pinned revision.

```sh
s=programs/geometric-complexity/sprints/cost-of-convolution
d="$s/runs/convolution-dec31/tickets/cv-gap-stability"
for file in "$s/controls.py" "$d/walls.py" "$d/sums.py" "$d/faces.py"
do
  python3 -B "$file" || exit 1
done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Walls Sums Faces Centered
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
```

**Priority open.** On 1 January 2027 UTC I compared the published tree from `cae7bd27736e09151c6378084e87359ca39142ea` with semantic searches of the program, public and local collections. Queries covered normal contact under support errors, prefix order losses, approximate affine stability and virtual extension complexity. The local semantic snapshot warned of staleness. Offline title and two-way citation checks covered `math/0011239`, `math/0505291`, `2512.05307`, `2410.04907`, `1204.0957`, `1905.02894`, `2411.03006` and `2610.15909`, including corresponding publication identifiers where available. The arXiv metadata window ran through 29 December 2026, S2AG CS v2 was dated 10 November 2026 with citing years from 2020, and the Crossref links were from July 2026. These sources undersample pure mathematics. Several publication identifiers and both older approximate convexity preprints lacked local citation matches. Live primary texts and targeted searches for revisions and corrections supplemented the snapshots. No exhaustive edition or citation comparison was made.

**Remaining implication.** The robustness question is resolved at the stated sufficient tolerances. No result excludes every polynomial or improves the unrestricted growth order. The [earlier intrinsic ceiling](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md#transfers-and-limits) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` still applies to a proof counting only distinct target faces. Each has a relative interior average of $D+1$ binary vertices with repetitions, so at most $`(D+2)^D`$ such faces exist. To exceed this logarithmic counting order, a further argument would have to charge compatibility or complexity within the positive records after all permissible sharing and redesign. No such implication follows from the loss bound alone.
