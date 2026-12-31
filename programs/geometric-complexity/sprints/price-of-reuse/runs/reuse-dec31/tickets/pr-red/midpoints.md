# Which inequalities can still witness a register switch?

**RED · [faces](../../../../../../OBLIGATIONS.md) · author result.** Fix the register layout of the [brief](../../../../SPRINT.md). One more common addition with $`O(D)`$ inequalities per side has the following property, independent of the starting pair and the chosen presentations.

> Every positive inequality that witnesses a sibling switch has slack that fails to be a single affine function of the ambient output on the initial parent. In particular the direct facet presentation of the positive body has **no switches at any stage** in this layout, even after optimizing the orders, multipliers and representatives. That presentation needs at least $`2^d`$ inequalities.

The addition itself is cheap. Requiring the direct presentation would lose the desired transfer to arbitrary lifts. We include the cost below.

## 1. A polytope for a fixed layout

Let $`C_n`$ be the hull of the bits and pair products, $`D=n(n+1)/2`$ and $`R=Q+C_n`$. Use arbitrary real lifts of sizes $a,b$ under the brief. Take either the whole target or an initial common exposed face whose projection $`\pi`$ onto the first $k$ bit labels and their pairs is $`C_k`$. Write $H$ for the kernel of the exposing linear price, using the entire ambient space if there is no exposure. Differences of target points on that face show that $`\pi H=\mathbb R^{D_k}`$, since $`D_k=k(k+1)/2`$ and the zero, singleton and two-bit words span the retained display. We will add a compact polytope $`K\subset H`$ on both sides. It survives the initial exposure intact. Any further common additions are allowed.

Fix the partition into data, payload and register banks on the retained labels with the assigned weights. Allow any order of these registers and payloads shared on the prefix, any masks, arbitrary valid cumulative prices, and all optimal choices and common columns. Siblings use the same current register. Put

```math
 l=\sum_{i\in A}x_i-u_h,\qquad F_j=l(l+1)/2-ly_j,\qquad G=l^2 .
```

For each register $h$ make a box $`W_h`$ of linear prices containing every $`F_j`$ and $`G/2`$ at that stage after linearization. Let $u,v$ index the bits of weights one and two of this register.

* On singles and pairs entirely within the data and payload banks use the same intervals $`[-4n^2,4n^2]`$ in every box.
* On singles and pairs involving register $h$ and otherwise confined to those three banks, use the same interval, with two exceptions. Fix the coefficient of $`E_{uv}`$ to two. Give the pair $`E_{iu}`$ the interval $`[-1,0]`$ for each data label $i$.
* Set all remaining coefficients to zero. In particular no cross between different registers appears.

Indeed the two exceptional coefficients are two and $`-{\bf1}_{i\in A}`$ in both types of price. The generous other intervals follow directly from the unsigned register weights, which are at most $n$.

For a complete assignment of masks $`\sigma=(A_h)_h`$ define $`z_\sigma`$ in the retained display by the following coordinates in every register, setting the rest to zero.

```math
 (z_\sigma)_{iu}=2{\bf1}_{i\in A_h}-1,
 \qquad (z_\sigma)_{uv}=(|A_h|-1)/2 .
```

Choose a preimage $`p_\sigma\in H`$ of every such vector and a finite $B$ large enough to place all of them strictly inside the ambient cube of radius $B$. Use

```math
 K=\{p\in H:\ \|p\|_\infty\le B,\quad
      w\cdot\pi p\ge-1\ \text{for all }h,\ w\in W_h\}.
```

**Cost.** Use one auxiliary variable for the smaller of each coordinate's two endpoint products. Impose $`s_i\le a_i(\pi p)_i`$ and $`s_i\le b_i(\pi p)_i`$ for the endpoints $`a_i,b_i`$. In each box require that the sum of the corresponding $`s_i`$ be at least $`-1`$. This is sufficient by taking minima in the individual intervals, and necessary by choosing the $`s_i`$ equal to those minima. Use the same variables for the common data and payload part at every register. All other coordinate sets are disjoint. Including the bounding cube, at most $`g=2D+2D_k+t`$ inequalities suffice, where $t$ counts registers. The total product budget is at most $`a+b+2g`$. The equality of bodies on every real price is preserved by addition, regardless of which test prices appear later.

## 2. A direction at the midpoint

At $`p_\sigma`$ the gap above $`-1`$ of any $`w\in W_h`$ is

```math
       \sum_{i\in A_h}(1+w_{iu})+\sum_{i\notin A_h}(-w_{iu}).
```

