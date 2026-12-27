# One linear space for every layer

Here is a further consequence of [the affine projection (10)–(11)](exterior.md#project-first-to-reduce-the-price). It gives a lower bound on **actual binary AND gates** for a prescribed coefficient pattern. There is no promise on higher layers and no charge for XOR, constants or reuse. The proof does not use a bound on formal circuit size.

## Simultaneous statement

Let $V$ be the space of linear forms on the $N$ original variables over $`\mathbb F_2`$. Regard $`P_d`$ as an element of $`\bigwedge^d V`$ using its squarefree coefficients in the given coordinates. For $`L\subseteq V`$ a subspace, let $`F_j^d(L)`$ be the span of wedges of $d$ vectors with at most $j$ outside $L$. In any basis starting with a basis of $L$, this is exactly the span of coordinate wedges with at most $j$ indices in the complementary list. This description follows by expanding each factor.

**Claim.** For every circuit of $g$ binary AND gates there exists **one** space $L$ of dimension at most $g+1$ such that simultaneously for every positive $`d\le g+1`$,

```math
 P_d\in F_{g+1-d}^d(L).
 \qquad (13)
```

All higher layers are zero. This statement uses an exterior change of basis on the coefficients of each layer. Applying a substitution to the original **Boolean function** and then taking a lower layer can give a different result.

**Proof.** List the linear parts of both affine forms at each gate and the affine output in the placeholder presentation. Let $W$ be their span in $`V\oplus\mathbb F_2^g`$. Write $`g-p`$ for its rank on the placeholder coordinates. The pure input space $`L_0=W\cap V`$ has dimension at most

```math
 (2g+1)-(g-p)=g+1+p .
```

Choose any subspace $`L\subseteq L_0`$ of dimension $`\min(g+1,\dim L_0)`$. Thus $`\dim(L_0/L)\le p`$. This choice precedes all branches.

For a missed set of size $q$, write $U$ for the used coordinates and $`u=g-q`$. Define

```math
 W_U=\{w\in W:w|_U=0\},\qquad E_U=\pi_V W_U .
```

If the corresponding term of (10) is nonzero, the placeholder columns indexed by $U$ have full rank $u$ even on the selected rows. In particular $`p\le q`$. The normals of every residual affine equation belong to $`E_U`$. Indeed after setting the missed variables to zero we combine the selected original rows to clear the used variables. The same combination on the full original rows can have nonzero placeholder coefficients only on the missed positions. Moreover $`L_0\subseteq E_U`$, and

```math
 \dim(E_U/L_0)\le\dim(W_U/L_0)
 =(g-p)-u=q-p,\qquad \dim(E_U/L)\le q .
 \qquad (14)
```

This argument needs no full-rank assumption on the original placeholder columns.

The projected indicator is a Boolean product of $`r\le g+1-q`$ affine forms with linear parts in $`E_U`$. In (4) the loss for an affine form with coefficients $`c,a_i`$ is $c$ times the identity plus the derivation of the exterior algebra induced by the diagonal map $`x_i\mapsto a_i x_i`$. On a wedge this derivation is the sum of all ways of applying the diagonal map to just one factor. This follows either by the product rule or by taking the linear coefficient in (5). Thus after $`r-d`$ losses, the result is a sum of wedges with at most $`r-d`$ exceptional factors outside $`E_U`$. Expand the remaining factors in a basis of $`E_U`$ extending one of $L$. No nonzero term can use more than $q$ extra basis vectors by (14). The total number outside $L$ is at most $`r-d+q\le g+1-d`$. Summing over all terms proves (13).

For comparison, (13) alone yields a useful estimate when $h=g+1-d$ is small. Complete $L$ to dimension $`a=\min(g+1,N)`$. For any split into row and column names in the derivative matrix, at least one side of every nonzero entry contains at most $`\lfloor h/2\rfloor`$ indices outside the first $a$. Decompose the matrix into those rows and, on the remaining rows, those columns. Add over derivative orders. Exterior changes of basis preserve these ranks, since the row and column transformations are the induced invertible exterior powers, as can also be seen by expanding the minors. Hence

```math
 \sum_k R_k(P_d)\le
 2^{a+1}\sum_{j=0}^{\lfloor h/2\rfloor}\binom{N-a}j .
 \qquad (15)
```

For $h=1$ the bound is independent of $N$. For higher $h$ the bound (2) remains useful when $N$ is large.

## Observable supports

Give the input names **pairwise distinct** nonnegative integer weights. In each layer consider the supports of **minimum total weight** among the nonzero coefficients. Distinct name weights permit ties of sums. There is a single set $J$ of at most $g+1$ names with

```math
 |S\setminus J|\le g+1-|S|
 \quad\text{for every such minimum support } S,\text{ in every layer}.
 \qquad (16)
```

To prove this, put $L$ in row echelon form, using the lowest-weight available nonzero coordinate first. Let $J$ be the pivot set. Complete the pivot rows by the nonpivot unit vectors, indexing the basis by the original names. Each old basis vector in the new coordinates is its own name plus terms of strictly greater weight, by triangular inversion. In the exterior expansion, any nonidentity choice produces either zero or a monomial of strictly larger total weight. Every minimum support therefore survives in the new coordinates. Apply (13). This proves (16) without assuming a supply of distinct field elements.

For any nonempty list $`S_1,\ldots,S_t`$ of these supports, possibly at different degrees, take their union to obtain

```math
 (t+1)(g+1)\ge\left|\bigcup_i S_i\right|+\sum_i |S_i| .
 \qquad (17)
```

For two minimum supports of degree $d$ whose union has $d+a$ elements this reads

```math
 g\ge d+\lceil a/3\rceil-1.
 \qquad (18)
```

The statement allows arbitrary heavier terms at the given degree, any further ties, and arbitrary terms at other degrees. To use it on an input substitution one must first check the supports of the actual resulting Boolean polynomial.

## Sharpness below the top

On disjoint triples take the Boolean product

```math
 P=\prod_{i=0}^{2t-1}(a_i b_i+c_i),\qquad t\ge1.
```

Its $`3t`$ layer has $`\binom{2t}t`$ monomials. Give the three names of block $i$ weights $`4^i,2\cdot4^i,3\cdot4^i`$ respectively. Every name weight is distinct. The two options within each block have equal total weight. Complementary choices of which $t$ pairs occur give two disjoint minimum supports covering all $6t$ names. Equation (18) forces $`g\ge4t-1`$ from this layer alone. The product costs exactly that many gates and has degree $4t$. Even allowing changes to **every other layer** cannot improve the binary AND count for this prescribed layer. The ordinary degree bound on the displayed representative would by itself apply only before those changes.

## Finite checks

[space.py](space.py) uses the truth-table transform of [exterior.py](exterior.py). For 700 seeded DAGs, including 128 with deficient placeholder rank, it constructs $L$ before examining degrees and changes coordinates explicitly in every nonempty positive layer. All 2,715 layers satisfied (13) and the individual derivative bounds (2). All 700 top layers passed (3). A separate control uses the rank-four affine indicator with the fifteen nonzero binary four-vectors as columns and a unit right side. Its degree-three layer has derivative dimensions $`(1,10,10,1)`$, exceeding the sixteen translates of the full indicator in total. This rules out charging just the translates of each individual indicator for arbitrary lower layers.

The same script checks the sharp example for $`1\le t\le5`$. For the selector family with a choice between two disjoint monomials in each group, it checks all fifteen ordered compositions through four pairs, all 374 subspaces for one pair and 392 further sampled spaces. The test directly expands the exterior basis change and checks the predicted outside count.

[Pivot.lean](Pivot.lean) checks strict increase under a pointwise heavier choice, survival of a minimum coefficient under an abstract triangular expansion, and the two-support counting inequality. The first reports `propext` and `Quot.sound`. The other two report those plus `Classical.choice` under the same Lean settings as [Loss.lean](Loss.lean). The construction of the common space, exterior operations and reduction to the triangular matrix are hand arguments.
