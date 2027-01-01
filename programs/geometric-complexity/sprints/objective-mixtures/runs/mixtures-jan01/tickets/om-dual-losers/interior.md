# Arbitrarily large relative changes on strictly positive tables

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Author refinement of [the support count](oscillation.md) at `557e5a81d162d41c30bc914b7e86fe88edd8af05`. Use the same [fixed uncentered SWITCH body](../om-switch-local/local.md) with its reversed pair slots, [true direct mixtures](../../../../MODEL.md) and the same regional premise. Let $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$.

**Claim.** Given any finite $`c\ge1`$ and $`J\gt1`$, even depending on $r$, there is a compact full-dimensional subsimplex of strictly positive probability laws with the following properties. Use just one fixed **nonzero** mode $01$ word on a pair $V$ against all the boundary-only vertices of $H$.

1. Every chosen vertex loses strictly everywhere on this subsimplex. The table is strictly positive. At **every** $`\gamma\ge1`$ there is an exact factorization of width at most $`\mathrm{xc}(H)+2`$ in which every factor entry is strictly positive. The row factors can be continuous.
2. On a single segment in the subsimplex fix finitely many ordered points and a corresponding sequence of these losing columns. For every $`\gamma\ge1`$, even a nonnegative product approximating this table entrywise within factors $`[1/c,c]`$, of width $b$ with $`\log b=o(d^2\log d)`$, must have the following behavior for large $r$. At $`\Omega(d^2\log d)`$ common factor indices **both** the row sequence and the corresponding column sequence swing between two fixed levels with ratio $J$ at least $`2^{\Omega(d^2\log d)}`$ times each. The levels can depend on the coordinate and side. No continuity assumption enters this lower bound.
3. On a product grid of segments in the same subsimplex, at least $`\Omega(d^3\log d)`$ common coordinates have exponentially large relative variation on both sides, as quantified below.

These are genuine losing deficits at the sampled positive prices. The selected columns use vertices which can tie elsewhere in the original simplex. No claim restricted to vertices losing strictly on the **original** simplex is meant here. The subsimplex may approach the boundary very closely as the size or required ratios increase. The statements apply to the indicated restriction of any full joint factorization too.

## 1. Preserve the winner index while making all payments positive

