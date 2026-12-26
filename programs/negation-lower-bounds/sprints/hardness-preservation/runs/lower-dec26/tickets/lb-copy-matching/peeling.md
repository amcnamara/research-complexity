# Simulating a multislice with arbitrarily many repeated wires

**Cost.** A positive gate sees $r$ distinct nonconstant Boolean signals with positive integer multiplicities $`w_i`$. Positions are counted even when their wires are identical. It is zero below input weight $a$, one above $`a+d`$, and increasing on the entire cube. Each such gate can be replaced exactly by at most

```math
12(r+1)\binom{r+d}{d} \qquad (1)
```

binary monotone real gates, independently of the magnitudes of the multiplicities. A real gate can apply any coordinatewise nondecreasing function of its two real inputs. Constants and one-input operations are allowed. This is an auxiliary counting model. The replacement returns a bit at every former gate, so its other uses and arbitrary nesting are permitted.

[Beimel and Nir](https://opencryptology.org/2026/2415) report peeling to slices and monotone real simulation at a cost polynomial in arity for fixed width. [Applebaum et al.](https://doi.org/10.1145/3812798) treat slices. We give the argument to track the number of **distinct signals** when the arity is unrestricted. The list of weighted signals can be exponentially shorter than the list of gate positions. No priority claim is needed.

## One layer

Identify each distinct signal with a formal variable $`x_i`$. Its different occurrences need only agree on evaluation. Even for formally independent variables, repeating them defines an increasing bit $`F(x)`$ with the specified behavior for $`q(x)=\sum_i w_ix_i`$. Subtract the constant-one positions from both weight endpoints. If the lower endpoint is negative, raise it to zero and retain the upper endpoint, handling a negative upper endpoint by the constant one. A lower endpoint above total weight gives the constant zero.

Write $`W=\sum_i w_i`$. With $`d=0`$, compute

```math
P(x)=2^r q(x)+\sum_{i=0}^{r-1}2^i x_i,\qquad
Q(x)=2^r q(x)-\sum_{i=0}^{r-1}2^i x_i .
```

Both linear forms have positive coefficients. They cost at most $`4r`$ binary or unary gates. On weight $a$, the image points are pairwise incomparable, and both components strictly increase between distinct weights. Use the indicator of the upward closure in the plane of the images of all accepted words as a single binary real gate. On a word of weight above $a$ it accepts by definition, and on a lower or rejected word no accepted image lies below its image. The real model charges one for this gate independently of its description. A zero coefficient from a signal with no remaining occurrences is handled by omitting the signal.

## Removing one position

Suppose $`d\ge1`$. First require the bottom slice, zero below $a$, equal to $F$ at $a$ and one above. For each $i$, remove just one of the $`w_i`$ occurrences. Compute $`B_i`$ on the residual weight $`q(x)-x_i`$ with endpoints $`a,a+d-1`$. Between those endpoints take $`F(x\lor e_i)`$, forcing the **whole** signal to one. Outside them clip to zero below and one above. This defines a monotone bit, independent of $`x_i`$ if $`w_i=1`$. In addition to the bottom slice require

```math
a+\sum_i w_i B_i(x)\ge W . \qquad (2)
```

* At weight $a$ the bottom slice rejects every false input. If $`F(x)=1`$, every inactive signal gives $`B_i=1`$ by monotonicity, accounting for weight $`W-a`$.
* Above $a$ every true input gives all votes. For false inputs we have $`q(x)\le a+d`$. Every active signal then gives $`B_i=0`$ since the residual weight lies in the clipped interval and forcing the signal changes nothing. Thus the voting weight is at most $`W-q(x)\lt W-a`$.
* Below $a$ the bottom slice rejects.

The weighted vote uses a monotone linear form and a threshold. Together with the slice, a conjunction and any constants, the local cost is at most $`12(r+1)`$. The count uses $`w_i`$ votes even though the child was formed by decrementing the multiplicity by **one**.

## Sharing in the recursion

A vector $u$ of removed multiplicities determines the residual weights $`w_i-u_i`$ and current span $`d-\sum_i u_i`$. Inside the current interval the bit is $F$ with all signals in the support of $u$ forced to one. Indeed, forcing in addition the next signal cannot drop the previous weight below $a$ there. If it takes the previous weight above its upper endpoint, forcing all previously removed signals in the original input raises that previous weight by at least $`\sum_i u_i`$, so the original value is already one. This proves the assertion by induction. Equal vectors therefore share one subcircuit. The number of nonnegative integer vectors of sum at most $d$ is $`\binom{r+d}{d}`$, giving (1) even on arbitrary ties. One may also omit memoization and use the coarser bound $`12(r+1)^{d+1}`$ by a direct tree count.

For $s$ gates on at most $m$ raw variables, the whole positive circuit therefore costs at most

```math
m+2+12s(m+s+1)\binom{m+s+d}{d} \qquad (3)
```

including input nodes and two shared Boolean constants. Each distinct incoming signal is a raw input or one previous output. The estimate does not apply to free gates outside this model.

## Checks

[Peel.lean](Peel.lean) checks the local reply implications and both directions of (2) in conjunction with the bottom slice. The real encodings and sharing count are by hand. Run `python3 -B peel.py` for [weighted tests](peel.py) on all increasing tables through four variables, the indicated weight patterns and spans zero through three, including $`6{,}916`$ admissible intervals. An extra case uses weights $`2^{256},2^{256},1`$ and span one. This checks the clipping, tie handling and shared recursion against truth tables.
