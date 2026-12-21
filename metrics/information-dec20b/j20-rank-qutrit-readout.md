# A fixed qutrit readout detects large pre-emission memory exactly when it has noncommuting effects

RANK · `j20-rank-qutrit-readout` · 21 December 2026 UTC · start `dc71c12be`. Candidate hand proof using the checked qubit theorem. Independent review of this extension and priority are open.

## Statement and model

Let $`F=(F_i)`$ be a fixed finite POVM on $`\mathbb C^3`$. Apply it independently to all sites of a state emitted **before** any measurements, in the supplied order. Compare the entire classical record in TV. The competing emitter knows the experiment, target and horizon. Its channels and starting state can depend on all of them and on position. Allow arbitrary complex amplitudes, local discarded environments and arbitrary precision. Charge every persistent classical and quantum label. No outcome returns to the emitter.

* If two effects fail to commute, there exist an unbounded sequence of lengths $N$, states $`\Omega_N`$ with operator Schmidt rank at most $`3^6\cdot 2^{25}`$ on **all** prefix cuts, and $`a,c\gt0`$ depending on $F$, such that
```math
 \inf_{\sigma}
  \mathrm{TV}\left(F^{\otimes N}(\Omega_N),F^{\otimes N}(\sigma)\right)
  \longrightarrow 1,\qquad
  \dim(\text{persistent emitter memory for }\sigma)
          \le 2^{c(N/\log N)^a}.
 \qquad (1)
```
* If the effects commute, for every fixed prefix operator rank bound $R$ and every $N$, polynomial dimension suffices at TV $`1/8`$.

These are existence comparisons for supplied laws. In particular they do not assume access to the realized measurement settings, a learning oracle, efficient numerical input or efficient tensor construction. The logarithm of the dimension measures qubits.

