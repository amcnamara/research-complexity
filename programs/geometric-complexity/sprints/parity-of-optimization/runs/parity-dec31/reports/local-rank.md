# How much parity variation must occur inside one winning cone?

**Supervisor result, 31 December 2026.** In every polynomial-size valid graph, **each** open winning cone must contain at least $`D-O(\log^2 n)`$ independent rows of odd jumps of physical maxima. If one comparison supplies the first odd jump on all incident walls, the bound becomes $D$ for $`n\ge3`$. Yet a common even addition of cost $`O(D)`$ can force this local full rank everywhere. A different constraint survives this control. Across the whole graph at least $`N(N-2)/4`$ distinct lines must carry odd changes inside winning cones, where $`N=2^n`$. Neither count proves a size exclusion.

Use the [sprint model](../../../SPRINT.md) with $`D=n(n+1)/2`$ coordinates. Fix one DAG with $g$ physical binary maxima, arbitrary binary additions, inputs and zero, exact signed integer prices, unlimited depth and fan-out. Require value parity everywhere. The [reviewed characterization](../tickets/po-check/review.md) permits any lattice summand $Q$ in $`C_n+2Q`$ with no cost bound on $Q$. The conclusions apply separately to each redesign. Everything below uses **physical** wires, including wires inactive at a price.

## Within one open cone

Fix a word $x$ and the open cone where it wins strictly in $`C_n`$. Write $`p(x)`$ for the vector of singles and unordered pair products. Refine the cone by the normal fans of **all** wires. For each generic interior wall record a binary row on the $g$ maxima. The entry is the exposed segment length modulo two in primitive lattice units, zero for a point. Define

* $`r_x`$ as the binary rank of these rows,
* $`W_x\subseteq\mathbb F_2^D`$ as the span of the reduced primitive directions of walls with a nonzero row,
* $`M_x`$ as the number of distinct $`p(y)`$ modulo $`W_x`$ over all words $y$, including $x$.

These are the unmarked rows of [LATTICE](../tickets/po-lattice/propagation.md) restricted to **one** strict winner. Put $`h=\lceil\log_2 M_x\rceil`$. Then

```math
 \dim W_x\le r_x,\qquad
 r_x+M_x-1\le g,\qquad
 D-\dim W_x\le 2h(h+2).                                             \qquad (1)
```

**First inequality.** Process maxima in topological order. For each prefix span just the directions with an odd entry in that prefix. Modulo this span each prefix wire has constant slope residue throughout the open winner cone. Indeed adjacent generic cells differ by that wall's primitive direction times the length, additions sum the changes, and the cells are connected through facets by perturbed segments. This argument concerns residues of exposed vertices. Interior formal terms have no effect.

The next maximum sees two fixed input residues in this quotient. Its changes can enlarge the span by at most one dimension, their difference. At each increase choose a witnessing wall outside the old span. Its row has a one in the new column and zeros at all preceding columns. This gives independent rows as in the global pivot proof of LATTICE.

**Second inequality.** Now use the final $`W_x`$. Call a maximum separated if its two input residues differ modulo $`W_x`$ inside the cone. Every such gate must select one fixed side on the full-dimensional cells, since its output residue is constant there as well. An open tie would give equal slopes. Its entire local column is therefore the column of that child, a linear combination of earlier columns by following additions back to maxima or leaves. Removing all separated columns preserves rank.

For every $`y\ne x`$ take a generic actual pair wall between $x$ and $y$. It exists by the negative product of the two Hamming distances. By the [first odd comparison rule](../tickets/po-check/review.md), a reached maximum has odd length and even child lengths. Its two extremes come from opposite children, and each child's endpoints have the same residue. Thus the difference of the child residues **seen from the $x$ side** is $`p(y)-p(x)`$ modulo two. If this projects nontrivially the gate is separated. Each separated gate accounts for at most one such projected difference, regardless of the chosen wall patches or changes of representatives. At least $`M_x-1`$ separated gates are needed in addition to the rank budget.

**One comparison for the star.** Suppose one gate can be chosen for every neighbor of $x$. All projected $`p(y)`$ with $`y\ne x`$ coincide. For $`n\ge3`$ the sum of all labels is zero modulo two since each coordinate occurs an even number of times. The omitted label has the same projection. Since zero, singleton and pair words span affinely, $`W_x=\mathbb F_2^D`$. This applies in particular to the [reviewed terminal form](../tickets/po-check-wall/review.md) of EDGE. At $`n=2`$ the three remaining labels span an affine plane only.

## The projection estimate

Here is a direct proof of the last inequality of (1). Let $f$ be a map from a binary vector space into a finite binary space $V$, with $`f(0)=0`$, spanning image, and every difference $`d_a(t)=f(t+a)-f(t)`$ affine in $t$. Write $`M=|\mathrm{im} f|\le2^h`$. We claim $`\dim V\le 2h(h+2)`$. Apply this to $`f(y)=p(y)\bmod W_x`$. Every coordinate has degree at most two and the image spans by the singleton and pair words.

For each $a$, the span $`H_a`$ of the difference values has size at most $`2M^2`$. The affine image has at most $`M^2`$ points, and its span is the union of that image and its translate to zero. For nonzero $f$, choose $a$ with $`f(a)\ne0`$. If $`d_a`$ never vanishes take $`b=0`$. Otherwise take a zero $b$. Since $`d_a(0)\ne0`$, for every $t$ at least one of $`d_a(t),d_a(t+b)`$ is nonzero.

