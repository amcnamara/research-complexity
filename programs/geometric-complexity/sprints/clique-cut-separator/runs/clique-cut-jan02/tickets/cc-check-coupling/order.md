# Exact coverage by one score

A row $X$ and a column $Y$ are subsets of an $m$-element set. Fix any real score $g$ on columns. Say a pair is won when

```math
 X\cap Y=\varnothing,\qquad
 g(Y)\gt g(A)\quad\text{for every }A\text{ with }|X\cap A|=1.
```

The maximum number of won pairs, over all scores, is exactly

```math
                  (1+m/2)2^m.                                      \qquad (1)
```

This sharpens the bound $`3\cdot2^{3m/2}`$ in [the pinned order argument](../cc-marginal-coupling/order.md#an-order-count). The proof uses all comparisons in one order together. [Kaibel and Weltge, v6, proof of Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3) bound a family in which every singleton crossing is excluded. Here a crossing from the row of a winning pair to a lower scoring column is allowed.

## Interval vectors

Give each subset $Z$ a block of $`1+|Z|`$ coordinates, a constant coordinate and one for each member. To each won pair assign the vector whose $Z$ block equals

```math
             (1,\mathbf 1_Y|_Z)
        \quad\text{if } Y\subseteq Z\subseteq\overline X,
```

and is zero otherwise. There are $`(1+m/2)2^m`$ coordinates by pairing each set with its complement. I claim the vectors are linearly independent.

Suppose there is a dependence with coefficients $`c_{Y,X}`$, extended by zero to all other pairs. For each $Z$ collect the coefficients by column,

```math
 A_Y(Z)=\mathbf 1[Y\subseteq Z]\sum_{X\cap Z=\varnothing}c_{Y,X}.
```

If any coefficient is nonzero, choose for that column an inclusion-minimal row $X$ with nonzero coefficient. At $`Z=\overline X`$ the aggregate equals that coefficient, since only subrows of $X$ could contribute. So some aggregate is nonzero. Choose a smallest $Z$ with this property.

Take a contributing $Y$, meaning $`A_Y(Z)\ne0`$. **Every** $`D\subseteq Z`$ with $`g(D)\ge g(Y)`$ satisfies $`D\subseteq Y`$. Otherwise remove $`i\in D\setminus Y`$ from $Z$. The new set still contains $Y$. Any row newly disjoint from it met $Z$ just at $i$, hence met $D$ exactly once. Its coefficient for $Y$ must be zero by the score condition. Thus deletion preserves the nonzero aggregate, contradicting minimality.

Consequently the contributing columns are a chain under inclusion, with no ties between different columns. If only one contributes, the constant coordinate contradicts dependence. Otherwise take a label in the largest column absent from the next largest. Its coordinate sees only the largest column's nonzero aggregate, again a contradiction. This proves independence and the upper bound.

## Attainment and application

Number the labels from zero to $`m-1`$ and set $`g(Y)=-\sum_{i\in Y}2^i`$. The empty row wins all $`2^m`$ columns. For any nonempty row with least label $i$, the earliest singleton competitor in increasing binary order is $`\{i\}`$. Exactly $`2^i`$ columns precede it, all disjoint. There are $`2^{m-i-1}`$ such rows. Summing proves (1), including $m=0$.

Write $`\phi(j)=(1+j/2)(2/3)^j`$. This fraction of all disjoint pairs is nonincreasing in $j$ since $`2(j+3)\le3(j+2)`$. If a block gets $j$ hidden variables out of $m$, each of the $`3^{m-j}`$ outside disjoint pairs can use its own order. It still wins on at most a $`\phi(j)`$ fraction overall for each physical score. If every block gets at least $h$ such variables, the [private lift lemma](private.md) and the [direct score test](../cc-marginal-coupling/order.md#how-a-failed-inequality-induces-a-fixed-order) therefore force

```math
                  s_0+\sum_j s_j\ \ge\ \frac{2}{h+2}(3/2)^h
```

under their common placement and scale conditions. This counts actual inequalities. A separate price for the number of blocks is used when obtaining a simultaneous placement for dense omissions.

## Verification

[Order.lean](Order.lean) proves the upper bound for any finite ground set. The pair type stores the column first. The statement `order_bound` counts exactly the disjoint pairs satisfying the strict score condition. It checks the interval argument, injectivity of the real linear map and the full dimension count. The six printed theorems use only `propext`, `Classical.choice` and `Quot.sound`. Attainment and the application are by hand.

The prefix recurrence in [placement.py](placement.py) takes a maximum over possible last columns at each prefix set. Earlier column contributions are independent of the last column, and the new contribution depends only on the preceding set. The exact maxima for $`m=0,1,2,3,4`$ were $`1,3,8,20,48`$. These finite values motivated the formula. Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-coupling
python3 -B "$d/placement.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Order.lean")
```
