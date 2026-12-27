# The cost of a path when source queries are limited

**Result.** For clocked bit evaluators on digraphs with loops, keep the [ranked path construction](path.md) and require zero output unless the path begins with `1,2`. Give each evaluation of a path access to the source only by $q\ge2$ bit queries. At a source bound of 12, two adaptive queries per path suffice with 39 vertices. Two queries fixed in advance require 40, and 40 suffice. Both optima allow use of **all** shorter lengths. The [calculation below](#a-strict-vertex-saving) concerns the worst case over source tables.

## Access and correctness

A path labelling beginning with `1,2` specifies one deterministic test. Each test can use its own query tree. Its only information about the source $E$ comes from answers to the queries. The size map, preprocessing, query trees and choice of which labellings to use are independent of $E$. A clock can be used to run the subroutine without disclosing any information to the test. The compiler plugs in that subroutine once, independent of the unary bound. The desired disjunction is exact over all paths through the translated bound. As in [the reduction](path.md), a positive test gives a disagreement with the mate starting `2,1`. Conversely any disagreement implies a positive test. These conditions define the **anchored** model used here.

A nonadaptive test chooses all its queries before seeing any answer. An adaptive test may branch, and the construction uses just one answer before fixing the other queries. The upper bounds are uniform with effective polynomial clocks. The lower bounds even permit arbitrary deterministic computation between queries. They use neither a restriction on the inspector nor a conjecture about computational complexity. They do require the specified access and rejection rule. In particular a compiler free to inspect the description of $E$ falls outside these lower bounds.

## How many tests are necessary?

Fix $u\ge2$, with $N=2^{u^2}$ labelled matrices. Write $H=2^{u^2-u}$ and $R=(u+1)H$. Each isomorphism class has a matrix with the diagonal sorted in descending order, so there are at most $R$ classes. Let $B$ count tests available through the translated bound for $u$. If the vertex bound is $V$ then $`B\le\sum_{i=0}^{V-2} i!`$. Only the suffix is free. Necessarily

```math
q B \ge N-4 \quad\text{(adaptive)},\qquad
(q-1) B \ge N-R \quad\text{(nonadaptive)}.
```

For this argument hold the source identically zero on all other sizes. Every assignment on size $u$ is possible since a finite lookup table at one fixed size extends to a clocked program.

* Exactly four matrices are fixed by all permutations. The diagonal and the off-diagonal are the two orbits of cells. Each of the other $N-4$ point flips of the zero table creates a disagreement. Some test must change its answer. The [zero-transcript bound](blocks.md) applies, even if a test repeats queries or queries other sizes.
* For fixed queries, join all matrices of size $u$ in each query set, losing at most $q-1$ components per test. Every isomorphism class must end up inside one component. Otherwise assign one component bit 1 and the rest bit 0, splitting that class. Each test sees a restriction of an invariant table, namely the appropriate constant on size $u$ and zero elsewhere. Such inputs must give zero on every test. Thus at most $R$ components may remain.

These bounds concern the entire list of tests. They allow tests shared across sizes or classes. A single query cannot detect any disagreement in this model, since its answer always agrees with some invariant table.

## Uniform construction

Partition the matrices by stable sorting of the diagonal. A **root** has $j$ leading loops, followed by $u-j$ unlooped vertices, and an arbitrary off-diagonal word of length $u^2-u$. From each root form $`t_j=\binom{u}{j}`$ matrices by moving the looped vertices to any $j$ positions, preserving the relative order inside each of the two groups. Apply the move to rows and columns together. Every matrix lies in exactly one such set. Its diagonal specifies the chosen positions, and stable sorting recovers the root. These sets refine the isomorphism classes.

Use the [one-set tests](blocks.md) on each set, with cost $L(t,q)$ equal to $A(t,q)$ for adaptive tests or $F(t,q)$ for fixed queries. They force agreement with the sorted root if all tests give zero. This alone misses disagreements, for instance on a loopless two-vertex graph with one arc. Its set has size one. For each root reserve an additional $u-1$ tests comparing it with each simultaneous adjacent exchange within a constant diagonal block. Return zero at the boundary between the blocks. This budget includes redundant comparisons.

If two matrices are isomorphic then their roots are isomorphic by a permutation preserving the two blocks. Such permutations are products of adjacent exchanges within those blocks. Every intermediate matrix is itself sorted and has its own tests. Hence absence of a positive test forces agreement throughout each isomorphism class. Conversely every detected difference is between isomorphic matrices. The additional tests alone would miss the source that returns just the first diagonal entry.

**Indexing.** The number of slots at size $u$ is

```math
S_u = H\sum_{j=0}^{u} \bigl(u-1 + L(t_j,q)\bigr).
```

Use suffix ranks $0,\ldots,S_u-1$ at $`V(u)=2+K(S_u)`$ where $K$ is the inverse factorial threshold in [the reduction](path.md). Set $V(1)=2$ and reject there. Reserve the first slots in each root for its $u-1$ adjacent tests. To decode, subtract the total widths of the sections for successive values of $j$. Divide the remaining rank by the per-root width. The quotient is the off-diagonal word and the remainder selects the test. No root list is enumerated. For a local test compute the indices of its requested positions directly from the row or batch number. Decode a subset rank in lexicographic order by counting completions that include the next vertex, using binomial coefficients. This constructs only the requested matrices.

**No collisions.** Since $`\sum_j t_j=2^u`$, for $u\ge2$ and $`k=K(S_u)`$,

```math
u!\le H \lt (u^2-1)H\le S_u\le uN\le (u^2+u)!,
\qquad u\lt k\le u^2+u.
```

Here $u\le2^{u-1}$, and each factor after $u!$ in $(u^2+u)!$ is at least two. The lower bound for $S_{u+1}$ and upper bound for $S_u$ give $`S_{u+1}/S_u\ge(u+2)2^u\gt u^2+u`$. Thus $`k!\lt k S_u\lt S_{u+1}`$. The inverse size search, gap rejection, prefix test and exchange are as in [the first code](path.md). Arithmetic has polynomial bit cost, and the clock pays for at most $q$ applications of the supplied evaluator. This preserves the unary bound and both polarities with a fixed description.

**Tightness in slots.** Put $d=q$ for adaptive tests and $d=q-1$ for fixed queries. Since $`L(t,q)\le t/d+1`$,

```math
S_u\le N/d+uR,\qquad R/N=(u+1)2^{-u}.
```

Thus the leading test counts are sharp. In particular, there is a factor of two between the two costs at $q=2$ before rounding to factorials. The same estimates allow a fixed nondecreasing, polynomially bounded, polynomial-time computable cap $q(u)\ge2$ given in the compiler. Require at most $q(u)$ queries on any path through $V(u)$ for the lower bound. For the upper bound use the cap at each decoded size. The size comparison above works across changes of cap, and $duR/N$ still tends to zero.

## A strict vertex saving

For $q=2$ denote the two values of $S_u$ by $S_A,S_F$ respectively. Set $`P_k=\sum_{i=0}^k i!`$. At $u=12$ and $k=37$ direct integer arithmetic gives

```math
2P_{k-1}\lt N-4\le 2S_A,\qquad
S_A\le k!\le P_k\lt N-R\le S_F\le(k+1)!.
```

Thus $k+2$ and $k+3$ are the respective optimal vertex counts in the anchored model. The same test passes at $(u,k)=(31,162),(37,216),(45,298)$. Even if a fixed-query construction distributed tests over all shorter paths it could not save the last vertex here.

Run `python3 -B groups.py` in this directory. [The control](groups.py) checks 81,900 Boolean tables on sets of sizes 1 through 12 with caps 2 through 6, counting both access rules. It partitions all matrices on at most three vertices, checks the path slots and swapped mates against the decoded queries, and tests every answer table within every full orbit for caps 2 through 4 (28,536 checks with repetitions). It verifies subset unranking through ten vertices, size growth through 40 with alternating caps, and the strict inequalities by exact integers. The lower bound for single flips and the cyclic choice of queries have [Lean coverage](blocks.md#formal-coverage). The graph partition, nonadaptive converse, compiler and cost estimates are hand deductions.
