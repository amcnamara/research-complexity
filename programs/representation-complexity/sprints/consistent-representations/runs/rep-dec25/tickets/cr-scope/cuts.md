# What optimized nonnegative cut tests can detect

SYNTH · `rep-dec25/cr-scope` · 26 December 2026 UTC · `simulation`

**Result for COINS.** Even with all nonnegative test matrices, all diagonal row and column rescalings and all bipartitions, the rank inequalities below are simultaneously feasible with the source tree's own numerical width budget. This does **not** construct a common amplitude. The distinction matters for a proposed obstruction using multiple restrictions of one amplitude vector. A proof would have to use relations among the witnesses beyond these separate inequalities.

## From scalar amplitudes to a joint rank

[Zhang v1.1.0, Theorem 7.2, pp. 22–23](https://zenodo.org/api/records/25632540/files/Zhang2026_Unstructured_SoS_PC_Euclidean_Tensor_Geometry.pdf/content#page=22) bounds the **sum** of matrix ranks when each amplitude has its own cut crossing at least $b$ edges of a graph consistency law with $q$ states per edge. At total variation error $`\tau`$ the lower bound is $`(1-\tau)^2q^b`$. This part uses elementary norm inequalities. The argument below takes one cut at a time and bounds the **joint** rank, charging no extra factor for the number of amplitudes. It does not assume the tensor price theorem.

Let $P$ be a probability table on two finite sets. A cut of a word gives a row $x$ and column $y$. Optimize over entrywise nonnegative test matrices $W$ by setting

```math
K(P)=\max_{W\ge0,\ \lVert W\rVert_{\mathrm{op}}\le1}
\left\langle W,\sqrt P\right\rangle^2 .
\qquad (1)
```

The root is entrywise. For a real or complex amplitude vector $`v(x,y)`$ of squared norm $`P(x,y)`$, let $r$ be the rank of the matrix with row $x$ and column $`(y,j)`$, entry $`v_j(x,y)`$. Then $`K(P)\le r`$. In fact expand in an orthonormal basis of its column space,

```math
v(x,y)=\sum_{i=1}^r a_i(x)b_i(y),\qquad
\sum_i \lVert b_i\rVert_F^2=1 .
```

Here $`b_i(y)`$ is vector valued. The triangle inequality gives $`\sqrt{P(x,y)}\le\sum_i |a_i(x)|\lVert b_i(y)\rVert_2`$. Taking the pairing with $W$ gives at most $`\sum_i\lVert b_i\rVert_F\le\sqrt r`$ by the operator norm and Cauchy–Schwarz. The bound retains arbitrary signed cancellations in the amplitudes.

For a proposal law $Q$ at variation distance $`\tau`$ from a target $P$, use $`W=\sqrt P/\lVert\sqrt P\rVert_{\mathrm{op}}`$ in (1) for $Q$. The affinity is at least $`1-\tau`$ by summing pointwise minima. Thus the joint rank for $Q$ is at least $`(1-\tau)^2/\lVert\sqrt P\rVert_{\mathrm{op}}^2`$. At a cut crossing $b$ graph edges in Zhang's Definition 2.3, deleting zero rows and columns of $`\sqrt P`$ leaves $`q^b`$ constant rectangular blocks on disjoint row and column sets. Each has squared Frobenius norm $`q^{-b}`$ and rank one, so the bound is $`(1-\tau)^2q^b`$. The scalar $`\sqrt P`$ attains rank $`q^b`$ at zero error. This is a positive control for the common-cut test.

## Exact value of the optimized test

With logarithms in base two,

```math
K(P)=\min\{c:\ P(x,y)\le c\,p(x)q(y)\ \text{for all }x,y,\ p,q\ \text{probability vectors}\}
=2^{J_\infty(X;Y)} .
\qquad (2)
```

The last equality uses [Lapidoth and Pfister, Two Measures of Dependence, Eq. (1)](https://arxiv.org/pdf/1607.02330v4#page=1), [Entropy 2019](https://doi.org/10.3390/e21080778). Their Lemma 6 identifies the corresponding **unoptimized** reciprocal squared spectral norm above with $`2^{J_{1/2}}`$. The following proof gives the equivalence for optimization over $W$.

Let $D$ consist of real matrices dominated entrywise by $`uv^\top`$ for nonnegative unit vectors $u,v$. This set is closed by compactness of the choices of $u,v$, and contains every matrix below a member. It is convex. Indeed, a convex combination of outer products with coefficients $`\lambda_i`$ is bounded entrywise by the outer product of the two unit vectors

```math
u(x)=\sqrt{\sum_i\lambda_i u_i(x)^2},\qquad
v(y)=\sqrt{\sum_i\lambda_i v_i(y)^2}
```

by Cauchy–Schwarz. For $`W\ge0`$, the support function of $D$ at $W$ equals $`\lVert W\rVert_{\mathrm{op}}`$, since absolute values of the optimizing vectors suffice. For any negative entry in $W$ the support function is infinite. Consequently $`\sqrt P\in tD`$ for $`t\gt0`$ exactly when every nonnegative test has pairing at most $`t\lVert W\rVert_{\mathrm{op}}`$. The reverse direction is finite-dimensional strict separation of a point from a closed convex set. Square the least such $t$ to get (2). For independent products across matched splits $K$ multiplies, by tensoring the two optimal test matrices for the lower bound and the two product majorants for the upper bound. This also follows from the known additivity of $`J_\infty`$.

### Optimizing the input weights

Delete zero columns. Write $`P(x,y)=C(x\mid y)d(y)`$ where $C$ is column-stochastic. Put $`m_x=\max_y C(x\mid y)`$, $`B=\sum_x m_x`$. Then

```math
\max_{d\ \text{probability vector}} K(C\,\mathrm{diag}(d))=B .
\qquad (3)
```

Indeed, $`P(x,y)\le m_xd(y)`$ gives the upper bound by (2). Assign each row to a maximizing column $`y(x)`$ and let $`M_y=\sum_{x:\,y(x)=y}m_x`$. Take $`d(y)=M_y/B`$. In row $x$ of the test put $`\sqrt{m_x/M_{y(x)}}`$ in the assigned column and zero elsewhere, skipping zero rows. The nonempty columns are orthonormal. Each row contributes $`m_x/\sqrt B`$ to the pairing, proving equality. If only strictly positive column weights are allowed, take a limit.

This is exactly $`B_4`$ of [Lee, Wei and de Wolf, arXiv v1, Definition 23 and Theorem 24](https://arxiv.org/pdf/1407.4308v1#page=10), a lower bound on positive semidefinite rank. Allow arbitrary nonnegative row scaling before normalizing the columns as well. The resulting supremum is their $`B'_4`$ (Definition 25 and Corollary 26, [journal version](https://doi.org/10.1007/s10107-016-1052-0)). In particular the supremum is invariant under transpose, since it is (1) optimized over both diagonal scalings followed by normalization. These scalings need not be efficient circuit operations. They preserve or decrease the matrix rank at this cut by scaling the corresponding amplitude rows and columns, with the column factor repeated for every output coordinate.

**Attainment matters.** Definition 25 writes a maximum. For the matrix with rows $`(1,1)`$ and $`(0,1)`$, row weights $`(a,b)`$ with both columns normalizable require $`a\gt0`$. The value is $`1+b/(a+b)\lt2`$ with supremum two. Dropping the vanished first column at $`a=0`$ yields one. Taking a supremum keeps the published lower-bound implication valid. This qualification follows directly from the example.

**Strict improvements on a positive law.** Let $`P=\frac1{18}\left(\begin{smallmatrix}9&1\\4&4\end{smallmatrix}\right)`$. The identity test gives $`K(P)\ge25/18`$. The outer product of $`(\sqrt3,\sqrt2)`$ with itself dominates $`\sqrt{18P}`$, giving equality. Column optimization gives $`9/13+4/5=97/65`$. For positive row weights $`(a,b)`$ set $`t=4b/a`$. The gap from $`3/2`$ is

```math
\frac32-\left(\frac9{9+t}+\frac{t}{1+t}\right)
=\frac{(t-3)^2}{2(9+t)(1+t)} .
```

So both optimizations improve the test strictly. On the diagonal law with masses $`9/25,16/25`$ the same argument gives $`49/25`$ before optimization over columns and two afterward.

## Why the whole set of tests still fits

Normalize any nonzero smooth monotone structured source of $S$ edges on a finite domain. Use its own binary tree. As in the [existing tree construction](../../../../../../../../metrics/information-dec20b/j20-coins-monotone.md) at `bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1`, label each nonroot tree edge $e$ by a gate at its child scope, with $`s_e`$ possibilities. A singleton table gives the gate value. At each internal node accumulate all same-scope sum coefficients into the pairs of child gates of the product units. These tables are nonnegative, including in the presence of DAG reuse. Select the original output at the root. Distinct child scopes have disjoint gate sets, hence $`\sum_e s_e\le S+1`$.

For **any** bipartition of the leaves and **any** set $F$ of tree edges separating the two sides, fixing the labels on $F$ splits the nonnegative contraction into a product of a function on each side. Assign components with no observed leaves to either side. The resulting mixture has at most $`\prod_{e\in F}s_e`$ terms. Every nonzero row and column reweighting followed by normalization preserves that bound. A nonnegative mixture of $r$ products gives a local vector of $r$ square roots of products with joint rank at most $r$. Thus simultaneously for all such splits, tests and reweightings,

```math
K(P_{\mathrm{reweighted}})\le \prod_{e\in F}s_e .
\qquad (4)
```

The numerical widths $`s_e`$ therefore pass even these tests at every cut on the source tree, with a putative scalar output of dimension one. An output leg can be put on either side at that dimension. This does **not** assert that a scalar of those ranks exists. The local mixture vectors can differ and have more than one entry. In particular one cannot multiply lower bounds across many cuts and charge the product to total circuit edges without a further argument about the same witness. Approximate tests after reweighting would also need to re-establish the error guarantee.

## Checks and attribution

[CutScore.lean](CutScore.lean) checks the bound from a separable majorant and its nonnegative mixture specialization, for finite real tables and a supplied bilinear bound. [cuts.py](cuts.py) checks the examples and all 511 nonzero three-by-three binary tables for the column witness in (3) using exact arithmetic. The basis expansion, convex separation, equivalences, and passage to tree circuits are hand arguments. No independent verdict or priority claim. Reuse the [pinned environment](projection.md#verification) and run

```sh
python3 -B "$ticket/cuts.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/CutScore.lean")
```

Both declarations report only `propext`, `Classical.choice` and `Quot.sound`.
