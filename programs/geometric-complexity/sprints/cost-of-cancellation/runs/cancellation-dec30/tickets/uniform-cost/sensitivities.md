# A deep gate with negative downstream influence

**Finding for compile.** In every polynomial-size scalar graph for the correlation support, all but an exponentially small fraction of the binary vertices have an open set of uniquely winning prices with the following property. **Every** compatible resolution of the comparisons, including fractional choices at ties, gives some maximum of height $`\Omega(n/\log n)`$ negative downstream influence. This holds simultaneously against any polynomial list of alternative polynomial-size exact graphs. The gate may change with the resolution, graph or price. This is a location and sign constraint. It gives no superpolynomial gate count.

## Which influence?

Fix one acyclic signed affine and binary maximum circuit with $`G\ge1`$ physical maxima, reusing each earlier value freely. Start with exact homogeneous computation of $`h_{C_n}`$ on all real prices. Remove biases as in the [audit](audit.md) if necessary. Use the [hinge notation](cubes.md#from-a-signed-graph) **without** the final extra hinge,

```math
z_i=v_i\cdot w+\sum_{j\lt i} A_{ij}r_j,\qquad r_i=\max(0,z_i),\qquad
h_{C_n}(w)=v_0\cdot w+\sum_i c_i r_i .
```

At each price let $`s_i`$ be one for $`z_i\gt0`$, zero for $`z_i\lt0`$, and **any** number in $`[0,1]`$ at zero. There is one choice per physical gate for all paths. Define the influence of the output of maximum $`i`$ by the formal backward rule

```math
\lambda_i=c_i+\sum_{j\gt i} A_{ji}s_j\lambda_j . \qquad (7)
```

Equivalently inject a unit perturbation **after** the maximum and propagate through the downstream graph, weighting its later maximum slots by $`s_j,1-s_j`$ in the orientation $`\max(a,b)=b+(a-b)_+`$. Indeed affine collection sums all paths between successive hinges, including bypasses. This also shows that swapping slots only relabels choices. Influence can be negative even at a gate with zero hinge output. This is a signed coefficient in a formal linearization, with no requirement that simultaneous perturbations of tied gates arise from an input perturbation. It does not assert a negative jump in the convex target.

Use the **original** maximum height from inputs and constants, counting the gate itself. For cutoff $`H\ge0`$ call heights at most $`H`$ low and all others high. The low set contains its ancestors, so order it first. Call a price good if **some** compatible choice has $`\lambda_i\ge0`$ at **all** high gates.

## The bound

Put $`\ell=\lceil\log_2(24nG)\rceil`$ and $`m=n-H\ell\ge1`$. The fraction of words whose **entire open winning cone** consists of good prices is at most

```math
(2G+1)(2/3)^{n-H(\ell+1)}. \qquad (8)
```

For instance $`H=\lfloor n/(2(\ell+1))\rfloor`$ gives $`(2G+1)(2/3)^{n/2}`$. At polynomial budget this forces negative influence strictly above that cutoff on some open part of almost every winning cone. With $`H=0`$, having some fully nonnegative resolution at every price requires $`2G+1\ge(3/2)^n`$. This allows signed edges and arbitrary cancellations that still pass the influence test.

### Proof by partial padding

Write $`S_i=\sum_{j\gt i}|A_{ji}|M_j`$ and $`L_i=|c_i|+S_i`$, working backwards. For high gates put $`q_i=0`$ and $`M_i=L_i`$. For low gates put $`q_i=1+L_i`$ and $`M_i=1+2L_i`$.

1. Take $`Q`$ from [the triangular inequalities](cubes.md#one-moving-facet-represents-a-scalar-circuit) on low gates only, with offsets $`q_i`$. On every feasible suffix its low widths lie in $`[1,M_i]`$ by induction. Its support is $`\sum_i q_i r_i`$ using only the original low graph and linear output. The empty prefix gives the origin. Its maximum depth is at most $`H`$ and it uses at most $`G`$ maxima.
2. Use the triangular inequalities on **all** gates with offsets $`q_i+c_i`$, and project by $`v_0+\sum_i t_i v_i`$ to define $`R`$. This uses $`2G`$ inequalities. Every feasible suffix has $`0\le t_i\le M_i`$ there. High widths might be negative on a suffix satisfying the later constraints, so some choices may have no extension. Low widths always lie in $`[1,M_i]`$ when the later constraints hold. The full feasible set is bounded. On every feasible point (3) gives the support upper bound $`h_{C_n}+h_Q`$.
3. At a good price put $`t_i=s_i\lambda_i`$ on high gates. Their widths are exactly $`\lambda_i\ge0`$ by (7). Thus the high suffix is feasible. Extend backwards at low gates, choosing upper for positive, lower for negative preactivation, either at ties. All terms of (3) vanish. If there is even one good price, $`R`$ is nonempty and satisfies $`R\subseteq C_n+Q`$. Every good price has equality. With no good price (8) is immediate.
4. Conversely, at equality take an optimizer. On high gates with positive width set $`s_i=t_i/U_i`$ and at zero width use any compatible choice. The equality test in (3) guarantees compatibility, and backward induction gives $`\lambda_i=U_i`$ there. Low choices may be arbitrary compatible ones. Thus good prices are exactly the contact set, closed by continuity. Each open cone covered by good prices has its closure covered as well. Each other open cone has a nonempty open subset of bad prices. Apply [(4)](cones.md#partial-agreement) with $`B=G`$ and $`b=2G`$.

At ties the existential quantifier over resolutions is important. For $`r_1=r_2=x_+`$ and $`r_3=(2r_1-2r_2)_+`$, the identically zero output $`-r_1+r_2+r_3`$ has a fully nonnegative resolution only with $`s_3=1/2`$. Requiring arbitrary formal masks is also stronger. With $`r_1=x_+`$, $`r_2=(r_1+y)_+`$, $`r_3=(r_1-y)_+`$ the value $`-r_1+r_2+r_3=\max(0,x,|y|)`$ permits nonnegative influence everywhere. The formal choice $`s_2=s_3=0`$ gives $`\lambda_1=-1`$, yet both slots cannot be strictly off. These examples are tested in [checks.py](checks.py).

### Simultaneous redesign and approximation

For a finite list, take the binary maximum of the outputs of disjoint copies. Use for $`G`$ the sum of the graph budgets plus one fewer than the list length. All heights inside the copies are unchanged. At a tie across identical outputs one can select any one graph with weight one, all others with weight zero. The added maxima then have nonnegative influence, as do all gates of unselected copies. Thus if even one copy is good the combined graph is good. The bad open sets from (8) for this particular combination are simultaneous for **all** copies. This does not choose prices before an unbounded family of redesigns.

For biased graphs with any fixed finite absolute error on all real inputs, apply the result to their homogeneous limits first. At a bad direction $`w`$, every nonzero limiting slot difference fixes the actual sign at $`tw`$ for all sufficiently large $`t`$, since the normalized differences converge. Every actual resolution then remains compatible with the limiting signs, with the same backward coefficients. Thus the conclusion holds on sufficiently distant portions of those rays in the original graphs. For an open region at finite distance take a smaller open set where the finitely many limiting signs are fixed, including zeros on whole cells. On a compact neighborhood inside that region, nonzero differences have uniform margin. Normalized values converge uniformly there by finite affine and maximum composition. No magnitude bound independent of arbitrary biases is implied.

### Drawing a single price

On the representation-independent hierarchical prices of [(6)](cones.md#a-price-distribution-with-a-different-guarantee), the probability that some compatible resolution has nonnegative influences above $`H`$ for arbitrarily small scales is at most $`2GH/(K+1)+(2G+1)(2/3)^m`$, using the register length for that $`K`$. For example $`K=12n^2G`$, $`\ell=\lceil\log_2(2nK)\rceil`$, $`H=\lfloor n/(2\ell)\rfloor`$ give failure probability for forcing negativity at most $`1/(6n)+(2G+1)(2/3)^{n/2}`$. This statement uses exact homogeneous graphs. In the biased case one first takes the homogeneous limit, with a separate large radial scale for actual signs. The distribution provides no bit bound on either limiting process.

## What this changes

[The earlier depth review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) charges the depth of a graph for a supplied negative support. Here the shallow negative support is built from a prefix of **the scalar graph itself**, and the partial positive lift need only touch on the prices in question. This gives the signed path directly on the original graph, without asserting a shallow network for an arbitrary lift. A graph with an arbitrarily deep tail of nonnegative influences cannot use that tail alone to meet the depth requirement.

[Gagneux, Massias, Soubies and Gribonval, v2, Proposition 6.3](https://arxiv.org/pdf/2501.03017v2#page=12) ([journal](https://doi.org/10.1007/s10851-025-01253-x)) already use downstream path weights times activations. Their necessary nonnegativity for convexity concerns isolated neurons on the corresponding switching tests. Equation (8) concerns all gates on *open* price sets and permits ties. It neither contradicts their test nor counts different physical gates across cones. The same long ancestor chain could be charged on many cones. A lower bound against every polynomial size still needs control of such reuse or another size obstruction. This is an author derivation, independent of V3 and V4. Only the [application to uniform pairs](audit.md) takes an external compilation premise.
