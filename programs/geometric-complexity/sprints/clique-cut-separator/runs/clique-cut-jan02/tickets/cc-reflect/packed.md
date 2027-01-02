# One fixed scalar observation pays all signed slots

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** On the [registered cut](../../../../MODEL.md#the-registered-test), any joint payment can be replaced at additive linear cost by a scalar squared difference, with all signed factors prescribed up to one positive scale. The nonnegative products for the excess are still unrestricted. Its ordinary rank is **three**.

Choose any edge order once. With $`w=dJ`$, $`N=2dw`$ and $`m=d(w+1)`$, pack the translated signed coordinates in that order,

```math
 U(Z)=\sum_{e=1}^d 2^{(w+1)(d-e)}(Z_e+2^w),\qquad
 \Delta=U(Z)-U(T).
```

This is affine on the original bits. All encodings of one array give exactly the same integer. Each digit block is in $`[1,2^{w+1}-1]`$, so different arrays have different integers. In particular $`\Delta`$ never vanishes on the promised rectangle, including the zero row and negative columns. Define

```math
 \kappa=\min_{C\gt0}\mathrm{rank}_+(C\Delta^2-1)
```

with entrywise squaring and constant subtraction and with a nonnegative result required. Let $`\rho`$ denote the optimized shifted nonnegative rank of the sprint's $`D'`$ on the **original** strings. Then

```math
 \begin{aligned}
 \kappa&\le\sigma_0+10m\le\sigma+10m\le\lambda+2N+10m,\\[0pt]
 \lambda,\ p,\ \sigma&\le\kappa+4N,\\[0pt]
 \rho&\le\kappa+8N,\qquad \kappa\le\rho+4N+10m .                  \qquad(8)
 \end{aligned}
```

Here $`\sigma_0`$ uses only the [canonical nonnegative lists](fields.md). These are one-copy, exact, nonuniform comparisons with real entries. Thus **every** polynomial budget for the original objective is excluded precisely if every polynomial budget is excluded for this one family at all positive scales. This follows through the [checked grid implications](../../../../MODEL.md#the-registered-test), retaining their single common body, all mixtures, ties and strict losses. It gives no direct rate for $B$ or $V$.

## From any products to the one observation

Given width $a$ for $`H_0-e`$ at any $`e\gt0`$, necessarily $`e\le1`$ by the [one-edge test](fields.md#two-normal-forms). Write $`H_c`$ for Hamming distance on the ordinary $m$-bit expansions of the two packed integers. On nonnegative columns it equals $`H_0`$, since all leading bits of the blocks equal one. Pull the products back and extend them by zero on columns with a negative entry. On those columns pay $`H_c`$ by directed mismatches. In each such column the leading bit of its first negative block disagrees with **every** row. Reduce its right coefficient by $e$. This gives $`H_c-e`$ at width at most $`a+2m`$ on every original string pair.

Write $`c_1,\ldots,c_m`$ for the binary digits of an integer $u$, most significant first. Use $`b_1=c_1`$ and $`b_i=[c_i=c_{i-1}]`$ thereafter. This is the binary reflected Gray code with the later output bits complemented. In the [fold recurrence](../../../../MODEL.md#pay-for-one-common-decrease) on $b$, the product of the first $i$ signs is $`2c_i-1`$. Thus the folded location is $`2u+1-2^m`$.

Let $`h_i`$ be the disagreement on $`c_i`$ and $`g_i`$ the disagreement on $`b_i`$. Set $`h_0=0`$, so $`g_i=h_i\mathbin{\mathrm{xor}}h_{i-1}`$. For $`H_b=\sum_i g_i`$ we have

```math
 m H_b-H_c
 =\sum_{i=1}^m\left(mg_i+(m-i+1)h_{i-1}-(m-i)h_i-h_i\right).
```

A summand is zero if the disagreement state stays unchanged. It is $`i-1`$ on entry and $`2(m-i+1)+i-1`$ on exit. Each has nonnegative rank at most four by grouping the row's two adjacent digits. This includes the initial transition by taking a common dummy digit. The coefficient $m$ cannot be reduced for arbitrary binary words of length $m$ in this particular difference. The complement of a word changes only the first Gray bit.

The fold telescope gives $`4\Delta^2-H_b`$ at width $`4m`$. Indeed the mismatching digit contributes $`ab-1=(a-1)b+(b-1)`$ on its rectangle for the two positive doubled radii, each at least two. Adding the three factorizations now gives

```math
 4m\Delta^2-e=m(4\Delta^2-H_b)+(mH_b-H_c)+(H_c-e).
```

Divide by $e$. This works with $`C=4m/e`$, charging all $`a+10m`$ products. The new left and right functions depend only on decoded arrays. There is no assumption on locality or signs of any signed factors used to reach $`\sigma`$. The [simultaneous decrease theorem](https://github.com/amcnamara/research-complexity/blob/3ae94155c3936688a54d10b43900d888ae42519d/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-shrink/review.md) and restriction give the other two inequalities on the first line of (8).

## Back to the exact physical strings

Write $`U(Z)=u_0+\sum_i l_i x_i`$ with the actual signed place weights $`l_i`$. At $`x_i=j,\ y_i=1-j`$ put

```math
 D_{ij}(x,y)=C(2j-1)l_i\big(U(Z)-U(T)\big) .                       \qquad(9)
```

Take zero elsewhere. This uses two signed products per direction. Summing gives $`C\Delta^2`$ exactly, so the same nonnegative excess works simultaneously at all cancellations. In [(6)](profile.md#an-unrestricted-alternative-with-two-signed-products-per-slot) this is $`q_Z=C a a^\top Z`$ and $`b_T=-C a a^\top T`$ for the fixed radix vector $a$. The variation of the rule is linear with rank one. The [two-cap formulation](profile.md#an-unrestricted-alternative-with-two-signed-products-per-slot) costs $`2N`$ cube sides, $`2N`$ caps and $`\kappa`$ nonnegativity inequalities for the excess, with equations free. It needs no promise on the gap.

For Hamming set $`\eta=1/(C2^{2m})`$. On each mismatch replace the unit product by the sum of the row and column terms

```math
 \left(\tfrac12-(2j-1)l_i U(Z)/2^{2m}\right)
 +\left(\tfrac12+(2j-1)l_i U(T)/2^{2m}\right).
```

Both are nonnegative since $`|l_i|\le 2^{m-1}`$ and both observations are below $`2^m`$. Add $`\eta`$ times the excess. This pays $`H-\eta`$ at width $`\kappa+4N`$. Now add $`D'-H`$ at width $`4N`$ for the original order and all original names. Conversely add $`L^2 H-D'`$ to any $`D'-\epsilon`$ at width $`4N`$ extra and divide by $`L^2`$ with $`L=2^{N+1}`$, then use the first line of (8). The [two fold corrections](../../../../MODEL.md#pay-for-one-common-decrease) are exact on the very same inputs. The shifts need not agree.

The ordinary rank of the excess is at most three by expansion. The arrays zero, a clique and twice that clique are genuine and have distinct positions. Three negative multiples of one edge supply distinct forbidden positions. On them the matrix is the product of two invertible three-point Vandermonde matrices and an invertible coefficient matrix with antidiagonal $`C,-2C,C`$ and only one further entry $`-1`$ at the constant term. Hence the rank is exactly three. This leaves the nonnegative rank unconstrained by an ordinary-rank bound.

All extra integer locations and weights have $`O(N)`$ bits. Shifts and $C$ are symbolic functions of the supplied scale. Forming the bit lists, transition and radius values and evaluating (9) take polynomial bit work per name or pair for rational input scales, including their lengths. The transformations copy the supplied products by evaluation on the indicated names. They do not generate arbitrary real factors, compress an exponentially long list into a circuit or promise a polynomial-length scale. No fixed-margin result is used.

## Nonnegative width even at arbitrarily small shifts

Uniformly over **all** scales with nonnegative entries, and also at zero shift, the packed squared distances need at least $`(1-o(1))m`$ nonnegative products and the original folded squared distances need at least $`(1-o(1))N`$. At zero shift they cost at most $`2m`$ and $`2N`$ products respectively by the fold. Thus this obstruction is linear and cannot by itself decide the positive-shift question.

**Two neighbors.** For integral required positions $z$ and forbidden positions $t$ suppose $`(z-t)^2-\epsilon`$ has nonnegative width $b$, with $`\epsilon\ge0`$. From its right factors $`f_t`$ form the planar projection in coordinates $`(u,v)`$ of

```math
 p\in\mathbb R^b_{\ge0},\qquad v-2tu+t^2=\epsilon+p^\top f_t\quad\text{for all }t .
```

Each required $`(z,z^2)`$ lies in the projection. Whenever $`z-1,z+1`$ are forbidden, the sublevel $`v-2zu+z^2\le0`$ satisfies $`2|u-z|\le1-\epsilon`$ by the two inequalities. It is compact since $v$ is bounded there as well. The minimizing face has a vertex of the projection, even if the original lift has unbounded fibers. Two required positions with both neighbors forbidden are separated by at least two, so they require different vertices. There are at most $`2^b`$ projected vertices since each exposed vertex pulls back to a distinct face and faces are determined by the tight inequalities.

**Many neighbors on this grid.** Take $`r\ge4`$. Mark the least significant edge for the packed representation. For the original fold mark the edge or edges of the **last two bits** in the specified order. In either test the graph of marked edges is bipartite. Pick disjoint sets of endpoints $`I,J'`$ so every marked edge goes from $I$ to $`J'`$. Both sizes are at most two. Require every clique used below to avoid $I$ and contain $`J'`$. In particular every marked edge has value zero. Changing a single such edge to a negative number is forbidden. A positive change is forbidden too. For its endpoint $`j\in J'`$ the singleton cut has zero loss on every chosen clique and coefficient $`(2-r)/(r(r-1))\lt0`$ on the edge. This also works starting at zero.

Choose a pool of $`k-4`$ further labels and let $`d'=\binom{k-4}2`$. The cliques on $`s=r-|J'|`$ pool members span the $`d'`$ edge coordinates there. Indeed if weights sum to zero on every $s$-set, comparing sets differing by one label shows that all size-$`(s-1)`$ sums of the corresponding incident weight differences vanish outside those two labels. Comparing such sums differing by one term forces the differences constant, hence zero, since $`2\le s\le k-6`$. All edge weights are equal and then vanish. Pick $`d'`$ independent clique vectors and adjoin $`J'`$ to each. Integer weights from zero through $`\lfloor(2^{w-1}-1)/d'\rfloor`$ give distinct genuine arrays with entries below $`2^{w-1}`$. Write $A$ for the number of choices per weight. Then $`\log_2 A\ge w-1-\log_2 d'`$.

In the packed order each of these $`A^{d'}`$ points has both adjacent integers forbidden by changing the last edge by one in either direction. Apply the neighbor bound with $`\epsilon=1/C`$ or zero. For the physical fold keep both unsigned fields at every marked edge zero. On each unmarked edge choose the negative field freely below $`2^{w-1}`$ and add it to the desired value to get the positive field. All these names are genuine. The suffix $`00`$ folds to $`-1`$ before the prefix is applied, and $`01,10`$ fold to $`-3,1`$. The common prefix acts by a translation and a possible reflection. Each single flip produces a forbidden decoding. The fold maps all words bijectively to consecutive odd integers by the sign-product formula above. Translating and dividing by two gives integer positions, with the shift divided by four. Therefore

```math
 b_{\rm packed}\ge d'\log_2 A,\qquad
 b_{\rm original}\ge d'\log_2 A+(d-2)(w-1).
```

Since $`d'/d\to1`$ and $`w\gg\log d`$, these give the stated bounds. The proof allows every extension dimension, every extra projected point and arbitrary real nonnegative products.

## Which approach this settles

The [menu lower bound](profile.md) charges distinct column rules. Already (9) can use exponentially many values along one fixed line. Its unscaled signed entries on each rectangle are affine in raw bits, and its total is quadratic. Any proof that polynomial cost is impossible for this one prescribed total, uniformly in $C$, would now cover all products. A restriction just to these degrees, to a single linear observation before squaring, or to agreement of each charge on names inside its rectangle leaves the full polynomial-price question intact. A convex set applied directly to one linear reading, as in the [observation test](https://github.com/amcnamara/research-complexity/blob/e1b55ee71c99ef293d7c9a12a6fd75529d60853b/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary/views.md), would have different power. Here the lift includes a square on the prescribed points and potentially many extra variables. The unresolved resource is nonnegative width after the common positive shift.

[Hrubeš, Lemma 6](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) gives the doubling fold. The earlier [secant comparison](https://github.com/amcnamara/research-complexity/blob/f87f9416402439845959889d105ef9075bc51e59/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/secants.md) and [rank-three report](https://github.com/amcnamara/research-complexity/blob/2c97e9081444a2b8d20db1fb2552dd55402dad00/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/reports/2027-01-01-parabola.md) already compare Hamming and squared distances on the raw strings. The data here are the new affine location on decoded signed arrays, the additive transition cost, the resulting simultaneous payment and the counts of neighboring forbidden points for both orders. See [search coverage](active.md) and [the factorization references](profile.md#tests-and-scope). No priority claim.

[Packed.lean](Packed.lean) checks the local transition weight, reflected correction, scaling cancellation and tangent confinement. All four declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero with Lean 4.19.0. The geometric, counting and width arguments are by hand. [packed.py](packed.py) tests all 87,380 binary word pairs through length eight, 24,700 two-edge name pairs with shortened fields, 2,047 suffix tests and 90 single-coordinate changes using cliques of size four. These are local exact checks and carry no independent verdict.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect
python3 -B "$d/packed.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Packed.lean")
```
