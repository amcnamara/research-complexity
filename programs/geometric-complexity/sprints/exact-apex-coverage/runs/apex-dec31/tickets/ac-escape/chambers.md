# One physical comparison for prescribed dominance chambers

**Decision on signed reuse.** Simultaneous coverage of every order and sign with at most one weak coordinate is necessary for coverage and insufficient to force even superquadratic cost. A single last maximum can be the **only** witness, with a primitive jump, on every tested generic wall. Two interacting weak coordinates suffice for an open miss. Allowing every weak pair is still quadratic. The obstruction below concerns which prices are tested. It leaves unrestricted $`L(k)`$ open.

Use the [sprint model](../../../../SPRINT.md) at revision `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. Write $`u_i`$ for singleton prices, $`b_{ij}=b_{ji}`$ for pair prices and $`t^+=\max(t,0)`$, $`t^-=(-t)^+`$. A single fixed DAG of binary additions and maxima has inputs $`(a,u,b)`$ and zero. All gates count once, with arbitrary reuse and depth. Test every wire, including unused ones. There is no output requirement, randomness or tolerance.

## Exact restriction and bound

Set $`D_i=\max(u_i-R_i,-u_i-L_i)`$. The opening test took $`R_i=L_i=\sum_{j\ne i}|b_{ij}|`$. The proof also works with the stronger test

```math
 R_i=\sum_{j\ne i} b_{ij}^-,\qquad L_i=\sum_{j\ne i} b_{ij}^+ .
```

Fix one convention for the graph. Write $`W=\{i:D_i\lt0\}`$ for the weak set. In the stronger test, outside $W$ and away from equality, the interval of one-bit score differences $`[u_i-R_i,u_i+L_i]`$ excludes zero. This is invariant under complementing any subset of bits. Indeed the possible differences are permuted, with their signs reversed when the bit itself is complemented. Both conventions imply that on an open apex wall indexed by $x$, each $`i\notin W`$ with $`D_i\gt0`$ has $`x_i=1`$ for $`u_i\gt0`$ and $`x_i=0`$ otherwise, by comparing just the two endpoints of the corresponding cube edge.

**Claim.** For any nonempty predetermined family $`\mathcal F`$ of proper subsets of the coordinates, one graph of cost

```math
 O\!\left(k^2+\sum_{S\in\mathcal F}2^{|S|}(1+|S|)^2\right) \qquad (1)
```

has a nonpoint maximizing face on a generic open apex wall **if and only if** $`W\in\mathcal F`$. Its only such gate is the last maximum. The segment there has endpoint difference $`\pm(e-c_x)`$. The graph includes the comparisons defining the signs and $`D_i^+`$, so no equality $`D_i=0`$ is generic. Every strict patch of a wall retains a relatively open dense generic subset, since only finitely many proper hyperplanes are removed. In particular the choice of graph cannot hide a missing open patch by declaring it exceptional.

This also gives simultaneous contact at limits of the tested generic patches. The set of prices exposing a nonpoint face at the last gate is closed, being a finite union of ties at the top between distinct vertices. For any fixed incident label a subsequence even keeps the same pair of endpoints. This observation says nothing about patches outside that closure.

## Slopes on one wall

Use a pair of physical support wires $`(A,B)`$ as notation for the formal difference $`A-B`$. Addition is componentwise, negation swaps components, and taking the positive part gives $`(\max(A,B),B)`$. Thus minima, maxima and absolute values of formal differences take constant cost. Integer scaling uses repeated addition and doubling. These are sign conventions on actual wires. No subtraction gate or extra input is used.

At a generic point of $`a=p(x)^\top y`$, all wires using only $y$ expose points, since any nonzero difference of their vertices has first coordinate zero. When the two components expose points, let $g$ denote the difference of their integral slopes. Restriction to this wall sends $g$ to

```math
 \pi_x(g)=g_y+g_a p(x).
