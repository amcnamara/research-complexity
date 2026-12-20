# Broadcast bits for the interactive entropy gain

VALUE · `j20-value-entropy-broadcast` · 20 December 2026 · start `15cc9a737`. Hand proof following [the free-history comparison](j20-value-entropy-interaction.md).

## Exact order

Let $`\alpha=1/2`$, $`N=n\alpha^2`$, $`d=S-1`$, and $`A_0 S\le\log N\le B_0 S`$ for positive fixed constants. There are $n$ independent samples from an arbitrary law $p$ on $S$ letters, one per observer. Estimate Shannon entropy $`H(p)=-\sum_i p_i\log p_i`$ with the zero term defined by continuity. Natural logs are used unless marked.

First-batch channels are independent conditional on a free public tape independent of the samples. After receiving their replies the referee broadcasts one $h$-bit message. Second-batch channels may depend on their identities, the tape and that message only. They operate independently with fresh samples and coins. For either batch every channel for every permitted public setting has event probabilities within a factor $`e^\alpha`$ across input letters. The referee retains all replies. No other feature of the pilot can be signaled, including by the identities of observers. We count broadcast bits once, with no limit on report length or computational cost.

**Theorem.** Uniformly in integers $`h\ge0`$ for large $S$, the infimum over these procedures of the worst-distribution mean squared error satisfies

```math
 \mathcal R_h\asymp
 \frac{\log^2 N}{N}\left(1+d\,2^{-2h/d}\right). \qquad (1)
```

