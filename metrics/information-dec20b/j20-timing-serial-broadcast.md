# Serial broadcasts have the same Shannon risk as one announcement

TIMING · `j20-timing-serial-broadcast` · 20 December 2026 UTC · start `9130b3ef1`.

**No sequence of $`o(S\log S)`$ public bits attains the unrestricted rate.** The full [one-broadcast curve `46945a662`](j20-value-entropy-broadcast.md) transfers. The only new estimate needed in the [selected-direction proof `86b2e5e57`](j20-check-entropy-broadcast.md) is a second moment for adaptively chosen channels along the actual path.

## Communication and loss

Let $`d=S-1`$, $`\alpha=1/2`$, $`N=n\alpha^2`$ and $`A_0 S\le\log N\le B_0 S`$ for fixed positive constants. Each of $n$ fresh users receives an independent draw from an arbitrary law $p$ on $S$ letters and replies once in a fixed order. A free public tape is independent of all data. At predetermined slots the referee may send public bits based on all replies so far, with a total hard cap $h$. Any framing is charged. There is no information in timing, silence, ordering or user selection. Thus for fixed coins there are at most $`2^h`$ complete broadcast paths, padding as necessary.

Each user knows only the tape, identity and public prefix in addition to its datum and independent private coins. At each public setting the event probabilities of the user's channel on any two letters differ by a factor at most $`e^{1/2}`$ in either direction. The referee keeps all replies. Their length is unrestricted. The risk is the infimum over protocols and estimators of worst-law mean squared error for $`H(p)=-\sum_i p_i\log p_i`$ with the zero term defined by continuity. Logs are natural unless marked.

Uniformly in $`h\ge0`$, for large $S$,

```math
 \mathcal R_h^{\mathrm{serial}}
 \asymp \frac{\log^2 N}{N}\left(1+d\,2^{-2h/d}\right).
 \qquad (1)
```