```

Its kernel is the line through $`H_x=e-c_x`$. When taking a positive part, if $`\pi_x(g)\ne0`$, the comparison must be strict. Otherwise its maximizing face would be the segment between the two exposed points, with a forbidden vertex difference. If $`g=\pm H_x`$, the comparison is tied by homogeneity and the segment is primitive. This reasoning uses the actual physical maximum in the pair representation.

In particular include positive parts of the raw prices $`u_i,b_{ij}`$, both branches of each $`D_i`$ compared by a maximum, and $`D_i^+`$. These comparisons are strict at generic points. The branches of $`D_i`$ have different singleton slopes, and the selected branch has singleton slope $`\pm1`$ at $i$.

## The chamber comparisons

For each $`S\in\mathcal F`$ use every binary marking $`s\in\{0,1\}^S`$. The following forms describe differences of slopes before the final comparison. Define $`F_{S,s}`$ by adding the following contributions.

* A singleton contributes $`u_i^+`$ outside $S$ and $`s_i u_i`$ inside.
* For an edge $ij$ start two minima with $`b_{ij}^+`$ and $`b_{ij}^-`$ respectively. Each endpoint $`i\notin S`$ adds $`(u_i+b_{ij}^+)^+`$ to the list of arguments of the first minimum and $`u_i^+`$ to the second. An endpoint in $S$ marked zero makes both minima zero. An endpoint marked one imposes no constraint. The edge contributes the first minimum minus the second.

When $`S=W`$, a positive strong endpoint leaves both minima unchanged, since $`u_i\gt R_i\ge b_{ij}^-`$. A negative strong endpoint kills both, since $`-u_i\gt L_i\ge b_{ij}^+`$. Consequently at the marking $`s=x|_S`$ the local slope of $`F_{S,s}`$ is exactly $`p(x)`$. This argument concerns the specified wall. The graph includes all markings without choosing among them.

Use the common penalty and the formal residual

```math
 \begin{aligned}
 G_S &= \sum_{i\in S}D_i^+ + \sum_{i\notin S}(-D_i)^+,\\[0pt]
 r_{S,s} &= a-F_{S,s}-(2k+3)G_S .
 \end{aligned}
```

For the moment form only the pairs representing $`r_{S,s}`$, with no positive part applied to them. Every maximum so far is independent of $a$. Write $`v_{S,s}=\pi_x(\nabla r_{S,s})`$. The following two facts do the separation work.

1. **Different sets.** Each singleton slope of $`F_{S,s}`$ has magnitude at most $k$. At most one of the two minima per incident edge can contribute, and its singleton derivative has magnitude at most one. The singleton slope of $`G_S`$ is zero off $`S\triangle W`$ and has magnitude one on it. Hence $`|(v_{S,s})_i|\gt k+1`$ holds exactly on $`S\triangle W`$. Different sets have different absolute singleton profiles.
2. **Same set.** At $`i\in S`$ the singleton slope of $`F_{S,s}`$ is exactly $`s_i`$ because the edge terms never use $`u_i`$. Two markings differing at $i$ give integer entries of $v$ differing by one there. They cannot have equal absolute value.

Thus no two projected slopes agree up to sign. The only possible zero projection is for $`S=W`$ and $`s=x|_S`$, and for that label the full difference of slopes is $`H_x`$. If $`W\notin\mathcal F`$ there is no zero projection.

## Why earlier maxima stay silent

Combine disjoint groups of residuals by any binary tree with the following operation on pairs of formal differences.

```math
 T(U,V)=(U+V)^+-(U-V)^+-V .
