# Recovering many tied faces from one strict winner

**Supervisor test, 31 December 2026.** Take $`n=t+m`$, $`t,m\ge2`$, with $t$ selector bits and $m$ payload bits. Fix any [valid graph](../../../SPRINT.md) with $g$ physical maxima and any number of additions. Use a common nonzero price where exactly one selector must be on and all payloads are free. Arbitrarily close to this price, fix all fields except the $tm$ selector times payload prices. Inside this one slice keep the first selector alone, with no payload, as the **unique** winner.

For $`1\le b\le m`$ write $`k=tb`$. There is a choice of this slice and a single set of $k$ maxima tied at the common price, such that the local odd jumps of their strict ancestors have rank $r$ satisfying

```math
 b^{t(m-b)}\le g^{tb} 2^r. \qquad (1)
```

The rank is over the binary field. It counts rows inside the strict winner, even after discarding walls whose primitive direction is zero modulo two on the mixed coordinates. No other winner contributes a row. The same set of maxima must also realize at least $`b^{t(m-b)}/g^{tb}`$ **different prescribed subspaces** of input differences at actual ties on the boundary. This last requirement includes the locations.

In particular take $`t=\lfloor n/2\rfloor`$ and $`b=\lfloor m/\log_2 n\rfloor`$ at large $n$. If $g$ is polynomial in $n$, then

```math
 r\ge \tfrac14 n^2\log_2 n-O(n^2\log\log n).
```

Indeed the loss $`tb\log_2 g`$ is only $`O(n^2)`$. This localizes the scale of the [reviewed global count](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) to one strict winner, one price slice and the ancestors of a fixed small set of comparisons. It goes beyond the ambient dimension in the [earlier local estimate](local-rank.md). The global size exponent does not improve. We give a counterexample below to using the number of subspaces without their prescribed positions.

## A family of centers on the same slice

Use $y$ for selectors, $z$ for payload, and $u,v$ for their respective weights. Write $`x=(e_1,0)`$. Start at the field vector with score $`H(1-(u-1)^2)`$ where $`H=4m^2+4`$. Squares of bits stand for the bits. The price is nonzero and all its mixed fields vanish. We describe perturbations, all to be multiplied by the same sufficiently small positive scalar.

In each selector row independently assign the payload positions to ordered blocks $`1,\ldots,b`$. Fix the first $b$ payload positions as anchors, one in each block in order. There are $`b^{t(m-b)}`$ assignments. Add the score

```math
 v^2-\sum_{i\ne1} y_i-\sum_{i,j} c_{ij} y_i z_j.
```

For a block occupying positions $`a+1,\ldots,d`$ in its row's order, put $`c_{ij}=a+d`$ throughout the block. In each row other than the first, subtract $`1/d`$ from the coefficients of the first block. All coefficients are nonnegative.

For one active selector the smallest cost at size $v$ takes earlier blocks first, since coefficients strictly increase between blocks. Before the row correction, when $`a\le v\le d`$ its excess over $`v^2`$ is

```math
 a^2+(v-a)(a+d)-v^2=(v-a)(d-v).
```

Equality occurs just at the block endpoints. Each other selector pays one and recovers at most one, with full recovery as soon as its first block is taken. Thus the winners are $x$ and, for each row, its $b$ nonempty complete prefixes. Other selector counts stay excluded by the original gap. Write $F$ for this target face.

Project differences from $x$ to mixed coordinates. In each row they are the prefix indicators, and taking successive differences gives the disjoint block indicators. The projected differences have rank $k$ both over the reals and modulo two. Thus $F$ has dimension $k$, and projection is injective on its difference space. Its projected space consists exactly of vectors constant on each block within each row.

