# Failure of the vertex-parent criterion would require an undistillable NPT Werner state

RANK · `j20-rank-readout-werner` · 21 December 2026 UTC · start `36ac3627e`. **Direct prior consequence.** Stop on the published tensor-stable map implication. No resolution of distillability, independent proof of the cited theorems or novelty claim.

## Implication

Let $F$ be a finite POVM on dimension $d$ with polytopic single-site image $K$ and vertices $`v_j`$. Write $`K_n`$ for the image of $`F^{\otimes n}`$ on arbitrary density matrices and $`P_n`$ for the convex hull of products of $n$ vertices. Suppose

* $`K_n=P_n`$ for every positive integer $n$,
* there is no POVM $`(G_j)`$ with $`F_i=\sum_j(v_j)_i G_j`$.

Then there exists an **undistillable Werner state with negative partial transpose** on $`\mathbb C^d\otimes\mathbb C^d`$. If the parent test fails already on a compression of input dimension $r$ using the same ambient vertex list, the argument gives local dimension $r$ instead. No converse follows.

### Reduction to published hypotheses

The [separation in (1)](j20-rank-polytope-residual.md#failure-of-a-parent-is-seen-by-a-finite-power) `36ac3627e` works before the qubit restriction is used. Explicitly the cone of tuples $`(\sum_j(v_j)_i B_j)_i`$ with $`B_j\succeq0`$ is closed because summing outputs bounds all coefficients along a convergent sequence. Summing outputs would also normalize a solution for the POVM. Separate the actual tuple by Hermitian $`W_i`$ to get
```math
 Q(v_j)=\sum_i(v_j)_iW_i\succeq0,\qquad
 \sum_i\mathrm{Tr}(F_iW_i)\lt0 .
```
With $`M_d`$ the complex matrix algebra, the map
```math
 \Phi:M_d\longrightarrow M_d,\qquad
 \Phi(X)=\sum_i\mathrm{Tr}(F_iX)W_i
```
is positive. Its Choi matrix in input-first convention has negative expectation on the unnormalized maximally entangled vector by the second inequality. Thus $`\Phi`$ is not completely positive. For every $n$, $`\Phi^{\otimes n}`$ has fully separable positive outputs on all positive inputs. Indeed normalize a nonzero input and apply $Q$ on each factor of a $`P_n`$ decomposition. There is no need for $Q$ to preserve mass. For a compression use the compressed effects throughout, since its input states embed in the original space.

Complete copositivity could prevent direct use of the tensor-stable positivity theorem on $`\Phi`$. Use instead the direct sum from [Christandl, Müller-Hermes and Wolf, proof of Lemma III.2, pages 12–13](https://arxiv.org/pdf/1807.01266#page=12). With $T$ the matrix transpose put
```math
 R:M_d\longrightarrow M_{2d},\qquad
 R(X)=\Phi(X)\oplus T(\Phi(X)).
```
In each power the output splits into blocks that are partial transposes of a fully separable positive matrix. All are positive. Both $R$ and its output transpose contain $`\Phi`$ as a corner, so neither is completely positive. This is the flag construction in that proof, without use of its qubit-only conclusion.

Now apply [Müller-Hermes, Reeb and Wolf, Theorem 4](https://arxiv.org/pdf/1502.05630#page=3). The Werner form and the input-side dimension follow specifically from [Lemma 7 and the proof of Theorem 4, pages 17–18](https://arxiv.org/pdf/1502.05630#page=17). For either the input or output dimension their separable completely positive transformation of the Choi matrix gives an entangled Werner state. Their proof rules out distillability of that state because it would force complete positivity of $R$. Choose the input dimension. The negative swap expectation of the entangled Werner state is a negative partial-transpose test, since the partial transpose of the swap is the unnormalized maximally entangled projector. This directly discharges the conditional implication. No additional construction of local filters is required.

### Comparison and conditional emission criterion

[Plávala, Gühne and Quintino, Theorem 4 and Appendix E](https://arxiv.org/pdf/2403.10564#page=9) take as premise incompatible measurements on dimension $d$ giving Bell-local behavior for every party count and every multipartite state, with the same measurements at all parties. They deduce an NPT bound-entangled state via the positive-map reduction and [Aubrun and Müller-Hermes, Theorem 1.3](https://arxiv.org/pdf/2110.11825#page=3). The conditional-table polytope is the deterministic-response case. Here the separator is on the actual vertices of any output polytope, and the explicit flag and input-side choice in the published arguments identify the Werner consequence. I had seen the conditional-table comparison and the earlier qubit transfer before checking these locators.

Consequently, **conditional on all NPT Werner states of local dimension $d$ being distillable**, the four criteria in [the residual-block result](j20-rank-polytope-residual.md#decision) are equivalent in dimension $d$ without a residual-block restriction. The only step needing this external premise is the implication from all product hulls to a vertex parent. Polytopic product images have only product vertices by the common eigenvector argument there. A nonpolytopic block gives the superpolynomial lower bound by [the curved-image transfer](j20-rank-curved-readout.md) `f914c722e` at fixed supplied order and TV $`1/8`$, conditional on that hand proof. A parent gives a polynomial-dimensional classical emitter for every fixed prefix operator rank by the signed repair argument. These remain supplied-law statements, with time dependence permitted and all persistent labels paid. The result does not show that undistillability would furnish an inexpensive parentless readout.
