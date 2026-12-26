# A small circuit passing the degree and fixed-count tests together

**COINS · cr-obstruct · simulation · 26 December 2026.** There is an explicit family of smooth monotone structured Boolean circuits with all three properties below.

* Every exact representation whose amplitudes have the archived layer degree cap needs superpolynomially many squares.
* Every exact representation whose amplitude vector depends only on the output value needs exponentially many edges in the chain length, for **every** common tree. The same holds for polynomial-dimensional variation under the shifts in [the grid test](grid.md).
* A polynomial total-edge sum of compatible real squares computes the function on **every input**. Its amplitudes can even be nonnegative. It uses one balanced tree.

The family agrees with the complete layered path count $F$ on **all** inputs with up to a chosen polynomial number of paths, the whole collection of programmable addition grids, and dense examples with exponentially many paths. Thus these tests together cannot refute polynomial simulation of $F$. A repeating two-state example below shows where it disagrees. [Loconte, Mengel and Vergari, Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) remains unresolved.

The construction gives a general sufficient condition. A nonnegative tree network of $t$ vertices of degree at most three, with one bit per observed leaf, and bond dimension at most $q$ admits an exact explicit polynomial conversion if $`q^2=O(\log t/\log\log t)`$ and each Boolean input has at most polynomially many positive assignments to the internal indices. One can sometimes first combine huge numbers of paths into a few weighted paths. No approximation to the function values is used.

## Reserving output coordinates

Consider any binary computation of lists of weighted choices. A leaf at a fixed boundary assignment has zero or one choice. At a join the choices are disjoint alternatives of Cartesian products of two child lists. Their weights are products of child weights, with a nonnegative factor per alternative allowed. Exclude zero weights. Let $m$ denote the number of choices at the current entry. This counts labels, regardless of how close or how large their weights are. The circuit only builds positions up to a fixed budget.

For an integer budget $`M\ge1`$ and join height at most $H$, choose the least power of two $u$ with

```math
u\ge \max(1,2H\lfloor\log_2 M\rfloor),\qquad \delta=1/u .
```

Each entry reserves an integer number $c$ of positions. Leaves use $c=m$. At a join first compute $`s=\sum_i c_i d_i`$ from the two child capacities for each alternative. Skip a zero local factor even if both child capacities are positive. Keep zero exact. For positive $s$, round **up** to a multiple of $`\max(1,2^{\lfloor\log_2 s\rfloor}/u)`$. This fixes one, never decreases $s$ and gives $`c\le(1+\delta)s`$.

### The rounding cost depends on ambiguity

Before capping, an entry at height at most $h$ satisfies

```math
m\le c\le m(1+\delta)^{h\lfloor\log_2 m\rfloor} .\qquad (2)
```

Use exponent zero for $m=0$. To prove the upper bound by induction, positive terms have child counts $`l_i,r_i`$ with $`l_i r_i\le m`$. The sum of their two floored logarithms is at most $`\lfloor\log_2 m\rfloor`$. Thus the unrounded sum costs at most $`m(1+\delta)^{(h-1)\lfloor\log_2 m\rfloor}`$. For $`m\le1`$ this is exact. Otherwise the additional rounding factor fits in the remaining exponent. The lower bound follows by induction from rounding up. For $`m\le M`$ the exponent $k$ in (2) satisfies $`2k\delta\le1`$, so $`(1+\delta)^k\le1+2k\delta\le2`$ by elementary induction. Therefore $`m\le c\le2m`$. [Slots.lean](Slots.lean) verifies these statements for the abstract binary rule.

Keep only capacities through $2M$, and one overflow symbol. Zero times overflow is zero. Overflow times a positive capacity is overflow. A sum containing overflow is overflow. These rules report exactly the capped version of the uncapped calculation because a product of positive integers is at least each factor, rounding never decreases capacity, and the zero rule handles a dead partner. An unused large subproblem has no effect. In each binary magnitude range at most $`u+1`$ multiples arise. The menu size is