```

At a generic wall point each child has point components, and locally equals a signed leaf of its own group. This holds at leaves. By the separation just proved, the projected slopes of $`U+V`$ and $`U-V`$ are both nonzero. Their two physical maxima are therefore strict. According to the signs of these arguments in the order $`(++),(+-),(-+),(--)`$, the result is respectively $`V,U,-U,-V`$. This proves the induction, including point exposure at all intermediate wires. Moreover $`|T(U,V)|=\min(|U|,|V|)`$. A zero leaf forces a zero at the root with the same slope up to sign, since at a zero child the other child must be nonzero and the smaller magnitude is locally strict.

Take the one physical maximum between the root components. When $`W\in\mathcal F`$ its slope difference is $`\pm H_x`$. Otherwise the surviving projected slope is nonzero and even this maximum must be strict. This proves both directions, including the assertion about *every* earlier gate.

## Counting the shared wires

Build the unmarked singleton and edge terms, their total and all incident row sums once. For each endpoint and each marking, also build the change in its row when only that endpoint is marked, leaving its neighbors unmarked. This costs $`O(k^2)`$ in all. For a set $S$ add to the unmarked total the singleton changes and these precomputed row changes. For every edge internal to $S$ add the correction

```math
 E_{11}-E_{10}-E_{01}+E_{00},
```

where the indices specify which endpoints use their prescribed marks, and zero in this subscript means unmarked. This restores exactly the twice-modified term. Use $`G_S=G_{\varnothing}+\sum_{i\in S}D_i`$ and precompute the scaled terms, at cost $`O(k\log k)`$ beyond the raw sums. Each label then costs $`O((1+|S|)^2)`$, and the tree costs linearly many more gates in the number of labels. This proves (1) for a single DAG, including all auxiliary work. In particular the shared contributions need not be charged once per sign pattern, per order, per limiting wall or per final direction.

## An open miss with a vanishing margin

Take every set of size at most $r$, with $`1\le r\lt k`$. Put $`m=r+1`$. Give a block of $m$ coordinates all internal pair prices one and singleton prices $`-(m-1)/2+\eta`$ for $`0\lt\eta\lt 1/4`$. Give the other coordinates singleton prices $-2$ and set the remaining pairs to zero. Precisely the block is weak in either convention. A base vertex using $h$ block bits and $j$ outside has score

```math
 h\bigl(\eta-(m-h)/2\bigr)-2j .
```

The full block alone has score $`m\eta`$, the empty word zero, and every proper nonempty subblock has negative score. Take $`m\eta\lt1`$. The full block therefore has strict margin $`m\eta`$. Set $a$ equal to its score. The strict inequalities persist on a relatively open patch of that wall. Perturb within the patch off every exceptional hyperplane, with perturbation small enough to keep the margin between $`m\eta/2`$ and $`2m\eta`$. The price norm stays bounded away from zero, so even the normalized margin can tend to zero. Every remaining generic point there is missed. For $`r=1`$ this uses the smallest possible number of weak coordinates outside the opening test.

Small positive margins also occur **inside** the tests. For the first two singleton prices use $3$ and $`-1+\eta`$, with pair price one and the same outside convention. Only the second coordinate is weak. The wall for both bits has gap $`\eta`$ over the first bit alone. The same arbitrarily small generic perturbations preserve coverage. No scale threshold is involved.

## Other controls

**Exact subtraction.** Let $P$ sum the polytopes of all physical maxima once each. On the missed patch $P$ and $C$ both expose points, whereas $K$ exposes the apex segment. Thus $`P+C=Q+K`$ is impossible even for an arbitrary nonempty polytope $Q$, in particular for the proposed $`Q=P\cap(P+C-e)`$. An empty intersection cannot give equality either. The failure is consistent with the exact criterion in the [brief](../../../../SPRINT.md). On a tested wall the unique primitive segment supplies exactly the segment length required there. This local check gives no global summand.

**Approximation.** For any fixed finite auxiliary graph missing every generic wall of weight at least two, the disjoint union still misses the displayed generic patch, since $`m\ge2`$ and genericity for the union implies genericity for both parts. The original auxiliary wires retain any prescribed approximation guarantee on them. Thus the approximation control described in the brief, taken at each fixed precision, cannot fill this gap. The restricted graph itself makes no approximation claim.

**Multiplicity.** From the two final child wires form further pairs by adding the same input repeatedly to both, comparing after each translation. Each extra three gates give another distinct physical witness on every tested wall. All earlier work is shared. Every missed generic patch persists. This option and the single final gate test different multiplicity requirements.

**Extraneous breaks.** Use $`c=b_{12}`$ and add the [tent control](../../../../TRANSFER.md#failure-test-for-b) with a shift,

```math
 t_0=a-2c,\qquad t_{j+1}=\min(2t_j,2c-2t_j).