Take the [product grid and segment](oscillation.md#1-a-product-grid-with-high-winner-entropy) of actual laws $`\lambda(X)`$ tight for $V$, with $p=d-1$ coordinates. Denote by $`Z(X)`$ the unique boundary-only winner there. Its entropy over the grid is at least $`\rho=\Omega(d^3\log d)`$. The fixed segment from [the entropy argument](oscillation.md#2-a-choice-of-sides) has entropy at least $`\rho/p`$. Consider the table of unscaled gaps $`T_z=h_H(w)-z^\top w`$ on the grid and the resulting chosen columns. Let $`\eta`$ be its least positive entry and $M$ its largest entry.

Put $`B=\lceil2^{\rho/(8p)}\rceil`$ and

```math
                   e=\eta^2/(32 c^4 J^2 B^2 M).
```

With $`\bar\lambda`$ the uniform law, replace every price by

```math
                   \lambda^\tau=(1-\tau)\lambda+\tau\bar\lambda
                   \qquad(0\lt\tau\lt1).
```

Use the image of the entire simplex. Every entry is positive there because every boundary-only vertex loses on full-support mixtures and $`G_V`$ is the probability of missing the pair. For this finite grid and its chosen columns take $`\tau`$ sufficiently small that the entries

```math
             T_z(\lambda^\tau)+G_V(\lambda^\tau)/\gamma
```

differ from the old gaps by at most $e$, simultaneously for all $`\gamma\ge1`$. This follows from continuity of the finitely many gaps, vanishing of $`G_V`$ before tilting, and $`0\le G_V/\gamma\le G_V`$. Segments remain segments with the same order. At each perturbed point keep the **old** label $Z(X)$. It now names a strictly losing column. If desired decrease $`\tau`$ so the opposite endpoint of each formerly exposed edge wins uniquely there, by finiteness and strict positivity of the formerly tight word.

## 2. Strictly positive factors exist

Fix a dilation. Take a nonnegative gap factorization $`A(w)D(z)^\top=\gamma T_z(w)`$ of width $`a=\mathrm{xc}(H)`$ via supporting multipliers and fixed preimages. It can have bounded continuous row factors on this compact subsimplex. Subdivide by closed support cells and take their common barycentric subdivision. Choose one optimal multiplier vector at every subdivision vertex and extend it by affine interpolation on each simplex. This preserves every gap, since the support height is affine on each simplex. The finite shared vertex choices give continuity.

Let $`m=\min G_V\gt0`$ there. Add a constant $`\xi\gt0`$ to every factor entry on both sides. The product increases by

```math
          R(w)+S(z)+a\xi^2,\quad R(w)=\xi\sum_i A_i(w),\qquad
                                  S(z)=\xi\sum_i D_i(z).
```

Take $`\xi`$ small enough that $`R+a\xi^2\lt m/4`$ and $`S\lt m/4`$ uniformly. Add the two positive terms

```math
             (G_V-m/2-R-a\xi^2)\cdot1 + 1\cdot(m/2-S) .
```

The result is exactly the desired table with all factors strictly positive. This argument uses only the one fixed word. It makes no assertion about simultaneous strictly positive factors for the other words.

## 3. Arbitrary bits between two levels

Scale any approximating product by $`1/\gamma`$, and use just the finite sample. We can assume $`b\le B`$. Normalize each column coordinate to have maximum one over the chosen columns, with the inverse change on the row side, setting unused coordinates to zero. Every row entry is at most $`2cM`$. Set

```math
                 u=\eta/(2cb),\qquad v=\eta/(4c^2 b M).
```

For the row side require bit one at values at least $u$ and bit zero at values at most $u/J$. On the column side use $v$ and $v/J$. Choose either bit in between, with arbitrary dependence on the sample point. The following hold for **every** such assignment.

* At a point paired with its old column label, the approximate payment is at most $`ce\lt uv/J^2`$. Hence a coordinate cannot have both bits one.
* Between two different labels the approximate payment is at least $`\eta/(2c)`$. Some product is at least $u$. Thus both bits are one there, by the upper bounds one and $2cM$.

Consequently every string choosing one side per coordinate, fixing those sides across the sample, determines the old label. Indeed a cross contribution with both bits one would give a forbidden diagonal pair if the two strings agreed. This repeats [the mixed-bit proof](oscillation.md#2-a-choice-of-sides) without any exact zeros.

Along the distinguished segment choose bits by keeping the previous bit in the intermediate range, starting from any bit there. Except possibly for the initial state, every switch to one witnesses the high level and every switch to zero the low level. In particular successive switches witness alternating high and low values. Taking every other pair even gives disjoint intervals. If $q$ coordinates have more than $L$ switches on both sides, the choice of the less variable side at the other coordinates gives

```math
                     \rho/p\le q+\log_2(1+bL)
```

as in [the segment bound](oscillation.md#2-a-choice-of-sides). With $`L=\lfloor2^{\rho/(4p)}\rfloor`$ this forces $`q\ge\rho/(2p)`$ eventually. Undoing the positive coordinate rescalings leaves the ratios unchanged.

## 4. Variation on the grid

Between nonnegative successive values $x,y$ define the cost

```math
     D_J(x,y)=\min(1,|\ln x-\ln y|/\ln J)\quad(x,y\gt0),
```

with value zero for two zeros and one for exactly one zero. Sum this cost on a grid segment. Suppose that except on $q$ coordinates at least one side has cost at most $L$ on **every** grid segment. Choose that side for each of these coordinates.

On each chosen side draw one threshold with log uniform between the logs of its low and high levels. Its decision bits obey section 3 and the probability of a switch at a successive pair is at most $`D_J(x,y)`$. For each coordinate line the expected number of distinct strings on these chosen sides is at most $`1+bL`$ by counting changes. For any fixed thresholds the [entropy inequality (4)](oscillation.md#2-a-choice-of-sides) bounds their joint entropy by the sum of the conditional entropies along the $p$ directions. On each line use the logarithm of the number of strings. Average over thresholds and apply concavity of the logarithm. The omitted coordinates cost at most $q$ bits for every assignment. Since the old label is determined in every case,

```math
                     \rho\le q+p\log_2(1+bL).
```

The same choice of $L$ forces $`q\ge\rho/2`$. Each of these $q$ coordinates exceeds $L$ on some segment on **each** side, possibly on different segments. This conclusion is scale invariant and is meaningful for the strictly positive factorizations of section 2. The thresholds are a counting device and contribute no error.

## Checks and limits

[Interior.lean](Interior.lean) checks the two implications for products and levels, the ratio at consecutive switches, perturbation, positive repair and uniform scale step. Six declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. [The exact line control](interior.py) checks 69,888 choices of mixed sides for positive factorizations on a two-mask line mixed with the full uniform law. The fixed word is an absent-pair test. Ratios include $`10^{25}`$ and dilations $`10^{40}`$. The body there is just a finite tangent-plane control. The volume premise, segment count, triangulation and general conclusions are outside these checks.

This uses the [prior entropy and geometry comparison](oscillation.md#verification), including its external qualifications. The added steps concern positive prices with no exact zeros, arbitrary prescribed ratios and a single tilted domain before choosing the dilation. Independent review and priority are open. The restriction to one word here is for the positive **upper** construction. The forced changes concern arbitrary common factors even on the full table. They leave open the unrestricted polynomial-width question.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/interior.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Interior.lean")
node graph/github_math.cjs "$d/interior.md"
```
