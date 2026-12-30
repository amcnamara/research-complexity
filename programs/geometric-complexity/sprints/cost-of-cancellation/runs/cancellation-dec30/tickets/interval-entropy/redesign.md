# A separation that survives minimum redesign

On [the binary hull (8)](paths.md) fix the linear price map (9), the paired options of (11) and the literal columns in [the interval test](boundary.md). For any minimum signed graph, consider its homogeneous limit, any topological order, any compatible continuations and any partition into consecutive intervals of lengths at most $`k`$. Put $`h_E`$ for the joint entropy in bits of the ternary signs on the union of any subfamily spanning the off-column sums.

**Theorem.** Uniformly over these choices, for $`1\le k\le 2p`$,

```math
 h_E\ \ge\ \left(1-O\left(\frac{k}{q}\right)\right)a\log_2(q+1).
                                                                            \qquad (12)
```

For **arbitrary** groups of at most eight gates, on each such minimum graph there is a spanning choice of cost $`O(a)`$ bits. On the displayed left-to-right graph the cost is zero. Thus increasing the permitted interval length even to $`o(q)`$ still leaves essentially full position information as $`q`$ grows. This is a lower bound on the cost of a basis, with a cubic-size control for balanced $`t=p=q`$. It does not exhibit a small graph for the correlation support.

## How a minimum graph can change the elimination order

We need more than a lower bound by dimension. Use [the first-comparison lemma (13)–(14)](../aligned-columns/prefix.md) at `f3b947c9fa4466bb130342dbd6fb838bc00831b8`. For a stable-set hull in dimension $`d`$, any graph using $`d`$ maxima has invertible raw matrix $`L`$. Every prescribed strict gap word occurs by taking $`w=L^{-1}(s-N[s]_+)`$. Every endpoint vertex determines its adjoint uniquely by $`p_{\rm vert}=l+L^\top\delta`$. These properties hold at each step after deleting a first comparison. Orienting and positively scaling a gap only permutes or reciprocally rescales its two residual products, leaving the whole-gate sum unchanged. Reversing a hinge uses $`[-s]_+=[s]_+-s`$. Rank and entropy conclusions below use the same orientation at all orders.

By the cited lemma, normalized first comparisons have just two forms. Write $`p_{\rm vert}`$ as $`v`$ here. On setting the first bit to zero the suffix is a minimum graph for the induced graph after deleting vertex $`i`$. The coefficient $`r_1=c_1+\sum_{j\gt1}N_{j1}\delta_j`$ before that bit and the projected vertex in the suffix are as follows.

* **Simplicial deletion.** The neighbors of $`i`$ form a clique. Read price $`w_i`$. The suffix drops membership of $`i`$ with all others unchanged. Then $`r_1=1-\sum_{h\sim i}v_h`$, and $`\delta_1=v_i`$.
* **True twins.** Vertices $`i,h`$ have equal closed neighborhoods. Read $`w_i-w_h`$. The suffix replaces membership of $`h`$ by $`v_i+v_h`$ and drops $`i`$. Here $`r_1=v_i+v_h`$, and $`\delta_1=v_i`$.

For clarity, the translation in the cited proof is by $`e_i`$ or $`e_i-e_h`$ from the zero layer. Its image indicator on that layer is exactly the availability of $`i`$ or membership of $`h`$, respectively. The two words at fixed later bits have the same $`r_1`$. This gives the formulas on both layers. They also force the actual forward substitution. Write $`r_1=\gamma+b^\top v_{\rm suffix}`$ using the indicated suffix coordinates. Then

```math
 N_{j1}=L_{j,\mathrm{suffix}}\,b\quad(j\gt1),
 \qquad c_1=\gamma+l_{\mathrm{suffix}}^\top b .
                                                                            \qquad (13)
```

Indeed compare coefficients in the later adjoints, which affinely span by the invertible later raw matrix and full-dimensional deletion hull. All later raw rows and the output row omit $`i`$ by the zero-layer argument. Hence the later gates are evaluated at the remaining prices plus $`b`$ times the first positive part. In the first case subtract that part from every neighbor. In the second add it to the surviving twin's price. These identities are exact at ties. They apply recursively in any topological order, as substitutions evaluate the same suffix functions with updated prices and project each endpoint as indicated. The twin step is also a valid construction, since either member can replace the other in any stable set using one of them.

## Regular comparisons

During this elimination keep the original names of surviving vertices. Edges among them are unchanged. We will set aside at most $`B=O(a)`$ comparisons. The bounds are deterministic and independent of the order positions.

