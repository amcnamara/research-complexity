# A constant maximum cut rank with high interval entropy

For [the same controlled family](paths.md) there is a minimum graph of maximum cut rank at most seven. Nevertheless [the interval lower bound (12)](redesign.md) holds in **every** minimum design and order. This separates the effect of the rank at a single cut, the rank of the combined coefficient matrix of many boundaries and the rank observed at actual prices.

## What crosses a cut

Use the elimination steps of [the redesign proof (13)](redesign.md#how-a-minimum-graph-can-change-the-elimination-order) as a construction. After any prefix, the prices on the remaining vertices are their raw prices plus $`B`$ times the vector of earlier formal positive parts. The column for a simplicial deletion is minus the indicator of its neighbors still present. The column for a twin merge is the unit at the surviving twin if still present and zero otherwise. This follows by updating the prices directly, regarding each new hinge output as its own scalar. The accumulated affine contribution to the support is separate.

The normalized coefficient matrix from earlier hinges to later gaps is exactly $`L_{\rm tail}B`$, where $`L_{\rm tail}`$ consists of the raw rows of the remaining eliminations on their own prices. It is invertible, since in deletion order the price read is a unit or a unit minus a later unit. Thus the usual rank of the cut is $`\mathop{\mathrm{rank}}B`$. This permits unrestricted access to the raw prices.

If all paths and complements are removed before touching the options, the cut just before the options has rank $`2tq`$. Indeed the difference of two data columns over the two runs supplies a unit vector in each bank at every destination.

## Another minimum design

In one bank at a time process the shift classes $`h=j-i\bmod q`$ successively. In each class process one destination $`s`$ at a time. For this destination remove both paths from left to right, with their complements, completing each path without interruption. Perform the following additional comparisons, each of which deletes one vertex.

1. Upon completing a destination, merge its option with the representative of the already completed destinations of the current class, if one exists.
2. Upon completing a class, merge its representative with the representative of all earlier classes in this bank, if one exists.
3. At the end merge the two bank representatives and take one final positive part.

For step 1, in the same class the only exceptions to coincident neighborhoods occur on the paths and complements of the two options themselves. All of these have gone. For step 2 every completed class has the same adjacency to all later classes' paths and complements. The options form a clique throughout, so these are true twins. Step 3 has only two adjacent vertices remaining. The order uses exactly $`d`$ gates and works for all real prices. Tied exchanges in any merge admit both options.

At any cut within a bank, classify the surviving options in the current bank into at most five types.

* The representative of all previous classes.
* The representative of the completed destinations in the current class.
* The option at the current destination, including the instant before merging it.
* The other unprocessed options of the current class.
* All options of later classes.

The first three are singleton types when present. Within either of the last two types all earlier data or complement columns of $`B`$ give equal entries. Their footprints depend on the shift and at most the single processed destination. No merge so far has updated those two types. At a transition finish the indicated merge before moving on. The other bank either has no updates yet or has one representative. Among the remaining nonoptions only the next vertex of a path in progress can have any update. Thus there are at most seven distinct nonzero rows, proving

```math
 \max_{\rm cuts}\mathop{\mathrm{rank}}N_{\rm later,earlier}\le 7.          \qquad (17)
```

In particular, the two boundary contributions in (1) have limited rank individually, apart from the raw term. This gives no small sign cost for a basis of the off-column sums. Even constant maximum rank and optimal ordering in the sense of (12) are compatible with essentially full entropy in this binary control.

## Formal and observed incoming ranks

Take all gates and use the order above. For **any** partition into lengths at most $`\ell`$, stack the formal incoming coefficient rows as in [equation (3)](boundary.md#the-information-available-at-selected-intervals). Even allowing arbitrary local strictly lower triangular subtractions, these rows have rank at least

```math
 4tq\left(\left\lceil\frac{4p-1}{\ell}\right\rceil-1\right).              \qquad (18)
```

At each subdivision boundary inside a path, the next gate's only earlier nonlinear input is minus its predecessor. There is no allowed earlier local term in the first row of a subdivision. These unit rows all have different predecessor columns. This proves (18), which is of order $`d`$ for fixed $`\ell`$.

Now pair each data gate with the following spacer on its path, leaving the last data gate and all other gates as singletons. On the **true test** the preceding spacer, if present, is strictly negative and transmits zero. The incoming prices of the two-gate blocks, last data gates and complements are raw linear functions of (9). Every twin comparison has gap zero. Indeed the two options would tie after subtracting their remaining nonoption losses by (10). These remaining losses are identical at the merge by equality of the two neighborhoods. Earlier merges have therefore added zero by induction. The final single option contributes just one scalar. Consequently the affine dimension of the stacked incoming center values satisfies

```math
 r\le a+tq+1 .                                                          \qquad (19)
```

This counts the $`a`$ selector-left totals and the $`tq`$ selector-right totals once, since $`X_0`$ is common and $`P`$ fixed. One can take the same test for a basis of this partition by deleting the unselected rows. For the all-gate choice the center records recover all thresholds from the data signs.

Take $`t=p=q\lceil\log_2 q\rceil`$. Then $`a=\Theta(D)`$, $`q=\Theta(n/\log n)`$, $`r\le a(1+O(1/\log q))`$. The full-record case of (4), with $`\ell=2`$, requires $`\Omega(aq)`$ gates. This use of (4) is valid on the binary family because the records distinguish all orders and the arrangement argument needs only the stacked dimension. The supplied graph uses $`\Theta(aq)`$. Hence one cannot improve the order of the resulting price in this regime by using those observations alone. The formal joint rank in (18) is much larger than the observed rank (19). The example does not satisfy the small **formal** rank hypothesis in the last example of [the bound](boundary.md#quantitative-consequences).

## Finite check

[cuts.py](cuts.py) verifies the containment for path deletions and the true twin condition at every merge. It constructs the formal updates at each cut, discards duplicate columns up to sign and computes real ranks by integer elimination. In a path interior the latest update is the sole column hitting the next vertex. It adds exactly one to the rank computed without that column. The first schedule uses final twin merges after all the nonoptions. The second uses the early merges above.

| $`p=t`$ | $`q`$ | Gates in either design | Maximum rank with late merges | Maximum rank with early merges |
|---|---|---|---|---|
| 3 | 3 | 630 | 19 | 7 |
| 4 | 4 | 1504 | 33 | 7 |
| 6 | 3 | 2556 | 37 | 7 |

The tests give no assertion of optimal cut rank. The entropy obstruction uses the independent proof over all minimum graphs.
