# Paying for shared nonlinear signs

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** Use the [full signed rectangle](../../../../MODEL.md#the-registered-test). Fix one acyclic network of $g$ binary Boolean gates on the raw $N$ bits, with constants available and $`s\ge1`$ output taps. The taps can repeat and include intermediate values. At both ends use the same signs $`t_i=1-2\,\mathrm{bit}_i`$. No labels or hidden laws are supplied. Let $D$ be the squared difference of the integer locations on the [physical fold](../cc-reflect-suffix/window.md), in any one bit order.

* For a single $`0\lt e\le1`$ chosen after the network, $`6N+4g`$ nonnegative products give
```math
 P=D-e+eE,\qquad E(x,y)=s^{-1}\sum_i t_i(x)t_i(y).                 \qquad (1)
```
* If the convex hulls of $`t t^\top`$ on required and forbidden names are disjoint, at most $`4s+2`$ **additional** products give an exact positive decrease of $D$. This uses no norm approximation. A separate direct lift then needs only $`2N+4g+2s+1`$ inequalities in total.
* If the hulls meet, the normalized Gram error in (1) has $`\gamma_2=1`$ by [the strict moment argument](https://github.com/amcnamara/research-complexity/blob/ff2e74ce65c228a99d5a7e01a13c140662e4ee05/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports/2027-01-02-local-gram.md#why-the-cheap-parity-list-cannot-use-this-reserve). This precludes a strict reserve even after any change of products preserving that error. Other repairs and other errors remain possible.

The forward bounds are conditional on **which features distinguish the lists**. They account for sharing without first constructing a Boolean gate for the answer. Conversely, given a valid Boolean classifier as a tap one could just use it with a constant tap. The calculations alone supply no such classifier on the full promise.

## Pay the network once

Let $`d_j`$ be the zero-one mismatch on wire $j$. Give every tap one unit of demand. From last gate to first pass the full current demand on its output to **each** of its two inputs, adding at shared wires, twice if there are two ports to that wire. Write $`c_j`$ for the demand reached at a gate or a source. Put $`P_0=\max(s,\max_{j\ \mathrm{raw}}c_j)`$ and $`e=s/(2P_0)`$. Constants never mismatch. With $`a_j,b_j`$ the inputs of gate $j$, collecting the coefficient of each wire gives

```math
 \sum_{j\ \mathrm{raw}}(1-c_j/P_0)d_j+
 \sum_{j\ \mathrm{gate}}(c_j/P_0)(d_{a_j}+d_{b_j}-d_j)
   = H-P_0^{-1}\sum_{i\ \mathrm{tap}} d_i .                     \qquad (2)
```

Here $H$ is raw Hamming distance. Each gate term is nonnegative because equal arguments force equal outputs. Condition on the row's two input bits, using four indicators and the corresponding nonnegative functions of the column. Each raw term takes the two orientations. Even unused gates and duplicate ports obey (2). Each tap has at most $`2^g`$ source paths counted with multiplicity, giving $`P_0\le s 2^g`$. The same bound holds at all gates. An exponential number of paths requires only $`O(g+\log(2s))`$ bits for these coefficients.

For the [fold](../../../../MODEL.md#pay-for-one-common-decrease) write $`A_i=2^{N-i}+f_{i+1}(x)`$ and $`B_i=2^{N-i}+f_{i+1}(y)`$, so $`1\le A_i,B_i\le2^N`$. The squared difference divided by four telescopes to $`D=\sum_i A_i B_i d_i`$ on the raw positions. Add $`D-H`$ by using $`(A_i-1)B_i+(B_i-1)`$ on each oriented mismatch. This costs $`4N`$. Since $`2d_i=1-t_i(x)t_i(y)`$ at a tap, this proves (1) on the **whole square**. More generally one can seed reverse demand by any nonnegative tap weights summing to $s$, and use those weights in $E$. Rational nonintegral demands require their own common denominator.

## A repair using only two readings per sign

Disjointness of the two finite convex hulls is equivalent to a strict threshold
```math
 Q(t)=q_0+\sum_{ij} A_{ij} t_i t_j,\qquad
 Q(t(x))\ge1,\qquad Q(t(y))\le-1                              \qquad (3)
```
for $`x\in X`$, $`y\in Y^-`$, by strict separation and scaling. Use unit tap weights. Take $`B=\max(1,\sum |A_{ij}|)`$, $`\alpha=1/(2B)`$, and write $`u=t(x),v=t(y)`$. With $`F=Au`$ and $`G=A^\top v`$ we have

```math
 Q(u)-Q(v)=\sum_i(u_i-v_i)(F_i+G_i).
```

In units of $`1/(2P_0)`$ add to (1) the following nonnegative table for each $i$,
```math
 1-u_i v_i-\alpha(u_i-v_i)(F_i+G_i).
```
It vanishes when the signs agree. On $`u_i=b,v_i=-b`$ it equals $`(1-2b\alpha F_i)+(1-2b\alpha G_i)`$. Each summand uses one side alone on this rectangle and each lies in $`[0,2]`$. This gives four products per sign including both orientations. Finally add $`\alpha(Q(u)-1)`$ and $`\alpha(-1-Q(v))`$ in the same units. Both are nonnegative on the promises. The total becomes

```math
 D-\alpha/P_0 .                                                  \qquad (4)
```

This proves the asserted width, including off-diagonal interactions of all pairs of taps in one common correction. In the weighted version with all weights positive, one may shrink $`\alpha`$ by the minimum of one and the least tap weight and replace each one in the two oriented summands by that tap's weight. Remove zero weights before testing the moments. Invertible diagonal rescaling of the surviving signs preserves disjointness.

**Precision.** Set $`h=1+\binom{s}{2}`$ by collecting duplicates and diagonals. The signed feature rows in (3) have entries in $`\{-1,1\}`$. Keep independent columns spanning the column space on both lists. In this reduced dimension $`l\le h`$, start with any feasible threshold at unit margin. If active constraints have rank less than $l$, move along their common kernel in a direction decreasing one other reading. Stop at the first newly active constraint. Full column rank ensures such a direction and finiteness ensures a first hit. Iterating reaches $l$ independent equalities. By Cramer's rule and multiplication by the absolute determinant, integer coefficients bounded by $`l^{l/2}`$ suffice, retaining margin at least one. Thus all displayed factors on actual words admit $`O(N+g+h\log(2h))`$ bits. The threshold argument is existential.

**Return and generator.** For (4) use $`2^{2N}H-D`$ at width $`4N`$ by splitting $`2^{2N}-A_i B_i=(2^N-A_i)B_i+2^N(2^N-B_i)`$ on both orientations. Rescale by $`2^{-2N}`$. The factor-to-grid return adds $`2N`$ box inequalities to one nonnegative variable per product, with equations against all forbidden columns. This gives $`p\le12N+4g+4s+2`$. Enumerating these equations is unnecessary. The following smaller lift is explicit given the network and coefficients.

At each gate use at most four inequalities. For AND on $`a,b`$ use $`0\le w,\ w\le a,\ w\le b,\ w\ge a+b-1`$. Input and output complements and projections are affine. For XOR use $`w\ge a-b,\ w\ge b-a,\ w\le a+b,\ w\le2-a-b`$. These cases with constants exhaust the truth tables. All wire ranges follow by induction.

Form $`t_i`$ and $`F_i`$ by equations. With $`z_i`$ auxiliary use
```math
 z_i\le F_i+B(1-t_i),\qquad z_i\le-F_i+B(1+t_i),\qquad
 q_0+\sum_i z_i\ge1
```
where the last inequality occurs once. At $`t_i=\pm1`$ the smaller upper bound is exactly $`t_i F_i`$ because $`|F_i|\le B`$. Choosing all maxima works on required inputs. Even these maxima fail on forbidden ones. This proves the smaller price with the raw box. All factors are evaluable per endpoint and all rows of this smaller lift are printable with polynomial work in the **supplied** description and $N$. For example with $`L=N+g+s^2`$ and $b$ bits per coefficient including the accumulated bounds, a dense row format using the intermediate equations takes $`O(L^2(b+\log(2L)))`$ bits and $`O(L^3(b+\log(2L))^2)`$ elementary bit operations suffice by direct integer arithmetic. Generation of a distinguishing network and (3) remains to be charged for any uniform conclusion.

These full-promise implications concern every signed name, including cancellations and zero. The tests never require an answer in the free gap. The [checked grid implication](https://github.com/amcnamara/research-complexity/blob/0229dcfad04f55ed1f5223e97474fc43c76e6d8e/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) then transfers a full bound to all genuine mixtures with a common winner, ties preserved and strict losers excluded. The transfer is conditional on success on both entire lists.

## First test, limits and verification

On the [two-bit ring](../cc-reflect-suffix/walsh.md#the-two-lists) read the $m$ displayed pairs $`c_i,z_i`$. Use $m$ AND gates and $`m-1`$ XOR gates to get $`W=(-1)^{\sum c_i z_i}`$. Complemented displays may be absorbed in input truth tables. One tap $W$ alone has identical second moment on both sides. With taps $`(1,W)`$ the cross moment distinguishes every required $`W=-1`$ from every forbidden $`W=1`$. Use $`Q=-t_1t_2`$. In fact on those pairs $`E=0`$ already. This pays the exact shift **on this layout**. More generally a separating quadratic may combine many weak readings.

Neither the Gram list nor its repair violates [the common-set bound](../cc-reflect-suffix/threshold.md#repair-via-a-short-list-of-rows). A single list of width $u$ hitting normalized entry error $`1/\sqrt{u+4}`$ or better for all distinct pairs from $M$ positions, nonnegative also at equality, requires $`M\le(u+3)^2`$. Here (1) can have error one on distinct words, including equal features. The row and column slack terms for (4) require opposite sides of (3). A moment collision only rules out strict norm saving for the tested Gram error. It is compatible even with exact payment via other products.

The tap demands extend the [complementary parity payment](../cc-reflect-suffix/threshold.md#a-cheap-payment-below-the-threshold). The threshold precision is the classical determinant argument, compare [Alon and Vũ, section 3.3](https://web.math.princeton.edu/~nalon/PDFS/av1.pdf#page=14). The new calculation here is the explicit budget for sharing and for adding the quadratic correction to the same list. No claim to priority or independent review.

[Payment.lean](Payment.lean) checks finite incidence collection, the oriented split, the nonsymmetric quadratic identity and final slack algebra under their stated assumptions. All four declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. Gate paths, hulls, folds, integrality, price and implications are hand arguments. [payment.py](payment.py) checks all 16 two-input tables across 4,096 network pairs, then 1,008 crossings on the six free ring literals with constant, 80 repeated ports, 82-bit demand and nonsymmetric perturbations. This last replay uses the free bits as inputs with their own fold. The registered fold was checked separately by the sprint controls.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features
python3 -B "$d/payment.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Payment.lean")
```
