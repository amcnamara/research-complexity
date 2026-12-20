# Positive overlap still costs the full seed at minimum communication

**COINS · i20-coins-endpoint-overlap · 20 December 2026.** For finite experiments with decoder-only observations, the seed threshold at minimum wire for a fixed iid input law holds even for overlap $`2^{-o(n)}`$. Consequently the [operational additivity theorem](i20-coins-privateproduct.md) at `ae957edb3` holds at every fixed TV error strictly between zero and one for input-transitive factors.

The problem with conditioning on a successful report is that one parity constraint can make **each** observation predictable from the others. We first restore independent observations, paying for a short description of the changes in entropy. Then we split a random history between two observation runs. The proof retains the correlations of the actual report with the actual observations.

## Setting and claim

Alice sees $`\mathbf X=X^n`$ and sends a single fixed-length message $M$ of at most $`nR_n`$ bits, with a uniform independent shared seed $K$ of at most $`nS_n`$ bits. Bob alone sees $`\mathbf Y\sim\prod_i A_{X_i}`$ and returns a reusable report $`\mathbf Z`$ before any questions. Both may randomize privately. The finite channels $A,B$ can have zeros. Set $`J=(K,M)`$. At a fixed prior $`\pi`$ let $P$ be the protocol law under iid input. The overlap is

```math
\alpha_n=1-\mathrm{TV}(P_{\mathbf X\mathbf Z},(\pi B)^{\otimes n}).
```

Here $`\pi B`$ denotes the joint law $`\pi(x)B_x(z)`$. This overlap averages the row overlaps under the prior. No observation enters the score. In bits, minimize successively over finite laws $`\pi(x)P_x(u)A_x(y)V_{uy}(z)`$ having $`XZ`$ marginal $`\pi B`$,

```math
r=\min I(X;U\mid Y),\qquad s=\min_{I(X;U\mid Y)=r} I(Z;U\mid X).
```

**Theorem.** Along any sequence of lengths tending to infinity,

```math
-\log_2\alpha_n=o(n),\quad \limsup R_n\le r \quad\Longrightarrow\quad R_n\to r,\qquad \liminf S_n\ge s. \qquad (1)
```

