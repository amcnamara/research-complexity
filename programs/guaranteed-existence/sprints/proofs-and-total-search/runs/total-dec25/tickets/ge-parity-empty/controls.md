# Testing the fixed extension condition

These checks concern the [independent proof](independent.md). Both tests in [local.py](local.py) were frozen by blob ID with the results before opening the pinned text.

## A counterexample to weakening the condition

Take two rows and two columns with every edge allowed. Order single cells first by row and then by column, starting at zero. On the smaller row set consisting only of row one, the greedy basis begins with one and the indicator of cell $`(1,0)`$. The coefficient functional therefore sends that indicator to zero.

Allow both rows and saturate them. Every choice on row one still extends, but the added row must use the other column. The first two basis vectors are now one and the indicator of $`(0,0)`$. The indicator of $`(1,0)`$ is one minus that earlier indicator, so its coefficient at the constant is one over every field. Thus mere existence of an extension per input does not imply compatibility.

The program tests every bipartite graph with three rows and three columns, including this example with two isolated vertices. It orders matching monomials by size then by their row-major bit mask. For each saturable row set it computes the greedy selection and the coefficient of one by elimination, then checks reconstruction from full-matching indicator values. It compares all strict inclusions of row sets with the larger set saturable. In each field there were 4,639 pairs admitting a fixed extension. Every smaller basis remained selected and all smaller monomial values agreed. Among 639 pairs admitting only input-dependent extensions, 225 had a value disagreement in each field. An unused column of a smaller saturation that is a neighbor could be used by moving that neighbor's row to it. Thus the union of columns used across all smaller saturations is the whole neighborhood. The program checks both descriptions of fixed extensibility.

## Exact sampling control

For four columns there are 672 ordered two-edge initial matchings on eight rows. For each one avoiding the forbidden cells, a remaining row with $b$ residual literals contributes

```math
1+\frac{1-(1-b/2)^6}{72}
```

to the conditional product for $`(73/72)^H`$. The program sums these products and divides by 672, leaving killed outcomes at zero. This is the relaxed survival event used in the proof, where forced positive cells can only give more reasons to discard a term. It uses fractions for the comparison and decimals only for display.

| Mask with a designated empty row | Initial matchings avoiding zeros | Weighted mean |
|---|---:|---:|
| Bare row | 504 | 0.760417 |
| Two empty rows | 360 | 0.550699 |
| Four required diagonal marks | 504 | 0.775336 |
| One required and three forbidden diagonal cells | 402 | 0.617958 |
| One forbidden cell per other row | 288 | 0.448281 |
| All except a diagonal forbidden | 12 | 0.019390 |
| Whole board forbidden | 0 | 0 |

This checks the counting for selected masks only. The uniform tail estimate is proved analytically.
