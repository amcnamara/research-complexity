# The marginal entropy of improving a two-party XOR score

**TIMING · `i20-timing-bipartite` · 20 December 2026.** Starting revision `2cb7811c8`. The [backward projection argument](i20-timing-excess.md#charging-the-interference-term) at `7e4b4cc17` extends to every fixed finite two-party XOR game with independent classical questions. An attained diagonal dual supplies the response bound even when the ordinary matrix norm overestimates the no-message bias.

## Cost and conclusion

Alice receives $i$ with law $p$ and Bob independently receives $j$ with law $q$. Delete zero-probability questions. The target sign $`D_{ij}\in\{-1,1\}`$ is fixed. Bias means the expected product of the answer signs times $`D_{ij}`$, with every trial counted. Let $`u\lt1`$ be the optimal bias with arbitrary finite input-independent shared entanglement and no communication.

After receiving their questions, the parties may exchange an arbitrary finite number of messages on a fixed schedule, including both directions. Encode private routing, length changes and inactivity on those wires. Keep local environments. The price is the sum of von Neumann entropies in bits of the true message marginals at their send times. A shared switch is allowed, and its effect on the marginal is charged. There is no additional public selector on which to condition the price. This is the [marginal wire convention](../../branches/the-entropy-of-the-messages-after-a-cubic-challenge.md), distinct from [conditional information with an input reference](../../branches/information-received-after-a-late-cubic-parity-challenge.md#which-information-is-charged).

Write $`S_G(\delta)`$ for the infimum price at bias at least $`u+\delta`$. Then

```math
S_G(\delta)=\Theta_G\big(\delta\log_2(1/\delta)\big)\quad\text{as }\delta\downarrow0.
```

More precisely, for a protocol $P$ write $`b(P)`$ for its bias and let $`L(P)=\sum_k(1-\lambda_k)`$, where $`\lambda_k`$ is the largest eigenvalue of the actual marginal of message $k$. Define

```math
\Gamma_G=\sup_{P:L(P)>0}\frac{b(P)-u}{L(P)}.
```

We prove

```math
0\lt\Gamma_G\lt\infty,\qquad
\lim_{\delta\downarrow0}\frac{S_G(\delta)}{\delta\log_2(1/\delta)}
=\frac1{\Gamma_G}.\qquad (1)
```

This is a variational coefficient. Evaluating the unrestricted protocol supremum remains open here. The game is fixed as the gain tends to zero.

## Dual prices at every question

Put $`M_{ij}=p_i q_j D_{ij}`$. Use [Cleve, Slofstra, Unger and Upadhyay v2, Theorem 4 and programs PB and DB on pages 6–8](https://arxiv.org/pdf/quant-ph/0608146v2#page=6). Their vector representation and strict feasibility give a finite optimum and an attained diagonal dual. In their normalization there are weights $`a_i,b_j`$ summing together to $u$ such that, for all real vector families,

```math
\sum_{ij}M_{ij}\langle X_i,Y_j\rangle
\le\sum_i a_i\|X_i\|^2+\sum_j b_j\|Y_j\|^2.\qquad (2)
```

Indeed the diagonal dominates the symmetric matrix with off-diagonal block $`M/2`$, and one can sum the scalar inequality over coordinates. Use realification for complex vectors. The same representation gives $`u>0`$ by matching one nonzero entry with orthogonal vectors for the remaining entries.

Each side has weight $`u/2`$. Scaling the two diagonal blocks by reciprocal positive factors preserves feasibility by congruence and cannot lower the sum. To bound $`a_i`$ below, take just one nonzero left scalar $u$ at question $i$, and right scalars $`p_iD_{ij}`$. Then

```math
u p_i^2\le a_i u^2+\tfrac u2p_i^2,\qquad
a_i\ge\frac{p_i^2}{2u},\qquad b_j\ge\frac{q_j^2}{2u}.
```

The last inequality uses the transposed test. In particular

```math
\gamma=\min\left\{\min_i\frac{a_i}{p_i},\min_j\frac{b_j}{q_j}\right\}
\ge\frac{\min(\min_i p_i,\min_j q_j)}{2u}>0.
```

## A uniform bound over interactive protocols

Purify the questions with separate computational-basis references and denote the initial vector by $`\psi`$. Let $W$ be the protocol isometry, $O$ the product answer observable times the diagonal reference sign, and $T$ the same map with each message projected at transmission onto a leading eigenvector. Put $`A=\langle T\psi,O T\psi\rangle`$ and $`L=L(P)`$. We keep the projected vector unnormalized.

The projected map is a tensor product of local contractions because every send becomes a bra and a ket. Pull the local answer observables back by these local maps and take their diagonal blocks at the respective input kets. This gives Hermitian contractions $`U_i,V_j`$ on the initial work registers. For initial shared work vector $`\xi`$, including all ancillas, (2) on $`X_i=U_i\xi`$, $`Y_j=V_j\xi`$ gives

```math
u-A\ge\gamma\left[\sum_i p_i(1-\|U_i\xi\|^2)+\sum_j q_j(1-\|V_j\xi\|^2)\right].
```

Distinct input pairs have orthogonal reference labels. Projecting the returned vector $`T^*OT\psi`$ at each label onto its original physical input can only decrease its norm. This gives

```math
\|T^*OT\psi\|^2\ge\sum_{ij}p_iq_j\|U_i V_j\xi\|^2.
```

Since $`(I-U_i^2)(I-V_j^2)`$ is positive on the two separate systems, $`R=1-\|T^*OT\psi\|^2`$ satisfies $`\gamma R\le u-A`$.

For completeness, at each projection $`P_k`$ let $`F_k`$ be its true prefix and $`B_k`$ its projected suffix, excluding the projection. The forward squared distance is at most $L$ since replacing the current approximate vector $y$ by $`P_k y`$ against the true vector $x$ increases squared error by at most $`\|(I-P_k)x\|^2`$ by orthogonality. Expanding $`W-T`$ in order, the real interference term before doubling is

```math
t=\sum_k\mathrm{Re}\langle (I-P_k)F_k\psi,(I-P_k)B_k^*OT\psi\rangle .
```

The first squared norms sum to $L$. The second sum to at most $R$ by telescoping projection losses backward from $`OT\psi`$ through the intervening adjoint contractions. Thus $`t^2\le LR`$. This uses the true send marginals and only a mathematical expansion in reverse order.

```math
b(P)\le A+L+2t
\le A+L+L/\gamma+\gamma R
\le u+(1+1/\gamma)L.\qquad (3)
```

The round count is absent. In particular $`\Gamma_G\le1+1/\gamma`$. Sending Alice's classical question and computing the exact sign at Bob gives $`\Gamma_G\ge(1-u)/(1-\max_i p_i)>0`$. Both supports have at least two elements since $`u\lt1`$.

## The entropy logarithm and its coefficient

If a leading loss is at least $`1/2`$, the corresponding entropy is at least one by min-entropy. Otherwise each wire costs at least the binary entropy of its loss, hence twice its loss. If their sum is below one half, summing binary entropies also dominates the binary entropy of the sum by concavity. Thus every small enough positive $`\delta`$ requires price at least $`H_2(\delta/\Gamma_G)`$ by the definition of $`\Gamma_G`$ and (3). This gives the lower limit in (1).

Conversely fix any finite protocol with gain $`d=b(P)-u>0`$. With probability $`r=\delta/d`$, use it. Otherwise use a finite optimal no-message strategy while sending the fixed leading eigenket of every active marginal on the same schedule. Both parties can keep local copies of the switch by measuring a prior shared pair and retaining environments. The inactive receiver ignores every wire. The conditional protocol is exact on each branch.

The unconditional marginal of wire $k$ is a mixture of the active state and its own leading eigenket. If $`l_k=1-\lambda_k>0`$ and $`\sigma_k`$ is the normalized remaining spectrum, its entropy is exactly

```math
H_2(r l_k)+r l_k H(\sigma_k).
```

For $`l_k=0`$ it is zero. Summing over the fixed protocol gives $`r L(P)\log_2(1/r)+O_P(r)`$. First send $`\delta`$ to zero with $P$ fixed and then take the infimum of $`L(P)/d`$. This proves (1) without exchanging limits over round counts. Paying only the average of the conditional entropies would lose the leading term.

## A game that needs the weighted estimate

Consider CHSH with Alice's probabilities $`(4/7,3/7)`$ and Bob's uniform. The normalized sign matrix with entries $`\sqrt{p_iq_j}D_{ij}`$ has norm $`\sqrt{4/7}`$, above the actual bias $`5/7`$. The two Alice vectors are the standard basis and Bob uses $`(4,\pm3)/5`$. They attain $`5/7`$. In (2) take

```math
a=(8/35,9/70),\qquad b=(5/28,5/28).
```

The dual Schur complement eliminating the Alice block is zero. This certifies optimality and gives $`\gamma=3/10`$. In this example $`2/3\le\Gamma_G\le13/3`$, and the rare exact transmission gives normalized cost tending to $`3/2`$.

By contrast the [three-party path](i20-timing-excess.md#matching-protocols) admits a coherent signal with cost of order $`\delta^2\log(1/\delta)`$. The two-party dual bound does not apply to that game with three separated players. The claimed result concerns deterministic sign targets with classical inputs and marginal entropy. It leaves the distinct receiver-information price open.

## Checks

Run `python3.13 -B metrics/information-dec20/i20-timing-bipartite.py`. The [replay](i20-timing-bipartite.py) checks the rational dual and response vectors, the projected defect and interference on alternating rotations through 32 sends, and the activation probabilities through $`2^{-512}`$. The entropy convergence display uses floating point. The rotation tests use fixed projections, sufficient for the vector inequalities.

[TimingBipartite.row, defect and charged](i20-timing-bipartite.lean) check the one-row dual test, the weighted sum of deficits and the final interference inequality. The diagonal dual, operator representation, telescoping identities and limits are handwritten or cited inputs. Lean 4.19.0 at trust zero reports `propext`, `Classical.choice` and `Quot.sound` only.

```sh
p="$PWD/metrics/information-dec20/i20-timing-bipartite.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

Author checks only. Independent review and priority are open. No historical class obligation changes.