Pass to the quotient by $`H=H_a+H_b`$. Each attained value shares its fiber with a different attained value. Indeed $`f(t), f(t+a), f(t+b), f(t+b+a)`$ have the same projection and are not all equal. The new image has at most half the original size and the lost dimension is at most $`4h+2`$. The hypotheses persist in the quotient. Starting with the singleton-image case gives

```math
 \dim V\le\sum_{j=1}^h (4j+2)=2h(h+2).
```

The quadratic order is necessary for a bound based on image size alone. Projection retaining the singles and pairs on $h$ bits has $`2^h`$ labels of span dimension $`h(h+1)/2`$. This is an abstract projection control. No assertion is made that a graph realizes this particular quotient.

**Prior comparison.** The order also follows from finite group breadth, for example [Skutin, Theorem 1.1 and its attribution to Vaughan-Lee](https://arxiv.org/pdf/1804.01745v1#page=1). To see the overlap, write the alternating polar form of $f$ as $`B(u,v)=T(u,v)+T(v,u)`$ using the strictly upper triangular part in a basis. On the product of the domain and $V$, add coordinates with correction $`T(u,v)`$ in the second coordinate. Bilinearity gives associativity, the commutator is $B$, and the conjugacy class at $u$ has size $`|\mathrm{im}B(u,\cdot)|\le M^2`$ by the difference identity. The quoted theorem at threshold $`2h+1`$ bounds the dimension of the commutator space by $`h(2h+1)`$. Modulo it, $f$ is linear and contributes at most $h$ more dimensions. This gives a slightly smaller bound. The direct proof of (1) has no external dependence on this comparison.

## Full local rank can be added cheaply

Take $`n\ge3`$. Start with zero, all singleton words and all pairs. For each pair include one triple extending it. The resulting family $A$ has size at most $`1+n^2`$. **Deleting any one word leaves full affine span modulo two.** Every original label is in a three-bit subcube fully in the family. The eight labels sum to zero, so the deleted one is an affine combination of the other seven. Deleting an extra triple leaves the original spanning family.

Order $A$ in a cycle. For each consecutive pair $y,z$ use the comparison of their two linear prices. Each word uses at most six input fields. Add twice the sum of these comparisons to any supplied valid graph. All prices, including ties, retain their parity. The additional physical cost is $`O(D)`$ even charging every addition. No claim is made about the cost of the supplied graph.

Fix $x$. Delete $x$ from the cycle if present, keeping only original edges disjoint from $x$. The surviving path or cycle is connected. For every such edge $y,z$, expose the triangle $`x,y,z`$ and perturb to make $x$ strictly first with $y,z$ tied below. For triangle exposure choose two bits distinguishing the three words, penalize the fourth pattern and square the deviations of other bits from their affine interpolations on the three patterns. Dropping constants leaves quadratic prices. A small perturbation within the pair hyperplane preserves strictness and avoids unrelated ties. The corresponding comparison has odd length one there. Even if other gates change too, this witnesses the reduced direction $`p(y)-p(z)`$. The surviving edge differences span all $D$ dimensions by connectivity and the deletion property. Thus all $`W_x`$ are full in the **same graph**. Any proposed size proof must account for the deletion of dispensable padding or use further information.

## A simultaneous constraint that the cycle alone misses

Count distinct unoriented real lines of **odd** physical changes strictly inside winner cones, across all words and all maxima. Every valid graph already needs at least $`N(N-2)/4`$ such lines. This statement concerns the original wires. It requires neither terminal switching nor a charge to $Q$.

Expose a word triangle at a generic price on its cone and work in a small transverse disk. All wire changes near the center lie in the difference plane of the triangle, by avoiding the finite additional equalities not forced on that cone. If there were no odd internal change, each of the three open sectors would have a single profile of wire residues. The output profiles differ. The earliest varying wire must be a maximum with two fixed child residues. The same nonzero difference would occur across two different sides. At a generic side all changes modulo two are zero or that side's label difference, and different sides give distinct differences. This is the three-cycle case of the [SUM forest argument](../tickets/po-sum/profiles.md).

Hence every triangle witnesses an internal odd line. By [GLUE's support argument](../tickets/po-glue/triangles.md) the affine support of such a line is a pair or a triple among those words and is intrinsic to the line. Two representations would involve at most six words, which are affinely independent. Mark one pair in the support of each used line. The unmarked pairs are triangle-free. The [complement count](terminal-lines.md#assigning-one-pair-to-each-internal-line) gives the bound. This uses the entire correlation incidence. Disjoint matching choices have square faces with repeated opposite differences, so the same step is unavailable there.

The small cycle supplies only $`O(D)`$ new comparison directions. Rank inside each cone alone therefore misses a simultaneous constraint. A single physical comparison can still change on many lines. A sufficient new step would limit the number of **distinct odd internal lines needed to hit all these triangles** to $`2^{(\log_2(s+2))^{O(1)}}`$ for a graph of polynomially related cost after justified redesign of any graph of size $s$. No such bound is proved. The [unrestricted question](../../../../../OBLIGATIONS.md) remains **Open**.

## Verification

The reviewed main snapshot was `70b9362cc6b03793df1bca4908053e0dfcc3fa8d`. [Lean](LocalRank.lean) checks the full finite projection estimate, including the subgroup sizes, halving and induction, given affine differences, normalization and spanning. The previously published [line bound](TerminalLines.lean) checks the extremal step given the pair accounting. [Exact replay](local_rank.py) enumerates all 262,144 linear readings into three bits at $`n=3`$ and checks the cycle support and full rank for every word through $`n=9`$. The projection to actual gates, the geometry, the conditional group comparison and the asymptotic consequences are written arguments. The tests combine published LATTICE, SUM and GLUE evidence. Independent review of the deductions and priority remain open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/local_rank.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/LocalRank.lean")
```
