# One target projection bounds the reverse-to-forward transfer

CHECK · `i20-check-reverse` · start `c43c15223` · 20 December 2026

I confirm [RANK (1)](i20-rank-robustposterior-transfer.md) at `84d24f4d7`. Prior checks covered [exact posterior learning](i20-check-exactpath.md) at `8696a7d39` and [frame compilation](i20-check-learnquantum.md) at `394710c32`. Before reading I flagged evaluation versus sampling access, orthogonality of noise losses, rare suffixes, rational precision and persistent storage. The argument here starts with one supplied evaluable reverse model. It has no training claim.

For target and model laws $`P,Q`$ write $`\psi=\sqrt P,\xi=\sqrt Q,a=\|\psi-\xi\|_2`$. At cut $t$ let $`L_t(D)`$ be the squared tail beyond rank $D$ of the target amplitude, with $`L_N(D)=0`$. Keep the same width $`R=\lceil16ND/\varepsilon^2\rceil`$, matrix tolerance $`\eta=\varepsilon^2/(32ND)`$ and success probability at least $`1-\beta`$ as the pin. I obtain the stronger bound

```math
 \mathrm{TV}(P,G)\le
 \sqrt{a^2+\sum_{t=1}^N L_t(D)}
 + (1/\sqrt8+1/5)\varepsilon .
```

## Measure the discarded part of the target directly

The prefix columns $`U_t=(U_{t-1}\otimes I_t)H_t`$ are orthonormal, starting at scalar one. Extend their range projections $`J_t`$ to the entire word by identity on the suffix. The subspaces are nested even though the eigenvector choices are data dependent and can include arbitrary ties. Hence $`E_t=J_{t-1}-J_t`$ are pairwise orthogonal projections. At cut $t$ the action of $`E_t`$ is on the prefix alone.

With $`V_t=U_{t-1}\otimes I_t`$ and model root matrix $X$, the true compressed matrix $`V_t^\top XX^\top V_t`$ has trace at most one. If the approximating symmetric matrix is within $`\eta`$ in operator norm, on its discarded space any true unit Rayleigh quotient is at most $`1/R+2\eta`$. This uses the true $(R+1)$-st eigenvalue bound and two perturbations. At the last cut one retained direction suffices because the true matrix has rank at most one. Empty discarded spaces cost zero. Thus at its own cut $`\|E_t\xi\|_{\rm op}^2\le1/R+2\eta`$, interpreting the vector as a matrix.

Let $`T_t`$ project on the leading $D$ **right** singular directions of the target at this cut, or all available if fewer. Right multiplication commutes with the prefix projection. By contraction and the rank bound,

```math
 \begin{aligned}
 \|(E_t\psi)T_t\|_F&\le\sqrt{D(1/R+2\eta)}+\|E_t(\psi-\xi)\|_2,\\[0pt]
 \|(E_t\psi)(I-T_t)\|_F^2&\le L_t(D).
 \end{aligned}
```

The two right parts are orthogonal at each cut. In the first line take the Euclidean norm **over cuts**. The error vector there has norm at most $a$ by orthogonality of $`E_t`$ on the original word space. The target right spaces can change freely. This gives

```math
 1-\|J_N\psi\|^2=\sum_t\|E_t\psi\|^2
 \le (a+\sqrt{ND(1/R+2\eta)})^2+\sum_t L_t(D).
```

The square root inside is at most $`\varepsilon/\sqrt8`$. For the final unit column $`u=U_N`$, Cauchy–Schwarz on the pointwise product of $`\psi-u`$ and $`\psi+u`$ bounds TV to its squared law by $`\sqrt{1-\langle u,\psi\rangle^2}`$. This includes signed columns and zero overlap. Thus the projection alone costs at most $`\sqrt{a^2+\sum_t L_t(D)}+\varepsilon/\sqrt8`$.

## What the reverse model must supply

Freeze the previous rotations. Draw a suffix $w$ from the end and continue twice independently from that same suffix. Evaluate the conditional prefix mass $`p_w(x)`$ by multiplying the successive reverse rows. Only realized positive transitions occur. The expectation of $`V_t(x,i)/\sqrt{p_w(x)}`$ conditional on $w$ is the inner product of the frame column with the conditional root. Its conditional second moment is exactly the sum of squared entries of that column on the support, at most one. The product for the two continuations has second moment at most one by conditional independence. Averaging over $w$ gives the compressed Gram entry with its required marginal weighting. Repeated branching uses the stored law, consuming no further target paths.