Thus for any fixed seed shortfall and $`R_n\le r+o(1)`$, the overlap decays at least exponentially. Otherwise there would be a subsequence with sublinear negative log overlap. This gives no explicit exponent. Attainment with overlap tending to one is [the earlier endpoint theorem](i20-coins-regular-endpoint.md) at `d8c40627c`. With constant observation, the successive minima specialize to the minimum-message boundary of [Cuff, v3, Theorem II.1, (8)–(10)](https://arxiv.org/pdf/1208.4415v3#page=3), which uses vanishing TV for a fixed iid law.

For worst-input TV, each prior attaining $`R_\infty=\max_\pi r(\pi)`$ imposes its seed lower bound at that message rate. Indeed its mean overlap is at least the minimum row overlap. For an input-transitive experiment the earlier uniform-prior attainment applies to maximum row TV. So (1) and the product theorem give exactly the sum of the two individual seed thresholds for independent input-transitive factors at their joint minimum wire, under unrestricted paired input words and fixed error below one. For general asymmetric channels the converse here does not cover priors with lower minimum wire.

## Restore the observations

Normalize the common mass of the two input-report laws and lift it by the protocol conditional law given $`\mathbf X,\mathbf Z`$. Write $Q$ for this law on the full records, $`k=-\log_2\alpha_n=o(n)`$. As in [the message-only converse](i20-coins-strong-general.md) at `6fd1be078`, domination gives

```math
D(Q\Vert P)\le k,\qquad D(Q_{\mathbf X\mathbf Z}\Vert(\pi B)^{\otimes n})\le k. \qquad (2)
```

All subsequent block entropies use $Q$ and its indicated extensions. The chain rule against the protocol factorization bounds each of the following by $k$,

```math
I(\mathbf X;K),\quad \mathbb E D(Q_{\mathbf Y\mid\mathbf X,J}\Vert A^{\otimes n}_{\mathbf X}),\quad I(\mathbf X;\mathbf Z\mid J,\mathbf Y).
```

In particular private decoder randomness is left inside the kernel.

Adjoin $`\mathbf W`$ with law $`A^{\otimes n}_{\mathbf X}`$ given $`\mathbf X,J`$. Couple it to $`\mathbf Y`$ sequentially under that conditioning. At each coordinate maximally couple the conditional law of $`Y_i`$ given its own past to $`A_{X_i}`$, ignoring the past of $W$ in this choice. For two rows take their common part on the diagonal and, if needed, the product of the two residuals divided by the total mass of either residual. This gives the prescribed marginals even on singular rows. Average mismatch $`e=n^{-1}\sum_i\Pr(W_i\ne Y_i)`$ obeys $`e\le\sqrt{k/n}`$ by the chain rule, Pinsker and Jensen. Sample by this coupling conditional on the original record's $`\mathbf X,J,\mathbf Y`$ only, leaving the actual $`\mathbf Z`$ unchanged. Then

```math
H(\mathbf Y\mid\mathbf W)\le n(h_2(e)+e\log_2|\mathcal Y|)=o(n)
```

by describing the error positions and replacement values. Crucially,

```math
\begin{aligned} I(\mathbf X;\mathbf Z\mid J,\mathbf W)&\le H(\mathbf Y\mid\mathbf W)+I(\mathbf X;\mathbf Z\mid J,\mathbf W,\mathbf Y)\\ &\le H(\mathbf Y\mid\mathbf W)+ I(\mathbf X;\mathbf Z\mid J,\mathbf Y)=o(n). \end{aligned}\qquad (3)
```

The second line uses conditional independence of $`\mathbf W,\mathbf Z`$ given $`\mathbf X,J,\mathbf Y`$. The restoration is only for the converse. Bob need not know the changes or implement a new decoder.

The $`\mathbf X\mathbf Z`$ and $`\mathbf X\mathbf W`$ laws have divergence at most $k$ from their iid references, the latter since the channel to $`\mathbf W`$ is exact. For either pair, the pooled one-site law converges to its reference by subadditivity against a product and convexity. The normalized block entropy tends to the reference entropy by subtracting normalized divergence from cross entropy, using finiteness on the reference support. This also applies to each margin. Thus

```math
n^{-1}H(\mathbf Z\mid\mathbf X)\to H_{\pi B}(Z\mid X),\qquad n^{-1}H(\mathbf X\mid\mathbf W)\to h_A(\pi),\qquad h_A(v)=H_{vA}(X\mid Y).
```

Since $`\mathbf W`$ is independent of $J$ given $`\mathbf X`$, we have both budget bounds

```math
\begin{aligned} I(\mathbf X;J\mid\mathbf W)&\le I(\mathbf X;K)+H(M)\le k+nR_n,\\ I(\mathbf X;J\mid\mathbf W)+I(\mathbf Z;J\mid\mathbf X)&\le H(J)\le n(R_n+S_n). \end{aligned} \qquad (4)
```

For the first, $`I(\mathbf X;K\mid\mathbf W)\le I(\mathbf X;K)`$. For the second the negative conditional entropy of $J$ in the first term cancels an upper bound on the second term.

## A random history and its two halves

Choose a uniform site $i$, a uniform $`t\in[0,1]`$, and a subset $L$ of the other sites by independent inclusion with probability $t$. These choices are external to the full record. Write $F$ for the remaining sites other than $i$ and let

```math
T=(i,L,J,X_L,W_F),\qquad X=X_i,\quad W=W_i,\quad Z=Z_i.
```

This history distribution is that of the predecessors and successors of a uniform site in a uniform permutation. For instance, use independent uniform real ordering keys and take $t$ to be the chosen site's key. Always $`W\mid X,T\sim A_X`$. Also

```math
H(X\mid T,W)=n^{-1}H(\mathbf X\mid J,\mathbf W),\qquad I(X;Z\mid T,W)\le n^{-1}I(\mathbf X;\mathbf Z\mid J,\mathbf W)=o(1). \qquad (5)
```

For each order and site the missing past observations $`W_L`$ supply no further information about $X$ given $`T,W`$ because their inputs are included. Sum by the chain rule to get the entropy identity. For the information bound subtract the conditional entropy also given $Z$, which is at least the entropy with all observations and all reports given. This is where using a mixed history avoids charging the same dependence at many sites.

Apply the construction also with $t$ uniform on either half of its interval. The information defect in (5) is still $`o(1)`$ for each half, since it averages the same nonnegative terms over $`i,L`$ with weights at most twice the original weights. The $`X,Z`$ and $`X,W`$ margins are unchanged. In each half we have

```math
I(X;T\mid W)\ge r-o(1).
```

Indeed, given $T$ write $p$ for its conditional input law and $V$ for the stochastic matrix $`Q(Z\mid T,W)`$ with arbitrary null-cell completions. The distribution obtained by using $`p(x)A_x(w)V_w(z)`$ given $T$ differs by $`o(1)`$ in TV by the defect bound. Pass to a weak subsequential limit of $`(p,V)`$ on the compact product of simplices. The limiting mixture has exact $`\pi B`$ margin with the required one-letter factorization. Its information is the subsequential limit of $`H(X\mid W)-\mathbb E h_A(p)`$ by continuity. Finite reduction follows as below, proving the bound.

The mean of the two half-interval information costs equals the full cost because the visible $`i,L`$ determine the conditioning rule and the block law is independent of the choice of subset. By (4)–(5) this mean is $`n^{-1}I(\mathbf X;J\mid\mathbf W)+o(1)\le r+o(1)`$. Therefore $`R_n\to r`$, the normalized block information tends to $r$, and **both halves** attain the optimum in the limit. In particular, independently upgrading each member of $F$ with probability one half to its input, removing its observation, leaves the limiting expected posterior entropy unchanged. The new inclusion probability $`(1+t)/2`$ is uniform on the upper half.

## A common posterior across the two runs

Use $`\mathbf W^1=\mathbf W`$ and sample $`\mathbf W^0`$ independently of everything else given $`\mathbf X,J`$ through the same product channel. Start with the full-interval history choices above. Split $F$ independently and fairly into $`F_0,F_1`$. Use three histories, each including the site, the split and $J$,

```math
\begin{aligned} T^*&=(i,L,F_0,F_1,J,X_L,W^0_{F_0},W^1_{F_1}),\\ T^a&=(i,L,F_0,F_1,J,X_L,X_{F_{1-a}},W^a_{F_a})\qquad (a=0,1). \end{aligned}
```

Let $`p^*,p^0,p^1`$ be their conditional input laws for $X$. The first history has the full-interval entropy since the two observation vectors are independent products given the input and $J$. Each other history has the upper-half entropy. Extra split flags add no information after fixing the observed and input sets. In particular $`T^1,W^1_i,Z`$ uses the actual restored run, so the upper-half defect bound applies to it.

For each $a$ the joint history just adds the omitted observations to $`T^a`$ at positions where it already contains the inputs. These observations are uninformative for $X$. The own observation $`W^a_i`$ still has the prescribed row given $X$ and both histories. Consequently

```math
\mathcal L(X\mid p^*)=p^*,\qquad \mathcal L(X\mid p^*,p^a)=p^a,\qquad \mathbb E D((p^a)_{W_i^a}\Vert(p^*)_{W_i^a})=\mathbb E[h_A(p^*)-h_A(p^a)]\to0. \qquad (6)
```

Here $`v_w`$ denotes the posterior after observing $w$ from prior $v$. The equality is the entropy drop on adding the second history after the own observation.

Pass to a joint weak subsequential limit of the three priors, $`X,Z,W_i^0,W_i^1`$ and the rule $`V^1=Q(Z\mid T^1,W_i^1=\cdot)`$. Use a subsequence attaining the lower limit of the seed rate first, unless it is infinite. Join states with intersecting observation supports. Let $`C(x,v)`$ restrict and normalize $v$ to the component of $x$ in the graph induced by the positive support of $v$. Use this operation only **after taking the limit**. Then (6) gives

```math
C(X,p^0)=C(X,p^*)=C(X,p^1)=:U\quad\text{almost surely}. \qquad (7)
```

For detail, the posterior identities pass by testing continuous functions. Thus almost surely $`p^a`$ is supported inside the support of $`p^*`$. Both updates are continuous at the sampled own observation since the sampled input has positive mass under both priors. By Pinsker and (6) the updates agree at each observation possible under $`p^a`$. Starting at any state of positive $`p^a`$ mass, every neighbor in the support of $`p^*`$ must therefore have the same positive ratio $`p^a(x)/p^*(x)`$ by cancellation at their shared observation. This propagates along paths and proves (7), as in [the component lemma](i20-coins-regular-endpoint.md#what-the-posterior-determines).

## Extract the seed lower bound

Under the limit conditional on $`p^1,V^1`$, the triple $`X,W_i^1,Z`$ has law $`p^1(x)A_x(w)V^1_w(z)`$ by the upper-half defect estimate and continuity. Further conditioning on $U$ restricts the input law to $U$ itself. Thus $X$ is independent of the old prior and rule given $U$. Averaging the rule given $U$ gives a valid one-letter decoder, retaining the exact $`\pi B`$ margin. The own observation already distinguishes different components of a fixed prior, hence

```math
I(X;U\mid W_i^1)=h_A(\pi)-\mathbb E h_A(p^1)=r.
```

On the other hand, at finite length $`p^0`$ uses only the independent run, site, external split, $J$ and inputs. It is independent of the actual report given $`i,\mathbf X,J`$. Therefore

```math
H(Z\mid X,p^0)\ge n^{-1}\sum_i H(Z_i\mid\mathbf X,J)\ge n^{-1}H(\mathbf Z\mid\mathbf X,J).
```

Conditional entropy of a finite variable is upper semicontinuous here by [the continuous log loss argument](i20-coins-regular-endpoint.md#the-report-entropy-charge). Since $U$ in (7) is determined by $`X,p^0`$, at the limit

```math
H(Z\mid X,U)\ge H(Z\mid X,p^0)\ge\limsup n^{-1} H(\mathbf Z\mid\mathbf X,J).
```

Using (4), $`n^{-1}I(\mathbf X;J\mid\mathbf W)\to r`$ and the block target entropy convergence gives $`\liminf S_n\ge I(Z;U\mid X)\ge s`$. To reduce to a finite auxiliary, preserve the input-report law and the two conditional entropies $`H(X\mid W_i^1,U),H(Z\mid X,U)`$ as averages of continuous functions of a prior and rule. Carathéodory gives at most $`|\mathcal X||\mathcal Z|+2`$ letters. This also justifies the earlier information minimization.

The proof used only (2) with $`k=o(n)`$ and the original protocol factorization. It does not require vanishing TV under the lifted law, a seed independent of the tilted input, or a new report coupled accurately to restored observations. There is no conclusion on seed costs at a fixed rate above the minimum.

## Checks

[Python](i20-coins-endpoint-overlap.py) builds lifted and recoupled laws using rational masses with a singular observation row, a shared bit, randomized message and correlated private decoder tape. For lengths two through four it checks the exact restored margins and computes the entropy bounds for all orders numerically. At length four the decoder defect rises from about $`0.3974`$ to $`1.1662`$ bits, within the $`2.0097`$ bit edit entropy bound. The test also checks 2,080 subset sizes and the parity failure at eleven lengths. For even parity the final bit alone needs restoration yet every original bit is known from the remaining ones.

[Lean](i20-coins-endpoint-overlap.lean) checks the coupling row sum including zero residual mass, transpose and diagonal, the entropy algebra for (3) and the two-half estimate using `propext`, `Classical.choice` and `Quot.sound`. The operational and limit arguments are handwritten. Independent verification and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-endpoint-overlap.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-endpoint-overlap.lean)
```
