# How much sharing is necessary, including for arbitrary lifts?

**RECURSE · signed · author deduction.** At the current cost $N$, use the sign cube in [the packing argument](packing.md) at `46b341d76dc227ce2811c1726ddcb03679f9f7a4`. The rows in either model yield a representation

```math
           az^\top=\sum_{i,\tau} D_{i,\tau}\, x_{i,\tau}(a)z .                \qquad (43)
```

There are $c=2$ fixed matrix columns per circuit position, $c=1$ per inequality in the pair of lifts. Here $`x_{i,\tau}(a)`$ is a row vector. At most one slot per position responds on a trial. Every response pays for the removal of its position on the actual child. For the circuit take the two columns of [the parent identity (3)](../ir-feasible/split.md#actual-prices-and-orientations) under any fixed mixed decoder. For the pair use the construction below.

## Partition test

Partition the sign cube **arbitrarily** into $`K=2^p`$ equal cells, $`0\le p\lt u`$. In particular this may be done after seeing all the responses. Fix a common exceptional set $H$. Choose a list $`J_b`$ of other positions for each cell $b$. For $`a\in b`$ let $`o(a)`$ be the number of actually responding positions outside $`H\cup J_b`$.

Select $`v=u-p`$ linearly independent signs in the cell by taking the cheapest one outside the running span at each step. These exist because a dimension $j$ subspace contains at most $`2^j`$ signs, by projecting injectively onto $j$ coordinates. At step $j+1$ at most $`2^j`$ signs are excluded. Thus the chosen cost at that step is at most the cell mean of $o$ divided by $`1-2^{j-v}`$. For the selected signs, the left sides of (43) as $z$ varies span $`uv`$ dimensions by sign independence. The common and listed positions can supply at most $`c(|H|+|J_b|)`$. Every other occurrence supplies at most one. Since $`\sum_{k=1}^{v}1/(2^k-1)\le2`$ by the geometric bound $`1/(2^k-1)\le 2^{1-k}`$, we obtain

```math
        u v\ \le\ c(|H|+|J_b|)+(v+2)\mathbb E[o\mid b].                     \qquad (44)
```

If the lists suffice with **zero outside use** on more than half the signs in each cell, one can drop the last term by choosing all $v$ signs from this majority. This allows a quarter of the signs in error in each cell. When each position outside $H$ belongs to at most $`b_*`$ lists, this implies

```math
      b_*(N-|H|)\ \ge\ K\big(uv/c-|H|\big).                                 \qquad (45)
```

A tolerance here means that all the needed columns are present on the good signs. Different trials are used solely to test the size of a common representation.

For $`p=O(\log u)`$, $`|H|=o(u^2)`$ and $`b_*=1`$, this costs $`\Omega(Ku^2)`$ positions. Thus the size order in [the isolated leaf construction](cap.md) at `5fe353446f7a5c89a46419bfb32630f013661ed7` is necessary for this routing property. It is a lower bound on **total cost**, and does not imply an additive excess over an arbitrary optimum. With $`N=O(u^2\log u)`$ it instead requires $`b_*=\Omega(K/\log u)`$. This tests more partitions than the coordinate subcubes of [the sequential argument](causal.md). It uses all necessary responses, including unsplit ones.

If $`b_*=o(K/\log u)`$ at this same budget and the lists may fail, averaging (44) forces $`\mathbb E o\ge(1-o(1))u`$. This is paid on **one** child. One may add any guarantee for the expected strict or tight count **inside** $`H\cup J_b`$ on exactly the same trials and take one maximizing price for the combined count. The outside estimate alone is too small at counting records. There is no general reason why a position rare under the uniform sign measure should be confined to a few cells.

## The unrestricted pair of lifts

Use any real lifts of a nonempty polytope $Q$ and $`R=C_n+Q`$ as in [the lift identity (25)](../ir-feasible/lift.md) at `b8d3947135e45485e6f7c431dd80d86a88d28c0a`. These may use arbitrary affine projections, equalities and unbounded fibers. The cost counts all inequalities of the pair. In the direct sum of the duals of the direction spaces of the two affine hulls, let $L$ pull back a common price and let $`d_i`$ be the individual inequality normals. As $R$ is full dimensional, $L$ is injective. The normals span the price image. Every common kernel direction preserves feasibility along a whole line through a feasible point, and both projections are bounded.

For each $a$ choose one patch where both optimizing faces are fixed, using the finite vertex lists of the projected polytopes. Keep only positions tight throughout the **full** preimages of the faces. The common pullback lies in the span of those normals. Average slack witnesses to get a point strict in all remaining inequalities in each preimage, taking any point if there are no remaining inequalities. Small moves in either sign in the kernel of the tight rows within the affine hull are feasible there. Optimality forces the price to vanish on that kernel. Subtract prices in the patch, lift a basis of differences and extend linearly to get arbitrary signed variation rows $`x_i(a)`$ supported on these tight positions with

```math
                   LT_a=\sum_i d_i\,x_i(a).                                  \qquad (46)
```

Fix a mixed decoder of $L$ and apply it to (46) to obtain (43). This works for any such decoder. With $`p_i=\Pr[x_i\ne0]`$, (28) applies using tight counts. At least $`u^2-|H_t|`$ mixed dimensions survive erasure of a single slot per position for every fixed decoder, and no $t$ others can recover a nonzero affine row with one quarter disagreement. The choice of coefficient arrays must be common across the packing, and can be made anew after redesign.

**A second paid test.** Choose a basis of the span of the normals from among them. Write (46) in those coordinates. The rows of the left side are affine functions of the signs whose span on a subcube of dimension $v$ has dimension $`d\ge uv`$. On the right side each basis position contributes its own $`x_i`$ and every other normal is expressed in the basis by fixed coefficients. On any three-quarter subset $T$ of the subcube let $h$ be the dimension of the span of the **nonbasis** coefficient arrays, or just of the resulting rows of the sum of their contributions. Write the latter as $`CY`$ by choosing a function basis. Take $d$ independent left rows. The distinct corresponding basis positions serve as local positions, with no outside term $Z$ in (30). Thus if $`h\le d/4`$, the exact same proof of [the bound (39)](causal.md#paid-consequence) gives a deletion in tight inequalities. Dense and variable nonbasis coefficients are allowed. In particular at analogous counting records for $V$ and $`v\ge u/2`$, **every** such basis and choice of actual arrays needs $`h=\Omega(u^2/\log^2(2u))`$. This statement uses neither a gate order nor binary orientations.

**One legal child.** At the selected common price impose the optimizing face in each lift by equations, and turn every inequality tight throughout the preimage into a free equation. Project both to all retained singles and pairs. The maximizing face of the sum equals the sum of the two maximizing faces at a common price. The first summand projects to the complete smaller hull by (27), giving a valid smaller pair with no new inequality. The same net margin (35) holds, now with the cost and any full redesign of **both** lifts charged to $V$. The growth comparisons in [the circuit calculation](causal.md#growth-and-first-gap) apply with actual packed row ranks for this model as well. The cap construction and the causal scan have no asserted counterpart on arbitrary lifts. The rate for $V$ remains **Open**.

These are hand deductions. The finite-dimensional cancellation and frame inputs are in [Rank.lean](Rank.lean). No optimal pair or independent review is claimed.
