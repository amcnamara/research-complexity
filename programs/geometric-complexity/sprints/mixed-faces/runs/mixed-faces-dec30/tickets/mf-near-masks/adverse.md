# A cheap payment for all weighted truncations

**SWITCH · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Work in [Bounds §1](bounds.md#1-the-active-model), with $`p=m\ge2`$ and any $`0\lt\eta\lt1/2`$, however fast it tends to zero. Write $`d=m^2`$. We construct one active $A$ and one mixed addition $H$ with the following properties.

* All required winning faces are complete, and every even mask attains minimum $`-\eta`$ on $A$. The selector and bank marginal requirements hold. The example uses the permission to violate the two label-constant masks too. No mixed upper bounds are imposed.
* Consider a sequence of nonnegative prices on the mixed positions, one for each successive truncation of any ordered list of distinct positions. At a truncation the last coefficient is one and the other nonzeros must occur earlier in the list. Suppose one point of $H$ is within additive $`1/4`$ of minimizing every such price. The mixed coefficients must concentrate at the first position. With zero loss they can be forced to grow exponentially relative to the last coefficient.
* Form the corresponding prices on the whole body using any even mask at each position. One common table of $`O(pm+d\log d)`$ nonnegative products pays the **exact** support gaps on **every** point of $A+H$ for all these rows together. It includes all orders, ties, choices of masks and choices of a common near minimizer. It also accepts the bank penalties in §2. The rows need no shared randomness. This cost is within counting order even with the test preimages fixed once for all rows.

Thus weighted truncations alone can no longer prove an above-counting bound at any positive tolerance. The all-price lift still costs at least $`\Omega(m^{5/2})`$ by [Bounds §2](bounds.md#2-an-unconditional-bound-in-this-model). This separates a family of actual support payments from the cost of the whole lift.

## 1. Conditioning on the mixed addition

Write $`e_i`$ for a mixed unit vector, $`i\in[m]\times[m]`$. Set $`\Lambda=8d/\eta`$ and take

```math
 Z=\sum_{i,j}[e_i,\Lambda e_j],\qquad
 H=Z-6\,\mathrm{conv}\{e_r:r\in[m]\times[m]\}.                        \qquad (9)
```

The sum includes every ordered pair, diagonals included. Fix any decomposition of the common point into its segment and simplex contributions. Loss is the sum of their nonnegative losses. For distinct positions $i,j$ with $i$ earlier than $j$, the truncation ending at $i$ has coefficients one at $i$ and zero at $j$. In the segment $`[e_i,\Lambda e_j]`$ the mass on $`e_i`$ is at most $`1/4`$. Thus any other price $t$ in the list must satisfy

```math
 \tfrac34(\Lambda t_j-t_i)_+\le\tfrac14,\qquad
 t_i\ge\Lambda t_j-1/3 .
```

With exact shared optimality the last subtraction disappears. At the final price of a list of length $k$, chaining consecutive comparisons gives a first coefficient at least $`\Lambda^{k-1}`$ in that case. Equality is possible. At each truncation ending at step $h$ give step $`\ell\le h`$ coefficient $`\Lambda^{h-\ell}`$. Order unused positions last. Choose the scaled right endpoint when the left index precedes the right, the left endpoint otherwise. These choices minimize on all segments simultaneously, and the negative simplex selects the first position.

From now on $i$ is the first position. Even with loss $`1/4`$, $`t_i\ge1`$ since either this is the first truncation or we can compare to its unit target. Consequently every $`j\ne i`$ satisfies $`t_j\le 2t_i/\Lambda`$. In particular, writing $`L=\sum_{j\ne i}t_j`$,

```math
         4L\le\eta t_i,\qquad 2t_j\le t_i\quad(j\ne i).                \qquad (10)
```

The proof below pays **all** nonnegative $t$ satisfying (10) with $`t_i\gt0`$. It never needs the common point as input.

**Cost of the addition.** The segment sum is the image of the unit complete bipartite graphical zonotope with $d$ coordinates on each side. Send the left units to $`e_i`$ and the right units to $`\Lambda e_j`$. The [three permutation constraints (10)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/dense-mixtures/uniform.md#reduce-to-three-permutation-constraints) at `bcc45c9f1a86fdc5ef9403eb651c5b9d101dba35` give a lift of size $`O(d\log d)`$. Briefly, write $`c_n=(0,\ldots,n-1)`$ and let $`\Pi(u)`$ denote the permutation hull. For totals $`b_L,b_R`$ use increasing witnesses $u,v$ with

```math
 b_L\in\Pi(u),\qquad b_R\in\Pi(v),\qquad
 (u+c_d,v+c_d)\in\Pi(c_{2d}).
```

Sorting true totals and adding the within-part complete graphs proves necessity. Conversely the constraints give total $`d^2`$ and each subset on $s$ left and $h$ right vertices has sum at least $`\binom{s+h}{2}-\binom{s}{2}-\binom{h}{2}=sh`$. These suffice by sorting any price and sending edges to the later endpoint, which minimizes every prefix sum. For the permutation constraints use the comparator construction in [Goemans, Theorem 3 and following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([journal](https://doi.org/10.1007/s10107-014-0757-1)). For variable ordered outputs each backward comparator step replaces its output by a convex combination of the two orders. Conversely every permutation can run the sorting network. This cost allows arbitrary real coefficients, including the large scaling in (9). The simplex adds $d$ inequalities.

## 2. Active body and prices

For a point supported on selector label $j$ use $x,y$ in the unit cubes as its bank means, entered only in selector row $j$. Keep the active equations throughout. The **regular** part is the convex hull over the labels of the pieces

```math
               (x_a+y_b-1)_+\le V_{ab}\le\min(x_a,y_b).
```

The **additional** part uses the following three possibilities at **each** label. Require $`\sum_a\min(x_a,1-x_a)\ge1/2`$ and the same for $y$. Use one of the displays below for the entire matrix,

```math
 V_{ab}=x_a-\eta,\qquad V_{ab}=y_b-\eta,\qquad
 V_{ab}=l_a+k_b-\eta ,                                                 \qquad (11)
```
where $`|x_a-1/2|\le l_a\le1/2`$ and $`|y_b-1/2|\le k_b\le1/2`$ in the third piece. Take the hull over these choices and labels. Each piece costs $`O(m)`$ inequalities since the minimum sums use hypographs and the output matrix uses equations. The whole additional part therefore costs $`O(pm)`$ by scaling each bounded description by its nonnegative mixing weight and summing the outputs. All zero-weight pieces have zero output.

Let $A$ be the convex hull of both parts. The regular part contains all atoms. At a prescribed minimizer the fixed bank is binary at the active label, so the intervals force the true products with the free bank. The latter means are obtained by mixing binary free words. Every piece of (11) pays at least $`1/2`$ on every prescribed test. Taking the hull preserves the full winning faces, including mixtures of labels.

For $`e=(a,b)`$ the mask value at a regular point of label $j$ is

```math
 M_e(u)=V_{ab}-[u_j=0](x_a+y_b-1)\ge0 .
```

Each of the three unshifted displays in (11) dominates $`(x_a+y_b-1)_+`$, the last by the triangle inequality. Every mask therefore satisfies (1) on the entire hull, and all attain $`-\eta`$ simultaneously in the third piece with half means and zero auxiliary readings. This point alone would fail the test of fixing earlier bits.

Consider the following row at prices satisfying (10),

```math
                  P=\sum_e t_e f_{e,u_e}+\pi .                        \qquad (12)
```

Here $\pi$ is any affine price of the selectors and bank margins nonnegative on their full domain in [Bounds §1](bounds.md#1-the-active-model). Allow it when at **some** label there is a subcube of the two bank words where it vanishes, with at least one free bit on each side. At the dominant position $i$ require either both bits free or at least one fixed opposite to the requested mask bit at that label. With $`\pi=0`$ all masks work. In [the prefix test](../mf-mixed-motion/prefix.md#2-one-translate-and-a-family-of-faces) use the eligible cube at any retained label. At the target both bits are free and each earlier position has a fixed bit ruling out the requested match. Thus arbitrary penalties enforcing these bank prefixes, including deletion of any proper subset of labels, are allowed. Such restrictions can be enforced exactly on finite polytopes by sufficiently large finite penalties.

**Actual minimum.** Write $`\delta=-\min_A P`$. Then
```math
        \eta(t_i+L)\ \ge\ \delta\ \ge\ \eta t_i-2L\ \ge\ L/2,
        \qquad \delta\gt0 .                                            \qquad (13)
```

The first inequality is the mask hypothesis. For the second use the specified label, set fixed bits as prescribed and use half for all free bits. The penalty vanishes at this average of eligible margins. If both dominant bits are free choose the third piece with minimal auxiliaries. For a left bit fixed to zero choose the first piece, and for a left bit fixed to one choose the second. For a fixed right bit interchange the pieces. In each case the dominant mask is $`-\eta`$ and every other mask is at most two. Apply (10) to finish. With zero penalty, $`\delta=\eta\sum_e t_e`$ exactly, as the all-half point shows. In particular even the worst possible contribution from the earlier positions in [Bounds §3](bounds.md#3-a-cubic-bound-at-positive-tolerance-for-controlled-prices) is real. There are no exact contacts on the regular part at these prices.

For comparison, using this same $A$ and an ordinary mixed permutahedron, the sum of the first $h$ unit masks without penalties has shift exactly $`h\eta`$. It reaches half a unit once $`h\eta\ge1/2`$. This verifies the possible numerical loss for that order. Formula (10) need not hold there, so the cheap payment below does not follow for that addition.

## 3. Paying the support gaps

First pay the gap on $Z$ by the lift in §1 and nonnegative optimal multipliers, independently of the remaining factors. Use simplex corner $`-6e_r`$ as part of the column. Its loss is $`6(t_i-t_r)`$. For columns from the additional part pay this loss by $d$ corner indicators. The actual minimum of (12) on $A$ occurs in that part by (13), so its $`O(pm)`$ lift pays the exact remaining loss by LP duality. Use separate column indicators for the two parts.

For regular columns use the margin description of size $`O(pm)`$ to pay $\pi$ directly by the same duality. Its minimum on that domain is zero. The remaining regular payment is

```math
          \delta+\sum_e t_e M_e(u_e)+6(t_i-t_r) .                      \qquad (14)
```

**All positions other than the first.** Pay $`t_e(M_e(u_e)+1/2)`$ at each $`e\ne i`$, using the half shift in [RED, Masks §4](../mf-red/masks.md#4-what-happens-at-half-a-unit) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1`. Write $`\mu(z,1)=z,\ \mu(z,0)=1-z`$. The identity extends to the full product intervals,

```math
    2M_e(u)+1=\mu(x_a,u_j)+\mu(y_b,u_j)+(1-x_a-y_b+2V_e).
```

The last term is the agreement mass in the two-bit table and is nonnegative by the lower interval bound. It uses one column function per position. The others use $`4pm`$ column functions, one per label, side, position in that bank and bit. The row sums the coefficients $`t_e/2`$ selecting each such function, excluding $i$. The constant $`\delta-L/2`$ needs just one product by (13).

**First position.** Write $`i=(a,b),\ r=(c,h),\ \lambda=[(u_i)_j=0]`$. Begin with $`t_i M_r(u_i)`$ by reading the pair at the **column** corner with the **row** mask for $i$. There are $`2p`$ functions selected by label and bit. Add $`t_i`$ times each of the following,

```math
 \begin{aligned}
 &[i\ne r]+V_i-V_r ,\\[0pt]
 &[a\ne c]-\lambda(x_a-x_c),\\[0pt]
 &[b\ne h]-\lambda(y_b-y_h).
 \end{aligned}
```

The first uses $d$ column functions indexed by the requested $i$, independently of the label. The others each use $`2pm`$ indexed by requested bank position, label and bit. They are nonnegative since coincident indices give zero difference, and all regular entries lie in $`[0,1]`$. The sum corrects the mask reading from $r$ to $i$, plus the three indicator charges. The remainder

```math
  6(t_i-t_r)-t_i\big([i\ne r]+[a\ne c]+[b\ne h]\big)
```

is zero at $`r=i`$ and nonnegative otherwise by (10). It needs $d$ column indicators indexed by $r$. This proves (14), including disagreements between the dominant position and the simplex corner.

**One column per point.** For every distinct sum fix one convex combination of the treated generating sums and one preimage in each auxiliary lift, all before any row. Average the column readings with those coefficients. The true gap is affine in the point, so every price receives its exact gap even at points with multiple presentations. The sum of these widths is $`O(pm+d\log d)`$. This also bounds the number of rectangles needed for the positive support of the tested table. The support of a sum of nonnegative products is the union of the product supports.

One can append these payments to any lift of $A+H$ as in [SWITCH, Neighborhoods §5](../mf-switch/neighborhoods.md#5-from-the-factors-to-actual-sums-and-lifts) at `4d22dbf0f8fdd8464afdb9f545f9f4c31ada6ed6`. Add a nonnegative variable per product, equate the linear row readings to the gaps, and retain a basis of those affine equations. Every original point still lifts. On all new feasible points the tested costs have the displayed optimal multipliers. The original inequalities can still be needed at other prices. In particular the cheap payment supplies no small replacement for the whole lift.

## 4. Replay and proof coverage

[Marker.lean](Marker.lean) checks the approximate endpoint comparison, its implication for the dominant coordinate, the shift budget, bank correction inequality, transfer from the simplex corner with the residual charge and the half-unit identity. All six declarations passed at trust zero with only `propext`, `Classical.choice` and `Quot.sound`.

[example.py](example.py) uses integer eighths, $`p=m=2`$, $`\eta=1/8`$ and $`\Lambda=256`$. It checked all 24 orders at all four truncations, with 1,536 individual segment choices including 144 positive ties. The resulting 64 distinct directions and all 256 mask arrays without penalties gave 16,384 rows. The regular payment check used all 32 label atoms, two fractional points with half marginals and three agreeing pairs and one opposite pair, and all four simplex corners. All 2,228,224 exact payments agreed, including 1,671,168 with a different corner.

The script separately tests the shift after fixing one label and any compatible bank prefixes or subsets of positions, using large positive margin penalties. At this label each auxiliary in the third piece may be minimized since the mixed coefficients are nonnegative. In each half cube defined by the signs around $`1/2`$, doubling the distances to the nearest endpoints leaves the unit cube cut by a sum at least one. Its vertices are binary, since two interior coordinates can exchange mass and one interior coordinate cannot make this integer threshold tight. Thus enumerating half-grid points suffices for this linear minimum. Of 18,432 compatible restricted tests, 12,720 had a strictly smaller shift than $`\eta\sum_e t_e`$. In every case (13) held. Requiring a fixed bit opposite to the request when just one dominant bit is free matters. A fixed matching bit and a half bit can give a positive unshifted mask.

General convex hulls, the small lift of (9), duality, preimage consistency and the extension to arbitrary real prices satisfying (10)–(12) rely on hand arguments. The finite replay does not enumerate the lift or certify its minimum size.

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-near-masks
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Marker.lean")
python3 -B "$d/example.py"
node graph/github_math.cjs "$d/adverse.md"
node --test graph/test_markdown_math.cjs
```
