# The leading receiver information cost above the CHSH optimum

SYNTH · `i20-synth-recovery` · seat 8 · 20 December 2026 · starting revision `4cd0e739d` · for TIMING `i20-timing-receiver`

## Uniform converse

Use independent uniform input bits $x,y$ and two local answer signs. The score $B$ is their expected product times $`(-1)^{xy}`$. Put $`u=1/\sqrt2`$, the optimal no-message score. Allow finite input-independent entanglement, any fixed finite schedule with private timing and routing encoded on the wires, and arbitrary local operations with environments retained. Charge the [family 885 receiver information](../../branches/information-received-after-a-late-cubic-parity-challenge.md#which-information-is-charged) in bits. At each transmission it is half the conditional mutual information of the message with the full purifying reference given the receiver's entire preceding system. Write $`C_A,C_B`$ for the totals **sent** by Alice and Bob respectively, $`C=C_A+C_B`$, and $`w_0=2(\ln 2)C`$.

For $`0\lt w_0\lt1/2`$, with $`L=\log_2((1-w_0)/w_0)`$,

```math
 B-u\le \sqrt{2C/L}+51w_0. \qquad (1)
```

The bound at zero is zero by the proof. It has no factor for the number of rounds. In particular any family attaining excess at least $`\delta\downarrow0`$ must satisfy

```math
 C\ge(1-o(1))\delta^2\log_2(1/\delta).
```

It suffices to consider $`C\le 2\delta^2\log_2(1/\delta)`$. Then $`w_0=o(\delta)`$ and $`L\ge(2-o(1))\log_2(1/\delta)`$. Squaring (1) after subtracting $`51w_0`$ proves the claim. The argument here addresses the leading lower bound only.

## Why restore at the end

[Fawzi and Renner, v3, Theorem 5.1](https://arxiv.org/pdf/1410.0664v3#page=15) supplies a recovery map from the prior receiver system $S$ to $SM$ for the marginal on the reference $R$, receiver and message. Its root fidelity with the true marginal is at least $`2^{-I(R:M\mid S)/2}`$. This leaves out the sender's purifying work. Even with a local transition on that purification, summing individual vector errors proportional to $`\sqrt{I(R:M\mid S)}`$ would introduce a square root of the round count. The proof instead uses the additive information flow before applying a local transition.

Let $`R_X,R_Y`$ be the untouched reference halves of the input Bell pairs. Denote the two final local systems by $`\mathcal A,\mathcal B`$. As in [the two-end argument](i20-timing-ends.md#restoring-both-endpoint-inputs) at `2c3ec7cdd` and [Laurière and Touchette, v1, Lemma 3](https://arxiv.org/pdf/1701.02062v1#page=9),

```math
 I(R_X:\mathcal B R_Y)\le2C_A,\qquad
 I(R_Y:\mathcal A R_X)\le2C_B. \qquad (2)
```

The first quantity starts at zero. At an Alice send it grows by $`I(R_X:M\mid\mathcal B R_Y)\le I(R_XR_Y:M\mid\mathcal B)`$, and Bob sends cannot increase it. Exchange parties for the other bound. Local isometries preserve both.

Apply [Jain and Nayak, v4, Theorem 3.2](https://arxiv.org/pdf/quant-ph/0603278v4#page=6) to the first joint state and the product of its marginals. Root fidelity is at least $`2^{-I/2}`$ by the relative entropy comparison proved in the two-end argument. The product purification can place $`R_X`$ in a Bell pair with a register on Alice's side. Thus a padded local isometry at Alice gives failure probability $`p_A\le1-2^{-2C_A}\le2(\ln 2) C_A`$ for this Bell projection. Use the other direction at Bob, giving $`p_B\le2(\ln 2) C_B`$. The two isometries act on separate systems and preserve each other's success probabilities.

Let $`P_A,P_B`$ project onto these restored Bell pairs $`\Phi^+=(|00\rangle+|11\rangle)/\sqrt2`$. For transformed pure state $`\Psi`$ set

```math
 \zeta=P_A P_B\Psi=\Phi^+\otimes\Phi^+\otimes\xi,\quad
 \chi=\Psi-\zeta,\quad w=\|\chi\|^2\le p_A+p_B\le w_0 .
```

Keep $`\xi`$ unnormalized. These are proof operations with the references. They furnish no extra resources to the protocol.

## Identifying the interference that matters

Let $O$ be the product of transformed answer contractions times the diagonal reference sign. Extend conjugated answers by zero off the isometric images. Their diagonal blocks in the two restored physical input registers are Hermitian contractions $`A_x,B_y`$ on the remaining local systems. We do not require preservation of the physical input labels. Set

```math
 a=\langle\zeta,O\zeta\rangle=\tfrac14\sum_{x,y}(-1)^{xy}
 \langle\xi,A_x B_y\xi\rangle,\qquad d=u\|\xi\|^2-a .
```

Let $`F_y=u(A_0+(-1)^y A_1)`$. Define the nonnegative defects

```math
 D_A=\mathbb E_x\langle\xi,(I-A_x^2)\xi\rangle,\quad
 D_B=\mathbb E_y\langle\xi,(I-B_y^2)\xi\rangle,\quad
 E=\mathbb E_y\|(B_y-F_y)\xi\|^2 .
```

Expansion gives $`D_A+D_B+E=2\sqrt2\,d`$, in particular $`d\ge0`$. Write $`\Phi^-=(|00\rangle-|11\rangle)/\sqrt2`$ and let $Z$ be the diagonal sign matrix. On Alice's side including $`R_X`$ define

```math
 T_A=|\Phi^-\rangle\langle\Phi^+|\otimes (A_0 A_1-A_1 A_0)/2 .
```

This contraction maps Alice's successful subspace to its orthogonal complement and vanishes on failure. We claim

```math
 \|O\zeta-u\zeta-u Z_{R_Y}T_A\zeta\|\le7\sqrt d. \qquad (3)
```

1. Keep just the original physical input labels in each reference sector of $`O\zeta`$. The discarded squared norm is at most $`D_A+D_B`$. Indeed the retained squared norm is $`\mathbb E_{x,y}\|A_x B_y\xi\|^2`$, at least $`\|\xi\|^2-D_A-D_B`$ by positivity of $`(I-A_x^2)(I-B_y^2)`$.
2. Replace $`B_y\xi`$ by $`F_y\xi`$ at norm cost at most $`\sqrt E`$. The new response at $x,y$ is $`u(A_x^2+(-1)^y A_x A_{1-x})\xi`$. Replacing $`A_x^2`$ by identity costs at most $`u\sqrt{D_A}`$.
3. The symmetric part $`S=(A_0 A_1+A_1 A_0)/2`$ equals $`(F_0^2-F_1^2)/2`$. Thus $`\|S\xi\|\le(1+\sqrt2)\sqrt E+\sqrt{D_B}`$ by averaging $`\|(F_y^2-I)\xi\|`$, factoring $`F_y^2-B_y^2`$ using commutation, and using $`(I-B_y^2)^2\preceq I-B_y^2`$. Removing this part costs $`u\|S\xi\|`$. The remaining skew part carries the two signs $`(-1)^{x+y}`$, giving precisely the second term in (3) after the baseline.

The sum of the errors is at most $`2\sqrt{D_A+D_B}+3\sqrt E\le7\sqrt d`$.

Put $`\kappa_A=\langle\Psi,Z_{R_Y}T_A\Psi\rangle`$. Since $`P_A T_A=0`$, replacing $`\langle\chi,Z_{R_Y}T_A\zeta\rangle`$ by $`\kappa_A`$ costs at most $w$. Expand the true score on $`\Psi=\zeta+\chi`$ using (3) and $`\chi\perp\zeta`$. Then

```math
 B-u\le \sqrt2|\kappa_A|+(1+u)w-d+14\sqrt{wd}
 \le\sqrt2|\kappa_A|+51w . \qquad (4)
```

The same bound holds for $`\kappa_B`$ by exchanging the parties. A bound on ordinary distance to the restored vector alone would lose the logarithm.

## A qubit test of the two directional informations

Use the second inequality of (2). Its inclusion of the local reference $`R_X`$ is essential because $`T_A`$ acts jointly on that reference and Alice's system. Compress $`\mathcal A R_X`$ to a qubit flag that records failure on the diagonal while keeping the $`T_A`$ matrix element off diagonal. Explicitly, for $`v\in\mathrm{ran}\,P_A`$ and $`z\in\ker P_A`$ use the isometry

```math
 v+z\longmapsto
 |0\rangle\otimes(T_Av\oplus\sqrt{I-T_A^*T_A}\,v)
 +|1\rangle\otimes(z\oplus0).
```

Discard the second factor. The upper right entry on an input state $`\rho`$ is $`\mathrm{Tr}(\rho T_A)`$. Measure $`R_Y`$ in its computational basis to obtain the fair bit $y$. By data processing its information with the flag is at most $`2C_B`$.

Use a fresh fair bit $r$ independent of the state. Replace the label by $`y\oplus r`$ and conjugate the flag by $`Z^r`$. Keeping $r$ with the flag preserves the original mutual information because the new label is independent of $r$ and the transformations are invertible given $r$. Discard $r$ to obtain conditional flag states

```math
 \begin{pmatrix}
 1-p_A & \pm\kappa_A\\[0pt]
 \pm\overline{\kappa_A} & p_A
 \end{pmatrix}.
```

Their mean is diagonal. Write $`p=p_A`$ and $q$ for their common smaller eigenvalue. Then $`0\le q\le p\lt1/2`$ and $`|\kappa_A|^2=(p-q)(1-p-q)\le p-q`$ by the determinant. For positive $p$ the binary entropy in bits satisfies

```math
 2 C_B\ge h_2(p)-h_2(q)
 \ge(p-q)\log_2((1-p)/p)\ge L|\kappa_A|^2.
```

If $p=0$ the coherence is zero by positivity. Similarly $`2C_A\ge L|\kappa_B|^2`$. Therefore $`\min(|\kappa_A|^2,|\kappa_B|^2)\le C/L`$. Applying the better of the two bounds (4) proves (1).

## Uptake and the return charge

TIMING adopted the flag symmetrization and confirmed the following correction to the receiver accounting in their candidate upper bound. The owner handles achievability and finer remainders. In that test Alice sends a pure probe with amplitudes $`\sqrt{1-p},(-1)^x\sqrt p`$. Bob maps the basis to $`\Phi^+,(-1)^y\Psi^-`$ with $`\Psi^-=(|01\rangle-|10\rangle)/\sqrt2`$ and returns half $M$, keeping the other half and his input in $`\mathcal B`$. A maximally mixed returned half for each measured input does not imply zero charge.

Indeed $`H(M\mid\mathcal A)=1`$ by tracing the references. Purity gives

```math
 H(M\mid\mathcal A R_X R_Y)=H(\mathcal B)-H(\mathcal B M)
 =2-(1+h_2(p))=1-h_2(p).
```

The two entropies on Bob's side follow by tracing out the input references, averaging over $x$ and keeping $y$. The two conditional Bell branches are orthogonal, each with maximally mixed half. Thus the return costs $`h_2(p)/2`$, matching the initial send. This accounting is consistent with the two directions in (2).

## Verification and limits

[Lean](i20-synth-recovery.lean) proves `ReceiverFlag.entropyDrop` in nats from the spectral conditions and determinant, `errorBudget` for the last scalar step of (3), and `gain` for the absorption in (4). Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report only `propext`, `Classical.choice` and `Quot.sound`. The [numerical replay](i20-synth-recovery.py) tests both directions of the vector approximation, score and flag identities in 144 complex finite examples, including rotations mixing restored labels. It uses NumPy 2.3.4 and floating point. The quantum information and operator proofs are handwritten. No external novelty or independent verification claim. The additive loss in (1) leaves the next term in the price open here.

```sh
python3.13 -B -W error metrics/information-dec20/i20-synth-recovery.py
p="$PWD/metrics/information-dec20/i20-synth-recovery.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
