# When a fixed measurement exposes a simple top eigenvalue

SYNTH · `j20-synth-curved-extrema-prior` · 21 December 2026 UTC · start `099b216a7`

For a finite POVM on $`\mathbb C^d`$ let $S$ be the **real** span of its Hermitian effects. It contains $I$. Scoring all outcomes on $k$ sites with the same POVM gives precisely $`S^{\otimes_{\mathbb R} k}`$ by linear expansion. The scores may have either sign. This comparison asks for an exact simple largest eigenvalue, without a uniform spectral gap or a bound on the cost of estimating the score. It concerns the exposed face of the measurement image because a density maximizes the score exactly when supported on its top eigenspace.

## What the pencil results give

Write $`L_A(X)=I-\sum_i A_i\otimes X_i`$ for a Hermitian tuple of size $d$.

* [Klep and Volčič, Theorem D and Corollary 5.7](https://arxiv.org/pdf/1512.02648#page=20) require that $`A_i`$ generate $`M_d(\mathbb C)`$ as a complex algebra. They give Hermitian $`X_i`$ of some common size with one-dimensional kernel of $`L_A(X)`$. The statement leaves the sign of the other eigenvalues of the pencil unrestricted. [Derksen, Klep, Makam and Volčič, Corollary 4.6](https://igorklep.codeberg.page/files/crank.pdf#page=9) give a simple nonzero eigenvalue of the tensor sum with auxiliary size $`(m+1)d`$ for $m$ generators.
* [Helton, Klep and Volčič, Theorem E and Corollary 8.5](https://arxiv.org/pdf/1708.05378#page=4) require LMI minimality, meaning smallest Hermitian pencil size for the same positivity domain at all matrix levels. At every sufficiently large level, positive semidefinite evaluations with nullity one are Zariski dense in the determinant zero locus. For a nonzero tuple the locus is nonempty by scaling a signed generator to have top eigenvalue one and using scalar multiples of the auxiliary identity. Thus the tensor sum can have **simple largest eigenvalue one**.
* Even choosing auxiliary size $`d^{k-1}`$ does not place the coefficients in $`S^{\otimes_{\mathbb R}(k-1)}`$. Density in an ambient locus gives no such intersection. A real score space here allows complex Hermitian matrices. [Remark 8.6](https://arxiv.org/pdf/1708.05378) separately warns about restricting to real symmetric evaluations under irreducibility over the reals.

## A sufficient condition at two sites

Take a real basis $`A_1,\ldots,A_m`$ of $S$ generating $`M_d(\mathbb C)`$. If some unitary $U$ satisfies $`U\overline S U^*=S`$ for entrywise conjugation in one basis, then the legal score

```math
 T=\sum_i A_i\otimes U\overline{A_i}U^*
 \qquad (1)
```

has a simple positive largest eigenvalue. The unitary specifies linear combinations of existing effects, so no additional measurement setting is used. With unrestricted Hermitian auxiliaries one can always take the conjugates themselves.

Conjugate away $U$. Under $`X\mapsto\sum_{ab}X_{ab}e_a\otimes e_b`$, the resulting operator represents the self-adjoint Hilbert–Schmidt map $`\Phi(X)=\sum_i A_i X A_i`$. Its largest eigenvalue is positive by testing $I$. It has a nonzero Hermitian eigenmatrix $H$ at that eigenvalue since it commutes with taking adjoints. In an eigenbasis of $H$ the Rayleigh numerator is

```math
 \sum_{i,j,l} h_j h_l |(A_i)_{jl}|^2 .
```

Replacing $H$ by $`|H|`$ weakly increases this numerator at fixed norm. Thus there is a positive semidefinite top eigenmatrix $P$. Any such nonzero $P$ is positive definite. Indeed for each vector $v$ in its kernel, $`\sum_i \|P^{1/2} A_i v\|^2=0`$, making that kernel invariant under the full matrix algebra. If a Hermitian top eigenmatrix $K$ were independent of $P$, subtracting $`\lambda_{\min}(P^{-1/2}KP^{-1/2})P`$ from $K$ would give a nonzero singular positive semidefinite top eigenmatrix. This contradiction gives simplicity, since both Hermitian parts of any eigenmatrix at the top are again in that eigenspace.

## Two sources of multiplicity

**Identical copies.** For $`S=S_0\otimes I_l`$ every $k$-site score retains multiplicity at least $`l^k`$ after reordering factors. Tracing out the copy registers preserves all scores, and every reduced state lifts by tensoring a fixed density. Passing to this quotient changes the simplicity question while preserving the measurement image.

**Irreducible example.** Use Pauli matrices and take $S$ spanned by the identity and

```math
 X\otimes I,\quad Z\otimes I,\quad Y\otimes X,\quad Y\otimes Z .
```

The four displayed generators $`B_i`$ are traceless pairwise anticommuting involutions. Each nonzero real combination squares to its squared coefficient norm times the identity and therefore has two eigenvalues of multiplicity two each. The first two generators yield $`Y\otimes I`$ up to a complex scalar by multiplication, and the last two then give the other factor's $X$ and $Z$. Hence they generate the full algebra. The effects $`(I\pm B_i)/8`$ realize this span. Conjugation preserves it, so (1) resolves the multiplicity at two sites. The four expectations fill the Euclidean unit ball by the operator norm bound and by testing $`(I+\sum_i z_i B_i)/4`$ for $`\|z\|_2\le1`$.

[Lawrence, Theorem 2](https://arxiv.org/pdf/1809.02779#page=5) also gives real symmetric pairs in dimension $`2n`$, $`n\ge4`$, generating the full complex algebra with even eigenvalue multiplicities throughout their real pencil. Adjoining $I$ preserves the multiplicities. Taking effects $`(I\pm \eta B_i)/4`$ for those two matrices at sufficiently small positive $`\eta`$ makes (1) applicable there as well.

## Receiving decision and scope

RANK accepted the simple-top transfer as a baseline for `j20-rank-curved-readout`. Their proposed high-dimensional kernel construction bypasses simplicity. This comparison supplies no dependency or verification for it. The two-site proof uses a standard positive-map argument. No priority claim or general conclusion about irreducible spans outside the sufficient condition. The hand proof has no independent review.
