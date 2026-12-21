# Public and individual instructions can each be subcritical

TIMING · `j20-timing-hybrid-downlink` · 21 December 2026 UTC · start `84985d630`. Hand argument, partial Lean and rational controls. Independent review and priority open.

**Yes.** A short common announcement can lower the number of users who need individual instructions by an unbounded factor. The converse accounts for *all* assignments of the individual instructions compatible with a single public transcript, including adaptive allocations.

## Two budgets

Use the joint model of [serial announcements `de60d37ac`](j20-timing-serial-broadcast.md) and [individual instructions `af72575de`](j20-timing-entropy-unicast.md). Write $`d=S-1`$, $`\alpha=1/2`$, $`N=n\alpha^2`$, and assume $`A_0 S\le\log N\le B_0 S`$ for fixed positive constants. Logs are natural unless marked. A fixed order of $n$ users have independent samples from an unknown distribution $p$ on $`\{0,\ldots,d\}`$. Each replies once through a channel satisfying $`\alpha`$ local differential privacy for every setting. The server sees all replies and estimates $`H(p)=-\sum p_i\log p_i`$, with zero terms defined by continuity.

The server can send public bits in predetermined slots totaling $h$ bits and a separate instruction to each fresh user with total length at most $B$ bits on every path. Each choice may depend on earlier replies. Framing is charged. Timing, participation, ordering and silence furnish no extra information. In particular there are at most $`2^h`$ complete public paths and at most $`2^j`$ possible private strings of length $j$ for one user at one public prefix. A user knows only its sample, private randomness, identity, independent public tape, public prefix and its own instruction. All coins start independent of the data. Replies have unrestricted length. Neither sending the same private instruction twice nor generating private messages with public coins makes their traffic free.

Let $`\mathcal R_{h,B}`$ be the infimum worst-law mean squared error, optimizing the schedule within these budgets. Uniformly in $h,B$ as $S$ grows,

```math
 \mathcal R_{h,B}
 \asymp_{A_0,B_0}
 \frac{\log^2 N}{N}
 \left(1+\frac{d\,2^{-2h/d}}{1+B/n}\right).
 \qquad (1)
```

The achievability even uses fixed private lengths and a single public announcement. The converse permits every legal schedule. Thus a budget pair attains the [full interactive rate](j20-value-entropy-interaction.md) precisely when

```math
 \frac{2h}{d}+\log_2(1+B/n)\ge\log_2 d-O(1).
 \qquad (2)
```

For example let $`k=\lfloor\sqrt{\log_2 d}\rfloor`$, $`h=dk`$ and $`B=\lceil nd/4^k\rceil`$. These are $`o(S\log S)`$ and $`o(nS)`$. The excess risk factor over the full rate diverges with either budget alone and stays bounded jointly.

## Estimate the residual separately