Every summand is nonnegative. The actual elementary prices for mask $`A_h`$ give zero. Thus $`p_\sigma`$ minimizes simultaneously every price down that history, including all cumulative prices. The normalization $`G/2`$ does not change its minimizers.

If two histories differ in mask at $h$, let $p$ be the midpoint of their chosen points. At every $`w\in W_h`$ the gap at $p$ is at least $`1/2`$, from one differing label alone. Every other box ignores all pairs or singles involving the current register's low bit $u$. Therefore

```math
 p+\varepsilon\Delta,\ p-\varepsilon\Delta\ \in K
```

for sufficiently small positive $`\varepsilon`$, whenever $`\Delta\in H`$ and $`\pi\Delta`$ is supported on the singleton $u$ and pairs containing $u$. Indeed the box $`W_h`$ is bounded, and the midpoint is strictly inside the bounding cube. This includes arbitrary components in $`H\cap\ker\pi`$.

## 3. Consequence for actual positive multipliers

Take any positive lift of the resulting body. Suppose on every preimage of the initial parent one row's slack is $`c+f(r)`$, where $r$ is its ambient output and $f$ is linear. This includes a direct facet or any inequality determined affinely by the projected output.

Suppose the row has positive multiplier at two sibling prices. It is tight on **every** preimage of every winner at each price, by the nonnegative dual loss identity. Complete each history arbitrarily. Keep all other summands at any of their corresponding optima and take the chosen $`p_\sigma`$ as the $K$ component. Varying that component over $K$ preserves feasibility in the initial parent. Nonnegativity and tightness imply that $f$ is minimized on $K$ at both chosen points. Their midpoint is another minimum. Section 2 now gives $`f(\Delta)=0`$ for every indicated change. This argument does not constrain those midpoint moves to stay optimal at a sibling price.

Take a disjoint end probe with its actual terminal optimizer. Toggle the current register from one to zero by turning off the bit of weight one. All earlier register settings remain correct. The new word satisfies $`l=0`$, hence wins at the end price with the same negative point. Choose any ambient parent preimages of the initial and changed translated points. Their difference lies in $H$ and projects onto precisely a change allowed in section 2. Thus the slack on the disjoint probe equals its zero value at the winner. No such row can pay there. This precludes even an arbitrarily small positive payment, with no assumption on tie breaking, the start word, or the later split.

**Cost of redesign.** In the direct positive presentation take a disjoint probe for each possible mask at the very first payload. The gap is one. There is a paying row at each mask and no such row can recur at another mask, by the preceding argument. Thus at least $`2^d`$ rows are required, where $`d=2\lfloor k/6\rfloor`$. Count the entire direct list if it is used. For instance if the product positive lift has $`b_*`$ rows, its projected polytope has at most $`2^{b_*}`$ faces by taking full preimages and recording tight inequalities. Even the resulting crude upper estimate for the direct list is exponential. We do not substitute that list into a polynomial budget.

On a polynomial-size pair with $`k=\Theta(n)`$, the [historical review](../pr-check/review.md) at `7c46987a9e3a4f13022e5d64c667eac8a838d86f` applies to the projected lifts for the stipulated choices. On its high-probability paths the selected $`tm`$ source positions have switches. Hence **each** of these positions must fail the stated affine-slack property. This observation cannot charge them again for each recipient. Even a product lift can have this failure because one factor's coordinate need not be determined by the total output.

## 4. Comparison and checks

The [changing partners example](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-partners/midpoints.md) at `5a8294a4310366f74885b3b86eb1f2d6d132784d` uses two convex representations of one barycenter on padded selector facets. Its obstruction concerns the same destination paying at two prices. Here the two minimizing points belong to an added polytope. A feasible displacement at their midpoint forces an affine source row to ignore an entire class of changes. Each split on a general lift may still choose new recipients. We make no inference from a missing fixed partner to a large total number of rows.

[Midpoint.lean](Midpoint.lean) checks the half-unit margin and the two-sided linear minimum implication with trust zero on Lean 4.19.0, using only `propext`, `Classical.choice` and `Quot.sound`. [Exact checks](guard.py) expand 96 elementary prices and test 3,240 midpoint moves, including a nontrivial earlier count. The extension, interpretation of preimages and cost arguments are hand proofs. No independent verdict or priority claim for this application.

```sh
d=programs/geometric-complexity/sprints/price-of-reuse/runs/reuse-dec31/tickets/pr-red
python3 -B "$d/guard.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Midpoint.lean")
```
