# Learning constraints from matching failures in positive exact-one SAT

**20 December 2026.** Follow-up to [§7 of the cubic matching preprint, version 3](https://github.com/amcnamara/research-complexity/blob/f995f37d036481b7915cb3c56c6dccb5090f4412/preprints/CubicMatching.pdf#page=17). This note concerns the projection onto the exceptional variables. It leaves the preprint, its theorems and the class objectives unchanged.

**Question.** When a matching check fails after a solver sets the exceptional variables, what constraint on those variables can the solver retain? Two families of constraints below have the same maximum violation on integral choices. One family can be exponentially more succinct on some inputs. This suggests comparing propositional, linear and parity reasoning on the *same* exact-one instances.

## Exact projection at Boolean choices

Suppose each variable appears positively in either two or three distinct constraints, at most once per constraint. Make the constraints vertices of a graph $G$. Each twice-occurring variable is an ordinary edge. Parallel edges are allowed. Each of the $k$ remaining variables corresponds to a triple $t$ of vertices, with choice bit $`x_t`$. Require that chosen triples are pairwise disjoint. Overlap is already a local contradiction. Write $R$ for their union and $`H=G-R`$.

A choice extends to a satisfying assignment precisely when $H$ has a perfect matching. More generally the smallest number of uncovered constraints, forbidding double coverage and fixing the triple choices, is $`d(x)=|V(H)|-2\nu(H)`$. The enumeration baseline takes at most $`2^k`$ matching checks. [Byskov, Madsen and Skjernaa, §2.2.1](https://www.brics.dk/RS/03/30/BRICS-RS-03-30.pdf) use the sparse-variable strategy in exact satisfiability algorithms. A bound in terms of total variables does not automatically improve the exponential base in $k$.

For a fixed set $S$ of vertices of the **original** graph let $`\mathcal C_S`$ be the components of $`G-S`$. Put $`a_S(x)=|S|-\sum_t |t\cap S|x_t`$. This counts available vertices of $S$. Define the parity bit $`p_C(x)`$ to be the residue in $`\{0,1\}`$ of $`|C|-\sum_t |t\cap C|x_t`$ modulo two. For fixed $C$ it is an XOR with a possible constant flip. Consider two scores, with sums and comparisons over the integers.

```math
P_S(x)=\sum_{C\in\mathcal C_S} p_C(x)-a_S(x).
```

```math
L_S(x)=
\sum_{\substack{C\in\mathcal C_S\\ |C|\ \mathrm{odd}}}
\left(1-\sum_{t\,:\,|t\cap C|\ \mathrm{odd}} x_t\right)
-a_S(x).
```

**Claim.** For every disjoint Boolean choice,

```math
\max_{S\subseteq V(G)}L_S(x)=
\max_{S\subseteq V(G)}P_S(x)=d(x).
```

**Proof.** For an originally odd component let $j$ count selected triples meeting it oddly. Its contribution to the first sum in $L_S$ is $`1-j`$, at most the parity bit of $`1-j`$. Originally even components contribute zero to that sum. Thus $`L_S\le P_S`$.

Each $`C\setminus R`$ of odd order must either leave a vertex exposed or use a matching edge to $`S\setminus R`$. There are no edges to other components and the receiving vertices are distinct. This holds even if deleting $R$ splits $C$. Hence $`P_S\le d(x)`$.

Take a maximizing set $U$ for the [Tutte–Berge formula, Theorem 1](https://math.mit.edu/~goemans/18438F09/lec3.pdf) on $H$. Set $`S=U\cup R`$. Then $`G-S=H-U`$, no selected triple meets a remaining component, and $`a_S(x)=|U|`$. Both scores equal the number of odd components of $`H-U`$ minus $`|U|`$, exactly $`d(x)`$. This proves the claim.

**Learning rule.** A failed integral choice supplies a set $S$ from one maximum matching computation with a returned barrier, or via the polynomial-time exposability tests of the preprint. Freeze $S$ and recompute the coefficients against *all* triples of the original instance. Retain $`P_S(x)\le0`$ or its weaker linear consequence $`L_S(x)\le0`$. Both exclude the failed choice and are valid for every completable choice. The parity version can be written as a cardinality comparison on XOR outputs and copies of choice bits. This is a separation procedure for integral choices. No fractional separation, short sequence of cuts, or improved worst-case search time follows.

## A bounded-width family requiring exponentially many linear inequalities

For $`k\ge1`$, form a chain of $`3k`$ triangles. Each has left, right and terminal vertices. Add an edge from the right vertex of each triangle except the last to the left vertex of its successor. For each consecutive block of three triangles introduce one exceptional variable covering their three terminals. All these triples are disjoint. There are $`9k`$ constraints, each of width two or three.

After a choice, each triangle retains either two or three vertices. Let $`b_j`$ be the bit indicating use of the bridge after triangle $j$, with $`b_0=b_{3k}=0`$. Write $`n_j`$ for the retained order. The only requirement in a triangle is

```math
b_{j-1}+b_j\equiv n_j\pmod 2 .
```

Indeed the bridge endpoints are distinct and always present. Removing the used endpoints leaves zero or two vertices whenever the parity condition holds. A remaining pair is adjacent. Propagating from the left succeeds exactly when the total retained order $`9k-3\sum_t x_t`$ is even. Thus the entire projection is the single parity condition $`\sum_t x_t\equiv k\pmod 2`$. It is captured by $`P_\varnothing\le0`$ since the original graph is connected. Summing all the exact-one equations modulo two also finds it immediately.

Every real linear inequality valid on all feasible Boolean choices excludes at most one infeasible choice. For two distinct infeasible words, flip a common differing coordinate in both. The two new words are feasible and have the same vector sum as the original pair. A linear inequality strictly violated by both original words contradicts validity on both new words. There are $`2^{k-1}`$ infeasible choices. One inequality per excluded word also suffices by requiring at least one differing bit. The same exact count applies to clauses on the choice bits alone.

This is the classical [Jeroslow parity obstruction](https://doi.org/10.1016/0012-365X(75)90003-5) realized in a sparse exact-one instance. Parity through perfect matchings has extensive precedent, including [Cai and Gorenstein on matchgates](https://theoryofcomputing.org/articles/v010a007/). The lower bound concerns an exact static conjunction after projection, without auxiliary variables. The chain is satisfiable and easy to solve. The bound gives no lower bound for deciding SAT or for producing a refutation.

## One nonempty barrier still helps after every global XOR equation

Take two copies of the chain with exception words $X$ and $Y$ of length $k$ each. Add three vertices $u$, $v$, $w$. Join $u$ by one ordinary edge to the first left vertex of each chain. Join $v$ to $w$. Add one triple on $`\{u,v,w\}`$ with choice bit $z$. There are $`2k+1`$ exceptions and $`18k+3`$ constraints, all of width two or three. The constraint-variable incidence graph is connected. The ordinary graph alone has a separate pair $v$, $w$.

Let $A$ and $B$ be the parities of the retained orders of the two chains. For example $`A=(k-\sum_i X_i)\bmod 2`$. **The exact projection is the integer equation**

```math
A+B+z=1.
```

The bridge into each chain must be used precisely when that chain retains odd order. The same triangular propagation proves sufficiency starting with that prescribed incoming bridge. When $`z=1`$ both bridges are unavailable, and when $`z=0`$ exactly one must cover $u$ while the pair uses its ordinary edge.

The empty-set inequality imposes $`A+B+z\equiv1\pmod 2`$, since the separate pair always retains even order. This single XOR captures **all** valid affine equations over the binary field on the exception bits. Indeed the affine map to $`(A,B,z)`$ is onto. The feasible vectors are the full preimage of the three unit vectors, which affinely span the odd-parity plane. Taking full fibers adds every kernel direction, giving affine dimension $`2k`$ upstairs. The one additional comparison $`P_{\{u\}}\le0`$ says $`A+B\le1-z`$. These two tests together are exact.

In contrast, allow every global affine equation free of charge and require any remaining tests to be linear inequalities over the reals on the original exception bits. Restrict to $`X=Y`$ and $`z=1`$. The global XOR now holds identically. Feasibility requires $`A=0`$, precisely the single-chain parity test on $X$. Every real linear inequality still restricts to a linear inequality on $X$. The midpoint argument therefore requires at least $`2^{k-1}`$ inequalities. This is exponential in the total number of exceptions. For $`k=5`$, of the 2,048 assignments, 1,024 pass global parity and the nonempty barrier removes 256 more, leaving 768 feasible choices.

**Interpretation.** The distinction is between imposing affine equations directly on the choice bits and using the values of parities inside a counting comparison. Two auxiliary parity bits expose a three-input exact-one constraint. A solver allowed to retain those bits can express it cheaply. The example does not separate general solvers with auxiliary variables or lower-bound adaptive running time.

## What to test next

Can a short proof of a reusable barrier comparison be derived from the input exact-one equations with the degree, size and AND-depth guarantees of the preprint? For a fixed $S$, try giving each component with odd residual order a conditional mark and showing that marked boundary edges consume distinct available vertices of $S$. Theorem 1.2 currently compiles a contradiction for a fixed graph. Free triple choices require a derivation of a relation on the original bits. [Gocht and Nordström](https://arxiv.org/abs/2209.12185) provide relevant background on certifying parity reasoning in pseudo-Boolean proofs.

A second problem is to bound the number of comparisons needed as the graph varies. A single failed assignment yields a valid violated inequality. The maximum-violation identity alone does not bound how many such inequalities a proof needs.

These deductions use established matching and parity arguments. Priority for the exact formulation has not been assessed. No change to a research window or class-proof obligation is implied.

**Checks.** Run `python3 -B metrics/cubic_matching_xsat.py` using the [standard-library script](cubic_matching_xsat.py). It compares both maxima with direct optimization on 12,595 graph and selected-triple pairs. This covers every labeled simple graph on one through five vertices, all spanning subgraphs of a fixed path on six vertices and all disjoint triple selections on each. It also checks the chain for one through nine exceptional variables by direct perfect matching search, and the coordinate flip for all pairs of rejected words. For the two-chain family it tests every assignment, both barrier scores, the affine dimension of the feasible set and the diagonal rejection count for one through five bits per chain. These finite checks test implementation and small cases. The arguments above cover arbitrary sizes.
