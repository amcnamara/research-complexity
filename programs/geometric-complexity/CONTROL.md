# The decision, two formulations and the first obstruction

[Program](README.md) · [Source register](LITERATURE.md) · [Open tests](FRONTIER.md)

## A total Boolean language

Let $`n\ge 1`$, $`d=n+\binom n2`$, $`p(x)=((x_i)_{1\le i\le n},(x_i x_j)_{1\le i\lt j\le n})`$ for $`x\in\{0,1\}^n`$ and $`C_n=\mathrm{conv}\{p(x)\}`$. Use singles first and lexicographic unordered pairs next. The redundant symmetric matrix convention is linearly equivalent. Write $`h_K(a)=\max_{y\in K}a\cdot y`$ for a nonempty polytope.

Given $n$ in unary, $d$ signed binary integers $a$ and a signed binary threshold $b$ in a self-delimiting encoding, accept exactly when $`h_{C_n}(a)\ge b`$. Reject malformed strings. Charge all bits. A witness $x$ suffices. For a graph, give each vertex weight one and each missing pair weight $-(n+1)$, with other weights zero. Any subset containing a missing pair scores below zero. The empty subset scores zero. The optimum equals the clique number. This gives NP-completeness by the standard CLIQUE theorem. Conversely, binary search between plus and minus the sum of absolute coefficients recovers the value with polynomially many threshold queries of polynomial bit length.

## The exact implication

An extended formulation describes a polyhedron by linear constraints in extra variables together with a projection onto the desired polytope. Count inequalities for ordinary extension complexity $`\mathrm{xc}`$. In a uniform construction also pay for every coefficient, equality, projection, dimension, bit and generation step. Use nonempty bounded projected sets.

The target is a single polynomial-time generator on $1^n$ of two rational extended formulations with projections $`Q_n,R_n`$ into the same $d$ coordinates satisfying

```math
C_n+Q_n=R_n,\qquad h_{C_n}(a)=h_{R_n}(a)-h_{Q_n}(a).
```

The identities are equivalent by support additivity and separation of compact convex sets. Equality on integer directions suffices by homogeneity and continuity. The two feasible sets are fixed before $a$ arrives.

