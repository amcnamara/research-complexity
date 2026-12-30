# Reusing a tied comparison can force a separate upstream maximum

**REUSE · signed · author result for the actual scalar support.** For $`n=2m\ge6`$ take two ordered-prefix faces that exchange selectors and payload. At a generic price exposing each face, mark $`r=m(m+1)-1`$ original tied maxima as below. The graph can have arbitrary signed affine gates, depth and reuse. If $c$ marks coincide, at least

```math
(c-m+1)_+
```

distinct **other** physical maxima must supply changes to shared comparisons along separate paths. For a prefix and a conflict with the same selectors, the corresponding number is $`(c-r+h)_+`$, where $h$ counts forbidden payload pairs. No tractability of the conflict graph is assumed. These are structural bounds on two restrictions of one scalar graph. The paths may be short.

The statement distinguishes two marking conventions. With all ties retained, the suppliers have **opposite strict outcomes**. For marks that individually survive simplification, suppliers can also be tied gates fixed to incompatible slots during simplification. Paths have disjoint maximum IDs up to the final comparison inputs. Including the receiving gate itself gives congestion at most two. No copy of a gate earns a second unit of work.

[The matching star](contacts.md) attains the first bound with all $r$ marks shared and the $`m^2`$ paths only one edge long. It agrees with the target on open neighborhoods of the selected prices. [The polygon](chain.md) addresses a different objection, the possibility of forcing high minimum depth separately at every center.

## A two-price statement

