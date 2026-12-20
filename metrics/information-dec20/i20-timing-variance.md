# Vector variance determines the interactive price of a small XOR gain

TIMING · `i20-timing-variance` · 20 December 2026 · starting revision `e2f505d3b`

Fix a finite two-party sign table $`D_{ij}\in\{-1,1\}`$ with positive product question law $`p_i q_j`$. The bias is the expected product of two local answer signs times the table sign. Let $`u\lt1`$ be the largest no-message bias with arbitrary finite input-independent shared entanglement. After receiving their questions allow any fixed finite schedule with timing, activation and routing encoded in messages. Keep every local environment, purify each question with its own reference, and charge every send half the conditional mutual information in bits between the wire and the full reference given the receiver immediately before delivery. Let $`C_G(\delta)`$ be the infimum total charge at bias at least $`u+\delta`$ with all trials counted.

Define a curve using real unit vectors in dimension at most the sum of the two alphabet sizes. Write $`c_{ij}=a_i\cdot b_j`$ and let

```math
V(d)=\max\left\{\sum_{ij}p_iq_j(1-c_{ij}^2):
\sum_{ij}p_iq_jD_{ij}c_{ij}\ge u-d\right\}.
```

**Theorem.** For every such fixed game,

```math
C_G(\delta)\asymp_G
\frac{\delta^2}{V(\delta)}\log_2\left(1+\frac{V(\delta)}{\delta}\right)
\quad\text{as }\delta\downarrow0 .
\qquad (1)
```

Two sends suffice for the upper bound. The lower bound is independent of dimensions and number of rounds. The constants may depend on the game including its smallest question probabilities. Thus (1) prices communication **after** the two questions for each fixed game. It does not supply a bound uniform over growing question alphabets or a reusable summary before a question. With the same questions the distinct sum of marginal wire entropies costs $`\Theta_G(\delta\log(1/\delta))`$ by [the wire theorem](i20-timing-bipartite.md) at `36e18b3c7`.

## Finite curve and probe