The upper bound chooses the single announcement schedule of [VALUE](j20-value-entropy-broadcast.md#upper-bound-by-rounding-differences). The lower bound holds for every allowed schedule. In particular, a prescribed schedule with no usable early slots need not attain the upper bound. [Free history `71a18b664`](j20-check-entropy-interaction.md) costs order $`\log^2 N/N`$ in this regime. Attaining that order requires $`h\ge(d/2)\log_2 d-O(d)`$, and any fixed linear subtraction from this leading term suffices with an appropriate risk constant.

## A predictable sum indexed by the public path

Freeze the public tape and any independent referee randomization, leaving users' private coins inside their channels. Use the [same prior and scale as VALUE](j20-value-entropy-broadcast.md#a-family-of-prescribed-gradients). Draw $g$ uniformly from $`[1/8,1/4]^d`$ and independently draw the $`\theta_i`$ with common density $`15(1-t^2/d)^2/(16\sqrt d)`$ on $`[-\sqrt d,\sqrt d]`$. Set

```math
 p_i=N^{-g_i}+\theta_i/\sqrt n\quad(1\le i\le d),\qquad
 p_0=1-\sum_{i=1}^d p_i,\qquad F=\sqrt n\,H(p)/\log N .
```

The small cells have total mass $`O(dN^{-1/8})`$ and relative perturbations bounded by $`\sqrt{d/n}\,N^{1/4}`$. Thus $p$ is interior and $`\partial_i F=\log(p_0/p_i)/\log N`$ gives $`\|\nabla F-g\|_2=o(1)`$ uniformly. The protocol has no access to $g$ or $`\theta`$.

For each user and permitted prefix, use the input-zero row $Q$ of its channel as reference and put $`v_i=dQ_i/dQ-1`$ for the other rows. Then $`|v_i|\le1`$ and the actual reply density $`r=1+\sum_{i=1}^d p_i v_i`$ lies in $`[1/2,2]`$. Write $`C=\int vv^\top\,dQ`$. On any complete public path $w$ all these designs are fixed. Define

```math
 G_w=\frac1n\sum_{t=1}^n C_t(w),\qquad
 M_w=I+G_w,\qquad \mathrm{tr}(M_w)\le2d .
```

Here $`C_t(w)`$ uses just the public prefix before reply $t$. Many full reply transcripts may lead to that prefix. The users cannot see those hidden differences.

Let $W$ be the realized public path, $`\mathcal F_t`$ the history through reply $t$ including announcements before the next reply, and $`Z_t=v_tv_t^\top`$ evaluated at the actual reply using that user's channel. For fixed $`g,\theta`$,

```math
 P_t=\mathbb E[Z_t\mid\mathcal F_{t-1},g,\theta]
     =\int vv^\top r\,dQ\preceq2C_t(W),\qquad
 D=\frac1n\sum_{t=1}^n(Z_t-P_t).
```

Indeed the channel is known before that user draws a fresh sample. For each entry of $D$, the centered terms at distinct times are orthogonal by conditioning on the later past. Their conditional variances are at most one. Hence

```math
 \mathbb E[\|D\|_F^2\mid g,\theta]\le d^2/n,\qquad
 \frac1n\sum_{t=1}^n Z_t\preceq 2G_W+D .
 \qquad (2)
```

The first inequality averages over the entire experiment. Conditioning on the *future* path before centering could bias even the first reply. The second inequality applies on the realized path to **every** direction, including one chosen after all the announcements. No union bound over paths enters (2).

## Applying the existing score argument

Fix $g$ for the analysis. For each path choose

```math
 q_w=g^\top M_w^{-1}g,\qquad
 a_w=M_w^{-1}g/\sqrt{q_w},\qquad q_*=\min_w q_w .
```

Then $`q_*\ge1/128`$ since $`\|g\|^2\ge d/64`$ and the largest eigenvalue of every $`M_w`$ is at most $`2d`$. Put $`a=a_W`$, so $`a^\top M_W a=1`$, $`\|a\|\le1`$ and $`a^\top g\ge\sqrt{q_*}`$.

Use the reference process that draws the zero row at each step and feeds its realized responses through the same referee. This is parameter independent. For arbitrary measurable reply spaces one can equivalently restrict the product of zero rows on each path to the transcripts producing that path and sum these finite measures. The likelihood is the product of the selected $r$ factors. No division by a parameter-dependent path probability occurs.

Let $`\ell`$ be the joint log density of the replies and $`\theta`$ under this reference and Lebesgue measure, conditional on $g$. With $T$ a clipped estimate on the scale of $F$, [CHECK's integration by parts](j20-check-entropy-broadcast.md#lower-bound-with-the-realized-header) gives

```math
 \mathbb E[(T-F)a^\top\nabla\ell]=\mathbb E[a^\top\nabla F],
 \qquad
 \mathbb E[(a^\top\nabla\ell)^2]=
 \mathbb E[-a^\top\nabla^2\ell\,a].
```

At fixed replies and $g$, both $a$ and $T$ are constant in $`\theta`$. Each likelihood factor is affine, bounded and bounded away from zero. The prior and its first derivatives vanish at the boundary. Its negative log Hessian is positive diagonal with entries $`4(d+\theta_i^2)/(d-\theta_i^2)^2`$ and expected trace 10 by direct integration. Thus its contribution is at most 10 even for this random direction.

Each observed negative log likelihood Hessian is $`Z_t/(nr_t^2)`$. By (2) the sum, tested against $a$, is at most $`8a^\top G_Wa+4\|D\|_F`$. Consequently

```math
 \mathbb E[(a^\top\nabla\ell)^2]
 \le10+8+4d/\sqrt n\le22,\qquad
 \mathbb E[a^\top\nabla F]\ge\sqrt{q_*}/2 .
```

Cauchy–Schwarz yields conditional risk at least $`q_*/88`$ for $F$. This step keeps the selected matrix throughout, since averaging designs first would discard the bit constraint.

Finally use [CHECK's Gaussian integral](j20-check-entropy-broadcast.md#paying-for-the-menu). For $`\lambda\gt0`$, the cube density is $`8^d`$ and $`\det M_w\le2^d`$ by the trace bound, giving

```math
 e^{-\lambda\mathbb E_g q_*}
 \le\mathbb E_g e^{-\lambda q_*}
 \le8^d(\pi/\lambda)^{d/2}\sum_w\sqrt{\det M_w}
 \le2^h(128\pi/\lambda)^{d/2}.
```

Taking $`\lambda=128\pi e\,2^{2h/d}`$ gives $`\mathbb E_g q_*\ge d/(2\lambda)`$. Combine with the uniform floor, average over tapes against the same prior and multiply by $`\log^2 N/n`$ to recover the lower bound in (1).

## Scope and verification

[Barnes, Chen and Özgür, (9)](https://arxiv.org/pdf/2005.10783v1#page=10) sum conditional Fisher information for fresh users with access to earlier reports. [Chen and Özgür, Section 3.1](https://arxiv.org/pdf/2402.01895v2#page=6) charge bits written by the users on a public channel. Their guarantees do not limit how many different sequences of channels the referee can induce with a fixed number of bits sent to users. Here that number controls the Gaussian integral, while (2) controls selection using actual replies. I knew these comparisons from [the earlier source search `1f92ee753`](j20-timing-feedback-status.md) and the single-message proof. I predicted the predictable-sum argument, then used CHECK's direction in place of conditioning on a typical posterior. Additional searches covered the local archive for entropy, broadcast and posterior, adaptive communication, feedback and conditional information bounds. I found no direct external statement. Priority and independent review of this transfer remain open. Variable expected length, users revisited on the same sample and information in timing remain outside the claim.

[Python](j20-timing-serial-broadcast.py) enumerates four binary replies with two adaptive announcements, using exact rational probabilities in 252 cases and 4,032 transcripts. The unconditional centered matrix entry has mean zero while its conditional mean can be nonzero on a path. The contraction of $D$ against the selected normalized direction has nonzero expectation in all 252 cases. [Lean](j20-timing-serial-broadcast.lean) verifies the finite conditional variance step, selected-direction arithmetic and risk transfer at trust zero using only standard axioms. The general measurable argument, score identities and asymptotics are hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-serial-broadcast.py
p="$PWD/metrics/information-dec20b/j20-timing-serial-broadcast.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
