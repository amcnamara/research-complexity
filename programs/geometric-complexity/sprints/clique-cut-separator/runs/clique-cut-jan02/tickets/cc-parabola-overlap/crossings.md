# Exponentially many descriptions at each of the same corners

PARABOLA · [slack](../../../../../../OBLIGATIONS.md) · author candidate. There is a family with exponentially many intersecting tight-cut descriptions per word, containing an entire smaller signed grid. **Its joint price is within an additive linear term of one smaller price in both directions.** This rules out multiplying that price by the number of these descriptions. It gives no polynomial bound for the smaller price.

## Family and result

Use the [registered grid](../../../../MODEL.md#the-registered-test), and let $`p_j`$ be its cube price at mask size $j$. For sufficiently large $s$ take any $`s\le r\le 2s`$. Set
```math
 m=3r+2,\quad R=2m,\quad t=m+1,\quad f=3m-1,\quad q=s+2,\quad
 d=3(r-s),\quad c=3s+2 .
```
Let $`w_j`$ denote an unsigned field width, $`N_j`$ the full bit count, $`N=N_R`$. Here $`N=\Theta(N_s)`$ by the [width bounds](../../reports/2027-01-02-slice.md#paying-for-every-bit). Use $`D_0=4t(t-1)(2m)(2m-2)f(f-1)`$ and $`A=D_0 2^{3w_r}`$.

Fix markers, endpoints and fillers as in the [proper embedding](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc`. Partition the endpoints into $d$ blocks of four and $`c-d`$ blocks of two, giving $c$ components. In each four-block choose any four-cycle, among three possibilities. Pair blocks have just their fixed edge. Take the center $`Z_*`$ obtained as follows.

* On each cycle take a perfect matching and on each two-block take its edge. This defines one proper center on all $m$ pairs.
* Average it with the proper center for the complementary choices on the cycles, retaining the two-blocks.

The average is independent of all matching choices. Indeed the fourth pattern type uses the average of the two uniform matching-edge laws, and the other types ignore the pairing. For $`d\ge1`$ there are $`2^{d-1}`$ distinct unordered descriptions. Every description has the same common tight cuts, selecting all markers, no filler, and one side of each component. Either individual center allows independent transversal choices on its own $m$ pairs. Thus the common cuts arise by intersecting genuinely different families. For $`r=2s`$ there are $`2^{3s-1}`$ descriptions, and $`r=s`$ includes the single matching case.

Consider **every encoding** in the larger cube of a pair array of mass $A$ within $`2^{-w_r}`$ in normalized maximum entry distance of one such $`Z_*`$. Use the following further restriction on the raw loss $`P=L_Y`$ at the common tight cuts. It is a polynomial in the $c$ component bits. Allow either orientation of each bit, any permutation, and any two components as controls. In some such coordinates require
```math
         P=M-\sum_i B_i x_i+\sum_{i\lt j}Z_{ij}x_i x_j .                \qquad (1)
```
Here the data are an **arbitrary signed** smaller decoding $`Y'`$ at $s$. Use the positive scale $E$ specified below, and define
```math
  M=\frac{E\sum_{i\lt j}Y'_{ij}}{\binom s2},\qquad
  B_i=\frac{E\sum_{j\ne i}Y'_{ij}}{s-1}\quad(i\text{ data}).
```
Give each control $`B_i=M`$. Put $`Z_{ij}=E Y'_{ij}`$ on data pairs, $`B_i`$ between datum $i$ and a control and $M$ on the control pair. Perturbations invisible in $P$ are unrestricted subject to the mass and distance conditions. Use the original required and forbidden promises within the restriction, leaving all other words free. Write $`a_s`$ for this price at the chosen $r$ and fixed block layout, taking the union over the cycles and all the other choices.

Then
```math
              p_s-O(N)\ \le\ a_s\ \le\ p_s+O(N),\qquad
                              a_s=\Theta(p_s).                          \qquad (2)
```
The analogous additive comparison holds between the reflected prices, or between optimized common-shift product widths, at these two sizes. The order comparison holds for the reflected polytope prices as well. We only assert the **additive** comparison for products.

The upper branch is sound on all larger words even without the restriction, in the sense of accepting only safe corners. All inherited slacks at its required corners can use one fixed preimage per recovered smaller word. Thus one may add this branch to any full separator and zero every old slack on the restricted required rows. The [single-section redesign](section.md) and [pairing test](pairings.md) already allow one copy of an incoming full lift plus near-linear cost if one does not insist on zeroing that copy.

## What a genuine reading forces

Write $`u,v`$ for the control choices and $`l=u+v`$. Then (1) equals
```math
        g(l)M+(l-1)\sum_{i\text{ data}} B_i x_i
                    + E\sum_{i\lt j\text{ data}}Y'_{ij}x_i x_j .         \qquad (3)
```
At $`l=1`$ two data choices detect any negative entry. With nonnegative entries only $`l=0`$ can fail, and then we have the smaller raw loss times $E$. Thus nonnegativity on the component cube is exactly smaller safety, including zero. The other large cuts are positive. They start at a margin of at least $`1/(2D_0)`$ since one of the two centers has positive loss there. The normalized perturbation changes any loss by $`O(R^2 2^{-w_r})`$ from the mass and incident formulas, and the positive entries also persist.

For the inverse on **genuine** rows we use the [cone of readings](section.md#the-cone-of-readings) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c`. It allows arbitrary repeated and complemented hits within a component. On any multilinear quadratic $P$ write $L$ for the sum of its linear coefficients and $Q$ for the sum of its pair coefficients. For $`q\ge4`$ the functional
```math
                \Phi_q(P)=q^2 P(0)+(2q-1)L+2Q
```
is nonnegative on $`\mathcal C_c`$. Its zero face consists exactly of the cone generated by $g$ of the sum on $q$ distinct **uncomplemented** bits.

Indeed on a generator with $p$ positive and $n$ complemented literals we have
```math
       P(0)=g(n),\qquad L=(n-1)p-(n-2)n,\qquad 2Q=(p-n)^2-p-n.
```
At $`n=0`$ the functional gives $`(p-q)^2`$. At $`n=1`$ it gives $`p^2-3p+2q-1\gt0`$. At $`n\ge2`$ put $`z=n-2`$. The value at $`p=0`$ is
```math
       (q-2)^2 z^2/2+(q^2/2-4q+5)z+2
                  \ \ge\ 2z^2-3z+2\gt 0 .
```
The added terms are $`p^2+p((2q-1)(n-1)-2n-1)\ge0`$. This proves the face assertion by positivity, with no designated controls in the functional. At $`q=3`$, $`p=0,n=4`$ the value is negative.

For (1) the sums of $`B_i`$ and $`Z_{ij}`$ are $`qM`$ and $`\binom q2 M`$ respectively, even with signed entries. Thus $`\Phi_q(P)=0`$. If the physical input is genuine, the face assertion gives a mixture of $q$-sets of total mass $M$, with singletons $B$ and pairs $Z$. Since each control has mass $M$, all positive terms use both. Deleting them and dividing the weights by $E$ gives a genuine representation of $`Y'`$. At zero mass the empty sum gives the same implication. This argument applies to **every** description of the same genuine word.

## Reading a single smaller word

The orientation is observable wherever it matters on safe words satisfying (1). In (1) we have
```math
                    \sum_{j\ne i} Z_{ij}=(q-1)B_i .
```
For a safe smaller array, $Z$ is nonnegative and $`0\le B_i\le M`$, by the singleton cuts. For any data label with $`B_i=M`$, the two-element cuts imply $`E Y'_{ij}\ge B_j`$ for the other data labels. Summing gives equality term by term since both sides sum to $`(s-1)M`$. Thus **every** saturated label, including either control, has $`Z_{ij}=B_j`$ at each other label. They can be exchanged freely. If $`B_i=0`$ its entire row vanishes.

Choose either initial side per component, deterministically. For $`y_i`$ an independent sign, the originally intended $`x_i`$ is $`(1+\sigma_i y_i)/2`$ for some $`\sigma_i\in\{-1,1\}`$. Four times the coefficient of $`y_i`$ in the sign expansion is
```math
                        \sigma_i(q-3)B_i .
```
Consequently use its sign to orient every active axis and a fixed convention on zeros. In the resulting ordinary bit coordinates take the first two labels with $`B_i=M`$, and read the other $`3s`$ in component order. This recovers $`Y'`$ up to permutation on every safe description, even when the original controls differ. The all-zero polynomial works with arbitrary choices. This is a choice from the observed polynomial alone. We need no canonical representative under graph isomorphism.

Here is the actual branch at an arbitrary larger corner.

1. Check nonnegativity, the mass, and distance to an allowed center. For a fixed layout, (1) of the [pairing calculation](pairings.md#recovering-a-family-at-a-corner) distinguishes cycle edges from the other pairs within a four-block by more than $`2\cdot 2^{-w_r}`$. Test the three options locally in each block. Outside these blocks the center is independent of those choices. Check every entry.
2. Read the constant, linear and pair coefficients on the common cuts. Orient by the rule above, then recompute the coefficients in these coordinates. Take the constant for $M$, the negatives of the linear coefficients for $B$ and the pair coefficients for $Z$. Require $`M\ge0`$, $`Z\ge0`$ entrywise and at least two saturations. For the chosen controls and ordered remaining labels require exact equality to (1), including the divisibility and width conditions on the recovered nonnegative data $`Z_{ij}/E`$.
3. Send the data on the first unsigned fields, with the second fields zero, into one smaller separator.

Failure of any check makes the branch infeasible. On acceptance, step 2 and the smaller separator force safety by (3) on every common cut, with all other signs guaranteed in step 1. On the restricted required inputs the face argument and recovery ensure all checks and produce one genuine smaller word, hence a feasible branch. Every encoding is treated in this way. A free corner in the restriction can be accepted or rejected, as allowed. No reverse conclusion about genuine **physical** membership is needed on arbitrary invisible perturbations.

### Linear price of these gates

Use the product of four positive differences of powers of two for $E$ as in the [proper account](../../reports/2027-01-02-proper.md#physical-costs-and-verification). For each $`h=s,s-1,f,f-1`$ choose two of $`2^0,\ldots,2^h`$ equal modulo $h$. This gives divisibility by $`s(s-1)f(f-1)`$ and at most sixteen signed shifts with indices $`O(r)`$.

All arithmetic uses $`O(w_R)`$ bits including sufficient guards on malformed inputs. Step 1 compares to fixed entry constants with $`O(N)`$ gates. In step 2 work with raw pair sums for the quadratic coefficients, which are integers from the bounded block pairs. Mass and linear terms may be rational, with common denominator $`R(R-1)`$. Accumulate incident sums and the other raw additions before clearing denominators. There are $`O(R^2)`$ additions, and only $`O(R)`$ distinct totals need multiplication by $`O(r)`$-bit constants. In detail, for each linear coefficient collect singleton contributions and the incident contributions from expanding each pair of literals. For the sign test add the row sum of the quadratic coefficients to twice the linear coefficient. After changing orientations repeat once. In checking (1), test integrality on the $`O(R)`$ candidate $`B_i`$ and the constant, then compare control entries without any per-pair denominator multiplication. Sum the data pair rows for the singleton and mass checks. The first two saturations are selected with a running count capped at two. At a data position the original position differs by zero, one or two, so each output pair selects among at most nine input pairs. These tests and selections take $`O(N)`$ gates, including masking by the roles of both endpoints.

For division by $E$ first test and remove the trailing power of two. The odd part $H$ is the product of four numbers $`2^{a_j}-1`$ with $`a_j\ge1`$. Its signed expansion has constant one and at most fifteen other shifts, counting repeated terms. Recover the quotient bits from low to high. To match a numerator bit, the carry plus the signed sum of the already available shifted bits determines the new bit uniquely modulo two. Subtract the target bit from this sum including the new bit, then halve for the new carry. Starting at zero, the absolute carry stays at most seventeen by the triangle inequality. After $`w_s`$ bits, check the full product by shifted additions, rejecting any remainder or overflow. This costs $`O(w_R)`$ gates per data pair. No division of fractional lift variables is used.

This proves the upper inequality in (2). The fixed layout is relevant for the linear cost. If the block layout and pools may vary arbitrarily across corners, the same conclusion with $`O(N\log^2(2R))`$ overhead follows by first applying the pairing test, requiring disjoint four-cycles and two-blocks and sorting by component. Check the reconstructed center and the same distance. In this restriction the fitted heavy edges are exactly the prescribed positive ones since their edge probabilities are at least $`1/(2m)`$, and the errors are at most $`8\cdot 2^{-w_r}`$. Arbitrary within-word mixing of the layouts is a different promise.

## The whole smaller promise at the same corners

Choose one endpoint per component and identify them with the $`3s`$ data labels and two controls. Fix distinct markers $`a,b`$. Perturb $`A Z_*`$ by the following $`\Delta`$, the same at every matching description. On the chosen endpoints put $Z$ from (1). On each $`a,i`$ for a chosen endpoint put $`-B_i`$. On $`a,b`$ put $M$. All other nonfiller changes are zero. Writing $`S_i`$ for the nonfiller row sums of these changes, put $`-S_i/f`$ from each nonfiller to each filler and $`\sum_i S_i/[f(f-1)]`$ on each filler pair. This fixes every singleton and the mass. The nonfiller sums at the chosen endpoints are $`(q-2)B_i`$, and those at $`a,b`$ are $`(1-q)M,M`$, so all entries are integral by the chosen scale.

The center entries times $A$ are integers even after averaging the two centers. The maximum change is at most $`2^{w_s+O(r)}`$, small enough for the radius and the field widths. On the common cuts the loss equals (1) because the singletons are fixed. This holds for **every** smaller signed input including negative entries, invisible cancellations and zero.

For a genuine smaller input pad every positive mask by the two controls, multiply its weight by $E$ and complete uniformly with fillers. Use brackets as in the section. Subtract
```math
       \sum_i B_i[a,i]+(1-q)M[a]-M[a,b]+M[b].
```
This list has mass $M$ and the same nonfiller singletons as the padded part. Its difference from that part, with the displayed list subtracted, gives exactly $`\Delta`$. All necessary subtractions are on the first three shared center types with weights available at least $`A/D_0`$ per pattern. The proof works on each individual proper center, even when the padded endpoints have different mates. Hence **the very same physical point** is an average of genuine inputs in every complementary description. For arbitrary signed inputs the face argument gives the inverse on genuine rows, while (3) gives the two-way safety implication. On this embedding every free input stays free.

The map costs $`O(N)`$ gates as well. Evaluate the constant center separately and the positive and negative contributions separately. On a data pair with unsigned halves $`u,v`$, if the positive and negative shift totals of $E$ are $`E_+,E_-`$, use
```math
                E_+u+E_-v,\qquad E_+v+E_-u
```
plus the center entry on the first field. This is injective on the two halves since $`E_+\gt E_-\ge0`$. Every partial sum fits the larger field. Compute raw incident and total sums once for each half. All other entries use $`O(R)`$ distinct integral multiples of such sums with $`O(r)`$-bit multipliers, including filler corrections. There are constantly many shifts for each data pair and one center addition per entry. This is $`O(N)`$ bit gates. Substituting into a restricted lift gives the lower comparison. Gates in both directions use input bounds, four inequalities per AND and free complement equations, with bounded gate coefficients and polynomial bit generation for all constants, widths and wiring. No coefficient or generation bound on the reused lift is assumed.

Finally, at the center one can vary all bits above $`4w_r`$ identically in the two unsigned fields on every pair. The lower positions carry the center, which fits below that level. These required encodings span dimension $`\Omega(N)`$, so $`a_s=\Omega(N)`$ by the kernel argument for bounded projections in the [proper comparison](../../reports/2027-01-02-proper.md#physical-costs-and-verification). Likewise $`p_s=\Omega(N_s)`$ from equal fields encoding zero. This absorbs the additive terms for the order assertion. In the plane the required distinct endpoints are all extreme in the ambient polygon and hence in every retained subpolytope. A lift with $h$ inequalities has at most $`2^h`$ exposed faces by their active sets, even with unbounded fibers. Pulling back exposing directions gives the needed $`\Omega(N)`$ from these encodings, and likewise at size $s$.

The [polygon and product conversions](section.md#polygon-and-products) cost $`O(N)`$ in either direction, including optimization of a single positive shift. The branch can be added by the homogenized union there. At every restricted required word take weight one on the new branch and zero on the old. At each recovered word use the same smaller preimage every time, also across descriptions. These conclusions concern one joint witness and arbitrary real redesign. They place no small-rank restriction on its individual slacks.

On real unit smaller mixtures the forward map is affine with fixed mass $A$. With the two control choices set to $`u=\alpha,v=1-\beta`$ for the two original mode bits, (3) after division by $A$ gives exactly $`E/A`$ times the [original loss](../../../../SPRINT.md#first-independent-review). This preserves every tie, strict sign and common winner on the mapped words. If pulling back a direct witness, extend the map of normalized pairs linearly using smaller mass for its constant part and use the adjoint image of the serving body scaled by $`A/E`$. The support and every vertex deficit pull back by that same factor. Each vertex of the image has a vertex above it, by exposing it and taking a vertex of the maximizing face. Restrict the **same** product list to the mapped words and chosen vertex columns and scale the row factors by $`A/E`$. No product or inequality is added. This is only a restriction as in the proper report. It makes no direct-price upper claim from the comparison.

## Evidence and boundary

The [graph argument](../cc-parabola/decision.md) at `c0d2bc594e696dccf9a84a81fc04ce897cfdddf9` forced a high rank somewhere and shared it across star layers. The issue here is simultaneous physical inequalities on *identical* words. On these crossings the entire residual smaller cost, whatever it is, can be shared. A superpolynomial count cannot follow from a superpolynomial repetition factor for such views. One would need a lower bound inside the remaining coloring, or a family whose demands survive the single common recovery and arbitrary alternative lifts.

[Exposure.lean](Exposure.lean) proves the atom bound, its zero characterization and the positive-sum implication for the real scalar expression with the stated sign cases. Its two trust-zero reports in Lean 4.19 list only `propext`, `Classical.choice` and `Quot.sound`. [crossings.py](crossings.py) checks 256 equal aggregates, 16,384 signed cut identities, 20,480 recoveries on safe examples including the [known free example](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md#exact-controls-and-formal-coverage), 8,193 sparse division cases and 18,432 atom signs with a further size-three failure. The checks use small instances and do not test lift minima. Incidence, gating, asymptotics and transfers are hand arguments.

The [source comparison](section.md#checks-and-provenance) applies. The signed padding, correction and direct restriction use the proper report. The exposed face, recovery from common cuts, complementary descriptions and linear reverse cost are deductions here. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-parabola-overlap
python3 -B "$d/crossings.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exposure.lean")
```