Constants can depend on $`A_0,B_0`$. Hence to retain risk $`O(\log^2 N/N)`$ one needs and suffices to have $`h\ge (d/2)\log_2 d-O(d)`$, with the offset depending on the permitted risk multiplier. A linear number of bits retains risk of order $`S\log^2 N/N`$. This agrees at zero bits with [Issartel v1, Corollary 3](https://arxiv.org/pdf/2611.25063v1#page=12) and [the independent upper bound](j20-value-private-entropy.md) `a619a6778`. The proof below also allows public coins at zero bits.

## Upper bound by rounding differences

Use [the estimator (4)](j20-value-entropy-interaction.md) `15cc9a737`. Its hypotheses hold since $`N\ge S^2\log S`$ for large $S$. Recall that all but the reserved batch use fixed independent $S$-bit reports. Their pilot determines coefficients $`|c_i|\le D`$ with $`D=O(\log N)`$. The only adaptive task is to add an estimate of $`M=\sum_{i=0}^{d}p_ic_i`$. The other terms estimate $`H(p)-M`$ with root mean squared error $`O(S/(\sqrt N(\log S)^{3/2}))`$ by the proof there. In this regime that is $`O(\log N/\sqrt N)`$. The decoder also has the fresh vector $`V_1`$ of that construction with mean $p$ and covariance at most $`320I/N`$, independent of the pilot.

Use letter zero as reference. Quantize every $`c_i-c_0`$, $`1\le i\le d`$, to the midpoint of its bin among $`2^{\lfloor h/d\rfloor}`$ equal bins on $`[-2D,2D]`$. Broadcast these indices and write the decoded values as $`q_i`$, with $`q_0=0`$. Then $`e_i=c_i-c_0-q_i`$ obeys $`|e_i|\le4D\,2^{-h/d}`$. A reserved observer on input $i$ sends one sign of mean $`\alpha q_i/(8D)`$, which satisfies privacy by $`|q_i|\le2D`$. Scaling the average by $`8D/\alpha`$ gives an unbiased estimate of $`\sum p_iq_i`$ conditional on the pilot with variance $`O(D^2/N)`$. Add $`c_0+\sum_i e_i V_{1i}`$. The residual estimate has conditional variance at most $`320\sum_i e_i^2/N`$. It can share reports with the nonlinear corrections, since the triangle inequality on root mean square errors suffices. This proves the upper bound in (1), including when the header is empty.

## A family of prescribed gradients

Fix the tape, also conditioning on any auxiliary randomization used by the referee that is independent of the samples and private reports. It suffices to lower bound Bayes risk for a single prior independent of this choice. All bounds below are uniform in the fixed design. Clip the final estimate to $`[0,\log S]`$ without loss.

Draw $g$ uniformly from $`[1/8,1/4]^d`$. Independently draw $`\theta_i`$, $`1\le i\le d`$, each of density

```math
 \rho(t)=\frac{15}{16\sqrt d}(1-t^2/d)^2,\qquad |t|\le\sqrt d,
```

and zero elsewhere. Use

```math
 p_i=N^{-g_i}+\theta_i/\sqrt n\quad(1\le i\le d),\qquad
 p_0=1-\sum_{i=1}^d p_i .
```

All these probabilities are positive for large $S$, since $N$ grows exponentially. Put $`F=\sqrt n\,H(p)/\log N`$. Uniformly over both parameters,

```math
 \partial_{\theta_i}F=\frac{\log p_0-\log p_i}{\log N},
 \qquad
 \|\nabla_\theta F-g\|_2=o(1). \qquad (2)
```

Indeed $`1-p_0=O(dN^{-1/8})`$ and the relative perturbation of any small cell is at most $`\sqrt d\,N^{1/4}/\sqrt n`$. Thus we have a full cube of desired derivative vectors. In analyzing the conditional risk we may disclose $g$ to the decoder. Both batches of channel designs and the available message set remain fixed.

## Information available after seeing a pilot

For any single channel fix its row on letter zero as reference $Q$, and define the column vector $v$ of densities of the other rows minus one relative to $Q$. Privacy implies $`|v_i|\le1`$, and the density of an observation under $p$ is

```math
 r=1+\sum_{i=1}^d p_i v_i\in[1/2,2].
```

All statements hold outside a common reference-null set since the number of rows is finite. The negative Hessian in $`\theta`$ of its log likelihood is $`vv^\top/(nr^2)`$, dominated by $`4vv^\top/n`$. The average of this upper bound under any $p$ is at most $`8\int vv^\top\,dQ/n`$ in matrix order.

Let $`G_0`$ be the sum of $`\int vv^\top\,dQ/n`$ over pilot channels, and $`G_j`$ the analogous deterministic sum over second-batch channels under header $j$. Each has trace at most $d$. For the observed pilot $Y$, let $B(Y)$ be the sum of $`vv^\top/n`$ at its actual replies. With probability $`1-o(1)`$ uniformly over $`g,\theta`$,

```math
 B(Y)\preceq 2G_0+I . \qquad (3)
```

Indeed its expectation is dominated by $`2G_0`$. Each entry has variance at most $`1/n`$ by independence conditional on the parameters. The expected squared Frobenius deviation is at most $`d^2/n=o(1)`$. This bound needs no union over headers.

The negative log Hessian $`J(\theta)`$ of the prior density on the interior is diagonal with entries $`4(d+\theta_i^2)/(d-\theta_i^2)^2`$. The expected trace is 10 by direct polynomial integration. Therefore, for every fixed $g$, with probability at least $`7/8`$ over the pilot under this subprior,

```math
 \mathbb E[J(\theta)\mid g,Y]\preceq 80 I. \qquad (4)
```

Use Markov on the conditional trace. In particular (3) and (4) hold jointly with probability at least $`3/4`$. The conclusion retains the actual pilot, including any dependence of the header on the pilot noise.

## Conditional information inequality

Condition on $`g,Y`$ satisfying (3) and (4). The header $j$ is fixed by the realized pilot. Denote by $W$ the score in $`\theta`$ of the joint density of $`\theta`$ and the second-batch observations under this conditioning. This density is proportional to the prior density times the pilot likelihood at $Y$ times the second-batch likelihood under $j$. The normalizer is independent of $`\theta`$. In particular there is no derivative of a channel choice with respect to the parameter. For any estimate $T$ of $F$ based on the reports,

```math
 \mathbb E[(T-F)W\mid g,Y]=u,\qquad
 u=\mathbb E[\nabla_\theta F\mid g,Y],\qquad
 \mathbb E[WW^\top\mid g,Y]\preceq
 M_j=(80+4)I+8G_0+8G_j . \qquad (5)
```

For the first identity integrate by parts over the box. At fixed data $T$ is constant in $`\theta`$. For the second bound use the equality of the score second moment to the expected negative log Hessian by integrating the density's second derivatives. The density and its first derivatives vanish at the boundary faces by the squared boundary factors. All likelihood factors are positive bounded affine functions on the box and the prior Hessian is integrable under the posterior by (4). These integrations may also be done directly against products of the channel references for arbitrary measurable output spaces. Now sum the prior contribution (4), the pilot bound $`4B(Y)`$ from (3), and the expected second-batch bound $`8G_j`$.

Conditional Cauchy–Schwarz against $`M_j^{-1}u`$ in (5) gives

```math
 \mathbb E[(T-F)^2\mid g,Y]\ge u^\top M_j^{-1}u. \qquad (6)
```

The matrices here are deterministic for the fixed tape and each possible header. In particular $`M_j\succeq I`$ and $`\mathrm{tr}(M_j)\le Cd`$ for a universal constant $C$. Replacing them by their average over the selected header before applying (6) would lose the finite message constraint.

## Volume needed to cover the derivative cube

For every $g$ and good pilot, $`\|u-g\|_2=o(1)`$ by (2). Thus $`\|u\|_2\ge\sqrt d/16`$ and (6) is at least $`1/(256C)`$ by the trace bound. This gives the unit term.

For any header the ellipsoid $`\{x:x^\top M_j^{-1}x\le t\}`$ has volume

```math
 \mathrm{vol}(B_2^d)t^{d/2}\sqrt{\det M_j}
 \le (2\pi e C t/d)^{d/2}.
```

Use the arithmetic-geometric mean inequality on the eigenvalues, and integrate the standard Gaussian density over a ball of radius $`\sqrt d`$ for the unit ball bound. Divide by the cube volume $`8^{-d}`$ and sum over at most $`2^h`$ headers. For a small enough universal $`c\gt0`$, taking

```math
 t=c d\,2^{-2h/d}
```

gives total covered fraction at most $`2^{-d}`$. When $`t\ge1`$, for every remaining $g$ and every good pilot, the norm $`\|M_j^{-1/2}u\|_2`$ is at least $`\sqrt t-o(1)\ge\sqrt t/2`$ since $`M_j\succeq I`$. Hence (6) is at least $`t/4`$. When $`t\lt1`$ the unit term already suffices up to constants. Integrate first over the observations and then over the cube, obtaining Bayes risk at least a constant times $`1+d\,2^{-2h/d}`$ for $F$. The argument holds for each tape against the same prior, so averaging over the tape preserves the bound. Undo the scaling of $F$ to finish (1).

## Comparisons and remaining checks

[Butucea and Issartel, Theorem 2.4](https://arxiv.org/pdf/2107.03940v2#page=9) use sequentially selected channels for powers above one. The pilot-dependent direction there and in `15cc9a737` is available to the fresh batch. [Barnes, Chen and Özgür, Section on interactive models](https://arxiv.org/pdf/2005.10783#page=10) use Fisher information to bound local experiments. [Chen and Özgür](https://arxiv.org/pdf/2402.01895#page=2) discuss distributed van Trees bounds with communication and privacy constraints. Those precedents concern the information passing through reports or an unrestricted history. This argument prices a single message **to** the second batch by controlling posterior information after the pilot for each available second-batch design. The measured loss is for one scalar entropy. No published statement of this broadcast law was located in the primary and local searches. Priority and independent verification are open.

Here $h$ is a hard bound with a prearranged message set. The proof does not charge an expected transcript length, permit extra pilot information at later users, or price multiple rounds of broadcast. It leaves other joint growth regimes open.

## Verification

The [exact finite checks](j20-value-entropy-broadcast.py) test (5) using a scalar polynomial target for which the integrations are rational. They cover 864 paths with a pilot-dependent binary header and 6,250 rounding cases. This checks the conditional calculation separately from the entropy derivative approximation (2). The [Lean file](j20-value-entropy-broadcast.lean) checks translation of the linear query, the quartic prior curvature after clearing denominators, the scalar implication in (6) and transfer through a bounded norm error. The full statistical argument is by hand.