[Cleve, Slofstra, Unger and Upadhyay v2, Theorem 4 and programs PB and DB](https://arxiv.org/pdf/quant-ph/0608146v2#page=6) give the vector optimum and diagonal dual. The feasible correlation tables are a compact convex projection of unit-diagonal positive semidefinite matrices. The variance objective is concave in the entries. Thus $V$ is nondecreasing and concave, and $`V(u)=1`$ by perpendicular spaces. Here $u$ is positive, for example by matching a single row with orthogonal vectors on the other rows. Consequently

```math
V(\delta)\ge\delta/u,\qquad
\delta V(d)\le (\delta+d)V(\delta).
\qquad (2)
```

Write $`R=V(\delta)/\delta`$. If $R$ is bounded by a sufficiently large game constant, (1) asks for order $\delta$. A shared switch active with probability $`\delta/(1-u)`$ sends Alice's question perfectly when active, otherwise using the silent optimum. Both sides keep copies of the switch on fixed slots, so the receiver charge averages over branches.

For larger $R$ take a maximizer at $\delta$ and a pair $`i_0,j_0`$ with $`v=1-c_{i_0 j_0}^2\ge V(\delta)`$. Represent the real vectors by self-adjoint Clifford matrices $`A_i,B_j^{\mathsf T}`$, with Alice measuring $`A_i`$ and Bob measuring $`B_j`$ on a maximally entangled vector $\Phi$. Explicitly use linear combinations of anticommuting reflections $`Z^{\otimes(k-1)}\otimes X\otimes I^{\otimes(n-k)}`$ for vector dimension $n$. Their normalized trace inner products are the coordinate deltas. Thus the correlation on $\Phi$ is $`c_{ij}`$ and $`U=A_{i_0}B_{j_0}^{\mathsf T}`$ has $`U+U^*=2c_{i_0 j_0}I`$. Hence

```math
K=(U-c_{i_0 j_0}I)/\sqrt v,\qquad
K^*=-K,\quad K^*K=I,\qquad
\Psi=(K\otimes I)\Phi
```

give orthogonal unit vectors $\Phi,\Psi$ since $K$ has trace zero. Every real unit superposition is maximally entangled and $`\langle\Psi,A_{i_0}\otimes B_{j_0}\,\Phi\rangle=\sqrt v`$.

Alice sends $`\sqrt{1-t^2}|0\rangle+t|1\rangle`$ on $`i_0`$ and $`|0\rangle`$ otherwise. Bob maps these basis states isometrically to $\Phi$ and $`s_j\Psi`$, sending Alice her half on the second slot. Choose each sign $`s_j`$ to make the real signed cross term nonnegative. The gain is at least

```math
-\delta+2t\sqrt{1-t^2}\,p_{i_0} q_{j_0}\sqrt v-2t^2 .
```

Set $`t=4\delta/(p_{i_0}q_{j_0}\sqrt v)`$. The threshold for large $R$ can ensure $`t^2\le\delta`$, enough for gain $\delta$. The mean probe has determinant $`p_{i_0}(1-p_{i_0})t^2`$. As in [the two Bell sends](i20-timing-receiver.md#a-probe-and-a-returned-half), retaining both inputs makes each half charge equal to half the mean probe entropy. In the return calculation both occurrences of one bit from a maximally mixed half are replaced by the log of its dimension and cancel. The total is $`O_G(t^2\log(1/t))`$. Since $`t^2\asymp_G\delta^2/V(\delta)`$ by positivity of the pair weight, we must check the logarithm in (1).

If $R$ diverges, the fixed finite curve gives $`\log(1/\delta)=O_G(\log R)`$ by the kernel argument below.

## Why degeneracy matters

Use $`M_{ij}=p_i q_jD_{ij}`$ and the attained positive semidefinite dual slack $Q$ with diagonal $`\lambda_i,\mu_j`$ and cross block $`-M/2`$. Its diagonal sums to $u$, and every diagonal entry is positive since no row vanishes. For the stacked row matrix $Z$ of unit vectors the deficit equals $`\mathrm{Tr}(Z^{\mathsf T}Q Z)`$.

If $`V(0)\gt0`$ then $`R\gtrsim_G1/\delta`$. Otherwise all optimal vectors are collinear by full support. Change their signs, together with the corresponding rows and columns of $D$, to make an optimal list constant. This preserves the variance and prices. Now $`Q\mathbf1=0`$.

* If the kernel consists of constants then $`V(d)=O_G(d)`$. The spectral gap controls the squared distance of the stacked list to the constant lists, and $`1-c_{ij}^2\le\|a_i-b_j\|^2`$.
* If the kernel contains a nonconstant real vector $f$, use at index $k$ the unit vector $`(\sqrt{1-t^2 f_k^2},t f_k)`$. Its second coordinate column is killed by $Q$ and its first is within $`O_G(t^2)`$ of the constant column. The deficit is $`O_G(t^4)`$. Some opposite-side pair has different $f$ values and hence squared sine of angle of order $`t^2`$. Thus $`V(d)\gtrsim_G\sqrt d`$ and $`R\gtrsim_G1/\sqrt\delta`$.

This covers both extremes needed for (1) without requiring strict complementarity. In particular the one-dimensional kernel gives linear cost, while any excess kernel at a collinear optimum permits $`O_G(\delta^{3/2}\log(1/\delta))`$. The [critical biased game](i20-timing-critical.md) gives a check at this scale. Larger kernels need not be classified to evaluate the formula from the curve.

## Converse for all finite schedules

In the converse use nats and denote a protocol's total charge by $C$. Follow [the permanent-copy restoration](i20-timing-critical.md#restoring-biased-inputs) on both sides. For any finite alphabet, copying the input labels locally can only lower the charge by the chain rule applied to coherent copies of the references. Align each conditional purification to a common purification of its average by an isometry controlled by the permanent label. The mean squared error is at most the mutual information in nats by the root fidelity argument there. Directional information flow bounds the sum by $`2C`$. The two restored label-reference pairs therefore have joint projection failure probability at most $`2C`$. The final vector takes the form

```math
\Omega=\zeta+\chi,\qquad
\zeta=\sqrt{1-w}\,\phi_p\phi_q\xi,\qquad
\|\chi\|^2=w\le2C,\qquad \phi_p=\sum_i\sqrt{p_i}|i,i\rangle,
```

and similarly for $`\phi_q`$. Dilate the restored conditional answers to reflections $`A_i,B_j`$ on padded residual systems. Here $\xi$ is a unit vector, with deficit $d$ and correlations $`c_{ij}=\langle\xi,A_i B_j\xi\rangle`$. They are real inner products of the realified vectors $`A_i\xi,B_j\xi`$, so their variance is at most $`V(d)`$.

Set $`W_{ij}=D_{ij}(A_i B_j-c_{ij}I)\xi`$. Its mean squared norm is exactly that variance. The table $`D_{ij}c_{ij}`$ has the same expectation on both $\Omega$ and the normalized projection. Subtract it in the score. The centered operator has norm at most two and on $\zeta$ produces the label-weighted array $W$ times $`\sqrt{1-w}`$. Hence

```math
\delta+d\le 2\sqrt{w V(d)}+2w .
\qquad (3)
```

We may assume $`C\le c_G\delta`$ for a sufficiently small constant, since otherwise (1) already holds from below. By (2)–(3), $`C\gtrsim_G\delta^2/V(\delta)`$. This suffices for bounded $R$.

### Moving the array to one side

The dual identity on the realified vectors gives squared Frobenius norm $`\|Q Z\|_F^2\le\|Q\|d`$. In particular

```math
B_j\xi=F_j\xi+O_G(\sqrt d),\qquad F_j=\sum_i M_{ij} A_i/(2\mu_j)
```

and similarly for $`A_i\xi`$ using Bob's operators. Therefore each column mean of $W$ is $`O_G(\sqrt d)`$ in norm. Indeed $`\sum_i p_i D_{ij} A_i B_j\xi`$ differs from $`(2\mu_j/q_j)\xi`$ by this order using commutation and $`B_j^2=I`$, and centering projects off $\xi$. Each row mean is small in the same way.

Use the Alice-only array $`U_{ij}=D_{ij}(A_i F_j-c_{ij}I)`$. It has bounded operator norms depending only on the game. Choose real orthonormal bases for the two weighted label spaces starting with the constant one. In the product expansion of $`U_{ij}\xi`$ all coefficients with a constant factor have norm $`O_G(\sqrt d)`$. Every remaining coefficient has form $`K\xi`$, with

```math
K=\sum_{ij}p_i q_j f_i g_j U_{ij}
```

for two centered unit basis functions $f,g$. Parseval and the approximation to $W$ give $`\|K\xi\|^2=O_G(V(d)+d)`$. For sufficiently small $d$ this is $`O_G(V(d))`$ by concavity. Small $d$ follows from (3).

Write $`\phi_f=\sum_i\sqrt{p_i} f_i |i,i\rangle`$, $`T=|\phi_f\rangle\langle\phi_p|\otimes K`$, and let $`H_g`$ multiply Bob's reference by $`g_j`$. Then $`H_g T\zeta`$ is precisely the term from this coefficient. Thus for at least one pair $f,g$,

```math
\kappa=|\langle\Omega,H_g T\Omega\rangle|\gtrsim_G\delta+d,\qquad
\kappa\lesssim_G \sqrt{w m}+w,\qquad m=\|K\xi\|^2 .
\qquad (4)
```

Indeed the terms with constant factors and the approximation error in the interference contribute $`O_G(\sqrt{wd})`$. Each retained term has output label orthogonal to $\zeta$ on Alice's side, so replacing its cross inner product by the full expectation costs $`O_G(w)`$. There are finitely many coefficients. Absorb the errors using sufficiently small $`C/\delta`$. Both alphabets have at least two elements by imperfection.

### Compression and the logarithm

Rescale $K$ by a fixed game constant to a contraction, changing (4) only by constants. Apply the success contraction on Alice including her reference that sends $`\phi_p\otimes v`$ to $`|0\rangle Kv`$ and $`\phi_f\otimes v`$ to $`|1\rangle v`$, completing with a failure symbol. Trace out the remaining work. For Bob's measured label $j$ let $`z_j`$ be the success qubit's upper off-diagonal entry. Then $`|\sum_j q_j g_j z_j|=\kappa`$. Some two labels differ by at least $\kappa$ in this entry, by centering $g$ and $`\sum q_j|g_j|\le1`$.

Use [the thinning and joint sign flip](i20-timing-crossover.md#a-lower-bound-that-retains-the-scale-inside-the-logarithm) on that pair. Accept only these labels, each with unconditional probability equal to the smaller original mass. The fair experiment has information bounded by $`O_G(C)`$ by the chain rule and (6) of [the critical proof](i20-timing-critical.md#restoring-biased-inputs). After symmetrization the two success matrices have common diagonal $A,B$ and opposite off-diagonals of modulus at least $`\kappa/2`$. Here $`B=O_G(C)`$ from Alice's failure probability. Also $`A\asymp_G m`$ since at each fixed $j$ the first success amplitude norm differs from $`\sqrt{(1-w)m}`$ by at most $`\sqrt{w/q_j}`$, and $`m/C\gtrsim_G(\delta/C)^2`$ by (4).

The entropy drop on the normalized qubits times their common success probability gives

```math
C\gtrsim_G\frac{\kappa^2}{A+B}\ln(A/B)
\gtrsim_G\frac{(\delta+d)^2}{V(d)}\ln(\delta/C).
```

For diverging $R$ we may take $`C=O_G(\delta\ln R/R)`$ by the upper bound. Thus $`\ln(\delta/C)\gtrsim\ln R`$. Use (2) once more and return to bits to prove (1).

## Checks and reopening condition

The [Lean checks](i20-timing-variance.lean) verify the correlation variance identity, probe gain budget and scalar conversion from the actual deficit to the requested gain. All three report only propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-variance.py) test 48 random Pauli realizations in three rectangular formats, checking both full-reference charges and the cross-term lower bound. Duplicating questions on a biased table tests one- and two-dimensional dual kernels. Three small perturbations in the latter test the fourth-power deficit estimate and moving the centered operator to Alice. These are finite controls. The theorem is a mathematical derivation, without an independent replication or priority claim.

```sh
p="$PWD/metrics/information-dec20/i20-timing-variance"
uv run --no-project --python 3.13 --with numpy python -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Special exponents for higher-dimensional kernels are parked. To transfer (1) to growing report families, the two-label selection probabilities, dual prices and number of retained coefficients would need uniform control. The pre-question storage cost also requires its own argument since the probe uses the actual question in choosing its phase.
