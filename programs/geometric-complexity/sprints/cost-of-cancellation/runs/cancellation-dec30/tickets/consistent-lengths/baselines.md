# Concentrating every switch measured from a prescribed price

**Exact obstruction for the projection.** Suppose an arbitrary graph of $G$ signed binary maxima computes the [paired support (1)](collisions.md#1-one-objective-space) on all real prices. Fix $b$ reference rays **before** the redesign. On each ray require a unique winning word and a nonzero vector of nonmixed prices. There is a graph for the **same function everywhere** with

```math
                         G+O_A(bD)                                    \qquad (10)
```

maxima or fewer. At each prescribed reference and throughout a neighborhood, there is one distinct physical label per mixed coordinate such that **all** changes of mixed gradient from that reference on generic probes are carried by those labels in the [baseline switch identity](collisions.md#4-charge-after-cancellation). Label $j$ in this selection contributes exactly the change of coordinate $j$ times its coordinate covector. Every other individual contribution vanishes. The same selection works on every probe, independently of branch order. Between any two probes use the identity twice.

In particular for a prescribed reference, on the entire grid of (2) the tensor on the designated label is exactly $K$ and every other label contributes zero. The switched coefficient matrix after deleting zero baseline slopes has rank **one** over all bit assignments at a fixed cell, while every flattening of the signal on that single label has full row rank. Even $`b=O(\log D)`$ prescribed references cost only counting order in additional work.

The hypothesis of an exact all-price graph is used for preservation, with no small size assumed. Section 4 gives a second construction covering the whole open family of standard endpoint references. It also applies to the [actual counting-cost control](routing.md) with its restricted correctness.

## 1. A local change of the mixed prices

Write the raw projected inputs as $`(a,C)`$, using the invertible cumulative basis for the mixed part. The dimension of $a$ is $`O_A(D)`$, including all private items, anchors, aggregates, mode prices and endpoints. The support is the maximum of finitely many word scores $`p_w a+q_w C`$. Each $`q_w`$ has at most $E$ ones. Use the duality between the coordinate maximum norm and the sum norm.

Merge repeated rays. Around each chosen reference $`(a_r,C_r)`$ choose a center $`(a_r,c_r)`$ with $`c_r`$ arbitrarily close to $`C_r`$. Fix a positive margin $`\delta_r`$ strictly smaller than the gap from the winning word $`w_r`$ to every competitor throughout a small ball of such centers. Write $`q_r=q_{w_r}`$. Choose a linear functional $`l_r(a_r)=1`$ on nonmixed prices and put $`\rho_r=[l_r(a)]_+`$. Take $P$ larger than every sum norm of the differences of two word vectors, and enlarge it as needed below. Suppress $r$ in the next formulas.

```math
 \begin{aligned}
 d&=C-\rho c,\qquad t=\|d\|_\infty,\qquad
 U=-\rho\delta+P\|a-\rho a_r\|_\infty,\\[0pt]
 H&=[U+(P+2)t]_+,\qquad
 C'_j=\rho c_j-H+[d_j+H]_+-[d_j-H]_+ .                              \qquad (11)
 \end{aligned}
```

This clips each residual to $`[-H,H]`$. If $`H\gt t`$, the calculation simply passes the table through. If $`H\le t`$, the excess of any competing score over the designated word at both $C$ and $`C'`$ is at most

```math
               U+Pt\le -t .                                          \qquad (12)
```

Indeed the scaled center contributes at most $`-\rho\delta`$, and the two deviations are bounded by the corresponding norms. This applies even when $`\rho=0`$. Thus in the changed region the designated word wins before and after, strictly if $`t\gt0`$.

For $`H\le t`$ away from the origin one must have $`\rho\gt0`$ and both distances from the scaled center are at most $`\rho\delta/P`$. Divide by $`\rho`$. After shrinking the balls of centers, choose $P$ large enough that these angular neighborhoods are pairwise disjoint. This is possible for finitely many different rays. Fix this $P$ first. Choose each center close enough that at the corresponding reference $`U+(P+2)t\lt0`$, with **all** residuals nonzero. These strict conditions hold throughout an open neighborhood of the reference. Further generic requirements in Section 2 remove only finitely many proper affine hyperplanes of centers.

Compute all the maps $`C'_r`$ in parallel. Form the input $`C^\circ`$ to the original graph $f$ and return

```math
 C^\circ=C+\sum_r(C'_r-C),\qquad
 f(a,C^\circ)+\sum_r q_r(C-C'_r).                                   \qquad (13)
```

At most one change is nonzero, and its correction is exact by (12). In particular the scalar equality holds also on ties. Each reference uses $`O_A(D)`$ maxima for absolute values, two maximum norms, the two scalar hinges and two clipping hinges per cell. The correction and the change of basis are affine. The old graph is present only once. The proof concerns nonuniform real coefficients and permits arbitrary fan-out.

## 2. Avoiding artificial ties inside the old calculation

We need the adjoint at the inner table to give the actual mixed gradient there. Substituting a lower-dimensional table into an arbitrary graph can create persistent ties whose two slots have different **inner** derivatives.

Consider all formal affine gaps $`A a+B C+c_0`$ of the old graph, over all branch substitutions. For every such gap with $`B\ne0`$ and each center avoid

```math
                         A+(B c_r)l_r=0.                              \qquad (14)
```

This excludes at most a proper affine hyperplane per gap, since $`l_r\ne0`$. On a full-dimensional cell of the new input, a nontrivial change in (13) uses just one center and $`\rho=l_r(a)\gt0`$. For $`H=0`$ the substituted gap cannot vanish identically by (14). For $`0\lt H\lt t`$, let $S$ be the clipped indices. For indices in $S$ we have $`C'_j=\rho c_j+\epsilon_jH`$ with fixed signs $`\epsilon_j`$. The remaining coordinates pass through. The unique largest absolute residual on a generic cell has index $`i\in S`$. The derivative of $H$ in that coordinate is $`\pm(P+2)`$, with all other mixed derivatives zero. Thus an identically vanishing substituted gap requires first $`B_j=0`$ off $S$ and then $`\sum_{j\in S}B_j\epsilon_j=0`$. The $H$ term disappears, again giving (14) if $`B\ne0`$. If $`B=0`$, the gap can persist only when already identically zero. The surfaces $`H=t\gt0`$ have empty interior by the nonzero residual slope of $`U+(P+1)t`$.

Consequently at generic probes the old graph is evaluated off its proper formal tie hyperplanes. Persistent inner ties have identical local slopes, so either fixed slot works there. These generic probe requirements can all be met by the common shift of [Section 2 of the experiment](collisions.md#2-a-family-of-crossed-prices). The result describes ordinary derivatives there. At the prescribed reference itself the next argument also works with any fixed branch choices for ties in the norm calculation and inner graph.

## 3. Individual signed payments

Fix a reference $r$. There $`C^\circ=\rho_r c_r`$ locally, independent of the mixed input. Thus **every** old gap has zero mixed baseline slope. For its own two clipping hinges per coordinate, $`H_r=0`$ with strictly negative hinge input. Both gap slopes are $`e_j^*`$ and both baseline bits are $`\mathbf 1_{\{d_j\gt0\}}`$. For every other center both clipping bits are the pass-through pair $`(1,0)`$.

At a generic probe let $`\gamma`$ be the true mixed gradient. It is also the gradient with respect to the inner mixed table by (12) and Section 2. The adjoint of $`C'_s`$ for **any** center $s$ is $`\gamma-q_s`$ by (13). If its table changes, this is zero. If it passes through, the coefficient of $`H_s`$ is zero because the two hinge bits are $`(1,0)`$ and the direct term is $`-H_s`$. Hence all the mixed norm and guard adjoints vanish. Nonmixed calculations have zero mixed baseline slopes.

For $`s\ne r`$ a clipping hinge has either zero adjoint or unchanged slot. For $`s=r`$, the two signed adjoints in coordinate $j$ are $`\gamma_j-q_{rj}`$ and its negative. When this difference is nonzero the slots are $`(1,0)`$. Exactly one slot then differs from the baseline. It is the first if the baseline residual is negative and the second otherwise. Its contribution, **including the sign of the slot change**, is

```math
                         (\gamma_j-q_{rj})e_j^*.                       \qquad (15)
```

The same designated hinge works if the difference is zero. This proves (10) and the individual assertion, including arbitrary reconvergence in the old graph. In particular no product of ranks over assignments, selectors and coordinates follows merely from observing large ranks on each price separation.

## 4. One set of labels for all the standard endpoint references

Here assume only $`M\le f\le F`$ everywhere, where $`M=\max(e_0,e_1)`$ in this section. Use the exact best **mode** value $`U_0(a)`$ with the mixed table set to zero. By the sorted private calculation in [paired-chains, Section 2](../paired-chains/control.md#2-the-graph-and-its-split), this costs $`O_A(D\log D)`$ even from raw prices. Take

```math
 t=\|C\|_\infty,\qquad H=[U_0+(E+2)t-M]_+,\qquad
 C'_j=-H+[C_j+H]_+-[C_j-H]_+ .
```

Return $`M+[f(a,C')-M]_+`$. This is identically $f$. Indeed if $`H\le t`$ then every mode before and after clipping scores at most $`U_0+Et\le M-t`$, so both scalar values equal $M$. Otherwise the table is unchanged. This wrapper preserves all prices of a supplied control too, including any failures. At suppressed probes choose the inactive slot of the final hinge on equality. This kills all inner adjoints even if clipping to zero creates artificial inner ties. At passing probes use generic derivatives as before.

At **any** generic reference with $`U_0+(E+2)t\lt M`$ and nonzero entries of $C$, all inner mixed slopes and the new last gap slope vanish. The preceding calculation yields (15) with $`q_r=0`$ and $`\gamma`$ the mixed gradient of $f$. Use one of two labels per cell according to the reference sign. These same $`2L`$ labels suffice simultaneously at every such reference, including the [parent baselines](../paired-chains/reuse.md#1-probes-from-one-base-price) with the mixed price scale taken sufficiently small at every tag. In particular the graph from [routing.md](routing.md) can be made to meet the exponential rank requirements of (4) in this concentrated form while still answering every tested crossing at counting cost.

[Signals.lean](Signals.lean) checks clipping, (12) given the two excess bounds, and the two individual signed payments in (15) including the vanishing guard coefficient. [reference.py](reference.py) exercises both transformations with two opposite signed evaluations of a small exact support. The disjoint neighborhoods, genericity argument and graph-wide accounting are on paper.

**Quantifier left open.** Section 1 permits any finite list fixed before redesign and pays for the list. Section 4 gives one specific open family. Neither permits a lower-bound proof to assume the adversary must use these references. A proof choosing references after the final graph could test whether the responses must spread somewhere else. The transformation also leaves the cost of producing the transmitted gradients in the old graph untouched. It gives no cheap all-price graph for (1) or for full correlation support.
