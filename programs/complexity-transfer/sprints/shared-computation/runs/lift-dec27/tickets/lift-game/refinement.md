# How many labels does one shared sink require?

On the full Index product, a clause answer need not specify its addresses. Refining it to a monotone Karchmer–Wigderson coordinate can be expensive. The following bounds allow **arbitrary local input maps**, with one fixed clause per directed coordinate. They measure a conversion required to work on every possible clause rectangle. They place no requirement on an optimal graph to visit such a rectangle.

## Statement

Fix one clause $C$ of width $d\ge1$ on distinct variables. A coordinate assigned to $C$ gives a rectangle of pairs with row bit one and column bit zero. It must be valid for $C$ everywhere. A collection of at most $L$ such coordinates must realize $C$ wherever it is permitted. For a nonempty rectangle entirely valid for $C$, charge the fewest distinct coordinates for $C$ whose directed rectangles cover it, with arbitrary overlaps and enlargement outside that rectangle. Minimize the worst charge over the fixed collection chosen **before** seeing the rectangle. Call the optimum $`R_d(m,L)`$. If only existence of some answer is required, the same lower bounds work for each clause admitting a word that violates only that clause.

The minimum feasible length is $`m^d`$, at which $`R_d=m^d`$. The least length for charge one is $`(2^m-1)^d`$. Between these endpoints, for any $`L\ge m^d`$ let $`\lambda=L^{1/d}/m`$. Then

```math
\max\!\left\{1,\frac{m}{16(1+\log_2\lambda)}\right\}\le R_d(m,L)^{1/d}\le\left\lceil\frac{m}{\min\{m,1+\lfloor\log_2\lambda\rfloor\}}\right\rceil .\qquad (1)
```

In particular the order is tight for fixed $d$. A constant multiple of the minimum length still requires order $`m^d`$ labels on some sink. With $`L=\lfloor m^{d+\epsilon}\rfloor`$ for fixed $`\epsilon\gt0`$ the order becomes $`(m/\log m)^d`$. Constant charge requires exponential length in $m$ even with unrestricted local computation. Bounds on the number of labels are different from bounds on the bits to select one.

## Exact reduction to unions of boxes

A box is a product $`P=P_1\times\cdots\times P_d`$ of nonempty subsets of $`[m]`$, in a fixed variable order for $C$. The optimum is exactly the minimum worst number of members of a fixed family of at most $L$ boxes needed to express **every** box as their union.

*Necessity.* Discard unused coordinates. For each remaining directed rectangle $`X\times Y`$ take the box of its row projections onto the variables of $C$. On every column in $Y$, the corresponding cells throughout these projections must give the falsifying bits, by [whole-sink decoding](terminals.md). Replacing a rectangle by the directed rectangle of its projection box thus only enlarges it, safely.

Given any desired $P$, use one table $`b_P`$ giving the falsifying bit exactly on each $`P_i`$ and the opposite bit elsewhere on these variables. Take all rows whose clause tuple lies in $P$. This is a valid rectangle with one column. Every coordinate for $C$ applicable there has projection box contained in $P$, since $`b_P`$ is one of its columns. Any cover must therefore express $P$ as a union of at most that many projection boxes. If $C$ has a private violating word, set all other tables to the corresponding constants. Now only $C$ is legal on the rectangle, even if relabelling is allowed.

*Sufficiency.* Use [the directed coordinates](terminals.md) of the chosen boxes. For any valid rectangle, express its box of projections as the prescribed union. Every selected coordinate is zero on the entire column side, and their row sides cover the row side. A binary split by Alice can find an applicable coordinate using at most $r-1$ internal nodes for $r$ pieces, even if pieces overlap. Order them and assign each row to the first containing piece. Equivalently OR the $r$ ports. For a single isolated conversion, any rooted binary DAG reaching $r$ different terminal labels needs at least $r-1$ internal nodes by edge counting. This does not justify adding such lower bounds across different sinks.

