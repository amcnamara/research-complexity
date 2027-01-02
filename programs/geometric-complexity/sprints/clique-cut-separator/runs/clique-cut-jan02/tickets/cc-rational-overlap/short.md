# A sharp length bound for mixtures with the global complement

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This gives a fixed list at **arbitrary rank and overlap**, using a different decomposition. The distinction between being given the mixture and averaging the input oneself is essential.

## Exact threshold

Write $`\mathcal C_h`$ for the nonnegative hull on $h$ axes of the [signed terms](signed.md#readings) at `99622e018c52872a72f65e592ea04648b571c4bd`. Write $`\mathcal C_{h,r}`$ for its restriction to lengths at most $r$, with $`3\le r\lt h`$. Let
```math
      J_t P(x)=(1-t)P(x)+tP(\mathbf1-x),\qquad 0\le t\le1 .
```
The sharp condition for the image of **every** length-$`k`$ term, $`k\gt r`$, to belong to $`\mathcal C_{h,r}`$ is
```math
            \min(t,1-t)\ \ge\ d_{rk}=\frac{2(k-r)}{(r-2)k(k-3)}.       \qquad (1)
```
For all lengths simultaneously take the maximum over $`r\lt k\le h`$. If $`h\ge2r-2`$ this maximum is exactly $`1/((r-1)(2r-5))`$, attained at $`k=2r-2`$. In particular every genuine quadratic with **zero centered linear part** has a list of signed triples and shorter terms. Indeed it is unchanged by $`J_{1/2}`$. More generally the same fixed list with length cap $r$ works for an input already in the stated image, regardless of which preimage witnesses that fact. Each summand can even have its own admissible averaging weight.

**Necessity.** Orient coordinates so the length-$`k`$ term has only positive literals. For a polynomial $F$ use the linear functional
```math
               H_r(F)=rF(0)+\sum_i [x_i]F.
```
On a length-$`l`$ term with $a$ negative literals this equals
```math
          r g(a)+(l-a)(a-1)+a(2-a),\qquad g(a)=(a-1)(a-2)/2 .
```
For $`a=0,1,2`$ the values are $`r-l,1,l-2`$. For $`a\ge3`$ the first and last terms together equal $`(a-2)(r(a-1)-2a)/2`$, nonnegative when $`r\ge l\ge a`$. Hence $`H_r`$ is nonnegative on the short cone, including all axes outside the chosen support. Its zeros among the short terms are exactly positive length $r$, reversed pairs and, when $`r=3`$, reversed triples which equal their positive triples. On the averaged long term the value is $`r-k+t(r-2)k(k-3)/2`$. Complementing all axes gives the other endpoint of (1).

**Sufficiency.** At $`t=d_{rk}`$ use the following two sums. Take a uniform average over all $r$-subsets of the original signed literals, with total weight $A$. Add weight $`1-\rho`$ on each **pair of reversed literals** from the same support, where
```math
              A=\frac{k-2}{r-2},\qquad
              \rho=\frac{(k-2)r(r-1)}{(r-2)k(k-1)} .
```
The missing numerator in $`\rho`$ is $`(k-r)((r-2)(k-2)-2)`$, nonnegative. For $m$ original hits the first sum contributes
```math
          A\left(1-\frac{rm}k+\frac{\binom r2}{\binom k2}\binom m2\right).
```
The second contributes $`(1-\rho)\binom m2`$, since a reversed pair pays exactly when both original literals hit. The sum equals $`(1-t)g(m)+t g(k-m)`$ by expansion. Reverse and interpolate for the rest of (1), including the coincident endpoints for $`r=3,k=4`$. For the maximum let $`n=k-2r+2`$. Then
```math
 (r-2)k(k-3)-2(k-r)(r-1)(2r-5)=(r-3)n(n-1)+n(n+1)\ge0
```
by integrality, with equality at $`n=0`$.

## What this buys on the actual input

For a quadratic already given in the covered family, take all
```math
                  \sum_{j=0}^r 2^j\binom hj
```
terms as proposals. Require the nonnegative mass equations for **the original coefficients**. A proposed list is fixed, so only the mass lower bounds and input cube cost inequalities. The coefficient equalities have integer entries with $`O(w+\log h)`$ bits for signed width $w$. Generate all terms and rows deterministically with polynomial bit cost per position in $`w,h`$. Even at unbounded rank this is polynomial at constant cap and quasipolynomial at polylogarithmic cap. In physical boxes add the priced common base and correction of [the embedding](slice.md#if-physical-boxes-are-used) at `9e3983e47149ebcb1f23c48878231af3604f2ef2`. The list also combines additively with the signed readout of long terms. For instance it covers any mixture for which those other positions supply all terms outside a complement-balanced part. Computation of the other positions must use the available coefficients of the whole input.

The equality is exact at every bit word. There is no claim that an arbitrary input may be replaced by its average while testing signs. In fact that use fails even at the sharp threshold.

## Where signs disappear

Use the [direct slice](slice.md#forward-map-and-signs) with $`q=s+2`$ and both controls. Write its constant as $M$, the negatives of its ordinary linear coefficients as $`b_i`$ and the mixed coefficients as $`D_{ij}`$. The row sums of $D$ are $`(q-1)b_i`$ and $`\sum_i b_i=qM`$ even on nongenuine arrays. At $`t=d_{rq}`$ with $`3\le r\lt q`$ the averaged polynomial has coefficients
```math
                   AM,\qquad -\frac{rA}{q} b_i,\qquad D_{ij}
```
with the above $`A,\rho`$ at $`k=q`$. It vanishes under $`H_r`$. By the equality cases a short representation exists exactly when there are nonnegative weights on positive $r$-subsets with total $`AM`$, singleton sums $`rA b_i/q`$ and pair sums **at most** $`D_{ij}`$. Reversed pairs pay the remaining coefficients.

Let $Y$ be genuine and let $`Y'`$ have the same incident sums. Whenever $`Y'\ge\rho Y`$ entrywise, the averaged short test passes on $`Y'`$. Use the uniform subsets from any law of $Y$ and change only the reversed pairs. Their remaining coefficients are nonnegative since also the control entries of $D$ are unchanged and nonnegative. This holds throughout $`d_{rq}\le t\le1-d_{rq}`$ by interpolation. Outside this interval the test rejects **every** genuine input of positive mass by the two face evaluations. It follows that even the intersection of all fixed averaging tests complete on the required inputs misses the same sufficiently small row-preserving losses. At $`q\ge5`$ we have $`\rho\lt1`$ for every shorter cap. The loss can also survive all these tests simultaneously.

For example use the [fixed mass defect (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at `40d790857fd93590e367000b2fee15cab73212bc`. The reference tie is genuine. Every pair is a positive multiple of the large radix $B$ there. The trade changes four edges by one unit, preserves all incident sums and makes one designated cut strictly negative. For all caps above, $`1-\rho\ge1/q^3`$, so $`B\ge q^3`$ suffices. The same argument works on the [entire smaller-grid injection](rigid.md#three-separated-contributions) at `340d4ecd25f5606a1a6afeee88a940a0aee84d1d`. Take the fixed base with the three high contributions as reference. Every entry is at least the base unit $`B^{14}`$ there, whereas the low change is below $`B^9`$ and preserves every incident sum. Here $`q=R+2`$. Thus on that image testing short membership of $`J_t P`$ at any fixed cap and weight reduces to the interval check alone. This does not constrain a generator that prunes positions depending on the input, or tests the original coefficients.

## Common controls

The equal-pair parity laws give the same mixed readings after taking uniform shorter subsets, though their underlying laws differ. On the two-block inputs at $`s=5`$ take $`q=7`$ and use the parameter $z$ for the formal size of the five-label block. The tie at $`z=2`$ is genuine. For the free $`z=5/2`$ point compare with the equal mixture of genuine uniform laws at $`z=2,3`$. For the neighbor of loss $`-2^{-j}/8`$ compare with a mixture giving mass $`2^{-j}/2`$ at $`z=1`$ and the rest at $`z=2`$. These references match the singletons. Direct substitution gives the entrywise domination above at all four caps, except for the neighbor $`j=0`$ at caps five and six.

Even these two tests pass. The following are probabilities before multiplying by $`AM`$. Choose the displayed numbers of labels uniformly in the first block, second block and controls, respectively.

| Cap | Counts with relative weights |
| --- | --- |
| $`5`$ | $`(1,2,2)`$ with $`6`$, $`(2,2,1)`$ with $`1`$, $`(1,3,1)`$ with $`7`$ |
| $`6`$ | $`(1,3,2)`$ with $`5`$, $`(2,3,1)`$ with $`2`$ |

For either row write $X$ for the count vector and $`a=(3/2,7/2,2)`$. Its mean is $`ra/7`$, with $`A\mathbb E[X_i(X_i-1)]\le a_i(a_i-1)`$ and $`A\mathbb E[X_iX_j]\le a_i a_j`$ on distinct groups. These are exactly the required degrees and capacities. This verifies the failure at the endpoint and hence after interpolation. The original signs and gap remain as in [the direct tests](slice.md#checks).

## Checks and comparison

Run `python3 -B short.py`. The [script](short.py) checks 39,701 face evaluations, 5,133 threshold cases, 20,624 hit readings, 512 explicit subset sums and 220 parity mixed totals. It checks 26 block comparisons and both special count laws, then 32 fixed-profile neighbor tests against the genuine ties. [Short.lean](Short.lean) checks face validity, threshold evaluation, the scaled matching identity, remaining pair sign and the discrete peak inequality given nonnegative consecutive products. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The cone conclusions, transfer and costs remain author arguments.

For the underlying consecutive-root inequality compare [Deza, Grishukhin and Laurent, Section 2.2, (2.8)](https://korandi.org/docs/misc/setsgraphsnumbers/setsgraphsnumbers11.pdf#page=8). On a cut of integral weight $u$ their expression is $`u(1-u)`$, so taking $u$ equal to hits minus one gives $`-2g`$ on the augmented cut. One can add a selected point of weight $`-1`$ and an unselected point of weight $`2-k`$ to the $k$ unit literal labels. The averaging threshold concerns the specific restricted list here. No priority or independent verdict is claimed.
