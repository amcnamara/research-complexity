# Which pairs can be chosen at a tie

Use [the original price and edge rule](signals.md#inputs). Let $A$ consist of any subset of the two sides forming an antichain together. This can be the full promise (11) of [the tag test](blocks.md#setup), or a subset of extrema in the exact total problem.

**Perturbation.** In each list independently, mark an arbitrary subset of the pairs in $A$ with $`B_i=b g_i`$. At any additive price $`\epsilon\gt0`$ for the whole family one can replace the lists so that

* marked pairs have $`B_i\lt b g_i`$ and unmarked ties in $A$ have $`B_i\gt b g_i`$,
* every originally strict comparison in the full problem retains its direction,
* every required gap is still at least one.

The number of lists, $b$, raw inputs, target and source charge are unchanged. Other ties outside $A$ may change. With the entire domain an antichain one can break **all** ties as specified. The claim is about the cost of alternative lists. The original product question concerns the lists as given.

## A construction with two-point sets

Work in a single list. Regard the marked edges as a simple undirected graph on $A$ and write $D$ for the maximum degree with a floor of one. Use one set consisting of the two endpoints of each marked edge. Add $`D-\deg(u)`$ copies of each singleton $`\{u\}`$. Every vertex now belongs to $D$ sets counted with multiplicities. Two vertices share one set if marked and zero otherwise.

For each set take both its indicator and the indicator of its relative complement on $A$. Each has a positive implementation by OR of the raw minterms of its included points, since $A$ is an antichain. Each pair of tests has gap zero on $A$ and contributes one reverse vote on a pair of points exactly when the set separates them. Thus with weight $`b/(2D-1)`$ on each test there is reverse weight

```math
\frac{b}{2D-1}\big(2D-2\mathbf 1_{\rm marked}(y,z)\big).
\qquad (17)
```

Add an exact positive separator of the original two sides with weight one. It gives gap one and no reverse contribution. Therefore the added list has $`B-b g`$ equal to $`-b/(2D-1)`$ on marked pairs and $`+b/(2D-1)`$ on all other pairs inside $A$. If there are no pairs the assertion is vacuous.

Add a sufficiently small positive multiple $`\lambda`$ of this finite list to the original one. This breaks every indicated tie and preserves all strict signs by finiteness. Even away from $A$ each original gap was at least one, so the minimum new gap is at least $`1-\lambda W`$ for added mass $W$ before scaling. Multiply the whole new list by $`1/(1-\lambda W)`$ if necessary. This preserves the signs. As $`\lambda`$ decreases to zero the final price tends to the original price, even counting the source term and every gate in the new tests. For finitely many lists split the allowed price increase among them. When $A$ is the entire promise no rescaling is needed.

For a union of components of the comparability graph one can also do the same on the **components** as single points. Assign each set indicator constantly on each component. The upward closure of its one-set cannot capture a zero from another component. This gives freedom to choose at the level of pairs of different components. A comparable winner and loser always have $`B=0`$ and cannot be a tie at positive $b$ and unit gap.

## Implication for the price test

On an antichain, if a list has $`B=b g`$ throughout a rectangle, arbitrary exceptional graphs on that rectangle are possible for arbitrarily little extra weighted price. One can use only polynomially many gates per singleton but the relative complements and the number of atoms can be large. The model places no lower bound on a nonzero weight and charges no description length. This explains why the complexity of specifying a sparse graph alone need not give a price lower bound.

The comparison [in (2)](signals.md#why-real-lists-allow-this-substitution) protects the whole reverse product and is allowed to accept many forward nonedges. Even replacing $b$ by $`2b`$ preserves its order of cost. Thus it can charge for reaching the threshold on a hard collection, despite arbitrarily cheap choices at that threshold. This distinction matters even for matchings.