**One choice of all nonmixed prices.** For each assignment the $k$ tie equations against $x$ can be solved for its $k$ mixed anchor prices. Their coefficient matrix consists of triangular blocks with unit diagonal. The remaining mixed prices are free locally, and strict inequalities persist. Consequently the nonmixed prices can be perturbed in common on an open set. For generic centers require that every equality between distinct wire vertices be forced by the span of the target price cone. This avoids finitely many proper hyperplanes in each tie space. After solving for the anchors, each forbidden equation either cuts a proper hyperplane on the free mixed coordinates or excludes a proper hyperplane of nonmixed prices. Avoid the latter for all assignments together, then the former separately. For the slice itself avoid tangencies and accidental coincidences of distinct ambient wall hyperplanes by the same finite exclusion. Indeed proportional restrictions with different offsets coincide only on a proper exceptional set, and a constant restriction can be kept nonzero.

All choices can be rational. Arbitrarily small perturbations followed by clearing denominators are allowed by homogeneity. Work inside a sufficiently small open ball around the original price so that no strict comparison there can reverse. Each target tie center is in the closure of the slice region with strict winner $x$. Lowering all mixed fields strictly favors $x$ over all its tied competitors. The region is convex since it is cut by strict price inequalities.

## Decoding from one side

At each chosen center take a full-dimensional common linearity cell on that strict side whose closure contains the center. Use the slopes there as references for every wire. At a tied maximum record the mixed difference of the reference slopes of its two inputs, modulo two. The reference slopes are maximizing vertices at the center by continuity.

1. Every such difference is constant on each block. The two vertices tie, so genericity places their actual difference in the real difference space of $F$. Equality on each mixed block holds before reduction.
2. These records span all block indicators. For any generic nearby direction, induction through the DAG expresses each projected slope change modulo two as a sum of the records. Addition adds changes. A maximum following its reference child inherits a change. Taking the other child adds that gate's recorded difference, and only a tie at the center can switch. This is the reference argument of [CONSTRUCT](../tickets/po-construct/lists.md#4-the-missing-physical-cost). Repeated appearances have their actual multiplicity modulo two. Every tied target vertex can be made the unique winner nearby. The [reviewed parity criterion](../tickets/po-check/review.md) identifies its output residue on an open cell, irrespective of its representative in the even summand. Therefore the output changes include all the prefix differences. These last refinements need not be used to count any local rows.
3. Retain $k$ physical tied comparisons giving a basis. Their mixed difference matrix identifies the assignment. Within each selector row, a free position has the same column as its own anchor. It cannot equal another anchor column because the span contains the indicator separating the blocks. This works with any choice of basis.

The selected gates are all tied at the original common price as well, by the ball condition. Order each selected set by physical index. There are at most $`g^k`$ such lists. A single list $T$ therefore accounts for at least the asserted number of distinct assignments. Their subspaces differ by the anchor test.

## The rank budget of the ancestors

Take just the strict ancestors of $T$ in the DAG, including both inputs to every selected gate. On the strict $x$ region of the slice refine by all wire fans. Record the projected slope residues of the ancestor maxima on each open cell. These determine the references of all selected children since additions sum residues. Thus at least $`b^{t(m-b)}/g^k`$ such profiles are necessary.

Use one row for each generic internal crossing between these cells, with columns indexed by the ancestor maxima. A bit records odd exposed lattice length. At a crossing all slope changes are parallel to one primitive vector, so all projected changes are the row entries times one common projected vector modulo two. Rows for which that vector vanishes can be set to zero. Let $r$ be the rank of this matrix.

In topological order keep just the columns increasing the rank. A dependent column is a fixed binary combination of previous columns. Subtracting the same combination of projected residues from the corresponding gate residue gives a constant on the entire region. It has zero change across every crossing, and any two cells are joined by a generic polygonal path there. Each retained column needs at most one bit to name its selected child once earlier residues are known. Persistent ties with identical slopes allow a fixed choice. There are at most $`2^r`$ profiles, proving (1). This step uses the binary operation and the physical order. A general vector of dimension $tm$ per retained column would lose the conclusion.