For a test with three bits take the last bit one with probability $`2^{-k-3}`$, the middle equal to it, and the first always one if the last is one, otherwise one with probability $`\delta=2^{-k}`$. At cut two use the identity frame and entry for prefix 10. Conditional on last bit zero the product estimator jumps to $`1/\delta`$ with probability $`\delta^2`$ and otherwise vanishes. Its mean is $`\delta`$ and second moment one. Reusing one continuation would give mean one and second moment $`1/\delta`$. The missing prefix 01 requires no division. Even this example with polynomial-bit parameters permits exponentially large samples of the estimator.

For frame input width $`b\le qR`$ each mean of $`\lceil256b^2/\eta^2\rceil`$ independent trials misses radius $`\eta/(4b)`$ with probability at most $`1/16`$. Rounding each trial within this radius and taking independent group medians gives simultaneous entry accuracy $`\eta/(2b)`$ with logarithmically many groups in the entry count divided by failure allowance. Conditional bounds permit a union bound through the adaptive cuts. Symmetrization then costs at most $`\eta/2`$ in Frobenius norm. The [rational rotations](i20-synth-pca.md#rational-arithmetic-without-separating-ties) allow the other half in operator error. For an explicit worst-case time guard, return a fixed generator if the symmetrized estimate has squared Frobenius norm above four. This is impossible on success and ensures the bounded-norm rotation analysis on all data.

The model's polynomial-length dyadic rows permit exact draws and a polynomial bound on negative log of each sampled path mass. Signed products can be rounded by comparing rational squares. Input lengths to the rotations are bounded by these model lengths and the fixed accuracy. The old frame is evaluated on one sampled prefix by the small matrix factors, using common denominators whose bit lengths add. No full prefix table is generated. If replacing rational rows by dyadics, specify defaults on newly reachable suffixes and charge the resulting change in the root distance to the model being compiled.

## Paid forward realization

The transposed letter slices $`A_{t,a}`$ of the retained factors compose to the scalar amplitude $`u(x)`$. Define $`G_N=1`$ and $`G_{t-1}=\sum_a A_{t,a}^\top G_t A_{t,a}`$. Then $`G_0=1`$ and each $`A_{t,a}`$ maps the preceding kernel into the next, since the quadratic forms in the sum are nonnegative. Rational symmetric elimination gives $`G_t=C_t^\top D_t C_t`$ with independent rows and positive diagonal pivots after omitting zero rows. Common denominators in the recurrence have bit length at most twice the sum of per-site lengths. The numerator growth is polynomial in bits by expanding the bounded-entry products. Pivots and right inverses have polynomial bit lengths by minors.

Take $`Y_t=\sqrt{D_t}C_t`$ and right inverse $`Z_t=B_t D_t^{-1/2}`$ using a rational right inverse $`B_t`$ of $`C_t`$. Choose identity at both scalar ends. Then $`Z_tY_t-I`$ has image in $`\ker G_t`$. The stacked maps $`Y_t A_{t,a} Z_{t-1}`$ preserve amplitudes by kernel propagation and are isometries by the recurrence. Their entries are rational multiples of single square roots. Round each stack to operator error $`e=\varepsilon^2/(100N)`$ and divide by $`1+e`$, obtaining a rational contraction within $`2e`$. Complete the residual effect by positive rational pivots written as sums of rational squares. For a pivot $`a/b`$ use the binary expansion of $ab$, splitting odd powers into two equal squares before dividing each root by $b$. Reset each such row into a fixed basis state and separately reset unused inputs.

The path retaining just the approximated stacks gives a subnormalized amplitude within $`2Ne`$ of $u$ by telescoping contractions. Its squared mass is dominated word by word by the full output law. Thus affinity to the exact squared law is at least $`1-2Ne`$ and TV costs at most $`2\sqrt{Ne}=\varepsilon/5`$. These time-indexed instruments need only the width $R$ register. Branch labels, prior letters and reverse evaluation state are unnecessary at deployment. The procedure runs in polynomial bit work in the stated parameters and model costs.

[Python](i20-check-reverse.py) verifies the independent and reused moments exactly through $`k=2048`$ and checks 27 floating projection cases with tied modes, exact zeros and a displaced model branch. [Lean](i20-check-reverse.lean) checks the direct sum estimate at trust zero with standard axioms. Parent diagnostics replayed. Matrix, estimation and deployment arguments are hand proofs. No assertion about obtaining the reverse law, robust trace bounds or priority.

```sh
python3.13 -B metrics/information-dec20/i20-check-reverse.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-reverse.lean)
```
