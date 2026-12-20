# Two remote bits and one central answer

**TIMING · `i20-timing-ends` · 20 December 2026.** Follow-up to [the layout theorem](i20-timing.md) at `c414d6cd8`, starting revision `8abd95d9b`. Two rank-one gaps individually allow bias $`1/\sqrt2`$ with zero receiver information across the gap. Their simultaneous threshold tends to

```math
\tau=\frac14+\frac1{2\sqrt2}=0.603553\ldots
```

The central site can send two halves of a Bell pair whose correlations depend on the center input. Each half separately reveals nothing. The converse allows this dependence, even with arbitrarily many messages.

## Exact statement

Use the [same independent flags, fresh mask, schedule, purification and costs](i20-timing.md#result-and-model). Take $`h=n+2`$ binary independent field columns. Place one at each extreme with input bits $x,y$, and the remaining $n$ in a contiguous central block with input word $z$. Each gap contains $g$ zero columns with independent flags. Each has $`g+1`$ cuts between the adjacent active sites. For unequal gaps use the shorter length. Let $`C_G`$ be the total mask-averaged receiver information charged on the cuts of the two gaps. A long send counts on every crossed cut. Free input-independent entanglement and the entire center's internal communication are allowed when bounding $`C_G`$ from below.

Write $`u,v`$ for the end columns and $`w(z)`$ for the central field sum. For fixed mask $a$ put

```math
P(s,t)=a(st(s+t)),\quad c=P(u,v),\quad f(z)=P(u,w(z)),\quad q(z)=P(v,w(z)).
```

After removing local terms in $x$, $y$ and $z$ separately, the exponent is $`cxy+xf(z)+yq(z)`$. This follows by expanding the cube in characteristic two, including any fixed field offset. Let $k$ count the nonzero linear forms among $`f,q`$, counting both even if equal. Define

```math
t_a=\begin{cases} 1/\sqrt2 & c=1,\\[0pt] 2^{-k/2} & c=0, \end{cases}\qquad T=\mathbb E_a t_a .
```

**Theorem.** The maximum bias at zero gap information is exactly $T$. Every protocol of signed bias $`\beta`$ satisfies

```math
\beta\le T+4\sqrt{\frac{2\ln 2}{g+1} C_G}.\qquad (1)
```

Here $`\tau\le T\le\tau+2^{-n}`$. Indeed $`uv(u+v)\ne0`$ makes $c$ fair. The map $`w\mapsto uw(u+w)`$ is injective on the center span, so $`\Pr[f=0]=2^{-n}`$, and similarly for $q$. Exceptional masks increase the baseline by at most one half each. This does not presume independence of the forms.

The attaining protocol uses $`O(h^2)`$ total receiver information. Consequently if $`g/h^2\to\infty`$, the largest limiting bias at total cost $`o(g)`$ is $`\tau`$. Above it by a fixed amount one must pay $`\Omega(g)`$. For equal gaps this scale suffices even for perfect answers, by [ordinary collection](i20-timing.md#a-common-collection-site).

## Sending a correlation at zero gap charge

Collect the central inputs at one central site after the mask arrives, retaining the word in computational basis registers. The center contributes its own local sign and the ends supply theirs. The other sites can always reply zero.

If $`c=0`$, use an independent shared Bell pair for each nonzero form, between the corresponding end and the center. Use [the CHSH measurements](https://arxiv.org/pdf/quant-ph/0404076v2#page=4) on the end bit and the value of the form. Each gives signed correlation $`1/\sqrt2`$ on every input. Multiply the central answers locally. This works for dependent forms because, conditional on all inputs, the two pairs are independent.

If $`c=1`$, let $`H=(Z+X)/\sqrt2`$ be the Hadamard matrix for the usual Pauli matrices. The center prepares

```math
(Z^{f(z)}\otimes H^{q(z)})\,\frac{\lvert00\rangle+\lvert11\rangle}{\sqrt2}
```

and sends one half directly to each end on a fixed pair of wires. The left observable is $`Z`$ or $`X`$ according to $x$. The right observable is $`(Z+(-1)^y X)/\sqrt2`$. Conjugating by $Z$ flips just the second left observable, and conjugating by $H$ flips just the second right observable. Thus the product has expectation $`(-1)^{xy+xf(z)+yq(z)}/\sqrt2`$.

At any crossed gap cut the receiving side consists of one end and possibly dummy sites. No other half is there, including on the second delivery. The center retains the word, so tracing it out removes the off-diagonal center labels in the reference. For each remaining label the sent half is maximally mixed, also after tracing the opposite half wherever it now resides. The receiving side has had no interaction with either half and can start with its local inputs alone on these masks. Consequently the joint state of the message, receiver and full reference factors as $`(I/2)\otimes\rho_{\mathrm{receiver,ref}}`$. Both gap charges vanish. Physical transmissions still cross the gaps. Central collection and these two sends across internal cuts cost at most $`O(h^2)`$ by the dimension bound.

## Restoring both endpoint inputs

Choose a minimum mask-averaged charge cut in each gap. For a fixed mask denote their combined charge by $C$, and put $`\eta=\sqrt{2(\ln 2)C}`$. Group the sites into the left end, middle and right end along these cuts. Each group includes all its dummy bits and all local environments. Defer reading answers and keep the joint state pure. Give each input bit a separate reference half of a Bell pair. Measuring those references selects the original classical inputs.

Consider either outer group $A$, its physical complement $B$, and the corresponding references $`R_A,R_B`$. At the final time

```math
I(R_A:B R_B)\le2C,\qquad I(R_B:A R_A)\le2C. \qquad (2)
```

In fact the first is bounded by twice the charge leaving $A$, the second by twice the charge entering it. Both start at zero. Sending $M$ to $B$ increases the first by $`I(M:R_A\mid B R_B)\le I(M:R_A R_B\mid B)`$ by the chain rule. Opposite sends cannot increase it. Exchange sides for the second. This is the elementary direction of [Laurière and Touchette v1, Lemma 3](https://arxiv.org/pdf/1701.02062v1#page=9).

We use the following finite-state estimate. For mutual information $I$ in bits the joint state and the product of its marginals have purifications at squared vector distance at most $`(\ln 2)I`$, obtained by an isometry on the purifying system after padding. Indeed, for joint and product states $`\rho,\sigma`$, in eigenbases with eigenvalues $`p_i,q_j`$, Jensen applied to $`\sqrt{q_j/p_i}`$ with weights $`p_i|\langle i|j\rangle|^2`$ gives

```math
\|\sqrt\rho\sqrt\sigma\|_1\ge\mathrm{Tr}(\sqrt\rho\sqrt\sigma)\ge 2^{-I/2}.
```

Zero weights are omitted and the joint support lies in the product support. Use [Uhlmann's equality in Jain and Nayak v4, Theorem 3.2](https://arxiv.org/pdf/quant-ph/0603278v4#page=6) and $`2(1-2^{-I/2})\le(\ln 2)I`$. Hence replacing either state by the other changes any contraction expectation by at most $`2\sqrt{(\ln 2)I}`$.

Apply the **outgoing** estimate to $`R_A:B R_B`$. The product purification can be chosen with $`R_A`$ maximally entangled with a restored register inside $A$. Thus a local isometry on $A$ gives failure probability for this Bell projection at most $`2\ln 2`$ times its outgoing charge. The two isometries act on disjoint outer groups. Applying them together preserves both individual success probabilities. Conjugate the answer observables accordingly, extending by zero outside the images. Call the transformed state $`\Psi`$.

The joint projection $P_0$ onto both restored pairs has

```math
\|\Psi-P_0\Psi\|^2\le 2(\ln 2) C=\eta^2
```

by the union bound for commuting projections. In particular the signed score changes by at most $`2\eta`$ on replacing the vector by its **unnormalized** projection. This uses only the norm-one bound for the product answers multiplied by the diagonal target sign on references.

## Controlling responses to a common center

In the projected vector each outer input and its reference are a separate maximally entangled pair of registers. Taking the diagonal blocks of each outer answer observable at the restored input and averaging over the outer dummy bits gives Hermitian contractions $`A_0,A_1`$ and $`B_0,B_1`$ on residual left and right systems. Absorb the local signs. Let $`\psi_z`$ be the residual vector at center reference value $z$, including any middle dummy references. Its squared norm contains the probability weight, with $`\sum_z\|\psi_z\|^2\le1`$. Write $`D_z`$ for the middle contraction including its local sign. No product assumption on these residual systems is justified.

When $`c=1`$, at each $z$ absorb the two linear signs into the two pairs of observables. The absolute CHSH sum divided by four is at most $`\|\psi_z\|^2/\sqrt2`$. Indeed its numerator is bounded by

```math
\|\psi_z\|\left(\|(B_0+B_1)\psi_z\|+\|(B_0-B_1)\psi_z\|\right)\le 2\sqrt2\|\psi_z\|^2
```

by contraction of the left and middle factors and the parallelogram identity.

When $`c=0`$, put $`F_i=(A_0+(-1)^i A_1)/2`$ and define $`G_i`$ similarly from the right. The projected score is the real inner product of the direct sums

```math
X=\bigoplus_z F_{f(z)}\psi_z,\qquad Y=\bigoplus_z D_z G_{q(z)}\psi_z .
```

Both norms are at most one. If $f$ is nonzero, then $`\|X\|^2\le1/2+2\eta`$. To see this, use the positive contraction that applies $`F_{f(z)}^2`$ controlled by the center reference. It acts on the residual left system and center reference only, so commutes with $P_0$. Its expectation on the projected vector is bounded by that on $`\Psi`$. Now apply the **incoming** half of (2), discarding all but the residual left system and the center reference. Replacing their joint state by its marginal product costs at most $`2\eta`$. On that product the center reference remains uniform and $f$ balanced, giving the operator average

```math
(F_0^2+F_1^2)/2=(A_0^2+A_1^2)/4\le I/2.
```

The same bound holds for $`\|Y\|^2`$ when $q$ is nonzero, dropping the middle contraction first. If both forms are nonzero, the projected score is at most $`1/2+2\eta`$ by Cauchy–Schwarz. With one nonzero form it is at most $`\sqrt{1/2+2\eta}\le1/\sqrt2+2\eta`$. With neither, use one.

Including the projection error gives conditional bias at most $`t_a+4\eta`$ in all cases. Average over masks and use concavity of the square root with $`\mathbb E_a C\le C_G/(g+1)`$ to prove (1). This proof never combines the two end systems into one receiver.

## Comparisons and checks

[Cleve et al. v2, Theorem 1](https://arxiv.org/pdf/quant-ph/0608146v2#page=4) multiplies optimal entangled biases of independent bipartite XOR games. Here the center has one answer, the two linear forms can coincide and communication may create center-dependent joint states at the ends. The [earlier exact endpoint analysis](../../branches/when-two-free-ends-preserve-the-entire-middle-charge.md) also warns that the two residual systems together may carry input information. The present proof uses separate approximate restorations directly at final time on independent inputs.

Run `python3.13 -B metrics/information-dec20/i20-timing-ends.py`. The [exact replay](i20-timing-ends.py) checks the controlled Bell coefficients, both individual reduced states with a center reference, and the exponent split on 87,360 mask-input pairs across field widths three through eight. For the width-eight basis the counts of masks at biases $`1,1/\sqrt2,1/2`$ are $`1,130,125`$.

[TimingEnds.balanced and twoEnds](i20-timing-ends.lean) check the fixed-marginal Fourier average and the final two-form inequality in a real inner product space. Use realification and isometric embeddings into a common space for the direct sums and marginal purifications. The two comparison estimates and projection error are hypotheses. The pinned Lean 4.19.0 replay at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`.

```sh
p="$PWD/metrics/information-dec20/i20-timing-ends.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

These are author checks. The quantum information argument is handwritten. Independent review and priority are open. The result concerns two isolated independent bits and a growing independent center. Larger exterior blocks remain outside this claim. No historical class obligation changes.
