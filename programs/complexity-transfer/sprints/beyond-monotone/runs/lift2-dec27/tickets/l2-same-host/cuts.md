# Letting every test choose its own cut

The [fixed interface](interface.md) result allows arbitrary monotone downstream computation but requires a common boundary. Here the boundaries can all be different. The new restriction concerns the positive inputs accepted by each test. This is an unconditional hand proof on **every** host of the ticket.

Use [the same gates, ports and charge](overlap.md). Suppose the redesigned separator is the conjunction of $r$ monotone tests $`F_i`$. Each necessarily accepts all raw rows. Test $i$ can use any bipartition $`S_i,\overline S_i`$, with crossing edges $`C_i`$. In this file a subscript on the cut letter refers to a test. Let $`B_i\subseteq C_i`$ contain just its nonbridge edges in $G$. All vector spaces below except in the tree estimate are binary.

For global edge address vectors $`x,\delta`$, form the **splice** of the row at $x$ on $`S_i`$ and the row at $`x+\delta`$ on the other side. At nonzero crossing differences this need not itself be a row. Let $`u_i`$ be the dimension of the span on $`B_i`$ of those differences $`\delta`$ for which $`F_i`$ accepts the splice for **every** $x$. Only the restrictions to $`B_i`$ are used in taking the span. Neither the accepted differences nor their original witnesses have to form a subspace.

For maximum degree $`\Delta`$ and edge expansion at least $`\alpha\gt0`$ put

```math
\rho=\frac{1}{1+\alpha^2/(16\Delta)},\qquad
\lambda=\frac{1+\rho}{2}\lt1.
```

Then

```math
1\ \le\ \sum_{i=1}^r \lambda^{u_i}. \qquad (1)
```

In particular at least one test has $`u_i\le\log_{1/\lambda} r`$. This statement uses no invariance hypothesis. Even one accepting rectangle in a given test can witness many of the differences if the acceptance condition admits translations. We give the gate consequence below.

## How connected slopes force a comparison

For any connected spanning edge set $D$, make the Bob tables $`b_e(j)=[e\in D]j`$. With the existing public charge $c$ the raw column requires incidence sums $`\partial_D x=c`$ using only edges in $D$. No quantification over other charges is needed.

Suppose test $i$ rejects this column. Each universally accepted difference for that test obeys

```math
\sum_{e\in D\cap C_i}\delta_e=0 .
```

Otherwise require $`\partial_D x=c`$ on the first shore and $`\partial_D x=c+\partial_D\delta`$ on the second. The right sides now have even total, since internal contributions on the second shore cancel in pairs. There is an $x$ by solving on a spanning tree of $D$. Its splice is contained in the rejected column, contradicting monotonicity. This works even when $D$ is disconnected **inside both** shores. It is essential that the difference is accepted at every base address.

All bridges of $G$ belong to $D$. Select $`u_i`$ differences independent on $`B_i`$. The rejection condition therefore imposes $`u_i`$ independent affine equations on the indicator of $`D\cap B_i`$, with constants supplied by bridges. There is a set of $`u_i`$ pivot coordinates in $`B_i`$ uniquely determined by the remaining bits whenever the equations hold.

## One distribution for all the tests

Take a uniform spanning tree $T$ of $G$, then retain each edge outside $T$ independently with probability one half in addition to all of $T$. Call the result $D$. For every set $Q$ of nonbridges we will show

```math
\Pr[Q\subseteq T]\le \rho^{|Q|}. \qquad (2)
```

For any specified $u$ pivot edges $J$ among nonbridges, reveal $T$ and all nonpivot bits. The remaining $`|J\setminus T|`$ random bits are independent. Satisfying all the equations has probability at most

```math
\mathbb E\,2^{-|J\setminus T|}
=2^{-u}\sum_{Q\subseteq J}\Pr[Q\subseteq T]
\le \lambda^u .
```

Every realization of the column must be rejected by some test. The union bound proves (1), with the **same** random $D$ for all cuts.

### Tree estimate

