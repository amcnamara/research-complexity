# Boundary checks and a missing column

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author checks.** The [guarded payment](guard.md) works on every required row against the paired layouts. The following additions buy the mandatory controls in the **same** shifted table. Even the augmented list leaves explicit forbidden columns unpaid by the stated construction.

## One simultaneous augmentation

For a signed word with decoded array $Z$ put $`D_i=\sum_{j\ne i} Z_{ij}`$ and $`L=r(r-1)`$. Include the affine entry readings $`Z_e`$. For each of the sets below take $`a_i=[i\in S]`$ and include

```math
                   L f_Z(S)=\sum_{i\lt j} Z_{ij}
                       (2-r(a_i+a_j)+L a_i a_j).              \qquad (16)
```

Use every fixed subset up to any chosen **constant** size, every subset when $`r\le10`$, and the sets $`\{i:D_i\le t\}`$ at $`t=2^b`$ and $`\lfloor 3\cdot2^b/2\rfloor`$ for $`0\le b\le w+\lceil\log_2 k\rceil`$. These suffice to hit the smaller class whenever the two positive degree levels are separated by a ratio strictly greater than $`3/2`$. The next threshold above or equal to a positive integer $d$ is at most $`3d/2`$, using the two powers bracketing $d$.

The value in (16) is integral. It is nonnegative on all genuine mixtures, including zero, by evaluating it on a clique with $j$ hits, where the unscaled loss is $`(j-1)(j-2)/2`$. Every entry or cut rejection is a registered strict violation. The free region therefore passes all these forms and the guard.

An incident comparison uses just one star with exact signed addition and comparison in $`O(w+\log k)`$ bits. Expand $`Z_{ij}`$ in raw bits. Use as taps products of a raw bit with one or both endpoint flags, so that (16) is affine. All new gate indicators are star functions or combinations of a constant number of products of star signs, including gates combining the two flags. There are $`O(w+\log k)`$ thresholds and polynomially many fixed sets for fixed size cap. Generation and endpoint evaluation are polynomial, including the finite small sizes. The coefficients require $`O(w+\log k)`$ bits. Append these gates and forms **before** choosing $P$ and $B$ in [the paid cover](covers.md#turning-a-cover-into-one-payment). With combined counts $`g,t,s`$ the prices remain $`2N+4g+s`$ inequalities and $`2N+4g+2t+s+1`$ products, one common shift $`1/(BP)`$. This includes all encodings, since only the physical Hamming payment cares how the two fields realize a difference.

## Ties and strict neighbors

Use [the equal-degree trade](https://github.com/amcnamara/research-complexity/blob/3b39d10be21ed8f3940d6f9fa442eee835282831/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary/repairs.md#three-neighboring-arrays) at $`r\ge4`$. Let $S$ have size $r$ and let $V$ sum all clique indicators hitting $S$ once or twice. Use $`Z^0=2^l V`$ at $`8\le l\le w-k-2`$. For $`a,b\in S`$ distinct and $`f,h`$ distinct in an outside $r$-set, take $`\Delta=e_{ab}+e_{fh}-e_{ah}-e_{bf}`$.

* The tie is genuine. The plus trade is genuine by adding the signed law on the outside set, its two one-swaps and the two-swap, with coefficients $`+1,-1,-1,+1`$. The subtractions occur on counted masks. The trade preserves all degrees and mass. The three homogeneous losses on $S$ are zero, one and minus one.
* Adding **one** cross edge unit to the tie gives $`L f(S)=2-r\lt0`$. From fields $`(Z^0_e+2,2)`$ this flips a single low bit. Each trade flips four low bits by incrementing the appropriate positive or negative field. Either trade therefore preserves raw bit parity. The one-bit case gives the global upper bound one on admissible decreases. This does not identify the optimizing shift.
* For $`r\ge11`$ let $M$ be the mass of the tie and $`v\in[1,2]`$ the mean hit count on $S$. By symmetry the tie degrees are $`(r-1)Mv/r`$ inside and $`(r-1)M(r-v)/(2r)`$ outside. Their ratio is at least $`(r-2)/4\ge9/4`$. The inner degree is at least $`2^l`$ by construction. Increasing one inner degree by one preserves a gap larger than $`3/2`$ between the maximum inside and the minimum outside. The threshold list therefore includes $S$ also on the nearest neighbor, at every relabeling. The smaller sizes are covered directly.

For the [other controls](../../../../MODEL.md#opening-controls), parity laws with the same observed pairs pass regardless of their different triples. At $`r=5`$ the two-block count two is a genuine tie. Mixing weight $`2^{-b}`$ of the formal count $`3/2`$ gives loss $`-2^{-b}/8`$, detected after clearing denominators. The formal count $`5/2`$ has minimum loss $`1/16`$ and passes, as allowed. Exact subtraction handles arbitrarily large legal cancellation names of zero and negative entries of any magnitude.

## A dense gap in this particular cover

Partition the labels into $`A,B,F`$ of size $r$ each, $`r\ge11`$. Give the blocks formal counts $`v_A=v_B=3/2`$, $`v_F=r-3`$. Put $`h_i=v_J/r`$ on block $J$. Within each block take entries $`v_J(v_J-1)/(r(r-1))`$ and between blocks use $`h_i h_j`$. These are positive and their row sums are $`(r-1)h_i`$, so the normalized mass is one. Multiplication by $`4r^2(r-1)`$ makes them integral, well within the fields. Either $A$ or $B$ has normalized loss $`-1/8`$.

There are two degree levels. Any degree threshold sees only unions of the two rare blocks taken together and the filler block. These have nonnegative loss by the formal counts zero, three, $`r-3`$ and $r$. For any subset let $u$ be the sum of its rare singleton values, $v$ its filler singleton sum and $z$ its internal rare pair sum. Let $`g_F`$ be the loss on just the selected fillers. The total loss is

```math
                              g_F+(v-1)u+z .
```

Here $`g_F\ge0`$ by actual uniform selection of $`r-3`$ fillers. For at least two selected fillers $`v\ge1`$. With zero or one selected filler $`g_F=1-v`$. Thus every cut with $`u\le1`$, in particular every cut on at most $`2r/3`$ rare labels regardless of filler choices, passes. This eventually includes every fixed size cap. The scaled array has only polynomially large entries. The sampled top digit is zero up to a possible borrow unit in every layout test at either offset, independent of the cancellation pattern. No pin can report $q$ variables. All headers fail, making (10) nonnegative.

Thus this column violates no direct form in the augmented construction. Its actual tap assignment makes the direct lift feasible at that corner. This example is specific to those forms. For instance a pivot in a rare block sees its two distinct incident rare levels, so a different rule can expose that block. It gives no lower bound for redesigned observations.

## Reproduction

[corners.py](corners.py) checks 20 boundary arrays, 1,024 toy names on one pair, the five mixture bit depths through 2,048 and the block profiles at $`r=11,12,17,32`$. Respectively 444, 598, 1,422 and 8,382 profiles satisfying the indicated controls pass and 8, 8, 16 and 42 profiles in the whole enumeration fail. The [sprint driver](../../../../controls.py) also passed with 5,120 conditional and cut checks, 528 block entries, four terminal examples, 98 density checks and 87,380 ordered reflection pairs. Sizes are finite diagnostics. The all-name, symmetry and field-size estimates above are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
python3 -B "$d/corners.py"
python3 -B programs/geometric-complexity/sprints/clique-cut-separator/controls.py
```
