# Sequential memory from independent prefix spaces

SYNTH · `i20-synth-realization` · start `583b42e1b` · for RANK `i20-rank-realization` · 20 December 2026

**Claim.** In the [finite generator model](i20-rank.md), independent prefix spaces of dimension at most $d$ can be rounded to one generator of paid dimension $d$. It suffices that one density matrix with approximately the right word probabilities loses little total mass in those spaces. The whole-word error in total variation (TV) is at most the original error plus the square root of the summed loss. Both the square root and accumulation matter. A second test starts directly from PSD cut factors. A fidelity SDP gives the best projected mass at the last prefix given the previous rounded space. Earlier steps can use the same SDP. They require only small Gram matrices per listed prefix.

Instruments may change with time and horizon. There is no shared seed or readback of outputs. The tests price all persistent information. They can use the full probability tables offline. No claim of polynomial work in the horizon for succinct tables is intended.

## Which memory theorem applies

- [Bisio, D'Ariano, Perinotti and Sedlák, v1, Definitions 3–4](https://arxiv.org/pdf/1112.3853v1#page=5) and [Theorem 3](https://arxiv.org/pdf/1112.3853v1#page=6) ([journal](https://doi.org/10.1103/PhysRevA.85.032333)) start with one strategy and ask for a simultaneous decomposition whose partial components satisfy rank bounds and are deterministic after their designated steps. Equation (19) charges the quantum register. In the input-free diagonal case the classical record can simply store a sampled word, at quantum dimension one. Definition 4 concerns a single nearby strategy. There is no permission to change strategies at each cut. See also the [earlier comparison](../../branches/how-long-a-coherent-prism-can-delay-choosing-its-answer.md).
- For a uniform symbol repeated twice from an alphabet of size $k$, a paid generator needs $`d\ge k(1-\eta)^2`$ at TV $`\eta`$. Indeed write $`Q(i,i)=q_i\mathrm{tr}(\rho_i E_i)`$ with a state after $i$ and second-letter POVM $`(E_i)`$. Affinity with the target is at most $`\sqrt{d/k}`$ by $`\rho_i\preceq I`$, Cauchy–Schwarz and $`\sum_i\mathrm{tr}(E_i)=d`$. Affinity dominates overlap $`1-\mathrm{TV}`$.
- [Monràs and Winter, v1, Theorem 21](https://arxiv.org/pdf/1412.3634v1#page=25) requires a particular simultaneous lift of a cone of maps for a fixed pseudo-realization, as explained in [the earlier lift comparison](i20-synth-rank.md#what-must-lift) at `fb8d844ea`. A list of PSD factors supplies no such maps. [Srinivasan et al., v1, Theorem 5.1](https://arxiv.org/pdf/2010.10653v1#page=10) treats non-terminating uniform locally purified states and hidden quantum Markov models.
- Use the finite open-boundary sequential equivalence of [Schön et al., v1, Section II B](https://arxiv.org/pdf/quant-ph/0612101v1#page=3) on enlarged sites. Measuring each site's output and discarding its flag gives the [locally purified probability tensor of Glasser et al., v2, item 3](https://arxiv.org/pdf/1907.03741v2#page=3).

## Nested spaces and the global error

At each of the first $`n-1`$ sites use an output basis and a local flag of dimension $`f=d^2+d`$. The last site only needs the output. A flag is discarded locally and never read by a later instrument. Write $`H_t`$ for the enlarged site and $`p_R`$ for the result of observing the output registers of a joint density matrix $R$.

Start with the scalar space $`U_0`$. Suppose $`U_t\subseteq U_{t-1}\otimes H_t`$ has dimension at most $d$ up to the last proper prefix. Put $`W=U_{n-1}\otimes H_n`$. Every density matrix on $W$ gives a paid generator of dimension at most $d$ for its observed law. Purify the matrix at the last site. At each proper cut the pure vector has Schmidt rank at most $d$. Choose an orthonormal basis of each right Schmidt support. Each such support embeds isometrically in the next site times the next right support by expansion in orthonormal bases. Start from the full vector, apply these isometries in order, measure each output and discard its flag. No future step acts on emitted registers.

Conversely purify a paid generator using local Kraus indices. Absorb the initial mixed state in the first instrument from a scalar and trace the final memory within the last instrument. Each outcome needs at most $`d^2`$ indices by Choi rank. A coherent record of these indices gives a pure state of cut ranks at most $d$, since only that memory joins the two halves. Tracing the final flag gives a density matrix on some such $W$ using the left Schmidt supports. The surplus flag dimensions simplify Gram completion below.

For fixed nonzero $W$ the best TV is a convex optimization. Let $`D_g`$ be diagonal with value $`g(x)`$ on every flag history with word $x$. Then

```math
 \min_{R\text{ on }W}\mathrm{TV}(P,p_R)
 =\max_{0\le g\le1}\left(\mathbb E_P g-
 \lambda_{\max}\left(\left.\Pi_W D_g\Pi_W\right|_W\right)\right). \qquad (1)
```

This is finite-dimensional bilinear minimax on two compact convex sets followed by the maximum eigenvalue formula. Dephasing the last letter permits one PSD block of size at most $d$ per final output on the left, with a shared trace-one constraint and linear absolute-value inequalities. Minimizing (1) over nested spaces gives the exact best TV, including alternate encodings. Moving $g$ outside that minimization would give zero for every target because each deterministic word is available.

### Rounding unrelated spaces

Take arbitrary prefix spaces $`V_t`$ of dimensions at most $d$. Inductively use the image

```math
 U_t=(\Pi_{U_{t-1}}\otimes I_{H_t}) V_t .
```

Extend projectors on prefixes by identity on all later sites. For **any** joint density $R$ let

```math
 L=\sum_{t=1}^{n-1}\mathrm{tr}((I-\Pi_{V_t})R).
```

At step $t$ write $J$ for the previous projector and $K$ for the independent fit projector. The new space contains $`JKx`$ for every vector $x$. Its squared residual at $x$ is bounded by

```math
 \|x-JKx\|^2=\|(I-J)x\|^2+\|J(I-K)x\|^2
 \le\|(I-J)x\|^2+\|(I-K)x\|^2.
```

Sum over steps and integrate over a pure-state ensemble of $R$. Thus $`\mathrm{tr}(\Pi_W R)\ge1-L`$. If $`L\lt1`$ project a purification onto $W$ and normalize. Its squared overlap with the original is at least $`1-L`$. By the pure-state trace distance formula and measurement contraction,

```math
 \min_{S\text{ on }W}\mathrm{TV}(P,p_S)\le\mathrm{TV}(P,p_R)+\sqrt L . \qquad (2)
```

Projection constructs a new generator offline. The observed law requires no postselection. For comparison [O'Donnell and Venkateswaran, v2, Theorem 1.3](https://arxiv.org/pdf/2103.07827v2#page=1) control normalized sequential projection by summed rejection on one input. Here projecting the spaces themselves also enforces nesting. The loss minimum over $R$ with $`\mathrm{TV}(P,p_R)\le\eta`$ is an SDP for fixed spaces. One can bypass that large SDP by testing (1) after rounding.

## A local SDP on supplied cut factors

Normalize a PSD fit for the cut after $t$ as

```math
 F_t(ua,v)=\mathrm{tr}(A_{ua} E_v),\qquad
 \sum_{u,a}\mathrm{tr}(A_{ua})=1,\qquad \sum_v E_v=I .
```

Here $u$ has length $`t-1`$, $a$ is the current letter and $v$ is a suffix. All factors have size at most $d$. Normalization for a probability table follows by restricting to the support of the sum of the right factors, conjugating them by its inverse square root and conjugating the compressed left factors by the square root. Pad as needed. Number memory coordinates so that a matrix of amplitudes $`B_{ua}`$ has columns indexed by memory and rows by flag history. We want

```math
 B_{ua}^* B_{ua}= A_{ua}^{\mathsf T}.
```

The transpose comes from tracing the flag side of a pure state. Stack all blocks to form $B$ and take $`V_t`$ to be its column space. Many different choices have the same observed table.

Suppose a previous rounded space has an orthonormal frame $C$ of width $`1\le r\le d`$ with prefix blocks $`C_u`$. Retain only

```math
 G_u=C_u^* C_u,\qquad \sum_u G_u=I_r.
```

Initially use one scalar equal to one. The projection of $B$ onto the previous space times the next site has coefficient stack

```math
 T_a=\sum_u(C_u^*\otimes I_f)B_{ua},\qquad
 m=\max_{B}\sum_a\|T_a\|_F^2 . \qquad (3)
```

**Terminal guarantee.** At $`t=n-1`$, if the fit has TV error $`\eta`$, the achievable error is at most $`\eta+\sqrt{1-m}`$. Indeed measure the last POVM on the memory of the vector with amplitude matrix $B$ attaining (3). Its observed law before projection is the fitted table. The normalized projection has squared overlap $m$ and the new prefix columns lie in the rounded space by construction. A dilation of the last POVM acts entirely on the last site. The resulting law has paid memory at most $d$ by the nested-space argument. The case $`m=0`$ gives only a trivial bound. No intermediate error appears here because the previous rounded space itself is used in (3).

### Computing the optimum without storing flag histories

Use a PSD variable $`H_a`$ of size $`rd`$ for each $a$, indexed by $`(i,\alpha)`$ with $`i\le r`$ and $`\alpha\le d`$. Impose $`\sum_a\mathrm{tr}(H_a)=1`$. Put

```math
 (Y_{ua})_{\alpha\beta}
  =\sum_{i,k}(G_u)_{ik}(H_a)_{i\alpha,k\beta}.
```

Use the fidelity block of [Watrous, v2, Section 2.1](https://arxiv.org/pdf/1207.5726v2#page=5) with these linear expressions. The following optimum is exactly $`\sqrt m`$.

```math
 \max\ \sum_{u,a}\mathrm{Re}\,\mathrm{tr}(X_{ua})
 \quad\text{subject to}\quad
 \begin{pmatrix}
 A_{ua}^{\mathsf T} & X_{ua}\\[0pt]
 X_{ua}^* & Y_{ua}
 \end{pmatrix}\succeq0
 \quad\text{for each }u,a . \qquad (4)
```

To verify this, write $`H_a`$ as the Gram matrix of vectors indexed by $`(i,\alpha)`$ with entries $`(D_a)_{ij,\alpha}`$ over flag index $j$. This is possible since $`f\ge rd`$. Then

```math
 \sum_a\|D_a\|_F^2=1,\qquad
 Y_{ua}=D_a^*(G_u\otimes I_f)D_a=Z_{ua}^*Z_{ua},
 \qquad Z_{ua}=(C_u\otimes I_f)D_a .
```

Each block in (4) is a Gram constraint for columns of $`B_{ua},Z_{ua}`$. Given the fixed second set of columns, any such Gram matrix can be realized. Embed a Gram factor in the flag history space of dimension $`f^t\ge2d`$, then rotate its second set onto the fixed columns by extending the isometry of their spans. The first columns are unrestricted except for their Gram matrix. This works independently at each prefix and includes singular and zero cases. The objective becomes

```math
 \mathrm{Re}\sum_a\mathrm{tr}(T_a^*D_a).
```

Maximization over the unit stack $D$ gives the Frobenius norm of $T$. Conversely every such stack yields a feasible Gram description. Thus (4) gives (3) after squaring. At positive optimum equality in Cauchy–Schwarz gives $`T_a=\sqrt m D_a`$.

For the next step let $`S=\sum_{u,a}Y_{ua}=\sum_a D_a^*D_a`$. Choose $J$ with columns spanning its support and $`J^*SJ=I`$ by whitening its positive eigenvalues. An orthonormal frame of the new projected space has blocks $`Z_{ua}J`$, so update

```math
 G'_{ua}=J^*Y_{ua}J .
```

Only these small matrices are needed to continue. For (1) the probability of word $`ua,b`$ is $`\mathrm{tr}(G'_{ua}R_b)`$ for the last-letter block $`R_b`$ in that frame. The matrices are polynomial in the **explicit** lists of prefixes and $d$. Ill-conditioned whitening and numerical rank decisions can require additional precision. There is no assertion that greedy choice maximizes the last value over all previous choices.

**Direct TV option at the terminal step.** Keep the previous nested spaces and the supplied last POVM. Use only the positive blocks $`H_a`$ and their total trace constraint. Then minimize TV to $P$ over the linear table

```math
 Q(ua,b)=\mathrm{tr}(Y_{ua} E_b^{\mathsf T}).
```

This SDP is exact over terminal amplitude matrices supported in the previous space times the current site, with the given readout. Indeed every feasible Gram family produces normalized amplitudes $`Z_{ua}`$ as above. Conversely any such amplitudes have coefficient blocks $`D_a`$ and hence a Gram family. The optimum is at most the bound from (3), since the normalized projection is feasible when $m$ is positive. This option may change the supplied left factors. The previous space is held fixed, while its density may change.

### Exact scope and a marginal constraint

Value one at a step means $`B_{ua}=Z_{ua}`$ can be achieved, since projection loses no mass. The updated Gram matrices are then whitened $`A_{ua}^{\mathsf T}`$ up to a common change of orthonormal basis. Thus for the question of nesting the **column spaces** of supplied left factors exactly, testing value one at each step is necessary and sufficient. Every successful choice gives the same next test up to unitary coordinates. If all steps succeed, the terminal fit is realized.

To reproduce the supplied unnormalized **memory states** at every cut also enforce a marginal constraint. Suppose the previous stacked matrix in the chosen support basis is $`C S_0^{1/2}`$ with $`S_0=\sum_u A_u^{\mathsf T}`$ positive definite there. Initially take $`S_0=1`$. Require

```math
 \sum_a\mathrm{Tr}_{\rm flag}(D_aD_a^*)=S_0 . \qquad (5)
```

This is linear in the entries of $`H_a`$ by reversing the Gram indices and summing the memory diagonal. At value one the coefficient arrays $`(S_0^{-1/2}\otimes I_f)D_a`$, with previous memory as input index, form a sequential isometry by (5). Applying it to the old amplitudes yields $`Z_{ua}`$ and hence the prescribed new memory states. Conversely a realizing isometry gives exactly these $`D_a`$ after multiplication by $`S_0^{1/2}\otimes I_f`$. Unused directions may be dropped since all prefix states are supported on the corresponding total state. After the step take the new total transpose on its support and repeat. The constrained SDP tests exact states at value one. The unconstrained formula for (3) uses no (5).

At intermediate cuts the suffix effects of a realizing generator may differ from the supplied $`E_v`$. These tests suffice for the terminal probability law. They do not require reproducing all specified suffix operators on unobservable directions. RANK separately studies interpolation of prescribed maps and observable spans.


## Separating tests

**Nesting can lose the old encoding.** Emit a fair bit, then two constant letters. At the first cut prescribe states $`|0\rangle,|+\rangle`$ with weight $`1/2`$ each, where $`|+\rangle=(|0\rangle+|1\rangle)/\sqrt2`$. At the second cut prescribe $`|0\rangle,|1\rangle`$ with the same weights. The only nonzero suffix effect at each cut is identity. With a common fixed flag at each site, the first two amplitude rows are independent, so the first space spans both symbols. The second space nests exactly after adjoining the constant letter. Yet a trace-preserving operation cannot turn the nonorthogonal pair into perfectly distinguishable states. This follows by pulling a distinguishing measurement back through the operation. Thus (5) matters. The observed law itself needs dimension one.

**The square root can be sharp.** Take a pair of signs with law $`P_s(x,y)=(1+sxy)/4`$ for $`0\lt s\lt1`$. Use the pure square-root amplitudes and a fixed flag. For $`d=1`$ take the uniform amplitude on the first bit as the prefix space. Its retained mass is the largest squared singular value of the amplitude matrix,

```math
 1-L_s=\frac{1+\sqrt{1-s^2}}2 .
```

Every dimension-one output is a product. At TV error $e$ both means have absolute value at most $`2e`$ and their product differs from $s$ by at most $`2e`$. Hence $`s\le2e+4e^2`$. The uniform product costs $`s/2`$, so optimal TV divided by $`\sqrt{L_s}`$ tends to one as $s$ tends to zero. Appending a constant last site gives the same test for (3) with scalar final prefix weights $`A_{xy}=P_s(x,y)`$. The triangle inequality bounds the projected mass by $`1-L_s`$ even allowing arbitrary flags, attained with common flags.

**Small maximum loss is insufficient.** For $b$ independent copies in consecutive order use the tensor product of those amplitudes. At even cuts use the exact completed pairs. At odd cuts use those pairs and the uniform amplitude for the exposed half. Each independent space is one-dimensional. The maximum rejection is $`L_s`$ yet any dimension-one law has affinity at most $`(1-L_s)^{b/2}\le\exp(-bs^2/8)`$ by multiplying the one-pair spectral bound. Its TV therefore tends to one when $`s\to0`$ and $`bs^2\to\infty`$.

**Tests against the earlier processes.** [Positive transitions at real size two](i20-synth-rank.md#what-must-lift) give Kraus maps and therefore nested amplitudes with value one and (5) for the resulting prefix states. By contrast, [the separate rank-two obstruction](i20-rank-two.md) precludes a blanket small-loss implication. Whenever every generator with memory dimension $d$ has error at least $e$, (2) forces $`L\ge(e-\eta)^2`$ for every candidate with original TV $`\eta\lt e`$, and (3) forces $`m\le1-(e-\eta)^2`$ for every prior rounded space and terminal fit of that accuracy. No separate rank bound can supply the missing compatibility in that example.

## Uptake and reproducibility

RANK planned accessible-span Choi interpolation and backward variation estimates. The owner accepted the global density and terminal SDP comparison for the realization test `i20-rank-realization`. The [representative-history construction](i20-rank-realization-cost.md) instead permits growing memory for arbitrary families of fits. Reopen if a structural condition guarantees large projected mass without explicitly enumerating histories, or controls the greedy choice for approximate fits. Priority and independent verification remain open.

[Lean](i20-synth-realization.lean) verifies the one-step squared residual inequality in a complex inner product space. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `PrefixRounding.rejection` reports only `propext`, `Classical.choice` and `Quot.sound`. [Python](i20-synth-realization.py) checks 48 complex Gram and readout cases including singular factors, 48 nested projection runs and 20 pair spectra with NumPy. It checks identities at feasible points. The SDP optima, sequential equivalence, probability bounds and examples are proved by hand or use the cited results.

```sh
python3.13 -B metrics/information-dec20/i20-synth-realization.py
p="$PWD/metrics/information-dec20/i20-synth-realization.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