1. Set aside options and the final two path vertices of every path. Also, separately for each bank, when at most $`2t+1`$ paths in that bank remain nonempty, set aside their remaining vertices. This costs at most $`2tq+8tq+2(2t+1)(4p-1)`$ comparisons. Until that time every surviving option in the bank meets at least two nonempty paths there, since at most $`2t`$ paths omit it in the first run. An option therefore cannot be simplicial or a twin of any vertex except another option in its bank. Every original option of this bank is still represented, possibly by a twin merge. The merged options have identical adjacency to the remaining path vertices.
2. In this phase an interior path vertex has two nonadjacent path neighbors. No two vertices in a path with at least three vertices are true twins, nor can they be twins of a path vertex elsewhere. Thus the path can only shrink from its two ends while it has at least three vertices. A regular data gap is its original price. Indeed earlier adjacent path deletions at a data vertex can only have removed negative spacers, which stay negative under subtraction. No neighboring option has been deleted except by option merges. All regular spacers are strictly negative, hence their whole contributions are zero.
3. For complements, set aside any surviving complement adjacent to an option that is about to be deleted other than by a merge into another option. There is at most one such complement per option. Two complements are nonadjacent, and neither is adjacent to a nonoption that could serve as a twin of the option. Also set aside a complement itself deleted by merging it into an option. This latter event can happen at most once per option **between option mergers**. A twin complement would preclude any other adjacent complement at that time. Deleting vertices cannot create edges. In particular $`4tq`$ additional exceptions suffice. All other complements read their original prices, and every original option adjacent to one is represented by a surviving option with the same adjacency until the complement is deleted.

For a regular data vertex the only other possible remaining neighbor outside the clique is a spacer with zero membership at each test. At the through and before endpoints, the neighbors in the clique therefore test exactly the original footprint. The same reasoning applies to regular complements, which have no other neighbors. In particular it is immaterial if a distant vertex of the losing bank was forced or merged. For bank $`\sigma`$, the difference of the two pre-bit coefficients at a regular gate is $`-\sigma W_{sb}`$, with $`J-W_{sb}`$ used for a complement. The difference of the adjoints is this same vector times $`\eta_r(v)`$ by (13) and the strict signs. Writing $`L_g(u)`$ for the derivative of the **test price** at the gate, the uncontracted whole contribution at a regular data gate is

```math
 K_g(v,u)=-\sigma(\eta_r(u)-\eta_r(v))\,
       \mathrm{vec}(W_{sb}) L_g(u).                                      \qquad (14)
```

For a regular complement replace $`W_{sb}`$ by $`J-W_{sb}`$ and use the derivative of its own price. Formula (14) follows from the whole-gate identity before (1), since the gap slope is $`L_g(u)`$ and the hinge slope is $`\eta_r(u)L_g(u)`$. This argument used actual endpoints. Arbitrary formal endpoint substitutions could invalidate it.

## Projecting to a single threshold

For each $`r=(i,l,j)`$ use two grid points $`u,v`$ with all other positions zero and $`u_{il}=j-1`$, $`v_{il}=j`$. For any joint matrix take half its array block at $`(v,u)`$ minus half its block at $`(u,v)`$ and retain the off-column entries. Denote this linear operation by $`\Phi_r`$. This uses both orientations of an **actual** neighboring pair on one table. Other thresholds do not change. Also the derivative row of $`m_r`$ is $`E_{lj}/2`$ at $`u`$ and $`-E_{lj}/2`$ at $`v`$, in matrix notation. Hence by (14) all regular complements vanish in every projection. Each regular data gate contributes only to its own $`r`$.

Use the prescribed positive left probes $`x,y`$ for input and output. Write $`U=P_s^\top y`$, $`V=R^\top x`$, $`Y=y_i e_j`$ and $`X_*=x_l e_j`$. Then

```math
 \Phi_r(K_g)=\beta_\sigma(-1)^{b+c}
      \mathrm{Off}\big((U+bY)(V+cX_*)^\top\big) .                        \qquad (15)
```

Here $`U,V`$ are strictly positive. The three off-column matrices obtained from $`UV^\top,YV^\top,UX_*^\top`$ are independent. Test first an off-diagonal position avoiding row and column $`j`$, then row $`j`$, then column $`j`$. The fourth product $`YX_*^\top`$ is diagonal.

Consequently for a subset of the eight data gates at $`r`$ with both banks regular, its projected sum vanishes **only** if in each bank the subset contains all four gates or none. Indeed put $`w_{bc}`$ equal to the sum of the $`\beta_\sigma`$ included at $`(b,c)`$. The three coefficients must satisfy