Every singleton box must appear. With only these boxes the whole product costs $`m^d`$. Charge one forces every box to appear. These give the claimed exact endpoints. For labelled clause occurrences the lengths add across clauses, since a coordinate has one decoder. An empty clause has one vacuous box and costs one port. For disjoint sets of variables, taking products of the two families multiplies lengths and multiplies the upper bounds on charge. This follows by distributing a product over both unions, with no distributional assumptions.

## Proof of the intermediate bounds

For the upper bound partition $`[m]`$ into consecutive blocks of size $`\ell=\min\{m,1+\lfloor\log_2\lambda\rfloor\}`$ with the final block possibly shorter. On each axis use all nonempty subsets within one block and then take all products. For a block of size $j$ we have $`2^j-1\le j2^{j-1}`$ by counting element incidences. Thus the number of boxes is at most $`(m2^{\ell-1})^d\le L`$. Intersecting each $`P_i`$ with each block gives the stated refinement count.

For the lower bound include each address in each $`P_i`$ independently with probability $1/2$. The expected volume of $P$ is $`(m/2)^d`$, counting any empty product set here as volume zero. For a fixed box $B$ of side sizes $`s_i`$, put $`u=(\sum_i s_i)/d`$. Its probability of inclusion in $P$ is $`2^{-du}`$, and its volume is at most $`u^d`$ by the arithmetic–geometric mean inequality. Put $`h=4+2\log_2\lambda`$. Since $`u2^{-u}`$ decreases for $`u\ge4`$, the expected volume covered by **all** contained family boxes with $`u\ge h`$ is at most

```math
L(h2^{-h})^d=\left(\frac{mh}{16\lambda}\right)^d\le (m/4)^d .
```

Here $`4+2\log_2\lambda\le4\lambda`$ for $`\lambda\ge1`$. Some nonempty $P$ consequently has at least $`(m/2)^d-(m/4)^d\ge(m/4)^d`$ points remaining. Every other contained box covers at most $`h^d`$ points. Hence $`R_d^{1/d}\ge m/(4h)`$, proving (1). The random choice only proves existence. The protocols, decoders and cost guarantees are deterministic and exact.

## Checks and attribution

[Covers.lean](Covers.lean) checks the reduction in both directions in Lean 4.19.0 with `Std`. `necessary` assumes row tuples are onto, every prescribed collection of falsifying address sets has a column, and a fixed list of at most $r$ labels suffices for each valid sink. In the formal statement the list has $r$ slots, with padding by repetitions or irrelevant labels. The nonempty dictionary and positive budget here permit padding even for empty rectangles. `sufficient` gives a cover selectable by the row, with each selected port valid on all columns at the sink. Its set maps use the clause variables as axes. `binary_join` checks the independent local gate step for two child signals. Run `(cd lean && "$HOME/.elan/bin/lean" "$d/Covers.lean")` with `d` the absolute ticket directory. `#print axioms` reports none for `necessary` and only `propext`, `Classical.choice` and `Quot.sound` for the other two. The numerical bounds are hand proofs.

[check.py](check.py) checks 1,947 combinations of projected products and block sizes at $`(m,d)=(2,2),(3,3),(4,2)`$. The separate exact enumeration in `test_small_optimum` includes every family containing all singletons, using bit masks to minimize union size with overlaps allowed. The optima for budgets 3 through 7 at $`(3,1)`$ are $`3,2,2,2,1`$. For budgets 4 through 9 at $`(2,2)`$ they are $`4,2,2,2,2,1`$. Adding the whole square to its four singletons already achieves two. These checks do not prove (1).

For $d=1$ this is the classical set basis problem. [Ellis and Sudakov, JCTA 2011, pp. 2319–2320](https://people.math.ethz.ch/~sudakovb/disjoint-unions.pdf#page=2) distinguish the overlapping basis from the disjoint generator and credit the partition construction to earlier work. Their Theorems 4–5 address disjoint unions. The product construction here uses that same partition idea. The reduction for arbitrary local maps and the estimate via expected volume for products are hand deductions. Priority remains open. The singleton necessity also parallels [TRACE's private-word argument](https://github.com/amcnamara/research-complexity/blob/22b787595368522983ae5bd815214d7a8cbcd9ad/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-trace/Forced.lean), which counts physical terminals for restricted row families.