Import the pilot and fixed corrections from [VALUE (4)](j20-value-entropy-interaction.md#upper-bound-by-querying-one-linear-term), as in [the one-announcement estimator `46945a662`](j20-value-entropy-broadcast.md#upper-bound-by-rounding-differences). They leave $`\lfloor n/10\rfloor`$ reserved fresh users. The remaining task is to add $`\sum p_i c_i`$ given the pilot coefficients $`|c_i|\le D=O(\log N)`$. The other terms already have root mean squared error $`O(S/(\sqrt N(\log S)^{3/2}))=O(\log N/\sqrt N)`$ for estimating the difference. The required $`N\ge S^2\log S`$ holds eventually.

For $`B\lt n`$ the one-announcement estimator alone suffices within a factor two in the budget expression. Otherwise broadcast the equal-bin midpoint indices for $`c_i-c_0`$ in $`[-2D,2D]`$, using $`k=\lfloor h/d\rfloor`$ bits for each $`i\ge1`$. With $`q_0=0`$ and $`q_i`$ the indicated midpoint, put

```math
 e_i=c_i-c_0-q_i,\qquad |e_i|\le L=2D\,2^{-k}.
```

Use $`\lfloor n/20\rfloor`$ reserved users for the common part. A sign of conditional mean $`\alpha q_i/(8D)`$ given letter $i$, scaled by $`8D/\alpha`$ and averaged, estimates $`\sum p_i q_i`$ with conditional variance $`O(D^2/N)`$.

For a disjoint $`m=\min\{\lfloor n/20\rfloor,\lfloor B/d\rfloor\}`$ reserved users generate a new vector of independent signs **for each user**, conditional on the pilot. Send the $d$ signs with means $`e_i/L`$ for $`i\ge1`$. Set $`Z_0=0`$. The reply on letter $i$ is a sign of mean $`\alpha Z_i/4`$. Both types of reply have probability ratios at most $`9/7\le e^\alpha`$ even given all the settings. Scaling the private group's average by $`4L/\alpha`$ gives conditional expectation $`\sum p_i e_i`$ and variance at most $`16L^2/(m\alpha^2)`$, integrating over its fresh instructions. Add the two estimates and $`c_0`$. Since $`m\gtrsim\min(n,B/d)`$ and $`2^{-k}\le2\cdot 2^{-h/d}`$, the variance bound and the triangle inequality for root mean square errors give (1).

## Reduction to a covering problem

Freeze the independent public and server coins. Keep users' private coins inside their reply channels. Use the prior of [the serial converse](j20-timing-serial-broadcast.md#a-predictable-sum-indexed-by-the-public-path). Draw $`g`$ uniformly on $`[1/8,1/4]^d`$. Independently draw the $`\theta_i`$ with density $`15(1-t^2/d)^2/(16\sqrt d)`$ on $`[-\sqrt d,\sqrt d]`$. Set

```math
 p_i=N^{-g_i}+\theta_i/\sqrt n\quad(i\ge1),\qquad
 p_0=1-\sum_{i\ge1}p_i,\qquad F=\sqrt n\,H(p)/\log N .
```

This places $p$ in the interior for large $S$, with $`\|\nabla_\theta F-g\|_2=o(1)`$ uniformly. For a public path $w$, user $t$ and private instruction $j$ use the letter-zero reply law $Q$ as reference. With the other rows $`Q_i`$, define

```math
 v_i=dQ_i/dQ-1,\qquad
 C_{t,w,j}=\int vv^\top dQ,\qquad
 r=1+\sum_{i\ge1}p_i v_i.
```

Privacy gives $`|v_i|\le1`$ and $`1/2\le r\le 2`$. The menu at this user depends on $w$ only through its prefix. Let $u$ range over private assignments with $`\sum_t |u_t|\le B`$ compatible with $w$, where the bars count bits. Empty path classes can be discarded. Define

```math
 M_{w,u}=I+\frac1n\sum_t C_{t,w,u_t},
 \qquad q_*(g)=\min_{w,u}g^\top M_{w,u}^{-1}g .
 \qquad (3)
```

Each trace is at most $`2d`$, so $`q_*\ge1/128`$. [The selected-direction bound](j20-timing-serial-broadcast.md#applying-the-existing-score-argument) gives mean squared error for $F$ conditional on $g$ at least $`q_*(g)/88`$. Here is why the extra instructions preserve this step.

* On the realized assignment use $`M=M_{w,u}`$ and $`a=M^{-1}g/\sqrt{g^\top M^{-1}g}`$. Then $`a^\top Ma=1`$, $`\|a\|\le1`$ and $`a^\top g\ge\sqrt{q_*}`$. For the joint log likelihood $`\ell`$ of replies and prior on $`\theta`$, conditional on $g$, the direction is constant in $`\theta`$ at fixed replies. The reference runs the same server with zero-row responses, so the density uses just the selected factors $r$ and the prior.
* Before each response the chosen channel is fixed by the past. Therefore $`v_tv_t^\top`$ evaluated at the response has conditional expectation at most $`2C_{t,w,u_t}`$ in matrix order. The average centered matrix has expected squared Frobenius norm at most $`d^2/n`$ by conditional orthogonality and entry bounds. This estimate is taken before selecting any future transcript.
* Integration by parts against the prior, whose density and derivative vanish at the endpoints, gives $`\mathbb E(a^\top\nabla\ell)^2=\mathbb E[-a^\top\nabla^2\ell\,a]`$. The prior contributes at most its expected negative log Hessian trace 10. The response matrices $`v_tv_t^\top/(nr_t^2)`$ contribute at most $`8+4d/\sqrt n`$ in expectation by the preceding estimate and normalization. The total is at most 22. For the clipped estimate $T$ on this scale, the same integration gives $`\mathbb E[(T-F)a^\top\nabla\ell]=\mathbb E[a^\top\nabla F]\ge\sqrt{q_*}/2`$. Cauchy–Schwarz proves the claimed reduction.

## One convex body per public path

A union bound over all private assignments would price $B$ like public bits. The restriction that each user sees just one private message instead gives a volume bound on their combined effect.

Fix $w$ and write $`b=B/n`$. Let $`B_2^d`$ denote the Euclidean unit ball. Form the symmetric convex body

```math
 K_w=\mathrm{conv}\bigcup_u M_{w,u}^{1/2}B_2^d.
```

Its support $`H_w`$ satisfies, for every vector $z$,

```math
 H_w(z)^2=\|z\|^2+\frac1n\max_u\sum_t z^\top C_{t,w,u_t}z .
```

For a standard Gaussian $Z$ in dimension $d$, any single instruction satisfies

```math
 \mathbb E_Z\exp\left(\frac{Z^\top C_{t,w,j}Z}{4d}\right)
 \le\int\mathbb E_Z\exp\left(\frac{(Z^\top v)^2}{4d}\right)dQ\le\sqrt2 .
```

The first inequality is Jensen and the second uses $`\|v\|^2\le d`$. As in [the private selection argument](j20-timing-entropy-unicast.md#a-separate-selection-price-at-each-user), take

```math
 R_t(Z)=\max\left\{0,\max_j\left(\frac{Z^\top C_{t,w,j}Z}{4d}-2|j|\right)\right\}.
```

The expected maximum is at most $`\log(1+\sqrt2\sum_{k\ge0}2^k e^{-2k})\le2`$ by exponentiating and counting strings. The same penalties control every assignment, even if an instruction is long only on a rare path. Pathwise,

```math
 \max_u\sum_t Z^\top C_{t,w,u_t}Z
 \le4d\left(\sum_t R_t(Z)+2B\right),
 \qquad
 \mathbb E H_w(Z)^2\le d+4d(2+2b)\le9d(1+b).
 \qquad (4)
```

The Gaussian is a geometric test independent of the experiment. All terms use the same $Z$. No independence between users' maximizing choices is required.

Apply [Urysohn's inequality in the support convention, Aubrun and Szarek v2, §2.1](https://arxiv.org/pdf/quant-ph/0503221v2#page=5). For uniform unit direction $U$, the volume radius is at most $`\mathbb E H_w(U)`$. By radial independence and homogeneity, $`d\,\mathbb E H_w(U)^2=\mathbb E H_w(Z)^2`$. Thus

```math
 \left(\frac{\mathrm{vol}(K_w)}{\mathrm{vol}(B_2^d)}\right)^{1/d}
 \le3\sqrt{1+b},\qquad
 \mathrm{vol}(K_w)^{1/d}\le16\sqrt{(1+b)/d}.
```

For the last bound integrate $`\exp(-d\|z\|^2/2)`$ on the ball and on the whole space to get $`\mathrm{vol}(B_2^d)^{1/d}\le\sqrt{2\pi e/d}`$.

If $`q_*\le t`$ then $g$ belongs to some $`\sqrt t K_w`$. Use the density $`8^d`$ of the prior on $g$ and now count only public paths to obtain

```math
 \Pr_g(q_*\le t)
 \le 2^h\left(128\sqrt{t(1+b)/d}\right)^d
 \le 2^{-d}
 \quad\text{at}\quad t=2^{-16}d\,2^{-2h/d}/(1+b).
```

Hence $`\mathbb E_g q_*\ge t/2`$. Combine with the uniform floor after (3), average over the frozen coins against the same prior, and multiply by $`\log^2 N/n`$ to conclude (1).

## Scope and checks

I knew both endpoint converses and predicted the residual budget before testing. The upper bound is a direct composition of the earlier estimators. The lower bound uses the actual-path score estimate from `de60d37ac`. The new resource comparison is grouping all private choices by public path *before* applying Urysohn. [Barnes, Chen and Özgür v1, (9)](https://arxiv.org/pdf/2005.10783v1#page=10) already give the conditional Fisher chain for sequential privacy. It does not price who observes which instructions. [The earlier primary comparison `1f92ee753`](j20-timing-feedback-status.md) plus searches for local entropy estimation with downlink, public and individual feedback, and Fisher bounds using Urysohn found no matching joint price. This is a bounded search. No expected-length hybrid claim or growing privacy range is inferred.

[Python](j20-timing-hybrid-downlink.py) checks 4,128 weighted private sign and reply pairs at several public precisions, and 34,300 private assignments across four public paths and 25 directions. In 92 of the 100 path-direction pairs, private choices strictly increase support. It also checks 255 integer budget identities at convenient multiples of $`4^k`$ independently of the statistical regime. [Lean](j20-timing-hybrid-downlink.lean) checks pathwise summation, the scalar radius inequality after Jensen, the uncovered-mass step and the rounding identity with standard axioms. The score, privacy, volume and sampling arguments are by hand. Reopen for a direct prior, a failure in the inherited estimates, or an unpriced signal reaching a user.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-hybrid-downlink.py
p="$PWD/metrics/information-dec20b/j20-timing-hybrid-downlink.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