## Adverse test with all nonmixed prices still fixed

The count of different subspaces on a few fixed tied comparisons is insufficient **if their locations and required blocks are dropped**. For balanced $t,m$, take $`M=tm`$, $`\ell=\lceil 6\log_2 n\rceil`$ and $`c=\lfloor M/(3\ell)\rfloor`$ at large $n$. The following legal even addition has $`O(M\log n)`$ gates. In a strict $x$ region of the same slice, just $`\ell`$ fixed simultaneous comparisons exhibit $`2^{c\ell(\ell-1)}`$ distinct mixed input-difference spans.

Use disjoint mixed fields for $`\ell`$ groups of $c$ variables, another $`c\ell`$ threshold fields shared across the groups, and one separate field per group. This fits since $`2c\ell+\ell\le M`$. Work in perturbation units. All mixed fields may be taken sufficiently negative. This keeps $x$ strictly first because it pays no mixed term, other empty selectors lose one, and each nonempty payload with one selector pays at least one large mixed loss. The small common nonmixed perturbation preserves these margins. The scale into the original ball can be taken small enough for all the finitely many tests at once.

Set each threshold field $h$ to $`-B`$ with $B$ large and positive. For each variable price $w$, start with $`L=0,R=w`$ and repeat the following fold $`\ell`$ times using a different threshold field for each position and stage within a group.

```math
 L'=2L+2R,\qquad R'=\max(4R,4L+h),\qquad
 L'-R'=\min(2f,B-2f),\quad f=L-R .
```

All small multiples use additions. Both open halves of $`(0,B/2)`$ map onto that interval. Start with $`-w\in(B/4,B/2)`$ to keep the variable sufficiently negative. There are $`2^{\ell-1}`$ strict branch strings. The slope residue of $`R'`$ is zero or the corresponding threshold unit vector. Sum all the $`R'`$ values of a group, across positions and stages. Compare this sum with the group's separate mixed price and set that price to the sum. It is at most $`-B`$ because the first stage gives $`-B`$ and all subsequent values are nonpositive.

At these simultaneous ties the mixed input differences restrict to the identity matrix on the separate fields. Thus the span recovers each row uniquely, and the threshold entries recover all the free branch bits. Strict branch inequalities persist under nearby perturbations, with the separate prices adjusted to preserve the ties. Add twice the sum of the group maxima to any supplied graph. All added gates are charged and all integer values retain their parity. No estimate for the supplied graph was assumed. This adapts the [ordered fold test](ordered-walls.md) to many local records. All the illustrated ties occur **inside** one winner. They do not meet the decoding requirement at the prescribed boundary faces.

## What would reopen the size inference

For instance, a proof that some allowed choice of the slice and reference cells forces each fixed list of $tb$ gates to supply at most $`2^{O(tb\log(s+2))}`$ of the required block subspaces, where $s$ is total gate count, would give a stretched exponential by taking $`b=\lfloor\sqrt m\rfloor`$. It must cover every valid graph or justify a polynomial-cost redesign. No such estimate follows from (1). The control shows why an unrestricted count of spans would fail.

**Scope and checks.** The comparison snapshot is `0aa5a7324bf9c1d6443379bca5abbb3d95cfc428`. The selector and prefix method is prior work, including the [counting attribution](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/count-prior/prior.md). The grouping, projected decoding, local rank deduction and padding here are supervisor arguments. [Lean](Slice.lean) proves the span decoder, finite coding inequality under the given readings, path and profile implications under the stated dependencies, strict chord loss and the two inverse fold branches. [Exact replay](slice.py) checks 64 and 729 faces on common offsets, all 194,816 scores, decoding after row changes, fold depths through 12 and 4,096 different spans at three simultaneous ties. Geometry, gate reductions and general cost remain written arguments. Independent review and priority are open.

```sh
r=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/reports
python3 -B "$r/slice.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$r/Slice.lean")
```
