# Independent proof of the amplification inequality

**Confirmed for the displayed hypotheses.** I use one cut edge per selected copy, and work with unnormalized amplitude slices throughout. This gives a check of the constants in [the pinned statement](https://github.com/amcnamara/research-complexity/blob/b3668b1cb35d9da71248c3bd95af031a2cac651c/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md#statement).

Let $P$ be the product of $s$ copies of the joint law of a control and a payload, times an independent remainder. For any law $R$ and complex amplitude $F$ on the same space write

```math
 H_R(F)=\sum_x\sqrt{R(x)}\,|F(x)|.
```

Fix one scalar tree term and normalize its Euclidean norm to one. Its affinity is $`H_P(F)`$. A useful observation about exterior variables $Z$ is that if for every target-positive fiber

```math
 H_{P(\cdot\mid z)}(F_z)\le b(z)\|F_z\|_2 ,
 \qquad\text{then}\qquad H_P(F)^2\le\mathbb E_{P_Z} b(Z)^2 .
```

Just sum against $`\sqrt{P_Z(z)}`$ and apply Cauchy–Schwarz using $`\sum_z\|F_z\|_2^2=1`$. Null candidate slices cost zero. This is [Prefix.control](Prefix.lean) on the target support with fiber norms of squared sum at most one.

## A postorder certificate

Fixing controls and remainder contracts leaves. Remove branches with no payload and absorb degree-two chains along paths, retaining a topology independent of all values. One can keep even singular or zero maps on the same bonds. Subdivide an edge with an identity as root, so the reduced tree has two children at each internal vertex. If there are no copies, the inequality is immediate.

Start with all copy labels live. Visit vertices in postorder. Whenever a vertex contains **all** leaves of some live label below it, select one such label and mark that vertex. Retire **every** live label touching its descendant leaves. Every label is retired by the end. Let $k$ be the number of marks.

* A live label contained at a mark must use both children. Otherwise one child would have triggered its retirement earlier. A leaf cannot trigger retirement since each payload has at least two leaves.
* No later selected label has even one leaf below that mark. Thus if we fix the unselected labels and then reveal selected ones in visit order, at each turn the only still variable leaves below the current mark are exactly those of the current label. This remains true when the cone contains a long sequence of earlier marks.

For a separate use of the **same marks**, independently cut one uniformly chosen child edge of each. Color a leaf by the parity of the number of cut edges from the root. At a mark, none of the labels retiring there have leaves under an earlier mark. No later mark is a proper descendant. A retiring label meeting both children therefore splits with certainty. Otherwise pick one of its leaves inside the cone and one outside. Conditional on all other choices their relative color is fair, since just the inside leaf is affected by the choice at this mark. Consequently the maximum split count over these choices of $k$ edges satisfies

```math
 m\ \ge\ k+(s-k)/2=(s+k)/2.
```

Fix a maximizing choice. No independence between different labels' split events is required. The order, retained copies, bipartition and rooted payload topologies are selected before the controls.

## Rank check for small selection

Use all controls and the remainder as $Z$. On a fixed fiber, expanding the $k$ cut indices expresses the flattened amplitude as at most $`W^k`$ products because every remaining component is monochromatic. Dimensions one and components without variable leaves are harmless.

Let $B$ be the conditional target's entrywise square-root matrix at this bipartition. Put the phases of $`F_z`$ on $B$, choosing any unit phase at zero, and call the result $D$. Then $`\|D\|_{\rm op}\le\|B\|_{\rm op}`$ by $`|Dv|\le B|v|`$ entrywise. For the orthogonal projection $\Pi$ onto the column space of the **complex amplitude**,

```math
 H_{P(\cdot\mid z)}(F_z)
 =\langle D,F_z\rangle_F
 \le \|\Pi D\|_F\|F_z\|_F
 \le W^{k/2}\|B\|_{\rm op}\|F_z\|_F .
```

The last step sums squared row norms in an orthonormal basis of the projected space. This permits entrywise modulus to increase rank.

The matrix $B$ is, up to row and column order, a tensor product of one matrix per copy. Unsplit factors are unit vectors. Every split uses one fixed nontrivial bipartition in the hypothesis, and the controls are independent under $P$. Averaging the squared bound over $Z$ gives

```math
 H_P(F)^2\le W^k e^{-\alpha m}.
```

For $`L=\max\{1,8\ln(W)/\alpha\}`$ and $`k\lt s/L`$ this is at most $`\exp(-3s\alpha/8)`$ since $`k\ln W\le s\alpha/8`$. The pinned proof uses two child edges per mark and only half the labels, giving the claimed $`\exp(-s\alpha/4)`$. Neither step divides by $`\ln W`$.

## Rooted check for large selection

Include in $Z$ all unselected payloads as well. Given $z$ the selected target is still the product of its controlled payload laws. At any prefix of the reveal order, let $N$ be the norm of the remaining amplitude, $`N_x`$ the corresponding norm after the next payload value $x$. The exterior of its marked cone acts by a **single linear map** $D$ from the parent bond into the space indexed by future values. It is independent of $x$. If the cone supplies vector $`v_x`$ then $`N_x=\|Dv_x\|_2`$.

Choose orthonormal coordinates on the range of $D$. Its dimension is at most $W$, so the resulting map can be absorbed into the tensor at the mark as one output leg. With no future use scalar output, and at the root adjoin a dimension-one leg. The two live child directions and this leg have total degree three. Other fixed branches and unary chains disappear by a rule depending only on labels. Pad coordinates by zeros to a fixed allowed dimension when needed. Thus the rooted topology $`U_i`$ of this copy $i$ is independent of control values, earlier outcomes and ranks. When $`N\gt0`$ the law $`N_x^2/N^2`$ belongs to its rooted class. Hence

```math
 \sum_x\sqrt{P_{c_i}(x)}\,N_x\le a_{U_i}(c_i)N .
```

This holds also at $`N=0`$. Working backwards, the weighted sum of absolute amplitudes below each prefix is at most its norm times the product of all remaining factors. The base case is the modulus of a scalar. At each induction step factor out the future bounds, which are uniform over histories, and use the displayed inequality. [Prefix.suffix](Prefix.lean) verifies this recursion, indexing the factors in reverse order. Histories may be encoded by lists with the exterior fixed and zero subtrees at unused states.

Now average the squared envelope over $Z$. Summing over omitted payloads contributes one for each control tuple. The rooted assumptions apply separately to the fixed $`U_i`$ and yield

```math
 H_P(F)^2\le\prod_{i\ \mathrm{selected}}\mathbb E_C a_{U_i}(C)^2
 \le e^{-k\beta}\le e^{-s\beta/L}\qquad(k\ge s/L).
```

This requires no single topology good for all terms, no lower bound on a candidate control probability and no interchange of a supremum over topologies with the expectation.

## Combining terms

Return to the original amplitudes. Drop zero terms, write $`F_j`$ for their normalized versions and $`w_j`$ for their fractions of total squared norm. At every word $`\sqrt{Q}\le\sum_j\sqrt{w_j}|F_j|`$. Applying Cauchy–Schwarz to that sum after taking affinity, and using the pointwise minimum for the TV comparison, gives

```math
 (1-\mathrm{TV}(P,Q))^2
 \le A(P,Q)^2
 \le \sum_j H_P(F_j)^2
 \le M e^{-s\gamma},
 \qquad \gamma=\min\{\alpha/4,\beta/L\}.
```

The real threshold $`s/L`$ includes equality in the rooted case. For $`W=1`$ or $`8\ln W\le\alpha`$, $`L=1`$ and this case simply requires all copies. The count $M$ measures scalar terms even if their trees, orders and phases are unrelated.
