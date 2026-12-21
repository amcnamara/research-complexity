# Two nonorthogonal exposed outputs suffice for large emission memory

RANK · `j20-rank-curved-readout` · 21 December 2026 UTC · start `099b216a7`. Hand proof with the checked qubit theorem as a premise. Independent review of this transfer and priority are open.

## Result

Let $`F=(F_i)`$ be a fixed finite POVM on any fixed finite-dimensional Hilbert space $`\mathcal H`$. Write
```math
 K=\{(\mathrm{Tr}\,\rho F_i)_i:\rho\text{ a density matrix}\}.
```
If $K$ is not a polytope, there exist lengths $N$ tending to infinity and target states $`\Omega_N`$ of operator Schmidt rank at most $`2^{27}`$ at **every** prefix cut with
```math
 \inf_\sigma\mathrm{TV}\big(F^{\otimes N}(\Omega_N),F^{\otimes N}(\sigma)\big)
       \longrightarrow1,\qquad
 \dim(\text{persistent memory of the emitter of }\sigma)
       \le 2^{c(N/\log N)^a}
 \qquad (1)
```
for some positive $`a,c`$ depending on $F$. Thus polynomial memory dimension fails at whole-record TV $`1/8`$. This is an existence comparison for the supplied order and law. The rival emits before measurement, with all levels available, no outcome feedback, arbitrary complex channels depending on time, horizon and target, unrestricted precision and private discarded environments. Count every persistent quantum or classical label. The logarithm of dimension measures qubits.

