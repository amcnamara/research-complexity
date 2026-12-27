# One integer histogram preserves every small linear comparison

REALIZE · [clock blocks](residues.md) · [fixed tests](inventory.md) · [arithmetic in Lean](Clock.lean) · [checks](levels.py)

A bound for growing systems should not charge the target size for a common multiple of every possible period. The published clock permits a **larger** genuine example chosen in any required index residue. The following argument places the cost of that multiple on the comparison graph. It gives a bound independent of the number of inequalities or Boolean branches.

## Integer transfer

Fix positive integers $D,H,Q$. In a vector of nonnegative integers in dimension at most $D$, designate a subset of coordinates as the histogram. Use $`|x|`$ for the sum on that subset only. Coefficient height at most $H$ for $`a\cdot x-b`$ means integer entries of $a$ and integer $b$, all of absolute value at most $H$. Set

```math
 s=D+1,\qquad \Delta=(D(H+1))^D,\qquad W=QD\Delta,\qquad
 B=(s+1)W,\qquad L=B+sW^2+sW.
```

Suppose $`Y\in\mathbb N^D`$ has histogram mass $N$, padding zeros if needed. Assume

```math
 n\ge L,\qquad N\gt B+sWn,\qquad N\equiv n\pmod d\quad(1\le d\le W).
```

There is a **single** integer vector $`0\le X\le Y`$ of histogram mass $n$ having all the following properties.

1. Every affine form of height at most $H$ has the same sign at $X$ as at $Y$, including equality.
2. Every coordinate agrees modulo $Q$.
3. On histogram coordinates the sum of the absolute differences between $X$ and $`(n/N)Y`$ is at most $2L$.

The conclusion includes all Boolean combinations, exact support, all counts up to $H$, and all capped comparisons of sums over arbitrary subsets up to this height. If extra variables are used, all comparisons are on **one joint tuple**. An existential test can use the transferred auxiliary values. For several existential tests one must account for all simultaneous auxiliary coordinates.

### Small integral generators of the sign constraints

For every form above impose the weak inequality $`a\cdot x\ge b+1`$, equality $`a\cdot x=b`$ or weak inequality $`a\cdot x\le b-1`$ according to its sign at $Y$. Homogenize each right side with a new coordinate $t$ and require $`(x,t)\ge0`$. This finite cone contains $`(Y,1)`$. Intersect with the simplex where the sum of **all** coordinates including $t$ is one.

Every vertex of the section lies on an integral ray with nonnegative entries bounded by $`\Delta`$. Indeed the active homogeneous rows at a vertex have rank $D$. Lower rank would permit a nonzero direction preserving those rows and the simplex equation in both signs near the vertex. The signed maximal minors of $D$ independent rows give a nonzero kernel vector. Orient it into the cone. Each absolute determinant is at most $`D!(H+1)^D\le\Delta`$. This includes the nonnegativity rows.

The normalized point is a convex combination of vertices. For example, split a nonvertex along the direction just described to the two endpoints of the available segment. At each endpoint the active rank increases. Eliminate affine dependencies of the resulting vertices by adjusting weights until one vanishes at a time. The section has dimension at most $D$, so at most $s$ vertices suffice. Undo the normalization. We have written $`(Y,1)`$ as a nonnegative real combination of at most $s$ integral rays $`(v_i,t_i)`$.

The coefficients of rays with $`t_i\gt0`$ sum to at most one. For each ray with $`t_i=0`$ and $`|v_i|\gt0`$, write its coefficient as $`Qz_i+\delta_i`$ with $`z_i\in\mathbb N`$ and $`0\le\delta_i\lt Q`$. Leave zero-mass rays unchanged. This gives

```math
 Y=u+\sum_i z_i g_i,\qquad g_i=Qv_i,\qquad
 d_i=|g_i|\in[1,W],\qquad A=|u|\le D\Delta+sW\le B .
```

The sum now ranges only over the split rays. The remainder $u$ is integral by subtraction, nonnegative by its representation and $`(u,1)`$ belongs to the cone. There need be no bound on the auxiliary coordinates of $u$. Replacing $`z_i`$ by any nonnegative integers preserves the signs and coordinate residues. Only the total and proximity remain.

### One abundant direction pays the exact difference

Some $`z_i\gt n`$, since there are at most $s$ terms and $`N\gt B+sWn`$. Call that index zero, with mass $`d_0`$. Leave a margin $`E=sW^2`$. First take

