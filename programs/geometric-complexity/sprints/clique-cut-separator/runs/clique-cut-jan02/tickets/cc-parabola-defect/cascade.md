# Many forced increases with very small total size

The [mixed-endpoint test](switch.md) charges increases relative to the **remaining deficit at a vertex**. This note tests a different denominator, the common drop. It gives a cheap addition to any witness and a result for the whole joint table under a restriction on its construction. In both, normalize each nonzero dictionary entry to have maximum one across all columns and rescale its payment inversely.

For arbitrary mixtures of genuine readings $`W=\sum_j\lambda_j W_j`$ write
```math
    \Delta=\sum_j\lambda_j h(W_j)-h(W),\qquad
    R=\sum_i\left(c_i(W)-\sum_j\lambda_j c_i(W_j)\right)_+ .
```
Here the $`W_j`$ can already be **mixed**, and any finite list and nonnegative weights are allowed. At zero drop, a bound $`R\le\epsilon\Delta`$ requires exact equality of the coefficients on all used entries, by the table equality and nonnegativity. At positive drops the bound controls the entire negative part in one-norm of the normalized correction. All identities of prices, words and deficits below are exact.

## A cheap addition with exponentially many changes

Take $`l\ge1`$ and $`T\gt4`$. Use the [real triple model](heights.md#exact-price), and set
```math
        w_0=4p_1-2M,\quad w_i=2|w_{i-1}|-M,\quad
        A_i=T^{l-i},\qquad h_T=\sum_{i=1}^l A_i |w_{i-1}| .
```
This support costs $`2l`$ inequalities. All its deficits, on all columns, cost $`2l`$ nonnegative products with
```math
                         R\le\frac{16}{T-4}\Delta .                    \qquad (1)
```
Add it by Minkowski sum to **any** witness, paying both costs. Bound (1) holds for the added entries alone, also relative to the total drop since drops add. Earlier entries can have their own increases.

For the lift put $`z_{l+1}=0`$, $`B_i=A_i+2z_{i+1}`$ and $`-B_i\le z_i\le B_i`$ recursively from the end. Then $`0\lt B_i\le 2A_i`$ throughout by induction from $`4/T\lt1`$. Use the score
```math
              z_1 w_0 - M\sum_{i=2}^l z_i .
```
Its deficit from $`h_T`$ is exactly $`\sum_i(B_i|w_{i-1}|-z_i w_{i-1})`$ by telescoping. This is nonnegative and vanishes for $`z_i=B_i\,\mathrm{sign}(w_{i-1})`$, either sign on a tie. The payment entries are $`|w_{i-1}|\pm w_{i-1}`$ with column coefficients $`(B_i\mp z_i)/2`$. Each is bounded by $`2A_i`$. This proves the joint count including losers.

Put $`D_0=0`$ and write $`D_i`$ for the average of $`|w_{i-1}|`$ minus its target value. The average of $`w_{i-1}`$ differs from its target by $`2D_{i-1}`$, so $`D_i\ge-2|D_{i-1}|`$. With $`S=\sum_i A_i|D_i|`$ this gives
```math
          S\le\Delta+4\sum_i A_i|D_{i-1}|\le\Delta+4S/T .
```
Each payment has average minus target $`D_i\pm 2D_{i-1}`$, hence increase at most $`4|D_{i-1}|`$ before normalization. Using the two coefficient bounds gives $`R\le16S/T`$, proving (1). This argument allows mixed endpoints, arbitrary real scales and zero. Restriction from all decompositions to one per actual serving vertex can only decrease the normalized bound.

### A lower bound on the number of convex pieces

Use a unit segment with $`p_1`$ going from $`1/4`$ to $`3/4`$ so that $`w_0`$ runs from $`-1`$ to $`1`$. The endpoint laws can each have full support by splitting mass uniformly within the triples containing and omitting label one. Both halves of $`[-1,1]`$ map onto $`[-1,1]`$ under $`w\mapsto 2|w|-1`$. Thus all $`2^l`$ sign sequences occur on successive open intervals. At an interior point of one, the corresponding saturated choice of $z$ uniquely attains the score. Every different sign sequence has a strictly positive deficit there by the telescoping formula. The support has exactly $`2^l-1`$ interior breakpoints on the segment. Adding a convex support cannot erase any of these slope increases.

For **every** joint list on the resulting body, any [convex cover of the compulsory zeros](switch.md#allowing-a-convex-cover) requires at least $`2^l-1`$ pieces. At a breakpoint take a vertex winning just to the left and losing just to the right. Every entry used by its zero word must vanish at the breakpoint. If every such entry had a covering piece containing the breakpoint and extending to the right on the segment, they would all vanish on one common short interval to the right. This contradicts the strict loss. Hence the breakpoint is the right endpoint of some piece on the segment. Distinct breakpoints require distinct pieces.

For the added body itself one may take fixed $`m=6`$ and pay the word losses with one linear row function per word, including only two-color words. This gives a whole joint witness with at most $`2l+64`$ products satisfying (1). For varying $m$ the analogous word list costs $`2^m`$. On the law simplex, if law-dependent word payments are allowed, one product per triple suffices by linearity in the law. None of these observations supplies subcubic width on growing triple tables. They do exclude a general inference from the number of convex pieces to a comparable count of products.

The small lift for many regions uses a classical mechanism. Compare [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1, pp. 3–4](https://arxiv.org/pdf/1401.8138v2#page=3) on the consecutive parabola, and the branch sequences in [Beach, Hildebrand and Huchette, Theorem 2, p. 13](https://arxiv.org/pdf/2011.08823v2#page=13). Here the weights are free and the test concerns the sizes of normalized payments under every interpolation.

## A whole table built from successive comparisons

Here is a sufficient hypothesis for arbitrarily small $`R/\Delta`$ on the **entire** table with no factor in the costs depending on the tolerance. Keep the real triple model, including $`\ast`$. Suppose on a reading $W$ we are given $l$ scalar comparisons, evaluated in order,
```math
       x_i=\ell_i(W)+\sum_{j\lt i}a_{ij}z_j,\qquad z_i=(x_i)_+ ,
```
and $g$ linear guards $`G_k(W,z)\ge0`$. All forms are homogeneous. Require that every genuine reading passes. On every real array $W$, passing the guards with these exact signals must imply $`U_W(x)\ge0`$ at every word. There are no auxiliary variables hidden in the guards. For each $`\epsilon\gt0`$ there is then a body and **one** joint list with
```math
        a\le 2l,\qquad b\le 2l+g,\qquad R\le\epsilon\Delta
                  \quad\text{at all interpolations}.                  \qquad (2)
```
The payment coordinates are just the two slacks per comparison and the guard slacks, with a common rescaling per entry. If $`l=0`$ the body can be a point and ordinary homogeneous duality on the guards suffices. No such cheap comparison list for the unrestricted triple price is assumed to exist.

### One dilation for the word losses

This uses the [comparison construction](../cc-parabola-section/transfer.md#composing-one-residual-witness-with-comparisons) at `61f5a64c04869fa19a8d228bf81601e7e651d110` without a terminal body. The extra issue is to control the size of the column coefficients when changing the scales.

Let $`A_i=T^{l+1-i}`$. Use the support $`h_T(W)=\sum_i A_i z_i(W)`$ at the true signals. For a pattern $`\sigma\in\{0,1\}^l`$ define successively from the end
```math
      B_i=A_i+\sum_{k\gt i} a_{ki} v_k,\qquad
      v_i=\sigma_i B_i,\qquad q_\sigma^T W=\sum_i v_i\ell_i(W).
```
Allow $`0\le v_i\le B_i`$ for the lift. For all sufficiently large $T$, every feasible suffix has $`A_i/2\le B_i\le 3A_i/2`$ by backward induction, using $`A_k/A_i\le1/T`$ for $`k\gt i`$. For arbitrary relaxed variables $z$ with $`z_i\ge0`$ and $`z_i\ge x_i`$, we have
```math
  \sum_i A_i z_i-\sum_i v_i\ell_i(W)
       =\sum_i\big[(B_i-v_i)z_i+v_i(z_i-x_i)\big].                    \qquad (3)
```
The right side is nonnegative and one pattern attains equality at the exact signals. This proves the support formula and the lift count on the whole real space. In particular the image equals the hull of the pattern scores. At a pattern, equality in (3) forces the exact signals, even on ties, since $`B_i\gt0`$ and either $`z_i`$ or $`z_i-x_i`$ must vanish at every step.

Fix one sufficiently large $`T_0`$. On the cone of all relaxed signals and guards, every gap in (3) for a pattern at $`T_0`$ is nonnegative. At zero gap, the guards imply all word signs. By testing on finitely many conic generators, including both signs on lineality, one $`\Gamma\gt0`$ suffices so every form
```math
       U_W(x)+\Gamma\left(\sum_i A_i(T_0)z_i-q_\sigma^{T_0}W\right)
```
is nonnegative there. For each word and pattern, express this form by homogeneous duality as a nonnegative combination of the $`2l+g`$ slacks. Fix these finite coefficients once.

For a final $T$ sufficiently large, $`B_i(T,\sigma)\ge\Gamma B_i(T_0,\sigma)`$ simultaneously. By (3) the new gap minus $`\Gamma`$ times the old gap is exactly the sum of these nonnegative coefficient differences times the selected slacks $`z_i-\sigma_i x_i`$. Add these coefficients to the fixed ones for that column. This pays the whole new table. In each comparison pair the final column coefficients are at most $`2A_i`$ by enlarging $T$, since the fixed coefficients are bounded and even $`A_l=T`$ grows. The guard coefficients remain bounded independently of $T$. Restricting to the actual vertices costs no more. This deals with all words at the same vertex and preserves strict deficits.

### Bounding the changes

Denote by $`D_i`$ the average of $`z_i`$ minus its target value and set
```math
  r_i=\sum_{j\lt i}a_{ij}D_j,\qquad d_i=\sum_{j\lt i}|a_{ij}|\,|D_j|,
  \qquad C=\max_j\sum_{i\gt j}|a_{ij}|.
```
The average of $`x_i`$ differs from its target by $`r_i`$. The average of the positive parts dominates the positive part of the average, giving $`D_i\ge-d_i`$. Hence $`|D_i|\le D_i+2d_i`$. The increases in the two slacks together, before normalization, are bounded by $`(-D_i)_++(r_i-D_i)_+\le3d_i`$. Write
```math
          S=\sum_i A_i|D_i|,\qquad E=\sum_i A_i d_i .
```
Then $`S\le\Delta+2E`$ and $`TE\le CS`$ by the weight ratios. By linearity, the guard increases after normalization total at most $`K\sum_j|D_j|\le KS/T`$ for a fixed $K$ independent of $T$. The comparison increases total at most $`6E`$. Consequently
```math
                 R\le\frac{6C+K}{T-2C}\Delta
                             \qquad(T\gt2C).
```
This proves (2). No precision, efficient generation or simulation of arbitrary lifts by these comparisons is claimed. In particular a subcubic comparison witness, if one exists, would still have to pass the [local test for compulsory increases](switch.md). It could suppress their size relative to the **common** drop to any desired tolerance.

## Checks

[cascade.py](cascade.py) checks the first construction with seven steps, all 128 sign choices and scales $`6,32,10^{40}`$. Each scale checks 32,896 columns including all breakpoints and 33,896 interpolations, including all pairs of grid samples and 1,000 seven-point laws. Of those interpolations 33,190 per scale have a strict increase on some coordinate. All arithmetic is integral and normalization uses the actual maxima over the sign choices.

[Cascade.lean](Cascade.lean) checks the change at one positive part, the two absolute-value products, and the final summation inequality for (2). Its three axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The lift, duality argument, interpolation hypotheses and counts are hand derivations.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-defect
python3 -B "$d/cascade.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cascade.lean")
```