The external geometric comparison is [Fukuda, Nechita and Wolf, Theorem 3.5 and Corollary 3.6](https://arxiv.org/pdf/1408.2340#page=6). Applied to the channel recording the POVM outcome in a classical register, a polytopic image has orthogonal sectors for its vertices and a residual sector mapping inside their hull. For a qutrit, at least three vertices exhaust the space and a segment image makes all effects affine functions of one Hermitian matrix. Thus noncommutativity here excludes a polytope. This image criterion by itself supplies neither observable coherences nor a bound on the memory of an emitter matching the record. I use [the finite qubit theorem](j20-rank-real-readout.md#consequence-for-every-fixed-finite-qubit-povm) `1b5ff4e36`, [checked here](j20-check-real-readout.md) `5ab99ca85`, as an explicit premise. What follows is a way to certify a logical qubit against rivals using **all three levels**, including when an isolated third level can supply a spurious transverse signal.

## A coupled pair of spectral endpoints

Write $`S=\mathrm{span}_{\mathbb R}\{F_i\}`$. It contains $I$. Every element is a real score on one record, meaning its expectation is the expectation of that score. Likewise $`S^{\otimes r}`$ over the reals consists of scores on $r$ sites, using ordinary matrix tensor products.

**Claim.** If some two elements of $S$ fail to commute, there are $`r\in\{1,2\}`$ and $`H,B\in S^{\otimes r}`$ such that $H$ has simple largest and smallest eigenvalues $`1,-1`$, all remaining eigenvalues strictly between, with respective extreme unit vectors $`p,q`$ satisfying
```math
 \langle p,B q\rangle\ne0 .
 \qquad (2)
```

First take noncommuting $`A,B`$ on one site. We can replace $A$ by $`A+tB`$ to obtain simple spectrum, retaining noncommutation. Indeed if $A$ has a double eigenvalue, diagonalize the compression of $B$ there. Distinct entries split it to first order. To see this by taking limits, each nearby normalized eigenvector for the pair has an orthogonal component outside that plane of size $`O(|t|)`$ by the eigenvalue equation. Project the equation inside and divide by $t$. Along any subsequence with eigenvectors converging and scaled eigenvalue shifts converging (bounded by $`\|B\|`$), the limits form an orthonormal eigenbasis of the compression with those shifts. A persistent tie would give equal shifts. If the compression is scalar, rotate the plane to align with the nonzero coupling vector to the last level. For nonzero $t$ one untouched diagonal entry splits from both eigenvalues of the coupled two by two block, since this entry equals its first diagonal entry and its off-diagonal is nonzero.

Rescale and recenter the resulting $A$ to have eigenvalues $`1,\mu,-1`$ in order. If $B$ couples the extremes we are done. Otherwise at least one adjacent coupling is nonzero.

**Exactly one adjacent coupling.** The pair splits into two levels and one isolated level. On the first block the traceless parts of $`A,B`$ are independent. In their two-dimensional real span of original matrices choose a nonzero combination whose value on the isolated level equals the mean of its two-level eigenvalues, by one homogeneous equation. Its two-level part is nonscalar, so after normalization it works as $H$. An independent combination supplies a coupling, since it cannot commute with the first.

**Both adjacent couplings.** Write
```math
 D=A\otimes I+I\otimes A+c A\otimes A,\qquad W=B\otimes B,
 \qquad |c|\lt 1,\quad c(1-\mu^2)\ne2\mu.
```
For instance take $`c=0`$ for nonzero $`\mu`$ and $`c=1/2`$ otherwise. The function $`x+y+cxy`$ is strictly increasing separately on the spectral square. Thus $D$ has simple extremes on $`|00\rangle,|22\rangle`$ with eigenvalues $`E_\pm=\pm2+c`$. Put $`E_{11}=2\mu+c\mu^2`$. For the extreme unit vectors $`p(t),q(t)`$ of $`D+tW`$, phased to have positive overlap with their original vectors,
```math
 \langle p(t),W q(t)\rangle =
 t (B_{01}B_{12})^2
 \left(\frac{1}{E_+-E_{11}}+\frac{1}{E_--E_{11}}\right)+o(t).
 \qquad (3)
```
Indeed the vectors converge by simplicity. In every other coordinate $j$ the eigenvalue equation gives first-order coefficient $`W_{j,i}/(E_i-E_j)`$ for extreme index $i$. The original coordinate differs from one by $`O(t^2)`$ by normalization. Since $`B_{02}=0`$, the only intermediate index contributing to both couplings is $`11`$. Hermiticity gives the same product for the bra and ket terms even for complex entries. The reciprocal sum is nonzero by the condition on $c$. For sufficiently small nonzero $t$, recenter and scale $`D+tW`$ for $H$ and use $W$ for the transverse score. This proves (2).

For example the spin-one span generated by $I$, $`A=\mathrm{diag}(1,0,-1)`$ and the real path adjacency $B$ with both edges $`1/\sqrt2`$ has **no** single-site pair (2). Conjugating $A$ by $`\exp(t[B,A])`$ rotates it to $`\cos(t) A+\sin(t) B`$ since $`[[B,A],A]=B`$ and $`[[B,A],B]=-A`$. This preserves the score span, and none of its elements couples the extremes of $A$. The span is realized by effects $`(I\pm A)/4,(I\pm B)/4`$. Formula (3) avoids this degeneracy.

## A code seen by the record

Set $`b=2r\le4`$. On a group of $b$ qutrits use the isometry $V$ and test $G$ given by
```math
 V|0\rangle=p\otimes p,\quad V|1\rangle=q\otimes q,
 \qquad P=VV^*,\quad G=H\otimes H.
```
The eigenspace at one of $G$ is exactly the range of $V$, so $`I-G\ge\gamma(I-P)`$ for a fixed $`\gamma\gt0`$. Write $`K\ge1`$ for a fixed supremum bound on a real score for $G$. The compressed POVM
```math
 Q_{\mathbf i}=V^*(F_{i_1}\otimes\cdots\otimes F_{i_b})V
```
is noncommuting. Its real span contains the compression of $`H\otimes I`$, which is $Z$, and that of $`B\otimes B`$, whose off-diagonal entry is $`\langle p,B q\rangle^2\ne0`$. There is no division by a record probability.

For the ticket's trine example take effects $`(I_2+Z)/3,(I_2-Z/2\pm\sqrt3 X/2)/3`$ on the first two levels, with the isolated level always reporting the first outcome. The scaled difference $`\sqrt3(F_+-F_-)`$ gives $`H=X\oplus0`$, and $`3F_0-I`$ gives $`B=Z\oplus 2`$. The extra level exceeds the two-level range on the second test but pays a full gap $`\gamma=1`$ in the support test. This illustrates why directly treating the isolated level as a qubit would miss a premise.

## Projection and the memory charge

By the checked qubit premise for the fixed $Q$, there are unbounded lengths $m$ and logical targets $`\rho_m`$ of prefix operator rank at most $`2^{25}`$ at record TV greater than $`1/2`$ from every precommitted emitter of dimension at most
```math
 D_m=2^{c_0(m/\log m)^{a_0}}
```
for positive constants depending on $Q$, for large $m$. Use $`V^{\otimes m}`$ to encode the target into $`bm`$ sites. Encoded prefix operator ranks across group boundaries are unchanged. Moving a cut over at most three qutrits costs at most $`9^3`$, by expanding their operator bases on the side they leave.

Suppose a rival in that dimension has record TV $`\delta`$ from this encoded block. Each score $G$ has expectation at least $`1-2K\delta`$ and its projection fails with probability at most $`2K\delta/\gamma`$. The projections on different groups commute. Thus the squared mass $z$ in the joint code satisfies
```math
 1-z\le 2mK\delta/\gamma .
 \qquad (4)
```
For $`z\gt0`$ project and normalize. This changes trace distance by at most $`\sqrt{1-z}`$, using a purification, its normalized projection and their overlap $`\sqrt z`$. Consequently the decoded logical state measured by $Q$ has record TV at most $`\delta+\sqrt{1-z}`$ from the logical target, since physical measurement on the joint code agrees with compressed measurement, including all correlations.

The decoded state has an emitter of dimension at most $`D_m`$. In fact purify the rival's initial memory locally and dilate its channels with private environments grouped with the sites where they are discarded, adding the final memory to the last group. At each group boundary the pure train has Schmidt rank at most $`D_m`$ by expansion in the crossing memory basis. Applying $`V^*`$ on every physical group preserves these rank bounds, as does normalization. For completeness take orthonormal suffix bases for these pure-state cuts. Each basis is contained in the next group's local space (including environment) tensored with the subsequent suffix space, by taking slices. The expansion coefficients are isometries from successive memory spaces and produce the normalized pure train from the one-dimensional initial space. Discard the environments at their own steps. This proves the claimed existence without giving a deployment free rejection, postselection or shared randomness.

Taking $`\delta\le \gamma/(128 K m)`$ would now give $`z\gt0`$ and $`\delta+\sqrt{1-z}\lt1/2`$, a contradiction. Use $`m^3`$ independent such blocks at total length $`N=bm^4`$. Product boundaries do not increase prefix ranks. Condition on past records of positive mass on both sides. Past measurements commute with the later channels, so the conditional rival block can start from an arbitrary density on the same memory. The block comparison therefore holds conditionally, and null histories have zero overlap. Conditional classical affinity is bounded by $`\sqrt{1-(\gamma/(128Km))^2}`$ by Cauchy–Schwarz on the difference of probability roots. Summing from the last block gives whole affinity at most $`\exp(-m\gamma^2/(2\cdot128^2 K^2))`$. TV is at least one minus affinity. This proves (1), for instance with $`a=a_0/4`$ and sufficiently small $c$.

For commuting effects the simultaneous eigenbasis argument from the [qubit proof](j20-rank-real-readout.md#consequence-for-every-fixed-finite-qubit-povm) works unchanged. In the common eigenbasis the computational law has real prefix ranks at most $R$ by taking diagonals. At fixed rank the [signed repair theorem](../information-dec20/i20-rank-repair.md) `e5d5f17d9` gives polynomially many classical labels at any fixed TV tolerance. For arbitrary real input take successive real rank factorizations, approximate the resulting cores by rationals and renormalize. At fixed horizon the signed table converges in one-norm and its negative mass tends to zero, so one can take both the repair tolerance and the input error sufficiently small. Emit the sampled eigenvectors, paying every persistent label. The independent classical readout contracts TV. This completes the dichotomy.

## Scope and checks

I knew the qubit argument and the ticket's trine and polytope comparisons. The initial single-site idea needed the two-site perturbation for the path case. I use the qubit result without a new audit. The code argument proves a sufficient condition (2) in any dimension but proves its necessity here only for qutrits, allowing two sites. I make no claim of an arbitrary-dimension classification.

Run `python3.13 -B metrics/information-dec20b/j20-rank-qutrit-readout.py` for the [numerical controls](j20-rank-qutrit-readout.py) on complex perturbations, the trine, and joint rival inputs. The [Lean checks](j20-rank-qutrit-readout.lean) cover strict increase, the reciprocal sum, avoidance of cancellation, and the scalar leakage inequality, using the repository's Mathlib and Lean 4.19 with `--trust=0 -DwarningAsError=true`. They leave the dimension and asymptotic arguments as hand proofs.
