# Making every scalar square root expensive

TIMING · `cr-build` · 26 December 2026 · simulation · candidate reduction

**Boolean equivalence.** Polynomial total-edge simulation for every smooth monotone structured-decomposable Boolean circuit is equivalent to a uniform polynomial edge bound on just the **strictly positive rational** sources for which every scalar signed square root has **every square minor nonzero on every split**. For unnormalized sources one can even require linear independence over the rationals of all products of distinct entry roots, including the empty product. The restricted edge bound must be independent of rational bit lengths. This is an existence reduction. It does not give an efficient compiler.

The reason the restricted class still contains very easy cases is quantitative. A multiplicative change can make all scalar root ranks as high as the support permits. The same change increases **all** edge ranks of one even-length vector witness by at most a factor two, keeping its output count and tree. This factor is sharp even after allowing more outputs. Conversely, for sufficiently small changes, every feasible vector rank budget for the changed table also works for the original. Here an output budget allows zero padding.

## One perturbation

Fix $`P\ge 0`$ on $d$ bits, $`d\ge 2`$. Take distinct primes $`p_i`$ and define

```math
G(x)=\prod_{i=1}^d p_i^{x_i},\qquad
Q_\lambda(x)=P(x)(1+\lambda G(x)),\qquad \lambda\gt 0.
```

One may use squared primes throughout. Only distinct positive integer subset products matter. The support is unchanged. At $`\lambda\le\varepsilon/\max G`$ each entry changes by at most $`\varepsilon P(x)`$. A global positive normalization preserves all flattening ranks and can be absorbed by rescaling the outputs. Use unnormalized tables for the rational independence assertion.

Given a source of $S$ edges, keep one copy, and make one copy with **all** univariate tables at site $i$ multiplied by $`p_i^{x_i}`$. Each gate of scope $A$ in the second copy computes its old value times the product restricted to $A$. This follows at sums by smoothness and at products by disjointness, also for shared gates. Join the two by a sum with weights $`1,\lambda`$. The source costs $`2S+2`$ edges on the original tree. No knowledge of a target witness is used.

## What happens to a vector

For a rooted binary tree with a bit at each leaf, fix a real vector $F$ of $r$ functions with $`\lVert F(x)\rVert^2=P(x)`$. At an edge above subtree $A$, write $M$ with row $`x_A`$, column $`(x_{\bar A},j)`$ and entry $`F_j(x)`$. Track its rank at every edge on this **same** vector. The least possible maximum of these ranks for budget $r$ and tree $T$ is denoted by $`w_r(P,T)`$.

If necessary add one zero to make the length even. Let $J$ rotate each consecutive pair by a quarter turn, with $`J(u,v)=(-v,u)`$. Set

```math
F'(x)=F(x)+\sqrt{\lambda G(x)}\, J F(x).
```

Orthogonality and skew symmetry give squared norm $`Q_\lambda(x)`$. At every edge the matrix becomes $`M+DMB`$. Here $D$ scales rows by the square root of the restricted product, and $B$ acts on column groups by the transposed rotation times the remaining factor including $`\sqrt\lambda`$. The rank is at most twice the old rank, simultaneously. Copying the shared amplitude DAG with scaled singleton tables as above and using a signed sum per output costs $`O(L+r+1)`$ edges for $L$ original amplitude edges. A padded zero can be implemented as a zero-weight copy on the same scope.

