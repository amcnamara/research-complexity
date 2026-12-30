# How many inequalities can be saved by taking old sections?

**Author theorem for [faces](../../../../../../OBLIGATIONS.md).** Keep all old coordinates. Allow even arbitrary affine equations in them, with any number of hidden variables. Suppose each use of an old maximizing face can also use $k$ auxiliary inequalities. On each of the $`2^r`$ [signed diagonal queries](observations.md#family-and-charged-resource) on the mixed display with $r$ new ports, recovering the projected tied face as a convex hull of $L$ such pieces requires

```math
 \log(2L)\ \ge\ \frac{(r-k)_+^{5/2}}{72\pi\,r^{3/2}}. \qquad (1)
```

Here the logarithm is natural and the subscript means positive part. This holds for **every nonempty polytope summand**. Polynomially many pieces require $`k\ge r-O(r^{3/5}(\log r)^{2/5})`$. Direct coverage of every point by finitely many pieces requires $`k\ge r`$. Thus dropping the fixed observation restriction still leaves an exponential price for free equations alone. The argument needs a matching edge in the mixed display. The diagonal of a product of bare squares admits free equations.

## Resource and quantifiers

Use $`P,P_0,\pi,Q,A,B,D,S`$ from [the setup](observations.md#family-and-charged-resource). Fix one sign word $`\sigma`$. Thus $`D=A+B`$ is the projection of the new maximizing face of $`P+Q`$ and $`S=P_0+\pi Q`$ is the entire old output. Allow pieces of the form

```math
 K_j=\{s\in G_j:\exists z,\ E_js+H_jz=b_j,\ C_js+J_jz\le d_j\},
 \qquad G_j=F_S(u_j).
```

The number of rows in the inequality system is at most $k$. All matrices are real. Count every convex use, even two uses of the same price with different sections. With one section per price per query, $L$ counts old objectives. Choosing the zero price is allowed. A single shared auxiliary polyhedron with $k$ inequalities linked by arbitrary equations to old outputs is included, as are its faces and projections, even with different links for every price. The proof permits a fresh paid system per piece. Equations may read every old weight and variable, with arbitrary affine functions of them. The pricing of $`G_j`$ and all old feasible-set constraints are free. This is an additional cost beyond the entire old display, with no charge for uniformity, bit lengths or query selection.

Require $`D=\mathrm{conv}\bigcup_j K_j`$. Thus the pieces must include all vertices and stay inside $D$. The pieces are chosen for this whole face before any test of a direction *within* it. This is weaker than covering all mixtures directly. Any lifted representation with the same old output $s$ that recovers a larger answer including the new coordinates also has to pass the test, by forgetting those coordinates. It suffices that every necessary vertex has a faithful witness and all such witnesses are sound, since equality of the old point with the projected answer can be imposed for free. An old point used only as storage need not be faithful. No common selection of a lift for different queries is assumed.

## A four-vertex face with a missing inequality

At each active bit use its first and third rows. Let $h$ and $y$ be their own-exit flags and $e$ the indicator pairing those two rows. Let $`t=x`$ for positive sign and $`t=1-x`$ otherwise. The old reading of $th$ is the first product or $h$ minus that product, respectively. On $A$ the label relation $`t=y`$ holds. In particular the affine expression

```math
 \lambda=1-e-h-t+th
```

is nonnegative there. If $`e=1`$, both flags are zero and $`t=0`$. Otherwise on a winning generator the expression is $`(1-h)(1-t)`$.

Inside $A$ expose the following face $C$. Fix inactive bits and all rows outside these pairs to prescribed choices, using exits on those rows. In each pair permit just their mutual edge or individual exits to their own bit or to one prescribed different bit. Forbid $`th=1`$. The forbidden indicators and $th$ are nonnegative on the configurations. Minimizing their sum with the fixing penalties exposes exactly these restrictions. All pairs are disjoint. For one pair the labels are

| Letter | $h$ | $y$ | $e$ | $t$ | $`\lambda`$ |
|---|---|---|---|---|---|
| O | 0 | 0 | 0 | 0 | 1 |
| H | 1 | 0 | 0 | 0 | 0 |
| Y | 0 | 1 | 0 | 1 | 0 |
| E | 0 | 0 | 1 | 0 | 0 |

These four form a tetrahedron in $`(h,y,e)`$ with $`t=y`$ and $`th=0`$. Every other old coordinate is affine on the product. In particular the first product is zero or $h$, the second flag is fixed, and the two alternative exits are $`1-e-h`$ and $`1-e-y`$. The [row table](../one-host/faces.md#forward-dictionary-and-coordinate-selectors) gives all remaining entries. Thus $C$ is affinely a product of $r$ tetrahedra. Write $V$ for its direction space, a direct sum of $r$ spaces of dimension three. The map $`\lambda=(\lambda_i)_i`$ sends $C$ onto the unit cube. Its linear part will be denoted by $T$.

In $`P_0`$ the same three-dimensional affine space per block includes another point. Average the two old configurations with tuples $`(h,y,e,t)=(0,0,1,1)`$ and $`(1,1,0,0)`$. Both have $`th=0`$. The average is

```math
 \tfrac12(\mathrm H+\mathrm Y+\mathrm E-\mathrm O)
```

in **every old coordinate**, with $`\lambda=-1/2`$. Here the letters are local points and the affine combination has mass one. The tuples violate $`t=y`$ individually but the average satisfies it. Other pairs can be chosen independently, so the product of these enlarged tetrahedra lies in $`P_0`$, by taking product distributions on configurations. Every strictly positive mixture of H, Y and E is interior in this enlarged three-dimensional block. Indeed its triangle separates O and the extra point, and a small positive weight on both off-plane points can be accommodated while retaining positive weights on all three letters. We will move locally in all three directions at such mixtures. This is where preserving the measured first product and the row edge matters.

## Removing irrelevant summand directions

Choose an old functional exposing $C$ on $A$. Perturb it generically **within** the annihilator of $V$, keeping $C$ exposed on $A$. This is possible by strictness on the remaining finitely many vertices. Avoid ties on $B$ between vertices whose difference is outside $V$, each excluding just a proper hyperplane there. Thus for the resulting maximizing face $`B'`$ of $B$,

```math
 D'=C+B'\text{ is a face of }D,\qquad B'-B'\subseteq V .
```

Consequently $`D'`$ has direction space exactly $V$. If the annihilator has dimension zero the containment already holds. The argument allows arbitrary variation inside $V$ and makes no assumption that $`B'`$ is a point. This generic refinement also occurs in [the earlier rank comparison](https://github.com/amcnamara/research-complexity/blob/e0f51f10ec2fd7f33230d68b56eb276bbd3ff139/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/rank.md). Here it limits the number of coordinates needed to record variations outside locally movable blocks.

Replace each piece by $`K'_j=K_j\cap D'`$. Within $`K_j`$ this needs only the exposing equation, because $`K_j\subseteq D`$. Ignore empty intersections. The remaining pieces still generate $`D'`$. Define $`h_j`$ as the dimension of the affine hull of $`\lambda(K'_j)`$. This number and the corresponding direction space are fixed before selecting the next tests.

## Many tied letters force low dimension

Test $`D'`$ by maximizing $`v\cdot\lambda`$ for generic $`v\in\mathbb R^r`$. Avoid zero entries and the finitely many proper tie hyperplanes among distinct values of $T$ on the vertices of $`B'`$. The maximizing face of $`D'`$ remains the same in an open neighborhood of $v$. In $C$, each of the $p$ positive entries forces O. Each negative entry allows H, Y and E. For each of the $`3^{r-p}`$ resulting words $w$, select a vertex $`d_w`$ of this maximizing face obtained by adding the indicated vertex of $C$ to a maximizer in $`B'`$. Such a vertex exists by further exposing the indicated word uniquely in the first component and breaking remaining ties generically on the second. These vertices are distinct by uniqueness of the decomposition of an exposed sum vertex. The second components can vary with the words.

Suppose $`K'_j`$ contains a nonempty group of these vertices, missing at least one of the three letters in precisely $`m_0`$ of the negative slots. Its group has size at most $`3^{r-p}(2/3)^{m_0}`$. We claim

```math
 h_j\le k+3(p+m_0). \qquad (2)
```

Choose any feasible lifted witnesses in this piece for the group and take their average. At the old output of the average, the $C$ component can move slightly in either direction in the entire block space at each negative slot with all three letters. This uses the old neighborhood just proved. Keep the average $`B'`$ component fixed in $`\pi Q`$. All these simultaneous small moves remain in $S$. Since their center maximizes the old score of $`G_j`$ and both directions are feasible, they stay in $`G_j`$ as well.

Let $W$ be the span of differences of feasible lifted points of $`K'_j`$ in $`(s,z)`$. The map taking such a difference to $T$ of its old component has rank $`h_j`$. On $W$ record the changes of the $k$ auxiliary left sides and all three old block coordinates in each of the $`p+m_0`$ exceptional slots. Each old difference belongs to $V$. A vector killed by this record has zero old component on those slots. From the average we may therefore move a small distance both ways along the lifted vector. All equations hold since the vector belongs to $W$. All paid inequalities stay unchanged. Old membership follows from the preceding paragraph. Thus both new points belong to $`K'_j`$.

The average maximizes the test on $`D'`$ throughout a neighborhood of $v$. The two feasible perturbations imply the test derivative is zero throughout that neighborhood. Therefore the change in $`\lambda`$ must be zero. This kernel inclusion proves (2) by rank-nullity. It also works with only the paid rows active at the average recorded, since the others remain strict for small moves.

## Why low dimension loses many tests

If $`K'_j`$ attains the maximum on $`D'`$, the projection of $v$ to the fixed $`h_j`$-dimensional direction space of $`\lambda(K'_j)`$ suffices to recover its signs. To see this, that projection determines all comparisons on this piece. Consider the first maximizing vertex in any fixed ordering on $`K'_j`$. Preselect one decomposition of every such vertex into $`C+B'`$. On success the chosen vertex also maximizes on $`D'`$, so its $C$ component must optimize on $C$. Its $`\lambda`$ vector on that component has ones precisely at positive slots. This produces a measurable sign guess from the projection alone, with no efficiency requirement. The guess need only be correct on successes. It is permissible for this counting argument to use all vertices of a piece.

Suppose $`g=r-k\gt0`$. Take independent standard Gaussian entries shifted down by the same constant so that the probability of a positive entry is $`q=g/(18r)`$. Non-generic tests have probability zero. By the expectation of $p$, the event $`p\le g/9`$ has probability at least one half.

* If $`\log L\ge(g/18)\log(3/2)`$, (1) already holds by $`g\le r`$.
* Otherwise for each generic test in that event some piece contains at least $`3^{r-p}/L`$ of the selected vertices. Hence $`m_0\lt g/18`$. By (2) this piece has $`h_j\le k+g/2=r-g/2`$. It attains the maximum.

For each such low-dimensional piece, [the sign estimate](signs.md) bounds its probability of attaining the maximum by

```math
 \exp\left(-\frac{q}{\sqrt{2}\pi}\frac{(g/2)^{3/2}}{\sqrt r}\right)
 = \exp\left(-\frac{g^{5/2}}{72\pi r^{3/2}}\right).
```

A union bound over the fixed pieces proves (1). The tests within $`D'`$ are a proof device applied to the whole output set, with no request to solve new optimization instances. Real tests are legitimate even if the target queries have integer coefficients. The original $`a_\sigma`$ have coefficients of absolute value at most two.

## Exact union and resources

For direct coverage take a generic all-negative test. Use the equal mixture of H, Y and E everywhere and add a maximizing point of $`B'`$. At that point every block permits the local old movements. The proof of (2) applies to any piece containing the point and gives $`h_j\le k`$. In a finite cover at least one such piece is full dimensional relative to $`D'`$. Indeed the closed pieces missing the point miss a neighborhood, and finitely many proper affine subspaces cannot cover a relative neighborhood in $`D'`$. A full-dimensional piece has $`h_j=r`$ because $T$ has rank $r$ on $V$. This proves $`k\ge r`$ even for direct coverage by many pieces. It also applies to a single convex piece generating the whole face.

The structural proof charges neither the old hull nor any description of $Q$. One may add the same arbitrary polytope to both sides of the pair and repeat it unchanged. A rational common summand with a lift costs one copy per side with ordinary addition equations. The argument uses $`O(r)`$ selected coordinates and unit local coefficients besides the signed exposing score. The analytical tests and generic refinements are existential. No bound on the description size of $Q$ is used or inferred. On the full retained lists, pull back the maps by the [coordinate selectors and score transposes](../one-host/faces.md#objectives-and-ties). They preserve ties and take $`O(n^2)`$ arithmetic operations on $`O(B_0+\log n)`$-bit integers for $`B_0`$-bit weights. The invertible product and normalized XOR change also commutes with deletion. Any invertible affine transport with the same deletion and maps pulled along preserves the proof, with translations counted once in a sum. Every class realizing a winning label ties. These are set statements and impose no bound on how many classes share a label or how an auxiliary fiber is parameterized.

## Verification

[Sharing.lean](Sharing.lean) proves the kernel and rank step (2) for any finite-dimensional real space of differences with the stated two-sided moves, a supporting score and one positive perturbation per test coordinate. Center at the average and take $C$ in that file to be its feasible displacements. The only printed axioms are `propext`, `Classical.choice` and `Quot.sound`. The construction of these moves from the old display, exposed-sum refinements, counting, probability and final assembly are outside Lean.

[blocks.py](blocks.py) checks all 256 words at each of the 16 sign choices on the first prescribed host. It verifies all 2933 old coordinates of the 64 one-block mixture identities and the 2937-entry new scores, including XOR pullback on the local changes. A separate three-dimensional check uses a sum of oblique segments on slack coordinates, giving two distinct summand choices for eight tests. It also checks the matching controls on a quarter grid. Use Lean `v4.19.0` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-reuse
python3 -B "$d/blocks.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Sharing.lean"
)
```
