# Enforcing the unique loop on unread positions

Under the [sparse hypotheses](sparse.md#hypotheses), the number of allowed prints whose only mutual tail is zero is at least

```math
F_u^{2u}\exp(-O(1+\lambda+\log u)),\qquad
F_u=1+2u+8(u)_2+128(u)_3 .
```

Here the parentheses denote falling factorials. In fact we start from the $`(128(u)_3)^{2u}`$ ternary prints with initial table bits zero, within a bounded factor of $`F_u^{2u}`$. We will change only a bounded number of records. Constants may depend on the fixed arity and uniform bounds, including $`\xi`$.

## Selecting a print

Sample uniformly from allowed prints and call the set of realized literals $Y$. By the [expectation bound](sparse.md#central-weights), at least three quarters of these prints have at most a fixed constant $K$ nonzero mutual tails, taking $K$ sufficiently large.

A position is unread if it occurs in no slot, even an immaterial one. Before imposing the forbidden patterns, the expected number of unread positions is $`u(1-3/u)^{2u}\sim e^{-6}u`$. A change of one independent record changes the count by at most six. The bounded differences inequality therefore gives probability $`\exp(-\Omega(u))`$ of fewer than $`e^{-6}u/2`$. This is still $o(1)$ after imposing avoidance by [the fraction bound](sparse.md#logarithm-of-avoidance).

We need one more typical property to control conflicts between changed records and original records. For label $j$ define

```math
D_j(Y)=\sum_{e\in\mathcal F}\ \sum_{\substack{B\subsetneq e\\[0pt] B\subseteq Y\\[0pt] j\text{ prescribed in }e\setminus B}}
u^{-|e\setminus B|}.
```

Let $`D_*(Y)`$ omit the condition on $j$. The marginal bound gives $`\mathbb E D_*=O_h(\lambda)`$, so $`D_*\le u^{3/4}`$ except with probability $o(1)$.

For any fixed positive integer $t$,

```math
\mathbb E D_j^t\le C_{t,h}\left(b_j+\max_{C\ne\varnothing} L(C)\right)^t .
```

Expand the power. The joint occurrence of the chosen sets $B$ costs at most $`O_{t,h}(u^{-|\cup B|})`$ by the marginal estimate. Disagreement at a slot gives zero. Charge this exponent as the number of new literals at each step. For one factor write $C$ for the intersection of $B$ with earlier literals. The weight including the new cost is exactly $`u^{-|e\setminus C|}`$. For $`C=\varnothing`$ the sum over $e,B$ costs at most $`2^h b_j`$. Otherwise $C$ is proper in $e$ and the sum costs at most $`2^h L(C)`$. Only boundedly many subsets of the earlier literals are possible. Iteration proves the bound. In particular for $`t\gt 2/\xi`$ a union bound gives $`\max_j D_j\le u^{-\xi/2}`$ with probability $1-o(1)$.

Fix any allowed print with all these properties, a constant fraction of the allowed law.

## Replacing a few records

For each nonzero mutual tail choose a set bit of that tail at a **read** position $j$. This exists because a word supported on unread positions has the same successor as zero. Let $`q=2(h+1)`$. For each chosen test reserve a separate ordered $q$-tuple of unread positions $`c_0,\ldots,c_{q-1}`$. Choose all these positions uniformly without replacement. There are at most $Kq$ positions in total.

Deleting the reserved positions gives two maps on the remaining coordinates. Their proposals there use no reserved positions. Every mutual tail on the remaining coordinates extends uniquely to an original one, since even the deleted records used only remaining positions. Conversely projection takes every original mutual tail to one of the remaining map. The nonzero projected tails are therefore covered by the chosen tests. This holds for **every** choice of the reserved positions.

Use both records at every reserved position. Put one special record at each, successor at even indices and predecessor at odd indices, with first slot reading the next position around the cycle. In the second slot at $`c_0`$ put the test name $j$. All other slots on these positions are independent uniform names from the $u$ labels for now. Set all companion records identically zero. All special functions copy the first input except

```math
S_{c_0}(v)=v_j\land\neg v_{c_1}.
```

In $`P(S(v))=v`$ the even positions vanish. All odd bits are equal, by the copy equations. The last odd bit equals $`v_j\land\neg v_{c_1}`$, forcing that bit and $v_j$ both zero. This excludes every nonzero projected tail, and zero extends uniquely by zeros. The argument uses an even cycle longer than the constraint arity because a permitted family can ban every instance of a shorter cycle.

## Compatibility after replacement

Within-record distinctness fails with probability $O_{h,K}(1/u)$ by the choice of read tests and distinct unread positions. For any fixed forbidden pattern that could become realized, partition its literals into $`B\subseteq Y`$ on unchanged slots and a nonempty set on changed slots. Overcount by allowing every such partition. Assign the $`t'=|e\setminus B|`$ changed literals to distinct roles among the bounded number of new slots. We bound the probability of the prescribed position and label in each such role.

Draw the reserved positions independently first, paying a bounded factor for conditioning on distinctness. Each random index has point probabilities $O(1/u)$. View each chosen role as an edge from its position variable to its name variable. A filler is a fresh leaf, and a test is a leaf with constant label. Use a separate formal leaf for each test even if labels coincide. The other edges come from the disjoint cycles. Since $`t'\le h\lt q`$, this is a forest. Each component has at most one constant leaf because each cycle carries just one test. An assignment to all roles fixes every incident random variable, including variables that occur as both position and name. Thus it costs at most

* $`O_{h,K}(u^{-t'-1})`$ if no test occurs, since a nonempty forest has more vertices than edges,
* $`O_{h,K}(u^{-t'})`$ otherwise, by deducting at most one vertex per component.

These are upper bounds even if the prescribed positions or labels collide. Summing over partitions, roles and patterns gives probability at most

```math
O_{h,K}\left(D_*/u+\sum_{\text{chosen tests }j} D_j\right)=o(1).
```

So simultaneous legal choices exist. Choose one resulting print for each starting print under consideration. From a result there are at most $`u^{O_{h,K}(1)}`$ possible original prints, by guessing the bounded number of changed positions and their two original records. Combining this with the allowed fraction proves the count.

## Local checks

[Unread.lean](Unread.lean) verifies the projection equivalence and the guard recurrence for arbitrary length, given coverage. [unread.py](unread.py) checks deletion and the guard outputs on small maps and the variable count for all slot subsets of permitted size in one cycle at arities three and four. It also tests the Bernoulli comparison in [the central estimate](sparse.md#central-weights). With four labels every tested triple met one of the two observed coordinates of the opposite map, leaving no acyclic case. Adding a fifth label gives both acyclic and cyclic cases. A directed four-cycle with no reciprocal pair already changes the mean density product.