```math
 \alpha=\frac{n-A-E}{N-A},\qquad r_i=\lfloor\alpha z_i\rfloor,\qquad
 R=n-A-\sum_i r_i d_i .
```

Here $`0\le\alpha\le n/N\lt1`$, and $`E\le R\le E+sW`$. For each other direction increase $`r_i`$ by the least nonnegative residue of $`z_i-r_i`$ modulo $`d_0`$. This stays at or below $`z_i`$. It costs at most $`sW^2`$ mass in total. The remaining gap is nonnegative and divisible by $`d_0`$, since the other multiplicities now agree with their original ones modulo $`d_0`$ and $`n\equiv N\bmod d_0`$. Fill it with direction zero. Its final multiplicity is at most $n$, so supply suffices. This is the [fill lemma](Clock.lean).

Every change after flooring is upward, of total mass $R$. Before these changes the vector is at most $`u+\alpha(Y-u)`$ coordinatewise. Its positive excess over $`(n/N)Y`$ on the histogram therefore sums to at most $A$. After filling this is at most $`A+R\le L`$. The final histogram and scaled original have equal total, so the absolute error sums to at most $2L$.

## Application to scheduled sizes

For any target index $j$ with $`n=S(j)\ge L`$, choose an arbitrarily large accepting block, with payloads long enough to cover every residue modulo

```math
 P=\mathop{\mathrm{lcm}}\nolimits(1,\ldots,W).
```

Choose the index in the block congruent to $j$ modulo $P$. The [coverage and congruence lemmas](Clock.lean) give exactly the arithmetic needed for the resulting size $N$. Choose the block high enough that $`N\gt B+sWn`$. The upper bound $W$ and hence $P$ must be known to **exist** before choosing the larger example. Its actual directions and occupied coordinates need not be known.

Suppose every such yes size admits an appropriate genuine histogram and joint auxiliary tuple, with at most $D$ nonzero entries altogether. Restrict to those coordinates and retain zeros everywhere else. All affine forms in the full list restrict without increasing height. Apply the lemma to the chosen tuple. Include the one-exception profile among the tests, using sums over all extensions of its forbidden and exceptional types. A rejecting target now has an impossible integer histogram with **all** the indicated comparisons unchanged. Every bounded-height inequality on counts valid on every genuine graph holds simultaneously. The normalized discrepancy from the true histogram is at most $`2L/n`$.

For arbitrary fixed Presburger conditions on counts alone one can first eliminate quantifiers, paying for resulting coefficients and taking a common multiple of the constant moduli. [The fixed test proof](inventory.md) avoids charging this common multiple to the input and supplies an affine construction. For a family with growing descriptions the quantitative bound here directly covers Boolean combinations of the displayed comparisons and congruences with moduli dividing $Q$, with optional existential auxiliaries. Substitute $`n=\sum_T h_T`$ before measuring height. Integer auxiliaries of unrestricted sign can be split into differences of two nonnegative integers. Projection by arbitrary growing quantifier elimination is not free.

In particular $`\log_2 L=O(D\log_2(D(H+1))+\log_2 Q)`$. Thus the discrepancy tends to zero and every query passes if this bound is $`o(\log n)`$ along the queries. For rejection by such a globally necessary filter at a particular late query, the bound must reach order $`\log n`$ there. These are representation costs. The comparison graph can be far larger than the target. No polynomial construction using that graph is claimed.

## Scope and checks

Compare [Haase, Proposition 5 and Proposition 11](https://arxiv.org/pdf/1401.5266#page=8) for semilinear bounds on systems of inequalities and periods of unary existential Presburger sets. Those projections may have large periods. The argument above uses small determinants, a larger congruent true vector, and one abundant direction to preserve all signs at the **prescribed** total without a target bound proportional to the common period. This is a hand deduction. Independent review and priority remain open.

[The replay](levels.py) checked 4,000 adjustments with unequal direction masses, including capacities far larger than the target, and 8,100 affine sign comparisons in a small example with three coordinates and fixed residues modulo four. It does not enumerate general sign cones. [Clock.lean](Clock.lean) verifies the raw residue hit, preservation under the size polynomial and the final one-direction correction under explicit capacity and congruence hypotheses. The determinant argument, selection of graph coordinates and estimates are informal.
