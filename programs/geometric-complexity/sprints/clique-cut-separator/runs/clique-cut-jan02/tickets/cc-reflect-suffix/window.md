# A logarithmic threshold for a guaranteed suffix disagreement

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Consider a shortcut for the [full grid](../../../../MODEL.md#the-registered-test). Promise that two words differ somewhere in a fixed block. Charge the decrease only on pairs with this promise. A logarithmic block allows a polynomial payment. On **any superlogarithmic block**, a polynomial payment would already imply a polynomial separator for the full grid. Even the comparisons between different copies of a smaller grid suffice. No comparison inside a copy needs to be specified.

## Statement

At clique size $R$ take the packed location $U$ of [the scalar comparison](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md), or the original folded location translated and divided by two to occupy integer positions. Write $L$ for the length, respectively $`D(W+1)`$ or $`N_R=2DW`$ with $`D=\binom{3R}2`$ and $W$ bits per unsigned field. Here $D$ counts **edges**. Write $`a(x)`$ for the location and use the target

```math
 T(x,y)=(a(x)-a(y))^2-\epsilon .
```

Divide packed excess by its positive scale, or original shifted squared distance by four. Allow **any** $`0\lt\epsilon\le1`$ per size, including arbitrarily small decreases. This covers all global shifts by the [neighbor test](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md#nonnegative-width-even-at-arbitrarily-small-shifts). The lower implication works even with larger positive shifts on a restricted list.

Choose $`b\ge1`$ positions. In the original order these can be **any** positions of the input bits. In the packed case take any consecutive interval of the complemented Gray digits used to fold $U$, or of its ordinary binary digits. A suffix and a prefix are both allowed. Fix any edge or physical bit order beforehand. Require one list of $u$ nonnegative products on the two sides of the grid to equal $T$ wherever there is **at least one** disagreement at these positions. No condition is imposed on the sum on other pairs. There is no requirement that a single paying bit be shared by the observed pairs. Use decoded arrays for packing or pull back to all names. The lower implication permits different factors on duplicate names.

Put $`R=3r`$, $`r\ge3`$, $`t=\min(b,r)`$ and let $`p_r`$ be the minimum number of inequalities on the full registered test at clique size $r$. The minimum restricted width, at any such fixed shift, satisfies

```math
 \min\{2^{\lfloor t/2\rfloor}-3,\ p_r-O(N_R)\}\ \le\ u
   \ \le\ 2^b+O(L).                                               \qquad (10)
```

On the packed side the first term can use $`2^{t-1}-3`$ and the second $`p_r-4N_r`$. This is a tradeoff with the actual unknown full-grid price. In particular the lower implication works after arbitrary replacement, with no restrictions on how many products are active or how factors depend on either word. It also works if the interval is chosen by the designer.

* If $`b/\log R\to\infty`$, polynomial price for the restricted task at all sufficiently large sizes is equivalent to polynomial full price. With $`b=O(\log R)`$ the upper bound is always polynomial.
* For $b$ growing faster than **every** fixed power of $`\log R`$, the equivalence holds for quasipolynomial price. If $b$ is polylogarithmic there is always a quasipolynomial payment.

For sufficiency in each equivalence use (10) on the indicated subsequence for every large $r$. The grid parameters depend on $`\lfloor n/12\rfloor`$ alone. Necessity follows from the checked grid inequalities and the [full comparison (8)](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md) followed by restriction. Here the shifts in the necessity direction can be optimized. There is **no** conclusion that a full payment is expensive.

## A missing strip forced by the other copies

Take $K$ copies of a row list and a column list, indexed by the same set of tags, with arbitrary locations. Suppose $P$ is a sum of $u$ nonnegative products which agrees with $T$ on every pair with different tags. Consider the residual $`E=P-T`$, including on equal tags. Its ordinary rank is at most $`h=u+3`$ because a constant shift can be included in the first of the three terms $`a(x)^2-\epsilon,-2a(x)a(y),a(y)^2`$.

Select actual rows spanning the residual, at most $h$ of them. For each tag absent from the selection the selected rows are zero on **every column** of that tag. Hence all rows vanish there. In particular, if $`K\gt h`$, there is a copy with an exact payment on its entire internal rectangle. This step only uses one common product list. Independent lists per pair of tags would invalidate the rank bound.

**Additive errors.** The same transfer works if all comparisons between distinct tags have absolute errors at most $`\eta=\epsilon/(2h)`$. Pick a maximum absolute determinant minor of size the actual rank in the residual. In the corresponding row basis each row has coefficients $`c_j`$ in $`[-1,1]`$ by replacing a row of this minor and expanding. Pad with zero terms to $h$. At an unused tag the basis row entries $`v_j`$ on columns of the copy have magnitude at most $`\eta`$. Thus add the following two nonnegative products per index to $P$ on that copy,

```math
 \frac{1+c_j}2(\eta-v_j)+\frac{1-c_j}2(\eta+v_j)=\eta-c_jv_j .
```

The result on the recovered rectangle is exactly the square minus $`\epsilon/2`$, at width $`u+2h`$. For zero rank use only padding. Thus the two growth equivalences survive this allowance as well. The tolerance is measured against the **decrease**, even where the square is enormous. Relative error against the whole square has a different meaning.

## Making the tagged copies on signed inputs

Here is the map in detail. It also works for $`R\ge3r`$. Use $`3r`$ old labels, $`R-r`$ fixed pads, and a pin $q$ outside these sets. Choose a positive multiple $A$ of $`r(r-1)`$ as below. For old signed edges $Y$ put

```math
 M=\frac{A}{\binom r2}\sum_{i\lt j}Y_{ij},\qquad
 B_i=\frac{A}{r-1}\sum_{j\ne i}Y_{ij}.
```

Use $`A Y_{ij}`$ on old pairs, $`B_i`$ from an old label to any pad and $M$ between pads. Other entries start at zero. This map pads every old mask with all the pads and multiplies its weight by $A$. Add any fixed nonnegative multiple of one $R$-clique through $q$ and disjoint from the pads and old labels, with weight fitting one unsigned field. The weight is constant inside a copy. Zero may thus acquire a genuine background. Each old signed name is retained, including every cancellation of zero.

**All signs.** Use homogeneous loss, with $`g(j)=(j-1)(j-2)/2`$ on each unit mask with $j$ hits. Given selected old labels $S$ and $c$ selected pads, the padded contribution for mode $`01`$ is

```math
 A Y(E(S))+(c-1)\sum_{i\in S} B_i+g(c)M .
```

Indeed the padded mass is $M$ and its unnormalized singleton totals are $`B_i`$ on old labels and $M$ on pads by summing the entries. For $`c=0`$ this is the old homogeneous cut reading times $A$. For $`c\ge1`$ it is nonnegative on nonnegative arrays. All extra mask contributions are nonnegative. Use just the pin among the remaining labels to make the background tie. With controls $`s,v`$ choose $`c=1+s-v`$ prescribed pads. This gives exactly $A$ times the homogeneous old word reading, since $`g(c)=v(1-s)`$. On positive genuine rows normalization multiplies each old loss by a positive factor common to that row. The common winner, every tie and every strict loss are preserved. Negative entries persist on the old pairs. Zero gives zero on all designated tests.

**Free region.** Cone membership also reflects. On a large mask let $J$ count old labels and let $a$ indicate the pin. The square $`(J-r+ra)^2`$ is a homogeneous linear reading on the pair arrays by expanding indicators and using the mass and singleton formulas. It vanishes on the background and on the entire padded subspace. For the latter, old clique vectors span the old pair space. Indeed, if edge weights sum to zero on every old mask, swap two labels and the differences of their incident weights have all sums of size $`r-1`$ zero on the remaining labels. Swapping once more makes those differences constant, hence zero. All edges are then equal and vanish. This argument works whenever the mask size is at least two and at most the number of labels minus two.

In any genuine representation of an image every positive mask must therefore have $`J=r`$ or $`J=0`$. Project to old edges and divide by $A$ to obtain a genuine old representation. Conversely pad and add the chosen background. Together the tests send the free gap into the free gap.

## Which digits can carry the tags?

Choose any $t$ of the tested raw positions, or a subinterval of length $t$ in the packed setting.

**Physical order.** Reserve the endpoint labels of every edge carrying a selected bit outside the old and pad sets. Their union has size at most $`2r`$ and there are $`2(R-r)`$ labels available. Use zero background and vary the common cancelling digits of each such edge. Each unsigned digit is repeated just twice in a matched pair of fields. Thus at least $`\lceil t/2\rceil`$ independent bits occur, giving at least $`2^{\lceil t/2\rceil}`$ distinct tags. A different tag forces a raw disagreement regardless of either old name.

**Packed order.** Include the immediately preceding binary position if there is one. Since $`t\le r\lt W`$ the interval with this extra bit touches at most two edges. Reserve all their endpoints outside the old and pad sets. Choose the pin elsewhere in that complement, and take one $R$-clique containing the endpoints and the pin inside the complement. This fits since $`R\ge9`$ and $`2(R-r)\ge R`$. Vary its weight $z$ from zero to $`2^W-1`$. Each touched edge displays the same block consisting of a leading one and the $W$ digits of $z$.

The binary interval therefore realizes at least $`2^{t-1}`$ patterns. For complemented Gray digits, around the cyclic block of length $`W+1`$ take equality indicators of adjacent bits. The only constraint is an even number of changes. In fact any such prescription recovers the unique binary block with initial one by propagation. Any proper consecutive subset of those indicators is free. The actual predecessor agrees with this cyclic one wherever needed, except that at the very first position of the whole word the output is fixed to one. This proves the same count for Gray digits even across a boundary. Choose one weight per pattern. Tags depend only on the copy.

In both orders, every crossing pair of copies is tested. Even if the construction misses all equal-tag pairs, the strip argument gives the old grid when the width falls below the tag count minus three.


## Price of the return

Let $v$ be the width on one recovered copy at a positive shift $e$. Use $`v=u,\ e=\epsilon`$ for exact comparisons and $`v=u+2h,\ e=\epsilon/2`$ for the approximate case. The argument calls for a single list on the entire copy including all forbidden names. The following costs include the box.

**Packed.** After removing the common location offset the scalar is linear $`a(x)=\sum_i l_i x_i`$ on the old raw bits. This follows directly from the signed padding and the affine packed observation, even if some translated digits change by a carry. Let $`z\ge0`$ have $v$ coordinates and let $`f_y`$ be the recovered right factors. Put $`a=a(x)`$ and take finite bounds $`m_i,M_i`$ for $`l_i a`$ on the old cube. Impose

```math
 s_i\le M_i x_i,\qquad s_i\le l_i a-m_i(1-x_i),\qquad
 z^\top f_y=\sum_i s_i-2a(y)a+a(y)^2-e\quad\text{for all old forbidden }y .
```

Required corners take $`s_i=x_i l_i a`$ and the recovered left factors. At a forbidden corner $`x=y`$ the caps force $`\sum_i s_i\le a^2`$, contradicting its equation. This costs $`v+4N_r`$ inequalities.

**Original fold.** On the copy add the nonnegative expansion of $`2^{2L}H-(a(x)-a(y))^2`$ and rescale. Here $H$ compares the *large* physical strings. The [fold telescope](../../../../MODEL.md#pay-for-one-common-decrease) divided by four gives at most $`4N_R`$ extra products. Thus $`H-e'`$ has width at most $`v+4N_R`$ with $`e'=e/2^{2L}`$. Nonnegative variables for those products and the equations against every copied forbidden column give a lift on the large cube. Each Hamming reading against a fixed column is affine, hence the equations exclude every copied forbidden point at its own column. Include $`2N_R`$ large cube bounds.

To pull back, the signed map takes $`O(N_r)`$ Boolean gates as in the [fixed-pad construction](https://github.com/amcnamara/research-complexity/blob/a809be836d0c22c4811b156cf067ec878f840e99/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-slice.md#paying-for-every-bit). For each of $`r,r-1`$ take the positive difference of two powers of two among exponents zero through the modulus that agree modulo it. Use the product of the differences for $A$. It is divisible by $`r(r-1)`$ and expands as $`A=P-Q`$ with $`P,Q`$ each the sum of two powers of two. On each old pair with unsigned fields $`a_+,a_-`$ use $`P a_++Q a_-`$ and $`P a_-+Q a_+`$. This is injective even across cancellations since $`P\gt Q\ge0`$. Compute both unsigned halves of $`B_i,M`$ separately from the corresponding input fields using the integral multipliers above.

With $w$ old bits per field and $`d=\binom{3r}2`$, all partial sums fit in

```math
 w_*=w+2r+\lceil\log_2(8d)\rceil+2\lt W .
```

Indeed $`P+Q\le 4\cdot 2^{2r}`$ and the remaining sums use at most $d$ fields times multipliers below $`2^{2r}`$. The [grid parameters](../../../../MODEL.md#the-registered-test) give $`W\ge 9w`$ by monotonicity of $J$ there and the ratio of edge counts. Old pairs use a constant number of additions each. Accumulations for all degrees and the mass use $`O(d)`$ additions. Their multipliers cost another $`O(r)`$ additions per distinct total. Each addition has $`O(w_*)`$ gates by binary carry propagation. New copies of wires and fixed bits including the tag cost equations only. All these constants have polynomial bit lengths. Four inequalities per AND and equations for NOT force the wires on binary inputs. Include $`2N_r`$ old box sides. Total cost is $`v+6N_R+O(N_r)`$.

In each return the old zero and all names of all old arrays obey the original promise. The old free region receives no prescribed answer. The use of one separator for all mixtures and a single competing lift then follows through the [checked grid comparison](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md). This costs a polynomial factor for the full mixture price. It gives no direct lower rate on that price. All rank and separator comparisons here are nonuniform over the reals. In particular selecting a basis or a good tag from a supplied factorization has no claimed efficient implementation.

## Short blocks

For actual fold bits, add the normalized squared distance minus their Hamming distance at cost at most $`4L`$ by the telescope. Keep the directed mismatches outside the specified positions, at width at most $`2L`$. On the designated bits tabulate by column pattern the positive part of the Hamming distance there minus $`\epsilon`$. This uses at most $`2^b`$ products, correct wherever the pattern differs.

For ordinary packed binary positions $i$ through $j$, let $`d_k`$ be the binary disagreement and $`g_k`$ the fold-bit disagreement, with $`d_0=0`$. The fold disagreement is the exclusive-or of $`d_{k-1}`$ and $`d_k`$. Use

```math
 \sum_{k=1}^i g_k-d_i=\sum_{k=1}^i (g_k+d_{k-1}-d_k).
```

Every summand is nonnegative and costs at most four products by conditioning on the two adjacent binary row digits. Keep the fold mismatches after $j$. Tabulate the positive part of $`d_i+\sum_{k=i+1}^j g_k-\epsilon`$ using the first binary digit of the interval and the following fold digits. These $b$ digits determine the original interval bijectively, so their disagreement is guaranteed. All terms added for these upper bounds use $`O(L)`$-bit integers and, for rational shift, polynomial bit work per listed coefficient in $L$ and the shift length. The patterns can simply all be included.

## Attribution and checks

The [earlier interpolation](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/loads.md) had a guaranteed mismatch in the final two positions on a particular subtable. The [slice report](https://github.com/amcnamara/research-complexity/blob/a809be836d0c22c4811b156cf067ec878f840e99/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-slice.md) used padding for a different restriction. The bounded-coefficient basis argument is [Awerbuch and Kleinberg, Proposition 2.2](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4). The deductions here use the copies, forced strips, bit placements and exact correction against the decrease.

I searched the program, historical and public semantic indexes for sparse errors, perturbation of nonnegative rank, maximum volume submatrices and perturbed identities. The local history flagged staleness. I also used the offline graph with [these snapshot limits](context.md#sources-and-verification), including barycentric spanner and author searches. The conference and journal DOI leads `10.1145/1007352.1007367` and `10.1016/j.jcss.2007.04.016` yielded later citations but incomplete reference coverage. I checked the conference statement. This is no priority claim.

[Window.lean](Window.lean) proves the missing-strip implication given the spanning rows, both steps of the correction and the four mode identity. All four declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero with Lean 4.19.0. [window.py](window.py) checks 8,192 word readings of both signs and zero, 3,253 digit selections, 94,206 binary interval cases and 14,760 exact corrections. These are short-field or local finite tests. The general embeddings, ranks, costs and growth statements are hand proofs awaiting review.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/window.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Window.lean")
```
