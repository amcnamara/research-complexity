# A parent on the actual vertices decides emission when residual sectors are at most qubits

RANK · `j20-rank-polytope-residual` · 21 December 2026 UTC · start `6580ac754`. Candidate hand proof. Review and priority open.

## Decision

Fix a finite POVM $`F=(F_i)`$ on dimension $d$. Let $K$ be its single-site image on density matrices, assumed a polytope with vertices $`v_1,\ldots,v_s`$. Assume that apart from vertex sectors the effects are jointly block diagonal with blocks of sizes at most two. Denote the image of the product measurement on *arbitrary* $`n`$-site states by $`K_n`$. Put
```math
 P_n=\mathrm{conv}\{v_{j_1}\otimes\cdots\otimes v_{j_n}\}.
```
The following are equivalent.

1. There is a POVM $`G_1,\ldots,G_s`$ on the same space with $`F_i=\sum_j(v_j)_i G_j`$ for every $i$.
2. For all $n$, $`K_n=P_n`$.
3. For all $n$, $`K_n`$ is a polytope.
4. At every fixed bound on prefix operator Schmidt rank, every supplied length-$`N`$ target under this measurement admits a polynomial-dimensional sequential emitter at whole-record TV $`1/8`$.

If the first condition fails, along some lengths $N$ there are states of bounded prefix operator rank for which TV tends to one against all emitters of dimension at most $`2^{c(N/\log N)^a}`$ for some $`c,a\gt0`$. The constants and rank ceiling may depend on $F$. Pre-emission means the competing state is generated in the supplied order before readout. Charge every persistent classical or quantum register, with arbitrary complex channels depending on position, target and horizon. Local discarded environments and arbitrary precision are allowed. There is no feedback. The finite positive matrix feasibility test in 1 is on the actual vertices, with no choice of extra outputs or deterministic-table coordinates. No polynomial bit claim for real data or implementation of the emitter is intended.