* **Construction implies P = NP.** Optimize the two rational linear programs on binary objectives by polynomial-time linear programming. Subtract exactly and compare. This direction uses no December manuscript.
* **P = NP implies construction, subject to V3.** The verifier and binary search give uniform value computation. Apply Kolman, Koreček and Tiwary, [Corollary 1.5](https://arxiv.org/pdf/2612.21167v1#page=5), to this integral, nonempty family of polynomial dimension with unit coordinate bound. Their statements 1 and 3 give the required generator. Statement 4 also yields polynomial-time constructible circuits with max, addition and subtraction computing the support function on all real inputs. [V4, Corollary 1.4 and §10.4](https://hexagonmath.org/pdf/2612.00451v1#page=5) gives a parallel route for this homogeneous function with integral slopes. Keep the papers as separate dependencies. Their proofs have not been audited here.
* **Lower bound.** Excluding every such polynomial-time generator rules out P = NP under that forward compilation theorem. A stronger sufficient target is superpolynomial $`\min_{Q}\big(\mathrm{xc}(Q)+\mathrm{xc}(C_n+Q)\big)`$, even allowing real coefficients. Under V4 this would exclude NP inside P/poly by the same value argument with nonuniform circuits. Existence of small real formulations alone gives no algorithm here. Polynomial-size rational descriptions of polynomial bit length without a generator give a nonuniform upper bound.
* **Quantifiers.** A uniform obstruction must defeat each generator with its own polynomial clock on at least one length. A size obstruction must defeat every polynomial bound at arbitrarily large lengths. Fixing the summand, the fan, depth, a triangulation, positivity of all intermediate operations or one input representation needs a costed reduction back to the target.

## Controls for the first review

The following elementary tests are candidates for independent checking. They carry no priority claim. Both apply to arbitrary nonempty polytopes $Q$ in these coordinates. Set $`R=C_n+Q`$.

### A cover by optimizing faces

For each nonempty $`A\subseteq[n]`$, define $`a_A`$ by unit singles in $A$, pair weights $-2$ within $A$, zeros elsewhere. At $p(x)$ the score is $2t-t^2$ for $t$ the intersection size of $A$ and the support of $x$. The support value is one. The slack is $(1-t)^2$.

Let $k$ be the smallest number of points of $Q$ such that every one of these directions is maximized by at least one of them. If $`r=\mathrm{xc}(R)`$, the baseline is

```math
k(r+1)+1\ \ge\ (3/2)^n.
```

Assign each row to a maximizing point $q$ in the cover. For that block use the same columns $`p(x)+q\in R`$ for all its rows. The support slack of $R$ on this block is exactly $(1-t)^2$. A lift with $r$ inequalities gives a sum of at most $r+1$ nonnegative rank-one matrices on the block. Indeed choose one feasible lift per column. Express each valid support inequality by nonnegative multiples of the defining inequalities, equality terms and a nonnegative constant via linear programming duality. Evaluate on those lifts. Extend row factors by zero outside the block. Include the empty row as a separate all-ones matrix. Each nonnegative rank-one summand covers a rectangle avoiding intersection size one. The rectangles cover all disjoint pairs, so [C1, Theorem 1 and its proof](https://arxiv.org/pdf/1307.3543#page=3) gives the bound. Using the empty row as a support equality would be incorrect.

For an axis-aligned box $Q$, one corner optimizes every row. Take upper ends on singles and lower ends on pairs. Thus even a box with exponentially many vertices leaves a large cost on $R$.

### Why this cannot settle the problem

Let $`e_i`$ denote single-coordinate vectors, $`u=\sum_i e_i`$, $`g_i=(n+1)e_i-u`$ and $`Q=\sum_i[0,g_i]`$ with zero pair coordinates. This is a linear image of the unit cube with $2n$ inequalities. For each nonempty $A$ the dot product with $`g_i`$ is $`n+1-\lvert A\rvert`$ inside and $`-\lvert A\rvert`$ outside. All signs are strict. The unique optimum is $`\sum_{i\in A}g_i`$, different for each $A$ since the generating matrix has eigenvalues $1,n+1$ on the singles space, with respective multiplicities $1,n-1$. Hence $k=2^n-1$. A large cover alone says little about the cost of $Q$. This example gives **no upper bound on the cost of $R$**.

### A pinned variable repairs this failure

Suppose $`n\ge 2`$ and every pair coordinate is constant throughout $Q$. Allow arbitrary variation of the singles. Index nonempty rows by $`A\subseteq[n-1]`$. Put coefficient one on pairs $(i,n)$ for $`i\in A`$, coefficient $-2$ on pairs inside $A$, and zero elsewhere, including every single. On the columns with $`x_n=1`$ the score is again $2t-t^2$. On the other columns it is $`-t(t-1)\le0`$. Thus these are true support tests of value one on the whole polytope. Every point of $Q$ maximizes every row. The block proof now gives

```math
\mathrm{xc}(R)+2\ \ge\ (3/2)^{n-1}.
```

The same argument works on any set of coordinates indexed by a clique of constant pair entries, using one vertex as the pin. This repairs the test even for the projected cube above. It leaves the case of varying pair entries open. The observed failure was a property of the selected rows.

Run `python3 -B programs/geometric-complexity/controls.py` for finite checks. The enumerations test arithmetic and examples. They do not verify the general factorization argument or either compilation theorem.

## An explicit topological comparison

On an explicitly listed finite simplicial 2-complex, a binary 1-cycle $b$ and a binary budget $B$, ask whether a subset of at most $B$ triangles has mod-two boundary $b$. Invalid inputs and nonboundaries are no instances. This language is in NP by checking incidence parity and size. [F1](LITERATURE.md#filling-and-duality) supplies NP-hardness already for unweighted complexes of coface degree three. The unrestricted test of whether any filling exists is linear algebra. Signed integer degree, minimum support over the binary field and multiplicity of solutions are distinct quantities.

A single triangle and its subdivision into three by coning from an interior vertex have the same marked boundary. The boundary has unique filling of cost one or three respectively, since each outer edge forces its incident triangle. Wedge a copy of each disk at one vertex and mark one outer cycle or the other. The underlying complex is now identical, as are ordinary constant-filtration barcodes. The two costs remain different. Any claimed topological invariant of cost should explain this example. An efficient solution of the full decision problem would imply P = NP. A lower bound only for a chosen way of simplifying the disks would need a separate transfer.