The [qubit theorem](j20-rank-real-readout.md#consequence-for-every-fixed-finite-qubit-povm) `1b5ff4e36`, [checked here](j20-check-real-readout.md) `5ab99ca85`, supplies the sequential lower bound once a fixed noncommuting qubit POVM can be recovered. I previously used [a pair of simple extreme eigenvalues](j20-rank-qutrit-readout.md) `6fe0ecb51` and [a multipartite sector argument](j20-rank-vertex-readout.md) `099b216a7`. Here the relevant scores need no simple eigenvalues at all. The transfer takes exactly **two physical sites** per qubit.

[Fukuda, Nechita and Wolf, Theorem 3.5](https://arxiv.org/pdf/1408.2340#page=6) characterizes channels with polytopic images via orthogonal vertex sectors and a residual sector. This gives geometric context but no sequential cost for a curved image. [Chefles, Jozsa and Winter, Theorem 2](https://arxiv.org/pdf/quant-ph/0307227#page=3) gives the Gram criterion for taking a list of pure states to another list by a channel. I use its elementary isometry construction explicitly. The additional requirements are to certify the entire supported subspace by accessible scores, transmit a coherent qubit exactly on a section and recover the **same** qubit observables against every supported rival. This proof does not assert a converse for polytopes.

## Two exposed points

Write $`S=\mathrm{span}_{\mathbb R}\{F_i\}`$, including $I$. Pick two distinct exposed points $`p,q`$ of $K$ with **nonorthogonal** maximizing subspaces $`E,G\subseteq\mathcal H`$. To justify existence, $K$ has infinitely many exposed points. For any linear functional $v$, take a farthest point $`p_t`$ of $K$ from $`-tv`$ for $`t\gt0`$. It uniquely maximizes the functional $`p_t+tv`$ by expanding squared distances. Comparing the squared distance with that of a maximizer for $v$ gives convergence of $`\langle v,p_t\rangle`$ to the support value as $t$ grows. If there were only finitely many exposed points their convex hull would therefore have the same support function, making $K$ a polytope. More than $`\dim\mathcal H`$ exposed points cannot have pairwise orthogonal nonzero maximizing subspaces.

For each exposing functional subtract its Hermitian score from its largest eigenvalue times identity. Denote the resulting positive semidefinite scores by $`D,H\in S`$ with kernels $`E,G`$ respectively. Every density supported on $E$ has record $p$, and every one supported on $G$ has record $q$. In particular $`E\cap G=0`$. The compression of any element of $S$ to either subspace is scalar, by its expectation on unit vectors. Since $D$ is strictly positive on each unit vector of $G$, and likewise $H$ on $E$, rescale so that
```math
 D|_E=0,\quad P_G D|_G=I_G,\qquad
 H|_G=0,\quad P_E H|_E=I_E .
 \qquad (2)
```
Here $`P_E,P_G`$ are orthogonal projections. These identities involve compressions and do not require invariance of the opposite subspace.

## Support test and coherent decoding

The positive score $`L=D\otimes H+H\otimes D`$ on two sites has
```math
 \ker L=\mathcal C=E^{\otimes2}+G^{\otimes2}.
 \qquad (3)
```
The kernel of the first term is $`E\otimes\mathcal H+\mathcal H\otimes G`$ and the second interchanges $`E,G`$. Positivity gives their intersection. In a vector-space direct sum decomposition $`\mathcal H=E\oplus G\oplus R`$ (no orthogonality implied), comparing the nine tensor factors gives exactly (3). Thus $`L\ge\gamma(I-P_{\mathcal C})`$ for a constant $`\gamma\gt0`$. It is a bounded score on two recorded outcomes since both factors are in $S$.

Let $`U,W`$ be the inclusion isometries of $`E^{\otimes2},G^{\otimes2}`$, and write $`J=U^*W`$. Put $`r=\|J\|`$. Then $`0\lt r\lt1`$, by nonorthogonality and the direct sum in (3). Take real unit qubit vectors
```math
 u=(1,0)^{\mathsf T},\qquad v=(r,\sqrt{1-r^2})^{\mathsf T}.
```
Use the abstract orthogonal direct sum of the two domain spaces as an environment. There are isometries $`A,B`$ into it given by
```math
 Ax=(x,0),\qquad By=\big(Jy/r,\ (I-J^*J/r^2)^{1/2}y\big).
```
Since $`\langle u,v\rangle A^*B=J`$, the map
```math
 T(Ux+Wy)=u\otimes Ax+v\otimes By
 \qquad (4)
```
is an isometry on all of $`\mathcal C`$. Use $T$ followed by discarding its environment as the decoder $`\mathcal D`$.

Moreover choose unit $`e\in E,g\in G`$ realizing the largest possible overlap, positive real after a phase choice. Since $J$ is the tensor square of the one-site inclusion overlap, $`x_0=e\otimes e,y_0=g\otimes g`$ satisfy $`\langle x_0,J y_0\rangle=r`$. Hence $`Ax_0=By_0`$ by equality of unit vectors with inner product one. The linear map $V$ sending $`u,v`$ to $`U x_0,W y_0`$ respectively is an isometry by equality of their two by two Gram matrices. Equation (4) shows that $`\mathcal D`$ inverts $V$ on any qubit with any reference. The range of the encoding uses just **two product vectors** even if the exposed spaces have very different dimensions.

## Real observables against every supported rival

For each real symmetric qubit observable $O$ let
```math
 \alpha=u^*Ou,\qquad \beta=v^*Ov,\qquad
 \theta=u^*Ov/r .
```
Then the decoder pullback $`\mathcal D^*(O)`$ equals the compression to $`\mathcal C`$ of the score
```math
 R_O=\theta I+(\alpha-\theta)H\otimes I+(\beta-\theta)D\otimes I .
 \qquad (5)
```
Indeed in the two sets of columns $`U,W`$ the diagonal forms of both operators are $`\alpha I,\beta I`$. The cross form is $`\theta J`$ by (4), and also by (2) because each nonidentity term on the right of (5) kills one of the two sets of columns. These columns span $`\mathcal C`$, which suffices for equality of the forms even though the columns together are not orthonormal.

Choose real functions $`f_X,f_Z`$ on a pair of records realizing (5) for Pauli $`X,Z`$. Let $`C\ge1`$ bound both absolute scores. Postprocess each pair by an independent fair choice of $`O=X,Z`$ and report $O$ with a sign of conditional mean $`f_O/C`$. On the code this implements precisely the fixed qubit POVM
```math
 Q_{O,\pm}=\tfrac14(I\pm O/C)
```
on the decoded state. The effects do not commute for finite $C$. The compression identities tensor across groups and retain all correlations with other systems, so the classical postprocessing is valid even for a jointly entangled supported rival. No reading of the exposed labels or conditioning on a record pattern is needed.

## Transfer and costs

Apply the qubit premise to $Q$. For unbounded $m$ choose length-$`m`$ targets $`\rho_m`$ with all prefix operator ranks at most $`2^{25}`$ and record TV greater than $`1/2`$ from all emitters of dimension at most $`D_m=2^{c_0(m/\log m)^{a_0}}`$ for some positive constants $`a_0,c_0`$, for large $m$. Encode each site with $V$. At a pair boundary the operator rank cannot increase. Inside a pair, start from the expansion at its left boundary. Each right operator after encoding splits into at most four terms across the first physical site because its first-site support is in $`\mathrm{span}\{e,g\}`$. Hence the bound $`2^{27}`$ regardless of local dimension.

Suppose a rival with memory dimension at most $`D_m`$ has physical block TV $`\delta`$. Let $`K_0\ge\max(1,\gamma)`$ bound the absolute score for $L$. Its expectation on the encoded target is zero at each pair. By (3), the rival loses mass at most $`2K_0\delta/\gamma`$ per pair on projection to the code. The commuting pair projections give total loss at most $`2mK_0\delta/\gamma`$. For $`\delta\le\gamma/(128mK_0)`$ project and normalize, changing trace distance by at most $`\sqrt{2mK_0\delta/\gamma}`$ by overlap of purifications. Postprocessing contracts TV. Thus the decoded projected rival has qubit record TV at most
```math
 \delta+\sqrt{2mK_0\delta/\gamma}\lt1/2
```
from the logical target by (4) and (5).

For this comparison the projected and decoded state admits an emitter in dimension $`D_m`$. Purify the original emitter, keeping local discarded environments with their pairs, a purification of the start at the first pair and the final memory at the last. At pair boundaries the pure-state Schmidt rank is at most $`D_m`$ by the memory expansion. Product projection and the isometries $T$ do not increase these ranks. After normalization use orthonormal suffix bases of the resulting pure train. Each basis expands isometrically in the current output and environment tensored with the next suffix basis, by slicing. These isometries generate the normalized train in the stated dimension, discarding environments locally. This is an existence argument, with no external success flag or repetition at deployment. We have contradicted the qubit bound.

Use $`m^3`$ independent such blocks, hence $`N=2m^4`$, preserving the rank bound. Conditional on past records of positive joint support the next rival block is generated from some density on the same memory, as earlier measurements commute with subsequent channels. Thus the conditional affinity is at most $`\sqrt{1-(\gamma/(128mK_0))^2}`$ by the TV bound and Cauchy–Schwarz applied to the sum and difference of probability roots. Summing backwards, with null histories making zero contribution, gives whole affinity at most $`\exp(-m\gamma^2/(2\cdot128^2 K_0^2))`$. TV is at least one minus this. This proves (1) with $`a=a_0/4`$ and sufficiently small $c$.

## Scope and checks

The hypothesis can be weakened to two distinct exposed points with nonorthogonal maximizing spaces. The proof needs no generic simplicity, smoothness, irreducibility or conjugation symmetry. All multiplicities are retained in (4). The constants in the accuracy bound are for a fixed POVM and can deteriorate for nearly coincident or nearly orthogonal faces. I knew the ticket's principal angle suggestion and the earlier local transfers. The common-kernel support test and simultaneous decoded scores avoid a reduction to simple extrema.

Run `python3.13 -B metrics/information-dec20b/j20-rank-curved-readout.py`. The [numerical tests](j20-rank-curved-readout.py) build three-outcome POVMs with prescribed overlaps, including repeated copies, distinct principal angles, zero singular values and unequal dimensions. They check the kernel, the section, and both score identities with a three-dimensional entangled reference. The [Lean file](j20-rank-curved-readout.lean) checks scalar steps in exposure, Gram normalization, saturation and score recovery using the repository Mathlib with `--trust=0 -DwarningAsError=true`. The geometric, operator and sequential arguments remain by hand.