```math
B=O\big((1+H\log(2M))\log(2M)\big) .
```

### Assigning the weights without rounding them

For a finite parent entry, concatenate blocks of lengths $`c_i d_i`$ in fixed order and leave the rounding slack empty. In each positive block, a position selects a unique pair of positions by quotient and remainder with divisor $`d_i`$. Put the product of the two amplitudes there, including the square root of any local factor. At a leaf put the exact square root of its weight in the occupied position. Empty positions contain zero. Induction gives exactly one occupied position per choice and the **sum of squared amplitudes equals the sum of the weights**. This argument tolerates holes inside blocks.

If the root capacity overflows, define the output to be zero. Otherwise use the $2M$ root positions, with zero padding, on *every* input. This defines a total function, including when the budget is too small. With at most $M$ positive choices per input it is the original function everywhere.

## Uniform compilation on a tree

Consider a tree of $t$ vertices of degrees at most three, with at least one observed bit. Edges have index sets of size at most $q$. Entries at internal vertices are fixed nonnegative real numbers indexed by incident bonds. Each observed leaf depends on its own bit and incident index. Fix the input before counting positive full edge assignments. Sum their weights, each the product of the selected vertex entries. The source is explicit. This is the nonnegative tree representation of structured circuits after same-scope sums are collected, with the width and ambiguity hypotheses imposed on that representation.

**Balancing.** In each round merge disjoint adjacent clusters when their current degrees sum to at most four. Use a maximal matching of eligible edges. Each merged cluster has at most two boundary edges. A single unmerged vertex of degree three has a constant table. To see logarithmic height, let $v$ be the current number of clusters, $`v\ge2`$. If at least $`v/10`$ are leaves, at least $`v/10`$ edges are eligible (count the two-vertex case once). Otherwise there are even fewer degree-three vertices than leaves, so fewer than $`4v/10`$ edges touch a leaf or degree-three vertex. All other edges are eligible. Each chosen edge removes at most five candidates, including itself. Thus each round removes at least $`v/50`$ clusters. The binary merge tree has height $`H=O(\log(2t))`$. This is a direct bounded-degree tree contraction argument.

**Tables and gates.** The table of a cluster gives all its capped capacities, one per assignment of its boundary indices. It is determined by the input inside the cluster. At a merge fix the exterior assignment. The alternatives in (2) are the values of the joining index, and the two factors use the corresponding child boundary assignments. Thus the choice count $m$ at the root equals the number of positive full assignments. Its capacity may be larger. Each nonconstant cluster has at most $`B^{q^2}`$ possible capacity tables. A degree-three singleton has only one table.

Build gates indexed by a table, a boundary assignment and a position. A gate gives its amplitude when the table matches and zero otherwise. At observed leaves these are just two-entry functions. For each pair of child tables, compute the parent table at construction time. For each finite entry and position, add the prescribed product of child gates to the corresponding parent gate, skipping empty positions. For each actual input only its true pair of tables can contribute. Hence all parent entries and positions use the same pair. No gates are needed to query a large input-dependent lookup table. At the root sum over matching finite tables for each position, then square and add.

Omit a constant-only scope by evaluating its entries and absorbing them as scalar weights at the next merge with an observed scope. Suppress unary nodes of the induced variable tree. Use zero functions on the proper scope for empty sums. All surviving products have disjoint child scopes and use the same splits, and all sums are smooth. One can realize the monotone source on its original tree by contracting child messages for each incident index. Constant-only subtrees again give scalars.

A conservative edge bound for the compiled amplitudes and the explicit squares and sum together is

```math
(tqM)^{O(1)} B^{O(q^2)} .\qquad (3)
```

