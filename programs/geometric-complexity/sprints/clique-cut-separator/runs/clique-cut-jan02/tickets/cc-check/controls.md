# Testing the optimizer and the boundary

[Exact checks](stress.py) · Run `python3 -B stress.py` from this directory.

## Frozen test on a projected cube

Write $a$ for the bits of an $r$-set and $F_a(w)$ for the given loss $`-u_A(p(w))`$. Extend the count formula to any binary $c$. Then $`F_c(w)\ge0`$ in all four modes. With $`g(j)=(j-1)(j-2)/2`$ in mode $01$, selecting the labels of a set $B$ gives $`g(|A\cap B|)`$, equal to one on disjoint pairs and zero on singleton intersections.

Take coordinate vectors in the dual space and use the cube with vertices

```math
 v_c=H\sum_{i=1}^k(2c_i-1)(e_t+2e_{t x_i}),\qquad 2H\ge k .
```

The independent generators have score $2a_i-1$ on row $a$. The unique maximizing vertex is $v_a$, and every other vertex pays $2H$ per mismatch. The lift uses $2k$ inequalities. Two different rows with one hit on the same $B$ have no common maximizing column on that word. Taking the maximizing vertex separately in each cell would change the column factor.

In fact the entire pure table on this cube admits at most $`1+2k^2`$ products. Expand each pair difference using $`a_i a_j-c_i c_j=(a_i-c_i)a_j+c_i(a_j-c_j)`$. With coordinates numbered from one the exact entry is

```math
 F_c(w)+\sum_{i:a_i\ne c_i}
 \left[2H+(2a_i-1)x_i
          \left(s-t+\sum_{j\lt i}c_j x_j+\sum_{j\gt i}a_j x_j\right)\right].
```

Use one term for $F_c$. On each directed mismatch $`a_i=b,\ c_i=1-b`$ take the column factor

```math
 2H-(k-i)+(2b-1)x_i\left(s-t+\sum_{j\lt i}c_j x_j\right)\ge 2H-k .
```

For each $`j\gt i`$ use two more products by splitting the row indicator on $`a_j=d`$ and using column value $`1+(2b-1)x_i d x_j`$. Multiply by the respective mismatch indicators on each side. All factors are nonnegative. There are $`1+2k+4\binom k2`$ terms.

**Failure on mixtures.** Let $`h_i=\mathbb E a_i`$. Averaging those row factors gives an excess independent of the column,

```math
 H\left(k-\sum_i|2h_i-1|\right).
```

The actual convex combination has support $`H\sum_i |2h_i-1|`$. In particular two disjoint masks at equal weight produce excess $2Hr$, even on a word hitting each once at a maximizing vertex. This rules out the averaging step. It gives no lower bound on a redesigned witness.

At $r=3$, $`H=2^{151}`$, the script checks every pure row and every assignment of the eleven active bits at four vertices, for 688,128 entries. For two disjoint masks and the common one-hit word, it checks every vertex at weights $`0,1/2-2^{-257},1/2,1/2+2^{-257},1`$. Among 2,560 cells, 64 tie for the maximum at the midpoint and one maximizes at each other weight. The smallest strictly positive loss at either adjacent weight is $`2^{-104}`$.

## Keeping all violations at once

At $r=5$ take two five-label blocks and five unused labels. For $`u=5-t`$ use within-first, cross and within-second edge weights

```math
 t(t-1)/20,\qquad tu/25,\qquad u(u-1)/20 .
```

All other entries are zero. At $t=2$ this is the genuine uniform law of two first-block and three second-block labels. Mix in weight $`2^{-b}`$ of the $t=3/2$ array, for $`b=1,257,1025`$. On the first block the loss becomes $`-2^{-b}/8`$. The 36 count profiles show that the violating label words are exactly that block plus any subset of the five unused labels. There are 32. Clearing denominators and adding the same $`2^{2048}-1`$ to both unsigned fields still fits the exact 23,901,150 bits per field. The script checks integral separation and both ordinary and cancelling encodings.

For these words use the matrices in [the pinned proof](https://github.com/amcnamara/research-complexity/blob/d96e29b52e1a715b8189caa67121f0ccb9baf156/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-price-flags/centers.md) at (9) with the exact evaluation moments and zero rounding error. Use $`\ell=16`$, $`2\alpha=1/800`$. A common change of coordinates sends the six constant ones, including the intercept, to a single one. Use the unit vector along their direction and divide that coordinate by $`\sqrt6`$. The ridge in this coordinate becomes $`1/4800`$. The five variable coordinates keep their ridge. The ten orthogonal coordinates have a constant positive ridge and zero word entries. They cancel in determinant ratios and do not affect the quadratic readings.

Start at the empty subset. Use each singleton in order, then the full subset, with update weight $1/32$. For each specified step the chosen word has quadratic reading above $127$ and the determinant more than doubles. The last maximum over these 32 words lies strictly between $50$ and $51$. All 32 differences $`128C-vv^\top`$ are positive definite by the rational pivot check. This is a fixed arithmetic trace. It checks the update inequalities on the chosen evaluations without asserting they are near-optimal readings on the full moment slice. The small dimension is for this control alone.

The script also checks the [correction count](repair.md) for $`k=3r`$ at each $`10\le r\le1609`$. All examples use integers or exact rationals. None establishes an asymptotic rank bound.