```math
 w_{00}-w_{01}-w_{10}+w_{11}=0,\qquad
 w_{11}-w_{10}=0,\qquad w_{11}-w_{01}=0.
```

All four weights are equal. The possible weights $`0,1/4,3/4,1`$ distinguish the four subsets of banks.

## Counting what a basis can miss

Ignore first any threshold with an exceptional data gate, losing at most $`B`$ thresholds. In the path for bank $`+`$ and $`c=0`$ at a fixed destination $`s`$, the two copies of $`l`$ are $`2p`$ steps apart in path order. If both are in one interval of at most $`k\le 2p`$ gates, they cannot have been removed from the same end, even if the other paths are interleaved. The earlier path position must have been removed from the left and the later one from the right. On the labels with such a pair, the interval indices of left removals are nondecreasing with $`l`$, those of right removals nonincreasing. If equal at two labels, the common indices are identical. Thus **all** such pairs occupy a single interval, with at most $`\lfloor k/2\rfloor`$ pairs per destination.

Discard also these at most $`tq\lfloor k/2\rfloor`$ thresholds. Every other threshold has a nonzero projected regular sum in at least one interval. In fact the interval containing its first data vertex on the indicated path misses its second, so (15) applies.

Take any spanning subfamily and consider among the remaining thresholds the set $`M_0`$ with no data gate in the subfamily. Project to all $`\Phi_r`$ for $`r\in M_0`$ together. In each selected interval only the exceptions can contribute there. The projected sums of **every** interval therefore belong to the span of the projected exceptions, of dimension at most $`B`$. This is still true on subtracting each interval's exceptional terms. These regular sums have at most $`k`$ nonzero threshold coordinates apiece. Some $`B`$ or fewer of them span all the regular sums. Their supports cover $`M_0`$, so $`|M_0|\le kB`$. This step allows an exceptional gate to affect all thresholds at once. [Missing.lean](Missing.lean) verifies the support bound `sparseCover` for vector-valued coordinates and the order comparison `sameBlock`.

Thus the selected signs directly give the threshold bits at all but at most

```math
 M=(1+k)B+tq\lfloor k/2\rfloor=O(ka)                                    \qquad (16)
```

positions of the threshold table. For one coordinate $`u_{il}`$ with $`d_{il}`$ missing thresholds, the known bits partition its $`q+1`$ values into consecutive intervals. A nonsingleton interval of size $`b`$ contains $`b-1`$ missing thresholds and $`b\le2(b-1)`$. Under the uniform distribution the conditional entropy given the known bits is at most $`2d_{il}\log_2(q+1)/(q+1)`$. Sum these upper bounds, using conditioning and the chain rule, to get

```math
 H(u\mid\text{selected signs})\ \le\ \frac{2M}{q+1}\log_2(q+1).
```

This proves (12) without any independence assumption on the gate signs. It applies to any topological order of any dimension-minimum signed redesign of the fixed hull. The linear map of prices, observed endpoints and uniform grid remain fixed.

## Why arbitrary grouping is different

For a threshold with eight regular data gates, add all eight terms (14) **on the entire table**, before the projections. The two banks remove the derivative of the common margin. The remaining alternating sum from (10) is exactly a matched-column map times the bit difference, with no off-column entry. Regular complements paired at opposite signs cancel identically. Regular spacers contribute zero. Put each exceptional gate and every member of a group spoiled by an exception into singleton groups. There are $`O(B)`$ such labels and their off-column sums span everything, so their signs cost $`O(a)`$ bits.

In the left-to-right construction with all paths and complements removed before the clique there are no spoiled data, spacer or complement terms. Every remaining option price at the test is the same strictly positive number by (10). The first clique gap is strictly positive on all orders, so its adjoint equals its pre-bit coefficient at each endpoint, even if the two endpoints give different values. Later clique gaps vanish throughout the box. Their contributions are zero as well. A basis for the arbitrary grouping is empty.

The high information in (12) therefore survives the optimization over consecutive groups, while arbitrary groups on the same labels permit a low-information basis. It would be incorrect to infer low interval entropy merely from low entropy for an unrestricted grouping. Budget and target still matter. The hull has many more coordinates than the original correlation hull, and the price map tests only the prescribed comparisons.

## Verification boundary

[projection.py](projection.py) checks both orientations at each of the 27 thresholds for $`p=t=q=3`$ and every subset of its eight data gates, for $`6{,}912`$ tests of (15). It also checks the opposite deletion order of the close pairs over all $`1{,}024`$ end-removal orders of the 11-vertex path with $`k=6`$. [Missing.lean](Missing.lean) verifies the two local deductions indicated above. The elimination classification, application to the projected gates and entropy estimates are hand proofs.