Here is a finite derivation of (2). For background compare [Burton and Pemantle, Theorem 4.2 and the finite-graph discussion at the end of Section 4](https://arxiv.org/pdf/math/0404048#page=17). The calculation below uses just reduced incidence matrices and a variational estimate.

For an edge $e$ of a connected multigraph, its uniform spanning tree inclusion probability equals

```math
\sup_{f}\frac{(f(e^+)-f(e^-))^2}
{\sum_{ab\in E}(f(a)-f(b))^2},
```

with nonconstant real vertex functions $f$. A loop has probability zero. To see the formula, orient edges arbitrarily and delete one row of the incidence matrix $A$. Each maximal minor is zero unless its edges form a spanning tree, in which case it is a unit up to sign by leaf elimination. Cauchy–Binet counts trees by $`\det L`$ for $`L=AA^{\mathsf T}`$. Deleting column $a$ of edge $e$ changes the determinant to $`\det L(1-a^{\mathsf T}L^{-1}a)`$ by the rank-one determinant formula. The complementary probability $`a^{\mathsf T}L^{-1}a`$ is exactly the displayed supremum by Cauchy–Schwarz in the $L$ inner product, fixing the deleted vertex at zero.

Conditioning on earlier included forest edges contracts them, by the bijection of spanning trees retaining the individual edge labels. Functions in the supremum are now restricted to be constant along those edges, so the probability cannot increase. An earlier cycle already gives zero joint probability. Thus it suffices to bound each original nonbridge's inclusion probability by $`\rho`$.

Delete that edge. The remaining graph has expansion at least $`\beta=\alpha/2`$. Any cut affected by the deletion had at least two edges and loses only one. On this remaining graph any nonnegative $g$ supported on at most half the vertices obeys

```math
\beta\sum_w g(w)^2
\le\sum_{ab}|g(a)^2-g(b)^2|
\le\left(\sum_{ab}(g(a)-g(b))^2\right)^{1/2}
   \left(2\Delta\sum_w g(w)^2\right)^{1/2}.
```

Integrate the cut inequality over superlevel sets of $`g^2`$ for the first step. The second is Cauchy–Schwarz. Apply the squared estimate to the positive and negative parts of $`f-m`$ for a median $m$. Their edge energies add to at most that of $f$, and $`\sum_w(f(w)-m)^2`$ is at least half the squared difference at the two deleted endpoints. The remaining energy is therefore at least $`\alpha^2/(16\Delta)`$ times that difference squared. Restoring the edge gives the desired supremum bound. This proves (2).

## What (1) prices in a physical circuit

Assume every cut has at least $`b`$ nonbridges. For instance if both shores are connected and each contains at least $`\gamma v`$ vertices, there are at least $`b=\alpha\gamma v`$ such edges for large enough $v$. Each crossing edge can be bypassed through another crossing edge and the two connected shores.

First suppose the two local parts of every global row are guaranteed to pass a common test alternative indexed by $`A_i x`$, where $`A_i`$ is a binary linear map of rank $`h_i`$ on **all** edge labels. The alternative accepts the product of the two local sets that pass it. Thus every kernel difference is universally accepted and $`u_i\ge b-h_i`$, by projecting the kernel. Some test must have $`h_i\ge b-\log_{1/\lambda} r`$. This prices the information in a label. Computing a label in binary need not cost one gate per possible value.

A gate conclusion holds under the following more general condition on accepted splices.

1. The test accepts all products in a collection of $`m_i`$ rectangles of left and right words covering every raw row.
2. If a splice passes the test, it still passes when adding the same arbitrary edge vector to both generating rows. This invariance is required only on splices, with no condition on other inputs beyond monotonicity.

Assign each row to one covering rectangle. Some rectangle gets at least $`2^{|E|}/m_i`$ rows. Splice a fixed one of these with each of the others, including itself. The differences all pass universally by condition 2. Projecting them to $`B_i`$ loses at most a factor $`2^{|E|-|B_i|}`$ in cardinality. Hence $`u_i\ge b-\log_2 m_i`$ and

```math
\max_i m_i\ \ge\ 2^{b-\log_{1/\lambda} r}. \qquad (3)
```

For a literal OR of ANDs of one left and one right monotone answer, use its physical term outputs as the rectangles. Each can employ arbitrarily large circuits and share producers. Discard duplicate outputs of the top conjunction and duplicate terms within each test. In a circuit of $s$ gates we have $`r,m_i\le s+P+2`$ even allowing individual input and constant terms. No sum of gate counts across tests is charged. Then

```math
\left(1+\frac{1}{\log_2(1/\lambda)}\right)
\log_2(s+P+2)\ \ge\ b .
```

In particular even varying the cut at every test requires $`2^{\Omega_{\alpha,\Delta,\gamma}(v)}`$ gates in this model. The same price applies to explicitly enumerating linear labels with one physical alternative per label, by the preceding rank bound. The argument also applies to other implementations when the indicated rectangle counts are bounded by a fixed polynomial in $`s+P`$. For a **single** cut and test, (3) requires at least $`2^b`$ rectangles. For an explicit boundary table with both shores connected, pinning every crossing address and calling any valid regional separator on each shore gives exactly this many alternatives if the cut has at least two edges. On a splice a matching pin gives a row on its side, and a mismatch gives an empty vertex and therefore rejection. Thus the test is invariant there regardless of solver behavior off the promise.

One can even replace the outer conjunction by an arbitrary monotone circuit of these test outputs, with no other inputs. Under condition 2, each test is constant on raw rows, by taking zero difference and translating the base point. Since the receiver accepts that vector and rejects each column vector, at least one test that is one on every row must be zero on the column. Apply the argument to just those tests that accept every row. Count distinct physical outputs in exactly the same way.

## Meaning for extraction

Combining many balanced partitions by AND is a natural way to cover different negative columns with different repairs. With explicit regional alternatives and the splice symmetry above, a polynomial simulation in $`N(G)=C_1(G)+1`$ by that route already implies $`\log_2 N(G)=\Omega(v)`$ on the family. The proof has no absolute lifting premise. Given an available balanced connected bipartition, the converse follows from a single table with row enumeration. This is a second obstruction to a relative proof that bypasses the absolute exponent, with **no fixed partition**.

For an unrestricted monotone redesign the inequalities on the $`u_i`$ still hold, but a general small DAG need not have a small rectangle description across any such cut. Translation invariance on splices is also a real hypothesis for the pigeonhole argument. For example, a test can accept only splices with the same value of a nonlinear Boolean function of crossing addresses. This can be implemented on splices by a disjunction of two products of monotone local tests, using the available tuple indicators as positive rails for each address value. With the function testing equality to the all-zero address string, no nonzero crossing difference works at **every** base address, although a single rectangle contains almost all rows. This test is only an illustration of the failed inference from a row cover. It makes no claim of rejecting all columns.

Nothing here forbids a pair of other connected subgraphs retaining fixed powers of the original cost, or a polynomial comparison by another circuit.