Indeed a merge enumerates pairs of tables, polynomially many boundary assignments, joining indices and positions. It reuses the child gates across all pairs. Even copying the resulting DAG per output and compiling each square by the compatible quadratic product rule stays within (3). For polynomial $M$ and $`q^2=O(\log t/\log\log t)`$ this is polynomial. More generally one can enumerate only reachable tables by combining all reachable child pairs, since their inputs are disjoint. Polynomially many reachable tables also suffice for polynomial $q$. The construction uses exact reals and elementary table operations, including square roots of local weights. It claims edge size, with no bit-cost bound for arbitrary reals.

This gives a finite check from the source. Inspect the root tables to certify that the chosen allocation works everywhere, or retrieve an overflow input by tracing the merged pair of tables. Overflow at budget $M$ implies more than $M$ choices. It need not imply more than $2M$ choices. A failed allocation gives no unconditional size lower bound.

## Applying it to many simultaneous paths

Take the [complete chain in the grid test](grid.md#the-grid-occurs-across-every-common-tree) with $`n=2^h`$ internal positions. Use $`q=\max(5,\lfloor\sqrt{\log_2 n/\log_2\log_2 n}\rfloor)`$ for $`n\ge4`$. Allow polynomially bounded $K$ private flags per edge. Choose any polynomially bounded integer budget $`M\ge (n+1)q^2`$.

**A quotient computed from the flags.** Start with the single source class. At a new position give each vertex a vector listing the number of its present incoming edges from each previous class. Remove all-zero vectors and group identical remaining vectors, ordering the classes by least member. For a new class $v$ and an old class $u$ the corresponding coordinate is the weight $`w(u,v)`$ of one quotient edge, omitted if zero. Repeat through the sink. All members of a class have identical prefix counts by induction. The count for one member is the sum of previous per-member counts times the displayed multiplicities. In particular, never multiply by the size of the destination class. At the singleton sink this proves that the weighted quotient computes $F$ exactly. Its number $R$ of unweighted paths satisfies $`R\le F`$.

Use the binary interval tree that splits each block of the $`n+1`$ transitions into floor and ceiling halves in that order. Use $`H=\lceil\log_2(n+1)\rceil`$ in the menu. Apply (2) to quotient paths between each pair of endpoint classes, with a positive quotient edge as a one-choice leaf weighted by its multiplicity. Define the **total Boolean-domain score** $`P_M`$ to be $F$ when the root capacity is finite and zero on overflow. If the sink is unreachable the result is zero. Thus $`0\le P_M\le F`$ everywhere, with equality whenever $`R\le M`$, in particular whenever $`F\le M`$.

**Circuit cost of grouping.** For each interval and each proposed incoming partition, including omitted vertices, its local summary contains the resulting outgoing partition and the table of capacities across the interval. Enumerate possible incoming partitions as separate gate parameters. At a join use the output partition of the left interval as the input parameter of the right one. For a given incoming partition and input, exactly one pair of actual summaries matches. Hence a single gate label needs just one incoming partition and one summary. At most $`(q+1)^q`$ partitions arise at either end, by labeling each vertex by the least member of its class or by the omitted symbol.

Each bottom transition has at most $`2^{q^2}`$ active-edge patterns. Compute presence by the product of the $K$ bits. Compute absence without subtraction by grouping assignments by the first zero, using the singleton table for a zero there, preceding ones and unrestricted later bits. Each case uses the same flag tree. Multiply these tests over the edge groups to get pattern indicators on the whole transition. The appropriate indicator times $`\sqrt{w(u,v)}`$ supplies the leaf amplitude. This costs polynomial in $K$ and $q$ per pattern and partition. Thus a safe edge bound including the expanded squares is

```math
(nKMq)^{O(1)}\, 2^{O(q^2)}(q+1)^{O(q)}B^{O(q^2)} .
```

This is polynomial in the stated regime. To build a monotone source for $`P_M`$ directly, use the same summary gates with ordinary weights in place of their square roots and add the outputs without squaring. Alternatively intersect the original interval count with the finite-table indicator. Monotonicity here means nonnegative singleton tables and mixing coefficients, as in the published question. No monotonicity under changing a flag from zero to one is required.

### Inputs the one circuit handles simultaneously

1. **Every sparse test, and much more.** Even a completely unrestricted graph with at most $M$ paths gives the original answer. With at most two present edges per layer, all reachable destinations stay in one class. From one class, the nonzero incoming counts with total at most two are equal across destinations. This allows exponentially many paths through repeated forks and merges.
2. **Dense choices.** Starting with every first vertex reached, let each new vertex have the same positive indegree as the others at its position. The actual subsets can differ independently. The quotient has one path, and the multiplicities multiply. This includes the all-ones input of count $`q^n`$.
3. **Every programmable grid, regardless of the placement of the marks.** In the five-state construction the unit state and every persistent counter of value one form a single class. Each counter of value greater than one has its own class. This is an invariant at step boundaries, with zero counters omitted. Indeed a duplicate has the same signature as its original. An updated positive counter receives two copies of its former class and possibly one unit, so its new signature differs from that of every unchanged counter receiving one copy. Updating a zero counter either leaves it empty or creates a unit. This also handles counter values that become equal above one. During a step, every class carrying a count above one has just one successor class along the computation, even when duplicated. It never returns to the unit class. Unit prefixes themselves have a unique quotient path. Consequently each quotient path is determined by its first edge leaving the unit class, or by the final edge if it stays there until the end. There are at most $`(n+1)q^2`$ choices. The final sum can merge paths but adds no further branching. The same bound holds with identity padding. Thus $`P_M`$ matches $F$ on all these inputs with the same target gates for every grid.

### Why both restricted lower bounds apply to this total score

The [fixed-count shift bound](grid.md) at `e3ff0735c322bf1c3e875398019c89a0e9ca652f` applies verbatim by item 3. A common count-only vector requires $`2^{\Omega(n)}`$ edges. In particular the large shift span required of every small target really occurs in polynomial-size circuits.

To apply the [archived interval proof, equations (3)–(5)](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md) at `c2bc923ad874277db32fc9a3329ed97e755e965a` assume all amplitudes have Boolean multilinear degree at most $`K+b`$ per layer with $`2b\lt K`$ and $`b\ge0`$ integral. The three score facts used there still hold. With no path, the vector vanishes even on every subset. Each surviving monomial must therefore contain a path by Boolean inversion, and cannot contain two by the layer cap. On a single path or the union of two paths differing on one interval, adding at most $2b$ flags per layer creates no other edge. The norms squared on these grids are one and two respectively. All these inputs have $`F\le2`$. After removing each path monomial its coefficient function has degree at most $b$ per layer. Inverting the norm identities of degree at most $2b$ on the extra flags gives the same unit vectors and interval orthogonality as in the archive. Its weighted interval inequality then forces at least

```math
\frac{q-1}{2}\left(\frac{q-1}{4}\right)^h
```

squares. This is superpolynomial in $d$ because $q$ grows without bound, $`h=\log_2 n`$ and $d$ is polynomial in $n$. No step requires the value of the new score on an overflow input with many paths. The earlier signed-source obstruction for Question 2 uses subtraction and plays no role.

### Failure and reopening condition

Even two active states can have exponentially many quotient paths. Start with counts $`(1,1)`$, form $`(1,2)`$ by a copy and a merge, then repeat $`(a,b)\mapsto(a+b,a)`$, ending at the first coordinate. The two positive states after the initial merge are distinct classes because the incoming signatures differ. Each subsequent update has the two distinct signatures $`(1,1)`$ and $`(1,0)`$. Quotient path counts now follow the same Fibonacci recurrence starting at $`(1,1)`$. For any polynomial budget and sufficiently many repetitions the root has more than $2M$ paths and overflows. Unused states are isolated. This demonstrates a genuine difference from $F$, with no conclusion about hardness on a single fixed sequence.

For **simulation**, retire arguments using only the tested inputs or inferring the stated degree cap or polynomial shift span from small edge count alone. An obstruction to the full chain must use additional inputs. A useful next test is a family of freely varying successive merges and forks where the ambiguity remains large even after grouping, allowing the target to redesign every amplitude. The degree and shift bounds themselves survive on a source with a small exact target.

## Prior work, earlier attempt and checks

[Quist et al., v1, Theorems 3–4](https://arxiv.org/pdf/2605.00106v1#page=6) give the structured circuit and tree network conversion. [Miller and Reif, Section 2](https://www.cs.cmu.edu/~guyb/paralg/papers/MillerReif89.pdf#page=5) give the logarithmic-height tree contraction method. [Buchholz, TCS 393 (2008)](https://doi.org/10.1016/j.tcs.2007.11.018) treats backward bisimulation and aggregation. The quotient here groups equal incoming multiplicities **after** the visible layer is fixed. [Jecker, Mazowiecki and Purser, LICS 2024, Theorem 1, arXiv v2](https://arxiv.org/pdf/2310.02204v2#page=2) decide whether polynomially ambiguous rational weighted automata admit equivalent unambiguous or deterministic automata. The target here permits a list of compatible real squares at each finite size. The cost in (3) comes from sharing rounded capacities across choices while preserving every occupied weight exactly. See [the grid note](grid.md#checks-and-comparison) for the lead question and search scope. Local and public searches also covered weighted automata, ambiguity, tree contraction and sparse Fourier sums of squares, with partial citation lists. Priority is open.

An earlier test in `check.py` codes one quotient path by a distinguished edge, a prefix decoded backwards and a suffix decoded forwards. Charge $`\lceil\log_2 k\rceil`$ bits per choice of one of $k$ incoming edges before the distinguished edge and analogously for outgoing edges after it. With a fixed budget on each side choose the last edge with prefix charge within budget. It minimizes the suffix charge among eligible edges. If both fit, the edge and two strings identify at most one path. The program checks injection and compares to minimization over every edge. Already budget zero passes the programmable grids. The Fibonacci example loses paths at every fixed budget, since the path staying in the first state sees two incoming and two outgoing edges at each repeated step. Bounded ambiguity alone can handle much longer examples, so (2) supersedes this restriction.

[Exact integer checks](check.py) use squared slot weights and explicit overflow. The replay of about five CPU seconds tested the following cases.

* All 65,536 width-two chains with four internal positions, of which 21,296 have at most two edges per layer. The code compares direct counts, quotient enumeration, codes and allocation.
* All 15,625 six-step programs including unused steps, 500 random width-four chains for the code test and two long dense controls.
* In 2,000 additional width-three chains, 906 overflowed at budget four with positive original count. Budget equal to the actual ambiguity (at least one when setting the budget) gave the exact count throughout. One Fibonacci test of weight 5,778 uses 4,181 paths and 4,192 slots, and a separate test discards a dead branch with overflowing capacity.
* On 360 small subcubic trees with two labels per bond, the merging implementation matches exhaustive enumeration of positive assignments and individual weights. This control keeps small counts exact and tests saturation separately. The checker also verifies the cyclic symmetric differences and difference bases for 64 grid sizes.

[Slots.lean](Slots.lean) proves the uncapped inductive bound and the allocation guarantee under the stated rounding assumptions. Both declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The menu implementation, compilation, path grouping, tree contraction and application of the archived spectral argument are hand proofs. The archived Python tests and the Lean proof of its dyadic recurrence were also rerun at the cited revision. The code does not enumerate every circuit or certify novelty. No independent review has been performed here.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-obstruct
python3 -B "$ticket/check.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Slots.lean")
node graph/github_math.cjs "$ticket/slots.md" "$ticket/grid.md"
node --test graph/test_markdown_math.cjs
```