Fix any scalar circuit computing the support of a real polytope on all real prices. A uniform finite absolute error is allowed by taking the homogeneous limit first, as in [the control](chain.md#lower-bounds-and-the-limit-on-charging-paths). Statements about ties then apply to that limit. No uniformity or coefficient-length restriction is imposed. The only charged operations are physical binary maxima.

For a face $F$ put $`W_F=\mathrm{span}(F-F)`$. Expose $F$ and another face $H$ at two prices fixed for this graph. Take full ambient directional derivatives. Each affine operation drops its bias and each maximum retains all winning slots. This computes $`h_F`$ or $`h_H`$ on arbitrary real directions since a strict base gap persists for sufficiently small positive steps along each ray. No common step size is needed. The derivative keeps the same original ID at all consumers.

Choose one convention.

* **Full.** Leave all tied comparisons free, including any that later become irrelevant.
* **Pruned.** On each derivative independently, fix some tied maxima to one slot so the derivative still computes its required scalar on every direction. Choose an inclusion-minimal remaining set. Such a choice exists by finiteness. Every remaining comparison is necessary against either fixed-slot substitution in that graph. This is a proof device, with no claim of efficient testing or unrestricted minimality.

Each gate now has one allowed bit or both in each derivative. Resolve both graphs by bits $`\alpha,\beta`$ agreeing wherever possible. Let $S$ be the IDs where they disagree. Both slots are fixed to opposite choices there, so no ID in $S$ is free in either derivative. A completion need not describe one realizable perturbation.

Substitute the selected linear slots topologically. In the first derivative let $`a_j^\alpha`$ be the linear row of slot one minus slot zero at maximum $j$, before selecting its own bit. From the free IDs mark in order those whose rows increase the span. Call this set $I$ and its span $`L_F`$. Similarly obtain $J$ and $`L_H`$. The pivot IDs within each derivative are invariant under changes of its free bits. Indeed such a change affects a later row by a linear combination of earlier free comparison rows, by triangular substitution. Thus each initial span is unchanged.

**Rank of the marks.** Always $`W_F\subseteq L_F`$. For a direction annihilating every marked row, induction shows that on this direction and its negative all free comparisons tie and their outputs equal the selected linear values. Hence $`h_F(v)+h_F(-v)=0`$, so the direction annihilates $`F-F`$. This proves the inclusion. The same holds for $H$.

For equality choose the base price in the relative interior of the normal cone, avoiding the finitely many proper hyperplanes on its span from every formal completion of the homogeneous circuit. This is possible arbitrarily near the specified exposing price within the same relative interior. The span is $`W_F^\perp`$ since equalities on the face are accompanied only by strict gaps to finitely many outside vertices there. Every tied row of every compatible completion must vanish on this span. This gives $`L_F=W_F`$, and similarly for $H$. For biased exact circuits one can first homogenize or use proper affine zero sets instead. At the prescribed central prices keep the measured mark counts even if extra dimensions occur.

**Linkage.** Set

```math
q=\big(\dim(W_F+W_H)-|I\cup J|\big)_+ . \qquad (1)
```

There are at least $q$ paths from distinct IDs in $S$ to the comparison inputs of distinct IDs in $`I\cap J`$, disjoint in their maximum IDs before the receivers. In particular $`G\ge |I\cup J|+q`$. At generic prices $`q=(|I\cap J|-\dim(W_F\cap W_H))_+`$. At special prices subtract also the two excesses $`|I|-\dim W_F`$ and $`|J|-\dim W_H`$ inside the positive part.

## Proof with all bypass wires

Write each slot as a direct input row plus coefficients $`c_{ji}^b`$ on earlier maxima $i$, for slot $b$ at $j$. Only affine chains were contracted. For the two linear resolutions write $`\Delta_j`$ for the difference of the resulting output rows of maximum $j$. Adding and subtracting the value of slot $`\beta_j`$ in the first resolution gives

```math
\begin{aligned}
\Delta_j &= (\alpha_j-\beta_j)a_j^\alpha + \sum_{i\lt j}c_{ji}^{\beta_j}\Delta_i,\\[0pt]
a_j^\alpha-a_j^\beta &= \sum_{i\lt j}(c_{ji}^1-c_{ji}^0)\Delta_i .
\end{aligned}
```

Raw inputs, including direct late wires, cancel in the second line and in the propagation term of the first. The first line's source term vanishes outside $S$. All coefficients may be signed.

Choose one marked row per ID in $`I\cup J`$. Together with the row differences at common marks they span $`L_F+L_H`$. Therefore those differences have rank at least $q$. They factor through the transfer matrix from the first line's sources to the second line's readings. Form this matrix with a private input stub at each $`s\in S`$ feeding vertex $s$ with weight one, weighted propagation edges given by the first line, and a terminal at each common mark fed by the second line. These stubs and terminals only describe the rank proof. The matrix entries are sums of products of edge weights on paths, by induction.

A nonzero minor of order $q$ supplies $q$ vertex-disjoint paths in this auxiliary graph. Expand the determinant. Among intersecting families choose the first multiply visited vertex in a fixed topological order and the first two start indices meeting there. Exchange their tails. The weight product is preserved and the permutation sign reverses, with the same vertex and pair selected on repetition. This proves the needed direction of the Lindström path identity even with negative coefficients. There is no reliance on generic edge weights or the converse.

Every nonzero edge lifts to an original wire or a path through affine gates alone. Drop the input stubs. A terminal at $j$ records an incoming path to the actual comparison at $j$. Before identifying it with that physical gate the paths use disjoint maximum IDs. After identification a receiver may also carry another path's signal, so charge that ID only once. For instance in $`\max(u,v)`$ the tested difference $`v-u`$ and the forwarded slot $u$ can carry independent changes. Treating the test and output as one scalar cut would be unjustified. If fully disjoint paths are wanted, keep at least half. Orient a collision from the path ending at a gate to the one passing through it. Outdegree is at most one, and final gate indices increase strictly along these arrows. The underlying graph is a forest, so one color class suffices.

This argument certifies a dependency in the physical graph. The formal resolutions do not assert that all the paths transmit nonzero derivatives on one simultaneous open activation cell.

## Two almost transverse prefix faces

Use the [ordered-prefix construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Write $Y$ for $m$ selectors and $X$ for $m$ payload labels, numbered from one within each set. At the prefix price a word with selector count $u$ and payload size $s$ scores

```math
P(1-(u-1)^2)+s^2-\sum_{i,j}(2a_i(j)-1)y_ix_j,\qquad P=m^2+1.
```

The maximum $P$ requires one selector and exactly a prefix of its order, since the least possible sum of $s$ distinct positive odd positions is $`s^2`$. Include every prefix length from zero to $m$. This gives $`m(m+1)`$ winners.

For $F$ order row $i$ by putting $i$ first and the other payload labels in increasing order. For $H$ exchange $X,Y$ and use the same prescription **except** in row two, where the first two tail entries $1,3$ are exchanged. Put $`D=2m^2+m`$. Then

```math
\dim W_F=\dim W_H=r=m(m+1)-1,\quad
\dim(W_F\cap W_H)=m-1,\quad
\dim(W_F+W_H)=D-1. \qquad (2)
```

Indeed, use row-start differences and successive prefix increments. Each increment has a private mixed coordinate $`y_ix_j`$, adds the payload single $`x_j`$, and adds the pairs of $`x_j`$ with its predecessors. The start differences span the zero-sum selector singles. This proves the individual dimensions.

Write $`Z_{ij}`$ for the mixed array of a vector in both spaces. Its two single arrays must be the row and column sums of $Z$, forcing total sum zero. All within-side pairs must vanish because each side serves as selectors once. Conversely those conditions suffice by the same increment expansions.

For $`j\lt k`$ the payload pair $`x_jx_k`$ in $F$ has coefficient $`\sum_{i\ne k}Z_{ik}+Z_{kj}`$. Only row $k$ puts $k$ before $j$. Define $`a_k=-\sum_{i\ne k}Z_{ik}`$ and $`b_k=-\sum_{i\ne k}Z_{ki}`$. Thus $`Z_{kj}=a_k`$. By transposition $`Z_{jk}=b_k`$ except that the swap in row two of $H$ changes the coefficient of $`y_1y_3`$ by $`Z_{12}-Z_{32}`$, giving

```math
Z_{13}=b_3+a_3-b_2 .
```

Descend from $m$ to $4$. Once all larger indices vanish the defining equations are $`a_k+(k-1)b_k=b_k+(k-1)a_k=0`$, hence both are zero. The remaining equations are

```math
\begin{aligned}
a_3+2b_3+a_3-b_2&=0,& b_3+2a_3&=0,\\[0pt]
a_2+b_2+a_3&=0,& b_2+a_2+b_3&=0 .
\end{aligned}
```

These force all four variables to vanish. Exactly the zero-sum diagonal arrays remain, proving (2). With **no** swap, $`Z_{21}=1,Z_{12}=-1`$ and all other entries zero give an extra common direction. This defeated the first symmetric version.

It follows from (1) that if all $r$ marks are common at generic prices, the circuit must supply $`m^2`$ other gates with incompatible fixed choices. Any earlier path cut has to account for the separate transfer channels up to the comparison inputs. A proof charging length still needs a lower bound on the number of physical maxima *before* those inputs.

## Prefix against a conflict, including arbitrary internal graphs

Keep $Y$ as selectors and use the [conflict price](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. Let $U$ be the full maximizing face, before projecting. Write $`c_0=\binom m2`$. For $h$ forbidden payload pairs it has dimension $`D-c_0-h`$. Indeed the origin, all singleton words and each allowed two-letter word win, and forbidden coordinates vanish. The projection of $`W_F`$ to the forbidden payload pairs has rank $h$. For all $`c_0`$ payload pairs at once the rows $`\sum_{i\ne k}Z_{ik}+Z_{kj}`$ are independent. Restrict to strictly lower triangular arrays. Descending in $k$, each equation determines the single variable $`Z_{kj}`$ once larger row indices are known. So every subset of rows is independent.

Consequently $`\dim(W_F+W_U)=D-c_0`$ and $`\dim(W_F\cap W_U)=r-h`$. Equation (1) requires $`(c-r+h)_+`$ paths at generic prices. If all prefix marks recur, even the inter-block conflicts alone require $`\binom g2 b^2`$ upstream suppliers for $g$ blocks of $b$ payload labels. This is quadratic when the blocks cover a constant fraction with $`g\ge2`$. Interchanging roles gives the corresponding statement for the other orientation by using its own selector set. This proof uses no nonnegative-rank or graph-hardness premise. A projection that forgets singles and within-payload coordinates also forgets part of the argument.

## What is and is not charged

The rank bound survives an arbitrary redesign computing the specified scalar. It gives $q$ **distinct original maxima** separate from the marked sets, even if all earlier work was shared, and separate paths up to the receiving comparisons. It does not add the counts from different pairs of prices. In particular, $`\dim(W_F+W_H)\le D`$ for each pair. Neither the depth of a supplied negative support nor the number of nominal restrictions forces long separate paths here. See [the stress test](contacts.md) for the exact short-path obstruction and [the source comparison](sources.md) for coverage.

[Switch.lean](Switch.lean) proves the scalar resolution identity, elimination of the high and exceptional rows and the final overlap arithmetic under the supplied rank inequality. [slots.py](slots.py) tests (2), the conflict ranks and the actual winner sets. The generic-price, transfer-matrix and combinatorial arguments above are human proofs.
