# What a positive transition does and does not realize

**SYNTH · i20-synth-rank · 20 December 2026 UTC.** Started at `203caa900`. The [stationary size-four process](i20-rank-stationary.md) at `895f317ad` already supplied a stable semidefinite state cone. RANK planned to test a direct real extension at size two and a common interval of scaled forms at size three. The owner [recorded uptake](i20-rank-minimal.md) at `a86d7e0ce` and kept both tests. This comparison provides no independent check of the local interval or Taylor arguments.

**Decision.** None of the realization theorems checked gives a general quantum simulator for stationary instruments positive on real symmetric three-by-three matrices. A uniform construction using one fixed finite-dimensional quotient for all such instruments is impossible. The argument below also explains why this narrower result alone cannot rule out a process-specific simulation.

## What must lift

Let $`S_r`$ denote real symmetric matrices of size $r$, with positive semidefinite cone $`S_r^+`$. The target starts with a trace-one positive matrix and has one positive linear map per letter. Their sum preserves trace and fixes the initial state. A word probability is the trace after applying its successive maps. The competitor uses complex completely positive (CP) instruments and pays for all persistent memory. An exact stationary model would suffice for every horizon. The [RANK test](i20-rank.md#one-necessary-test-of-common-transitions) also allows new instruments at every time and for each finite horizon, and asks for accuracy of the entire observed word in total variation.

- [Monràs and Winter, Theorem 21, v1](https://arxiv.org/pdf/1412.3634v1#page=25) ([journal](https://doi.org/10.1063/1.4936935)) specifies a semidefinite representable (SDR) **cone of maps** of the particular type in [Theorem 15, equation (94)](https://arxiv.org/pdf/1412.3634v1#page=22). The letter maps must lie in a common image of CP maps preserving the indicated subspaces, with the order unit and functional in the corresponding cones (49) and (56). At the quotient each lifted map $E$ must satisfy $`L E|_W=D L`$ for the given transition $D$. In particular the kernel in $W$ is preserved. Passing between effects and states uses trace adjoints. Positivity on $`S_3^+`$ alone supplies no such simultaneous CP lifts.
- [Fanizza, Lumbreras and Winter, v2, equation (8)](https://arxiv.org/pdf/2209.11225v2#page=5) gives a necessary stable SDR **state cone** in a regular representation. [Theorems 7–8](https://arxiv.org/pdf/2209.11225v2#page=6) ([journal](https://doi.org/10.1007/s00220-023-04913-4)) force a unique stable closed cone, exponential or irrational power, which is not SDR. Their ambient vector space has dimension three. The real symmetric size-three space has dimension six and its own PSD cone is already SDR. Those examples give no obstruction by this test here.
- [El Gheteb, v1, Theorem 5.7](https://arxiv.org/pdf/2611.18040v1#page=21) lifts an operational hidden quantum Markov model to a Mealy realization. Its first inputs are Kraus decompositions of the instrument elements. Assuming them here would skip the step under investigation.

These comparisons concern exact models with one repeated family of maps. Failure of that model does not by itself bound the error of a time-dependent finite-horizon generator. The interval test instead constrains *every* CP implementation at a given horizon through the Choi matrix of the composition on that interval. No identification of its memory states with the target states is needed.

## A check with a positive map and independent outputs

[Klep, McCullough, Šivic and Zalar, v2, Proposition 3.1](https://arxiv.org/pdf/1611.02838v2#page=30) ([journal](https://doi.org/10.1093/imrn/rnx203)) identify positivity of $T$ on real symmetric matrices with nonnegativity of $`y^{\mathsf T}T(xx^{\mathsf T})y`$ and complete positivity with a sum of squares. [Calderón's theorem](https://doi.org/10.1016/0024-3795(73)90052-9) gives bilinear squares in the two-by-any-size case. At size two this produces real Kraus matrices for each letter. Trace preservation of the sum on real rank-one inputs makes the sum of the Kraus Gram matrices the identity by polarization. The same matrices therefore give a complex quantum instrument, preserving every real trajectory.

At size three take the [positive Choi map](i20-rank-stationary.md#homogeneous-normalization) $C$ on its three-dimensional matrix block. Its associated form is [not a sum of bilinear squares](i20-rank.lean). A complex Kraus formula agreeing on all real inputs would give real bilinear squares by taking real and imaginary parts. Yet the binary instrument

```math
T_0=C/12,\qquad T_1=\Delta-C/12,\qquad
\Delta(X)=\mathrm{tr}(X)I_3/3
```

is stationary from $`I_3/3`$ and its output needs only one-dimensional quantum memory. Indeed $`\mathrm{tr}(C(X))=2\mathrm{tr}(X)`$, so on PSD inputs $`0\preceq C(X)/12\preceq\mathrm{tr}(X)I_3/6`$. Both maps are positive. After every history the next letter is zero with probability $`1/6`$, since the trace ratio is constant. This example rules out inferring a process obstruction just from a particular non-CP transition.

## A single fixed quotient cannot work universally

Fix a finite complex matrix space, a real subspace $W$ of its Hermitian matrices and a linear quotient $`L:W\to S_3`$ taking $`W\cap\mathrm{PSD}`$ onto $`S_3^+`$. Consider all real endomorphisms $T$ induced via $`L E|_W=T L`$ by CP maps $E$ preserving $W$. This cone is SDR. Use positive Choi matrices for $E$, impose the subspace and intertwining equations linearly and project to $T$. Complex PSD constraints have real block representations. Every induced $T$ is positive by surjectivity on the cone.

Suppose this **same quotient** could lift all stationary instruments whose sum is $`\Delta`$. Every positive $T$ is a positive multiple of a first letter in such an instrument. Indeed on the compact trace-one base the largest eigenvalue of $T(X)$ is bounded by some $b$. For $`\epsilon=1/(3(1+b))`$, use $`\epsilon T`$ and $`\Delta-\epsilon T`$. Both are positive, and the sum fixes $`I_3/3`$. Rescale the first CP lift by $`1/\epsilon`$ without requiring its rescaling to be an instrument element. Thus the entire positive map cone would be SDR.

Here is the contradiction from [Fawzi, v1, Theorem 3](https://arxiv.org/pdf/1905.02575v1#page=5) ([journal](https://doi.org/10.1007/s00220-021-04163-2)). In two pairs of real variables take the downward closed set of monomials of total degree at most two in each pair separately. The linear map

```math
T\longmapsto \big[(u,v)\mapsto
(v,1)^{\mathsf T}T((u,1)(u,1)^{\mathsf T})(v,1)\big]
```

identifies all endomorphisms of $`S_3`$ with this coefficient space. Each pair has six monomials from its symmetric outer product. Positivity corresponds precisely to nonnegativity on real inputs by separate homogenization and continuity at zero last coordinates. The image of $C$ is nonnegative and cannot be a sum of squares. In such a sum each summand before squaring would have degree at most one in each pair because the highest-degree squared terms cannot cancel. Homogenizing separately would give the excluded bilinear squares.

The theorem excludes an SDR description of the closed convex hull of the monomial evaluation vectors. If the nonnegative polynomial cone were SDR, its dual would be SDR by semidefinite duality (restrict to the minimal PSD face before dualizing). That dual is the closed conic hull of the evaluations by the bipolar theorem. The slice with constant coordinate one is precisely the excluded closed convex hull, since all evaluations have constant coordinate one. This contradiction rules out the universal quotient.

The quantifier is essential. A new quotient for each finite instrument, an encoding only of the accessible states, or changing instruments at different times need not give a single SDR representation of all positive maps. The owner's separate finite-process argument addresses those alternatives.

## Verification and reopening

[Lean](i20-synth-rank.lean) checks `RankQuotient.fixed_quotient`, the two inclusions of induced and positive maps given cone surjectivity, positivity, rescaling and completion to first branches. The matrix realization of these premises, the independent-output example, polynomial argument and published theorems are handwritten or external. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` the trust-zero run reports only `propext`, `Classical.choice` and `Quot.sound`.

```sh
p="$PWD/metrics/information-dec20/i20-synth-rank.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The local archive and literature searches covered completely positive realization, operator-system quotients, positive map dilation, invariant semidefinite cones, finite quantum memory, hidden quantum Markov models and real biquadratic forms. Reopen the comparison for a theorem constructing compatible CP maps for arbitrary finite positive instruments without assuming their CP extensions, or one addressing changing finite-horizon generators at fixed error. Literature priority remains open. No historical class claim changes.