```

Use the same pair convention and $`O(q)`$ gates for $q$ stages. For $`c\gt0`$ on $`[2c,3c]`$, each affine traversal of $`[0,c]`$ splits into two oppositely oriented traversals at the midpoint. Hence $`t_q`$ has $`2^q-1`$ interior breaks. At each one some physical component must bend. None can supply a generic target contact. For nonempty $x$ the direction $`H_x`$ has a singleton entry, absent from every padding slope. For the empty label $`a=0`$, with $`c\ne0`$ by genericity. If $`c\gt0`$ then $`t_0\lt0`$ and each stage doubles a negative value. If $`c\lt0`$ then $`t_0\gt0`$, $`t_1=6c`$ and subsequent stages double that negative value. No comparison ties. This padding preserves even the unique-witness variant, placing the added wires before the last comparison.

## Quantitative limit of the test

For all sets through size $r$ the cost is

```math
 O\!\left(k^2+\sum_{j=0}^r {k\choose j}2^j(1+j)^2\right).
```

For $r$ equal to one or two this is $`\Theta(k^2)`$ in order, whenever $`r\lt k`$. Indeed a strongly positive all-ones patch requires some witness with nonzero differences on all $`d+1`$ coordinates. Its ancestor graph must contain all those inputs. With $g$ binary gates it is connected with at most $`2g`$ edges and at least $`d+1+g`$ vertices, so $`g\ge d`$. This is a lower bound for passing the restricted test alone.

For any fixed $r$ the bill is polynomial. More generally it remains polynomial for polynomially many prescribed blocks of size $`O(\log k)`$ allowing every weak subset of any one block, by summing (1) over their subsets. For $`r\ge1`$ the logarithm of the all-sets upper bound is $`O(\log k+r\log(ek/r))`$ by the binomial estimate. A stretched exponential lower bound from these tested incidences alone would require $`r\log(ek/r)=\Omega(k^\delta)`$ for exponent $`\delta\gt0`$. Excluding every polynomial would at least require unbounded $r$ or a hypothesis beyond these restrictions. Neither condition is asserted sufficient.

In particular a recurrence cannot charge distinct predecessors solely because orders, directions or limiting incidences differ in this family. The graph already satisfies them simultaneously. A proposed charge needs evidence from outside these cells or another consequence of full coverage that fails on this graph. The bound does not test a restriction leaving an arbitrary large interacting block.

## Scope and attribution

The [signed obligation](../../../../../../OBLIGATIONS.md) asks how reuse can be bounded. This is an author counterexample to the specified restricted inference only. The single-last-maximum comparison in the brief motivates allowing a common witness. No parity assumption, prior run proof, class transfer or computational interpretation of a contact is used.

The representation of signed piecewise-linear functions by differences is standard. Compare Zhang, Naitzat and Lim, [*Tropical Geometry of Deep Neural Networks*](https://proceedings.mlr.press/v80/zhang18i/zhang18i.pdf), ICML 2018, Proposition 5.1 and Theorem 5.2 on the two components, and Proposition 6.1(ii) on containment in a tropical hypersurface. Containment permits additional bends. Here the point requiring proof is the absence of earlier contacts on prescribed walls in a paid graph, including all off-cell exclusions. The argument above is self-contained. The pair and tent formulas also appear in the cited sprint note at the opening revision.

Attribution remains open. The search used the published program register, semantic public search for tropical rational functions, the academic title index and the preprint record [1805.07091](https://arxiv.org/abs/1805.07091) with local citation links. The local snapshots include arXiv through 29 December 2026, the 10 November 2026 CS subset of S2AG and July 2026 Crossref-to-arXiv links. The preprint record gave no local outgoing links, and the sampled incoming records and conference text are not exhaustive. No independent verdict or formalization of the whole graph is claimed.