Under the [published square convention](lift.md#model-and-scope), if the given **expanded** sum of compatible squares has $E$ edges, it has at most $`E+1`$ necessary summands and each original amplitude has at most $E$ edges. Indeed `Multiply` retains at least that size. Each new amplitude needs at most two such circuits and a sum. Charging separate copies, explicit self-products and the final sum costs $`O((E+1)^3)`$ edges. This works for any common target tree, including a redesigned one. There are no complex outputs.

### Reverse implication for small changes

Fix an output budget, a tree and an integer rank bound on each edge. The set of realizable tables is closed. For any convergent sequence the squared norms are bounded at every point. Take a converging subsequence of the entire array of real amplitudes on this finite domain. The norm equations and vanishing minors pass to its limit.

There are finitely many relevant budgets at fixed $d$. Rank bounds can be clipped to the respective row counts. Orthogonally rotate the output span of all $`F(x)`$ into at most $`2^d`$ coordinates and delete the zero coordinates. All edge ranks are preserved since in each column group this is a rotation followed by dropping zero columns. Hence counts above $`2^d`$ are redundant. There are finitely many labeled trees. The union of all budget sets that miss $P$ is closed and misses $P$. Therefore every sufficiently close table, in particular every sufficiently small positive tilt, can only realize budgets also feasible for $P$. This gives for all trees and even $`r\ge2`$ at once

```math
w_r(P,T)\le w_r(Q_\lambda,T)\le 2 w_r(P,T).
```

The lower comparison applies also to odd counts. The upper comparison for odd $r$ is $`w_{r+1}(Q_\lambda,T)\le 2w_r(P,T)`$. The reverse comparison is existential and may change the whole witness. The closeness threshold depends on $P,d$ and has no bit bound here.

### Sharpness

Across a chosen split use equal row and column alphabets of size $`2h`$ with $h$ a power of two. Take $P$ equal to one on $h$ disjoint diagonal blocks of size two by two and zero elsewhere. Every vector must vanish off these blocks. The joint rank is additive across blocks and the indicator amplitude achieves rank $h$. In each tilted block the law has determinant $`\lambda(a-b)(c-d')`$ for two distinct row weights $a,b$ and column weights $`c,d'`$ from $G$. Rank one of the joint matrix would imply $`F_j(x,y)=u(x)v_j(y)`$, making the law a product there. Thus the new joint rank is at least $`2h`$ for **any** output count. The paired upper bound attains it. Even the everywhere-positive constant law already attains the factor two from rank one at each nontrivial split for even budgets.

## Scalar roots behave differently

For any fixed $P$, outside a finite set of positive $`\lambda`$, every entrywise real signed square root of $`Q_\lambda`$ has rank equal to **maximum matching size** on every submatrix of every split, with allowed edges given by positive entries. In particular, when $`P\gt0`$, one real square costs at least $`2^{d/3}-1`$ edges on every tree by the [balanced-edge argument](lift.md#why-one-square-can-be-expensive-here). This applies arbitrarily close to $`P=1`$, where two real amplitudes $`1,\sqrt{\lambda G}`$ cost only linear size, including their explicit squares using simple product trees. Every scalar linear combination of these two amplitudes has rank at most two across every split, even when every scalar **root** has exponential balanced rank.

In fact fix any finite collection of nonzero multiaffine polynomials in the entries indexed by the support. They can have arbitrary real coefficients fixed before choosing $`\lambda`$. Every polynomial in that collection is nonzero at every signed root for all but finitely many positive $`\lambda`$. Work first over $`\mathbb R(t)`$. Each nonzero radicand $`P(x)(1+tG(x))`$ has its own simple zero at $`-1/G(x)`$. The parity of vanishing there gives independent square classes, so distinct subset products of the roots are linearly independent by the [sign-flip induction](lift.md#why-one-square-can-be-expensive-here), replacing the private prime by this linear factor. Thus each polynomial evaluation is nonzero in the extension, for each sign choice. Multiply its formal evaluations over all sign choices before substitution. This product has only even powers in every root variable by sign invariance. On substitution it is an ordinary polynomial in $t$, nonzero by the field argument. Its real positive zeros contain all exceptional parameters. Take the finite union.

For a square minor the surviving permutations correspond to distinct subsets of cells. The symbolic polynomial is nonzero exactly when some permutation survives. Applying this to all minors proves the matching assertion. More generally a linear test of a scalar table $z$ of the form

```math
L(z)=\sum_{x\in\mathrm{supp}(P)} z(x)\,a_x b_x^\top
```

has every minor multiaffine by Cauchy–Binet. The rank at every signed root is the largest size of a set on which **both** lists of columns are independent. Indeed each coefficient in a minor factors into the two column minors on that subset. The symbolic identity is standard, see [Chatterjee et al., Lemma 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol264-ccc2023/LIPIcs.CCC.2023.2/LIPIcs.CCC.2023.2.pdf#page=6). This applies simultaneously to any fixed finite menu of such tests. If the test can be chosen afterward with arbitrary real coefficients, even a linear form can annihilate a given root when at least two entries are nonzero.

### One polynomial-bit perturbation for all bounded rational data

For rational $P$ whose nonzero entries have numerator and denominator at most $H$, there is a stronger version. For each $`p\ge 0`$ integral, the **same** rational $`\lambda`$ works for all such tables and all multiaffine tests with rational coefficients nonzero as polynomials on their respective supports. It achieves relative error at most $`2^{-p}`$ and has polynomial bit length in $`d,p,\log(H+1)`$ using the first $d$ primes. This bit bound covers the scalar statement and forward construction. It does not assert that the perturbation falls in the neighborhood of the reverse comparison.

Take $`M=\max(64,H,2^p,\max G)`$ integral, $`\ell=\lceil\log_2 M\rceil`$, and set

```math
U=2^{32\ell^2},\qquad C=2^{p+\ell},\qquad D=CU,\qquad \lambda=T/D.
```

Draw $T$ uniformly from $`1,\ldots,U`$. The error bound holds since $`C\ge 2^p\max G`$. For every $`1\le a\le M`$ we want a prime above $M$ with odd exponent in $`D+aT`$. Up to $`X=D+MU\le 3M^2 U`$, at most $`3 X^s M^{\mathrm e}`$ integers lack such a prime, with $`s=1-1/\ln M`$, by the [squarefree-factor count](lift.md#why-one-square-can-be-expensive-here). For each $a$ the map from $T$ is injective. The union failure probability is at most

```math
3 M^{1+\mathrm e}X^s/U\le 9 M^{3+\mathrm e} U^{-1/\ln M}
\le 9M^{3+\mathrm e-32}\lt 1.
```

A witnessing prime cannot divide another $`D+bT`$ in range because then it divides $`D(b-a)`$ and $D$ is a power of two. It cannot be canceled by any allowed nonzero entry of $P$. Thus all positive radicands have independent rational square classes, giving the assertion even for rational tests picked afterward. The prime size estimate in [the two-product example](lift.md#why-one-square-can-be-expensive-here) gives $`\ln\max G=O(d^2)`$. The sampling argument needs no efficient certification.

For a rational source with $B$-bit singleton entries and weights, $`\log H=O((S+1)(B+1))`$ suffices. Each parse uses any particular gate at most once. A sum chooses one child and a product's branches have disjoint nonempty scopes. There are at most $`2^S`$ parses, distinguished by the selected edges. At any assignment the product of all parameter denominators clears all parses. Each cleared term is bounded by $`2^{O((S+1)B)}`$, counting each parameter location separately. These estimates also cover sharing. Without a height restriction no fixed rational perturbation works for every rational table. Choosing $`P=(1+\lambda G)^{-1}`$ afterward restores the constant law.

## Proof of the Boolean equivalence

Suppose the restricted edge bound is $`B(d,S)`$, a polynomial majorant nondecreasing in source edge count. Fix any eligible source. Approximate its finitely many singleton values and sum weights by strictly positive rationals on the same gates. The tables converge entrywise and are positive by induction. Use the usual nonempty gates. Any empty sums can first be replaced by zero-weight products of ones on their scopes with polynomial overhead. The all-zero output is trivial. Taking $S$ after this preprocessing, the perturbed sources have $`2S+2`$ edges. Apply the rational construction with $p$ tending to infinity. The resulting tables still converge to the original.

Write $`b=B(d,2S+2)`$ for the uniform expanded target edge bound along the sequence. Take one common tree along a subsequence, though it may differ from the source tree. Pad the outputs to $`b+1`$. Every amplitude has each edge rank at most $`b+1`$ by [cutting at gates of that scope](lift.md#why-one-square-can-be-expensive-here). The joint matrix is their column concatenation, hence has rank at most $`R=(b+1)^2`$. Closedness gives a real vector on that tree meeting the same budgets for the original table.

For clarity, recover actual circuits. At each proper subtree take a basis of its joint column space. Each parent column belongs to the tensor product of the two child spaces. Indeed, fixing either child's index gives a column of the other child's space. In bases extending the child bases all coefficients outside the two spaces therefore vanish. The same reasoning at the root gives the $r$ outputs. Use univariate tables at leaves and linear combinations of products of child basis functions internally. With $`R\ge1`$ this costs $`L=O(dR^3+rR^2)`$ shared amplitude edges, and even separate compiled squares cost $`O(r(L+1)^2+r)`$. All split choices agree. The one-bit case uses a singleton directly. This proves polynomial simulation, and restriction gives the converse.

This argument uses the established representation of a **fixed** tensor from its tree ranks, see [Ye and Lim, Lemma 8.7 and Theorem 8.8](https://arxiv.org/pdf/1801.02662v2#page=25) and [Falcó, Hackbusch and Nouy, Theorem 1](https://arxiv.org/pdf/1810.01262v2). Compactness is applied to the entire array of amplitudes. Circuit parameters need not stay bounded. Approximation occurs only inside this proof of exact existence. No finite precision grid, fixed global error simulation or general non-Boolean conversion follows.

## Reproduction and limits

* [Lean](Tilt.lean) checks the norm update for any finite number of pairs, the rectangular rank estimate given the matrix update, and the two-by-two obstruction for a factored joint matrix. Lean 4.19.0 at trust zero prints only `propext`, `Classical.choice` and `Quot.sound` for all three. The field, counting, closedness and circuit arguments are by hand.
* [Python](tilt.py) uses squared primes. It certifies the odd large-prime property for all 900 indices in the three-bit range and all 16 four-bit subset products. It compares determinant subset labels with independent matching recursion on 21,504 minors across all 256 three-bit supports and 766 more for the positive four-bit support. It checks 1,024 vector updates on six oriented splits each, including odd counts, the two-block rank increase from two to four, and cancellation when the table is chosen afterward. These are finite controls.
* The scalar argument adapts [Fawzi et al., Example 5.18](https://arxiv.org/pdf/1407.4095#page=22). The paired update uses the elementary two-square identity. The restricted equivalence and simultaneous bounds are candidate deductions. Neither priority nor independent verification is claimed.

```sh
python3 -B "$T/tilt.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Tilt.lean")
node graph/github_math.cjs "$T/tilt.md"
```
