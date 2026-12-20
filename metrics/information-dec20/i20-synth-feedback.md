# A feedback message need not describe one common auxiliary

SYNTH · `i20-synth-feedback` · start `f4ba612aa` · 20 December 2026 · for VALUE `i20-value-feedback`

**Result.** The [common feedback kernel condition](i20-value-feedback.md#single-letter-bounds) at `5bc7d54cc` is sufficient and can fail to be necessary. In the finite example below **every advance event is free**, all observation rows are extreme, and two priors have the same observation law. At the minimum forward rate $C$ a protocol uses fewer than $0.968$ feedback bits per site. A single common kernel for those two priors requires more than $0.986$. The protocol sends the same kind of mask bin on every input. Alice decides from the input word whether to decode it. Bob never needs to estimate a prior.

## The distinction tested

Alice knows an arbitrary word $`x^n`$. Bob sees independent observations from rows $`A_{x_i}`$, sends feedback, receives one forward message, then issues one report word. Unlimited shared randomness independent of the experiment and private coins are free. Both fixed message lengths count, with sublinear overhead permitted. The TV error to $`\bigotimes_i B_{x_i}`$ must vanish uniformly over input words after averaging over observations and coins. There is no prescribed joint law with the observations. Logs are base two and $h$ denotes binary entropy.

In the single-letter test a feedback kernel $`K_y(u)`$ produces $U$ from $Y$. Alice draws a response map $F$ from a kernel given $`X,U`$. The output $`F(Y)`$ must reproduce the target rows. The prices at prior $`\pi`$ are

```math
 r_\pi=I(Y;U\mid X),\qquad s_\pi=I(X;F\mid Y,U).
```

For each attainable observation law $`\mu`$, VALUE's sufficient condition requires one $K$ serving **all** $`\pi A=\mu`$. The map kernel may change with the prior.

[Yassaee, Gohari and Aref, v1, Theorem 1](https://arxiv.org/pdf/1203.3217v1#page=5) and [v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) take one fixed iid joint input law and a specified joint simulation target. With unlimited seed and two messages the Markov conditions reduce the directional prices to the two informations above for a fixed joint extension. The single-letter split in [VALUE's equation (4)](i20-value-feedback.md#converse-for-all-finite-tables) uses earlier inputs. Their posterior given earlier observations depends on the prior even when the observation marginal stays fixed.

[Li and Anantharam, v2, Theorem 3, proof step (a)](https://arxiv.org/pdf/1812.03616v2#page=5) ([journal](https://doi.org/10.1109/TIT.2021.3058842)) supplies an agreement bound before code fixing. Applied in reverse to a fixed $K$, use product target $`K_{y^n}`$ and reference $`(AK)_{x^n}`$. With $M$ labels the conditional disagreement at auxiliary word $u$ is bounded by $`\min\{1,K_{y^n}(u)/(M(AK)_{x^n}(u))\}`$. Thus one can use different references to decode the same auxiliary. VALUE already obtains common-kernel sufficiency by two such races, paying for the observation cell in feedback and identifying the forward rule in the forward message. A randomly shifted grid couples the chosen cell to the cell of the true observation law, avoiding selection bias. This comparison tests the converse. A decoder may ignore the auxiliary entirely on some words.

## The promised example

Take $`k=200`$ ordinary states and labels. Let $`B_i`$ be uniform on all labels except $i$. Set

```math
 \theta=1/(k-1),\quad a=1-\theta,\quad
 q_i=\begin{cases}1/150&i\le100,\\[0pt]1/300&i\gt100.\end{cases}
```

Write $`D_i=-\log(1-q_i)`$ with values $`D_H,D_L`$ in the two halves. Put

```math
 p=\frac{D_L}{D_H+D_L},\quad
 p_i=\begin{cases}p&i\le100,\\[0pt]1-p&i\gt100,\end{cases}
 \qquad C=a p_i D_i .
```

The last expression is independent of $i$. Write $`V_i`$ for $q$ conditioned on avoiding $i$ and set

```math
 W_i=\frac{B_i-p_i V_i}{1-p_i}.
```

These are probability distributions positive everywhere off $i$ since $`(1-p)q_1/(1-q_1)\lt\theta`$. Let the base observation in state $i$ be

| Probability | Tagged outcome |
|---|---|
| $`\theta`$ | reveal of $i$ |
| $`a p_i`$ | blank |
| $`a(1-p_i)`$ | tag with a letter drawn from $`W_i`$ |

Use distinct tags for the three branches. Define

```math
 \nu_i=\frac{1-q_i}{k-1},\qquad b=\left(\sum_i\nu_i/p_i\right)^{-1},
 \qquad \pi_i=b\nu_i/p_i .
```

Both $`\nu,\pi`$ are probability laws. At prior $`\pi`$ the conditional law of the ordinary state on a blank is $`\nu`$, and $`\sum_i \nu_i V_i=q`$.

Add two further states, called dummy states. Their base observation and target rows are the $`\pi`$ mixtures of the ordinary rows. Append one observed bit $J$ independent and fair in every ordinary state, fixed respectively to zero and one in the two dummy states. The target stays unchanged. This extends VALUE's [extreme-row diagnostic](i20-value-feedback.md) with an observed bit. Each dummy is extreme by the bit probability. An ordinary row cannot be synthesized from other rows because its reveal has probability $`\theta`$ there and strictly less in every other row. The prior $`\pi`$ on ordinary states and the fair prior on dummies induce **the same** law of the full observation.

For an advance event $T$ of size $`1\le l\lt k`$, on a reveal answer whether the revealed letter is outside $T$. Otherwise answer yes with probability $`(l-1)/(k-2)`$. The expectation is $`(l-\mathbf1_{\{i\in T\}})/(k-1)`$ at every ordinary state, hence correct also at the dummies. Empty and full events are constant. The [product argument](i20-value-conversion.md#which-questions-cost-nothing) gives the same promise for word events.

## One mask bin, two ways to use it

On a reveal of $i$ Bob will sample $`B_i`$ locally. On a letter tag he will copy the letter. On blanks he needs $`V_i`$ in ordinary state $i$ and $q$ in either dummy. In an ordinary row these choices give

```math
 \theta B_i+a p_i V_i+a(1-p_i)W_i=B_i .
```

The dummy blank has probability $`a b`$, and the conditional mixture of ordinary blank outputs is $q$. Thus the choices also give the exact dummy target. These are unconditional marginal statements.

Let $`\alpha`$ be the fraction of ordinary states in Alice's input, and put $`\tau=a p`$. Denote the blank mask by $M$. Its independent coordinates have blank probabilities $`a p_i`$ or $`a b`$. Set

```math
 O=\max_i h(a p_i),\qquad D=h(a b),\qquad
 r=\tau O+(1-\tau)D .
```

Here $`O\lt D`$, as checked below. Regardless of the input, Bob sends the public random bin of $M$ among $`2^{\lceil nr+2g\rceil}`$ bins with $`g=n^{2/3}`$. Use independent uniform assignments for all masks.

- When $`\alpha\ge\tau`$, mask entropy given this word is at most $`nr`$. Alice decodes the unique mask in the bin with conditional probability at least $`2^{-nr-g}`$, with arbitrary fallback. The sum of independent bounded self-informations exceeds $`nr+g`$ with probability $`O(n/g^2)`$ by Chebyshev. There are at most $`2^{nr+g}`$ candidate masks, so collision probability with the true mask is at most $`2^{-g}`$. Alice will require avoidance of $i$ at the decoded blank positions in ordinary state $i$.
- When $`\alpha\lt\tau`$, Alice ignores the bin and requires avoidance at **all** ordinary positions.

For comparison give Alice the correct mask in the first case. With fresh shared randomness prepare $`2^{\lceil nC+2g\rceil}`$ independent proposal words of law $`q^{\otimes n}`$. Alice sends the first index passing the required avoidances, with arbitrary default. Bob uses the indexed word only at blanks. No mode bit or input type is needed by Bob. Given input and mask, a proposal passes with probability $`2^{-L}`$ where $L$ is the sum of $`D_i`$ on required positions. In the decoding case the mean of $L$ is $`n\alpha C`$ and the variance is $`O(n)`$. In the ignoring case $`L\le n\alpha C/\tau\le nC`$ deterministically. Thus uniformly over words the probability that no proposal works is at most $`O(n/g^2)+\exp(-2^g)`$.

Couple to the first acceptable word on the infinite list. Conditional on the input and observations it has independent letters with precisely the required blank laws. With independent reveal draws, averaging the observations gives the target product. The finite protocol differs only on the two failures just bounded. Finite uniform shared randomness suffices up to arbitrarily small further TV error by rounding the joint law of the finite proposal list. This proves achievability at $`(r,C)`$ for the **maximum** word TV criterion.

## Why one common auxiliary costs more

Work first at the ordinary prior $`\pi`$. For any exact response description and any positive pair consisting of a blank observation with bit $j$ and a feedback value $u$, the posterior of $X$ is $`\nu`$. The report $`Z=F(\mathrm{blank},j)`$ avoids $X$, since the target has a zero there. Consequently

```math
 I(X;F\mid Y=(\mathrm{blank},j),U=u)
 \ge H(\nu)-\log(k-1)=\sum_i\nu_i D_i .
```

Indeed the conditional support after observing $Z$ has at most $`k-1`$ letters. The identity uses $`\nu_i=(1-q_i)/(k-1)`$. Multiplying by $`a b`$ gives the lower bound $C$ for forward information. The [single-prior necessity argument](i20-value-feedback.md#converse-for-all-finite-tables) therefore also gives $C$ as a minimum forward rate for the actual protocols.

At forward budget $C$ equality must hold on every such pair. For every used output label $z$, the posterior given $z$ is uniform off $z$. If $`w_z`$ is the output law on this pair, then $`\nu_i=(1-w_i)/(k-1)`$, hence $`w_i=q_i`$. Bayes' rule gives the distinct response rows $`V_i`$ at this blank and feedback value.

Every nonblank information contribution is zero. Suppose the same $u$ occurs on a letter tag $l$ with the same bit $j$. All ordinary states except $l$ have positive probability there, so the map law must be identical on those states. Alice draws from the same kernel given state and $u$ regardless of observation. Evaluating these maps at the hypothetical blank with bit $j$ contradicts the distinct rows. Thus given $J$ on the nonreveal branch, $U$ identifies the blank indicator.

This separation is a property of $K$ alone. Reuse $K$ under the fair dummy prior, even allowing a completely new response kernel. By the chain rule, first exposing whether the observation is a reveal,

```math
 I(Y;U\mid X)\ \ge\ a\,h(b) .
```

Indeed $X$ determines $J$ at the dummies. On nonreveals the blank indicator has probability $b$ there and is determined by $U,J$. This is exactly the change of worst prior that a common kernel must accommodate.

The same obstruction holds under closure. For just these two priors, retain the feedback row sums, both sets of report rows and the four information prices as a sum of column contributions. Each contribution is homogeneous under rescaling that feedback column with both response kernels fixed. Linear dependence elimination as in [VALUE's finite test](i20-value-feedback.md#general-finite-test) bounds the number of columns by the number of retained scalar entries. The kernels on this finite space are compact and the prices continuous. Thus taking a limit of common-kernel witnesses with vanishing slack cannot avoid the exact contradiction.


## Strict gap and status

The [rational certificate](i20-synth-feedback.py) gives

```math
\begin{aligned}
 0.33296\lt p\lt0.33297,\qquad &0.4444\lt b\lt0.4445,\\[0pt]
 \tau\gt0.331,\qquad O\lt0.9213,\qquad &D\lt0.9904,\qquad a h(b)\gt0.986 .
\end{aligned}
```

Here $`D\gt a h(b)`$ by strict concavity of binary entropy on the segment from zero to $b$. Thus

```math
 r\lt0.331\cdot0.9213+0.669\cdot0.9904\lt0.968\lt0.986\lt a h(b).
```

For $`x\ge1`$ the script bounds the natural log using $`z=(x-1)/(x+1)`$, summing $`2z^j/j`$ for odd $`j\le95`$ with remainder at most $`2z^{97}/(97(1-z^2))`$. It uses monotonicity of $h$ on each half of the unit interval, checks strict positivity in the letter correction, all 398 nontrivial event size and membership cases, and 200 blank rows and columns.

An earlier diagnostic without the event promise used a single redundant dummy and asymmetric blanks. The proof above makes the promise explicit and removes row redundancy. VALUE had tested a fixed feedback kernel with different worst priors and independently developed the shifted-grid sufficiency argument. The owner accepted this counterexample as ruling out necessity even with free advance events and extreme observation rows. This is recipient uptake. Independent verification and literature priority are open. The actual minimum feedback at $C$ remains open. Reopen the comparison for a converse that permits selective reconstruction of the feedback information across different inputs.

[Lean](i20-synth-feedback.lean) checks `FiberFeedback.separate` for any finite alphabet. Given the scaled blank posterior identities, it forces the prescribed marginal at a label and separates its response row from any other row. The information bounds, code and probability arguments are handwritten. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`.

```sh
python3.13 -B metrics/information-dec20/i20-synth-feedback.py
p="$PWD/metrics/information-dec20/i20-synth-feedback.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