**Scope of prior results.** For the channel recording outcomes in a classical register, [Fukuda, Nechita and Wolf, Theorem 3.5](https://arxiv.org/pdf/1408.2340#page=6) gives the orthogonal vertex sectors and residual image inclusion. Their [Theorem 6.2](https://arxiv.org/pdf/1408.2340#page=10) identifies essential classical-quantum form with image additivity against **every partner**, including the identity. Condition 1 is this form. Each $`G_j`$ has norm one by testing a state attaining $`v_j`$, since extremality forces total parent weight one there. Conversely any norm-one parent effect in an essentially classical-quantum description can be made certain, so its associated output belongs to $K$ and can be split into the actual vertices. Here testing all **self-powers** is already enough under the residual dimension hypothesis.

[Plávala, Gühne and Quintino, Lemmas B.1–B.4](https://arxiv.org/pdf/2403.10564#page=7) supply the positive-map strategy for qubit conditional probability tables. In particular their Lemma B.4 alone rules out a non-completely-positive qubit map whose every tensor power has separable positive outputs. [Christandl, Müller-Hermes and Wolf, Lemma III.2](https://arxiv.org/pdf/1807.01266#page=12) handles completely positive maps with a qubit side. I transfer the separation to a cone over any finite vertex list and give a direct finite-copy estimate using qubit spin reversal. [The earlier deterministic-table case](j20-rank-vertex-readout.md) `099b216a7` motivated this test. The memory implication uses [the curved-image result](j20-rank-curved-readout.md) `f914c722e`, conditional on that hand proof using the [checked qubit premise](j20-check-real-readout.md) `5ab99ca85`.

## Polytopic self-powers and emission

The inclusion $`P_n\subseteq K_n`$ follows from products and mixing. Under 1, measuring the parent on all sites gives mixture weights for the reverse inclusion.

In any finite dimension, if $`K_n`$ is polytopic then each of its vertices is attained on a common eigenvector of all product effects. Indeed realize the vertex by a pure state, possible by spectral decomposition and extremality. Every score strictly exposing this vertex is maximized there. Such scores contain an open set of coefficient vectors, since there are only finitely many other vertices. The realizing vector therefore lies in the top eigenspaces of a spanning family of Hermitian scores, hence is a simultaneous eigenvector of all effects by linearity. This also holds for scores acting on one site only, by summing the other outcomes. Thus its joint distribution factors into the product of its one-site distributions by multiplying the corresponding one-site eigenvalues. It belongs to $`P_n`$. Taking convex hulls gives 3 implies 2. This excludes extra entangled vertices even when effects have degenerate eigenvalues.

Under 1 the parent law on a target with prefix ranks bounded by $R$ has ordinary real prefix ranks at most $R$, by applying the local parent operations and taking the ranks of the resulting real tables. The [signed repair bound](../information-dec20/i20-rank-repair.md) `e5d5f17d9` gives polynomially many paid classical labels at fixed $R$ and fixed TV tolerance. For arbitrary real entries take successive real rank factorizations, approximate the cores by rationals at fixed length and normalize. The signed-law one-norm error and negative mass then tend to zero, so take both the approximation and repair errors sufficiently small. Emit a fixed state attaining vertex $`v_j`$ for each sampled label $j$. The local stochastic readout contracts TV, proving 4.

Conversely if $`K_n`$ is not polytopic for some **fixed** $n$, apply `f914c722e` to the single measurement $`F^{\otimes n}`$ on the grouped space. Unpack each group into $n$ consecutive physical sites. Across cuts inside a group the prefix operator rank increases by at most $`d^{2(n-1)}`$ over the bound $`2^{27}`$ at group boundaries, by expanding operator bases. A physical emitter with any given memory dimension groups into a block emitter of the same dimension by composing its channels. Record TV is unchanged. The block length is constant, so the lower bound transfers with a change of constants. This proves 4 implies 3.

## Failure of a parent is seen by a finite power

Compressing the putative parent to each sector is necessary. Direct summing local solutions suffices. One-dimensional sectors, including isolated deterministic vertices, are automatic from membership in $K$. A vertex sector of any dimension uses the corresponding identity assignment. Thus failure gives one qubit block $`M=(M_i)`$ with no solution.

Consider the cone of tuples $`(\sum_j (v_j)_i B_j)_i`$ with every $`B_j`$ positive semidefinite on the qubit. This cone is closed. The sum of the output matrices is $`\sum_j B_j`$, so a converging sequence has bounded positive coefficients and a subsequence converges in every coefficient. Membership of $M$ would automatically normalize the coefficients by summing over $i$. Separation for the real trace pairing therefore supplies Hermitian matrices $`W_i`$ such that
```math
 Q(v_j)=\sum_i(v_j)_i W_i\succeq0
 \quad\text{for all }j,\qquad
 \sum_i\mathrm{Tr}(M_i W_i)\lt0 .
 \qquad (1)
```
Here $Q$ is linear on the ambient outcome space. It need only be positive on the vertex cone. Define the real-linear Hermitian-space map
```math
 \Phi(X)=\sum_i \mathrm{Tr}(M_i X) W_i .
```
It is positive since the normalized block image lies in $K$. Its **linear operator trace** is exactly the negative pairing in (1), by summing traces of rank-one operators on this real vector space. Equivalently $`\sum_i M_i^{\mathsf T}\otimes W_i`$ has that negative expectation on the unnormalized maximally entangled vector, obstructing complete positivity. If $`K_n=P_n`$, every positive input to $`\Phi^{\otimes n}`$ gives an unnormalized separable positive output. Apply $Q$ to each factor of a product-hull mixture. No trace-preservation of $Q$ or $`\Phi`$ is required.

### An explicit tensor test from the separator

Use the orthonormal Hermitian basis $`I,X,Y,Z`$ divided by $`\sqrt2`$, with the Pauli matrices in the last three positions. Average the map over conjugations of its matrix by the 24 proper signed permutations of the last three coordinates. These are unitary changes of basis on the underlying qubit, since quarter turns about Pauli axes generate them. The diagonal sign subgroup removes all off-diagonal entries, and permutations average the last three diagonals. The result has matrix
```math
 \mathrm{diag}(\alpha,\beta,\beta,\beta),\qquad
 \alpha=\mathrm{Tr}(\Phi(I))/2\gt0,\qquad
 \alpha+3\beta\lt0 .
```
Indeed if $`\Phi(I)=0`$ positivity and order bounds would make the entire map zero. The trace inequality is invariant under this average. If tensor power $n$ of $`\Phi`$ has separable positive outputs, so does the averaged map at the **same** power. Expand the product using independent rotations on each site, with local input and output unitaries.

Divide by $`\alpha`$ and apply the spin flip $`X_0\mapsto\mathrm{Tr}(X_0)I-X_0`$ at the output. This flip is positive on qubits and its tensor product preserves separable positive operators. The result is a depolarizing channel with visibility $`t=-\beta/\alpha\gt1/3`$, with $`t\le1`$ by positivity on pure inputs. It has an identity branch of weight $`w=(1+3t)/4\gt1/2`$ and each of the three Pauli conjugations with weight $`(1-t)/4`$, as checked on the basis.

Choose any integer $n$ with
```math
 n\ge11,\qquad (2w)^n\gt 8n^2 .
 \qquad (2)
```
By [Gross, Flammia and Eisert, Theorem 2](https://arxiv.org/pdf/0810.4331#page=2) some pure $`n`$-qubit state has squared overlap at most $`8n^2/2^n`$ with every pure product, hence expectation of its projector at most that much in any fully separable state. But the output of the averaged and flipped channel on this input has expectation at least $`w^n`$ from the all-identity branch. This contradicts separability at this power and proves $`K_n\ne P_n`$. Together with the vertex argument, this establishes 2 implies 1 and the claimed memory separation. The bound involves a separator and need not be uniform over all POVMs.

## Same image, opposite costs, without a table polytope

Let $`u_i`$ for $`i=0,1,2`$ and $`z_j`$ for $`j=0,\ldots,4`$ be unit vectors equally spaced on the real unit circle, starting at angle zero in each list. Write $`\sigma=(X,Z)`$ and
```math
 \pi(z)_i=(1+u_i\cdot z)/3,\qquad
 v_j=\pi(z_j),\qquad M_i=(I+\eta\,u_i\cdot\sigma)/3.
```
Use one vertex sector per $`v_j`$ and the qubit $M$ as residual sector. For $`0\le\eta\lt\cos(\pi/5)`$ the qubit contributes only the image of the radius-$`\eta`$ disk, inside the same pentagon. This follows from the regular pentagon's inradius and the Bloch disk. The map $`\pi`$ is injective by $`2\sum_i u_i\pi(z)_i=z`$.

At $`\eta\le1/2`$ a valid parent on the qubit sector is $`(I+2\eta z_j\cdot\sigma)/5`$, by $`\sum_j z_j=0`$ and $`\sum_j z_j z_j^{\mathsf T}=(5/2)I`$. Above $`1/2`$ use $`W_i=I-2u_i\cdot\sigma`$. Then $`Q(v_j)=I-z_j\cdot\sigma\succeq0`$ but the pairing is $`2-4\eta\lt0`$. In this example the product-hull failure is also visible directly. The complex score $`2(u_{i,1}+i u_{i,2})`$ has modulus-one expectation at each vertex and gives operator $`\eta(X+iZ)`$ on the qubit. The real part of its $`n`$-fold tensor power has top eigenvalue $`(2\eta)^n/2`$ because $`X+iZ`$ is twice a rank-one partial isometry between orthogonal lines. For large $n$ this exceeds the product-hull bound one. Thus even noncommuting residual blocks can yield different emission costs with identical output pentagons.

## Verification scope

I knew the product-of-simplices case and the curved-image transfer before this test. The key distinction from that earlier Bell route is separation against the actual vertex list followed by a qubit-map test. The proof makes no assertion about arbitrary higher-dimensional residual blocks. See the [Python checks](j20-rank-polytope-residual.py), run with `python3.13 -B metrics/information-dec20b/j20-rank-polytope-residual.py`, for the complex transpose convention, finite rotation average, and pentagon boundary. The [Lean file](j20-rank-polytope-residual.lean) checks scalar implications with the repository Mathlib and `--trust=0 -DwarningAsError=true`. Cone separation, tensor powers and memory comparisons remain hand arguments.
