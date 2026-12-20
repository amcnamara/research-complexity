# The overlap exponent with both message and seed charged

**COINS · i20-coins-tiltexponent · 20 December 2026.** For decoder-only observations, a regularized minimum over tilted auxiliary laws gives the exact overlap exponent. Two costs compete. One prices generation of the tilted records. The other prices their concentration relative to the desired reports. An exponentially rare agreement enters **both** costs. A bound on the second moment divided by the first keeps the agreement loss at its correct scale.

## Model and formula

Use finite observation and report channels $A,B$, an iid input prior $`\pi`$, and separate nonnegative rates $R$ for the message and $S$ for the seed. Alice knows only the input word. Bob alone sees the conditionally independent observations. They have private coins and a uniform independent seed. Alice sends one fixed-length message without feedback. Bob returns a reusable report before questions. Write $`b_n(\pi)`$ for the maximum overlap with the iid input-report target under $`\lfloor nR\rfloor,\lfloor nS\rfloor`$ bits. This is one minus TV on the input-report pair after averaging observations and coins. The [prior theorem](i20-coins-priorlift.md) at `34dd847cc` proves existence of the limiting exponent and identifies its maximum over fixed iid priors with the worst-row exponent.

For a block of size $k$, write $`X,Y,Z`$ for whole blocks. Set $`P=(\pi A)^{\otimes k},P_*=(\pi B)^{\otimes k}`$ on input-observation and input-report pairs respectively. Minimize over **arbitrary** finite laws $q$ of $`X,Y,U,Z`$. There are no Markov conditions, no fixed input marginal, and no prescribed coupling of observation and report. With logs in bits and $`[v]_+=\max(v,0)`$, put

```math
\begin{aligned} G&=D(q_{XY}\Vert P)+I(Y;U\mid X)+I(X;Z\mid U,Y),\\ T&=D(q_{XZ}\Vert P_*),\qquad d=I(X;U)-I(Y;U),\qquad c=I(Z;U\mid X),\\ \Phi_k&=\min_q \max\left\{G+[d-kR]_+,\quad T+[c+[d]_+-k(R+S)]_+\right\}. \end{aligned}\qquad (1)
```

**Theorem.**

```math
\boxed{\lim_n-\frac1n\log b_n(\pi)=\inf_{k\ge1}\frac{\Phi_k}{k} =\lim_{k\to\infty}\frac{\Phi_k}{k}.} \qquad (2)
```

For each $k$ a bound on $`|U|`$ is $`|\mathcal X|^k|\mathcal Y|^k|\mathcal Z|^k+4`$. Indeed preserve the full $`XYZ`$ probabilities and the averages over $U$ of $`H(Y\mid X,U=u),H(X\mid Y,U=u,Z),H(Y\mid U=u)-H(X\mid U=u),H(Z\mid X,U=u)`$. These determine all costs. Linear elimination of mixture weights gives the bound including normalization. Work on the closed face supported where both reference marginals permit mass. The objective there is continuous and finite, and constant choices give finite cost.

## Converse

Use a code of length $k$ with seed $K$ and message $M$. Normalize the common mass of the actual and ideal $`XZ`$ laws and lift by the actual conditional distribution given $`X,Z`$. Let $L$ be negative log overlap, assumed finite. This tilted law has divergence at most $L$ from the full protocol law and its $`XZ`$ divergence from $`P_*`$ is also at most $L$. Take $`U=(K,M)`$.

By the chain rule against the protocol factorization,

```math
L\ge D(q_{XY}\Vert P)+I(X,Y;K)+I(Y;M\mid X,K)+I(X;Z\mid Y,K,M)=G+I(X;K).
```

In particular seed dependence after tilting is charged. Since $`d\le I(X;U)\le I(X;K)+kR`$, the first term inside the maximum is at most $L$. Also

```math
c+[d]_+\le H(U\mid X)+I(X;U)=H(U)\le k(R+S).
```

So the second term reduces to $`T\le L`$. This proves $`\Phi_k\le-\log b_k(\pi)`$. The proof retains encoder randomization and leaves private decoder randomness inside its kernel.

## Achievability by repeated blocks

Fix $k$ and a finite-cost law $q$. Regard the blocks as single letters and repeat $m$ times. Use a joint type converging to $q$ on its support by rounding probabilities to multiples of $`1/m`$. In the construction write $q$ and the costs for that type. Write $`\doteq`$ for equality up to factors polynomial in $m$ in either direction with fixed alphabets, and $`\lesssim,\gtrsim`$ for the corresponding one-sided bounds. Conditional type classes have sizes $`\doteq 2^{mH(\cdot\mid\cdot)}`$ by multinomial estimates, also with zero counts.

Set $`r=kR,s=kS`$ and use the split

```math
a=r-\min(r,[d]_+),\qquad g=[d-(r-a)]_+=[d-r]_+,\qquad g-a=[d]_+-r. \qquad (3)
```

Use $`\lfloor ma\rfloor`$ bits for a table index chosen uniformly by Alice and $`\lfloor m(r-a)\rfloor`$ bits for a label among $M$ possibilities. Along with $`\lfloor ms\rfloor`$ seed bits this selects a uniform table among $`N\doteq 2^{m(s+a)}`$ possibilities. Only the index and label are sent. The table contents will be fixed once for all inputs. We use no public permutation. In particular $`N=1`$ is allowed.

### Agreement, even when rare

Use independent random tables. In each, order all pairs of auxiliary words and labels uniformly at random. For an input word $x$ of the specified type, Alice's candidate set $`\mathcal A_x`$ consists of auxiliary words $u$ of joint type $`q_{XU}`$ with $x$. She picks the first pair with such a word and sends its label. At observation word $y$, Bob takes the first candidate in $`\mathcal B_y`$ at that label, where the candidate set is given by $`q_{YU}`$. He samples a report uniformly of the conditional type given the selected $`y,u`$ from $`q_{YUZ}`$. All missing or empty cases can be completed arbitrarily.

For fixed $`x,y`$, Alice's word is uniform among her candidates. Given her winning pair with $`u\in\mathcal B_y`$, the probability of agreement over the random table is

```math
\frac{M|\mathcal A_x|}{M|\mathcal A_x|+|\mathcal B_y|-|\mathcal A_x\cap\mathcal B_y|} \ge \frac{1}{1+|\mathcal B_y|/(M|\mathcal A_x|)}\gtrsim 2^{-mg}. \qquad (4)
```

Indeed the pair must be first in the union, given that it is first among Alice's pairs. The log candidate size ratio per letter tends to $`H(U\mid Y)-H(U\mid X)=d`$ up to rounding. This is the uniform-set case of [VALUE's agreement bound (9)](i20-value-overlap.md#construction-with-matching-cost) at `8d7b2a024`. We need a bound on the success probability itself. In [the finite TV estimate (2)–(3)](i20-coins-conversion.md#a-finite-test-charging-both-resources) at `e42652db9` exponentially small additive slack would consume linear bits.

### A single table and the average of the tables

Fix $x$ of the chosen type and a report word $z$ of joint type $`q_{XZ}`$ with it. For one random table let $`D_z`$ be the probability of that report restricted to agreement and the entire prescribed joint type. It is a subprobability over **all** observations and private decoder draws for this table. Neither party has to test these events. Write

```math
D_X=D(q_X\Vert\pi^{\otimes k}),\quad G_0=G-D_X,\quad T_0=T-D_X,\quad h=H(Z\mid X),\quad h'=H(Z\mid X,U).
```

For a fixed winning $u$ with compatible $`x,u,z`$, ignoring agreement leaves this many possible observations, each with the indicated probability followed by the decoder probability,

```math
\begin{aligned} \# y &\doteq 2^{mH(Y\mid X,U,Z)},\\ P(y\mid x)&=2^{-m(H(Y\mid X)+D(q_{Y\mid X}\Vert A^{\otimes k}\mid q_X))},\\ P(z\mid y,u,\text{using }u)&\doteq 2^{-mH(Z\mid Y,U)}. \end{aligned}
```

Multiplying gives $`\doteq 2^{-m(G_0+h')}`$ because $`H(Z\mid Y,U)-H(Y\mid X,U,Z)=I(X;Z\mid Y,U)+h'-H(Y\mid X,U)`$. For incompatible triples the counted mass is zero. Thus for **every** table,

```math
0\le D_z\le B_m,\qquad B_m\doteq 2^{-m(G_0+h')}. \qquad (5)
```

Over the table draw Alice's candidate has compatible triple type with probability $`\doteq 2^{-mI(Z;U\mid X)}=2^{-mc}`$ by the conditional type size ratio. Given that candidate and its label, (4) applies to **each** counted observation. Thus, writing $`t_z`$ for the target probability conditional on this input,

```math
\mu=\mathbb E D_z\gtrsim 2^{-m(G_0+g+h)},\qquad t_z=2^{-m(T_0+h)}. \qquad (6)
```

Take $`W_z`$ the average of $N$ independent copies of $`D_z`$. The actual report probability dominates this average for each realization of the library. By independence and (5),

```math
\mathbb E W_z^2\le\mu^2+B_m\mu/N.
```

For $`t=t_z\gt0`$, Cauchy–Schwarz applied to $`W_z=\sqrt{W_z t/(W_z+t)}\sqrt{W_z(W_z+t)/t}`$ gives

```math
\mathbb E\min(W_z,t)\ge\frac{\mu^2t}{\mathbb E W_z^2+\mu t} \ge\frac{\mu t}{\mu+t+B_m/N}\ge \tfrac13\min\{\mu,t,\mu t N/B_m\}. \qquad (7)
```

In particular a rare agreement costs $g$ in the lower bound on the mean. It cannot be inserted as a discount on the per-table upper bound (5).

There are $`\doteq 2^{mh}`$ reports in this conditional type. Its input type has total prior mass $`\doteq 2^{-mD_X}`$. Sum (7) over reports, then average over inputs. Some **fixed** library therefore has overlap at least inverse-polynomial times two to the negative of

```math
m\max\{G+g,\ T,\ T+c+g-s-a\}.
```

The last term uses $`h-h'=c`$. By (3) this is exactly $m$ times the objective in (1). Send the two fields together in a single fixed-length message. The construction fits the floors of both budgets at length $`mk`$. Let $m$ grow at fixed $k$. Continuity on the chosen support and existence of the limiting exponent give the upper bound $`\Phi_k/k`$ on the exponent for every $k$. Together with the converse this proves the infimum and the ordinary limit in (2).

## Comparisons and the zero-exponent boundary

**Abundant seed.** If $`S\ge\log|\mathcal X|+\log|\mathcal Z|`$, a sufficient bound, the second positive part vanishes. What remains is the one-way cost from [VALUE (1)](i20-value-overlap.md#experiment-and-result) with constant feedback auxiliary and the input tilt included. That note fixes the input type and allows feedback. Here the prior is fixed and the actual input type is optimized at its divergence cost.

In this regime there is no need to regularize. To verify this even with dependent observation rows, write $`X^k,Y^k,Z^k`$ for a block, and take a uniform site $i$ with auxiliary $`V=(i,U,X_{\lt i},Y_{\gt i})`$. Let $`\ell`$ be the pooled cross entropy against $`\pi A`$. Expand

```math
\begin{aligned} G &= k\ell-H(X^k)+H(X^k\mid U)-H(Y^k\mid U)-H(X^k\mid Y^k,U,Z^k),\\ G+d &= k\ell-H(Y^k)-H(X^k\mid Y^k,U,Z^k). \end{aligned}
```

The difference of middle conditional entropies telescopes to $`k(H(X_i\mid V)-H(Y_i\mid V))`$. Expand the final conditional entropy in input order and drop the past observations and all other reports. Bound the unconditional word entropies by $k$ times the respective pooled entropies. This lower bounds both expressions by $k$ times their one-site counterparts with auxiliary $V$. The target divergence has the same lower bound by the chain rule and convexity. Taking the maximum of $`G,G+d-kR,T`$ gives the reduction. The bounded-seed term in (1) need not permit this step.

**What a zero means.** A zero at some finite $k$ is equivalent to an exact block witness. Indeed $`G=T=0`$ forces the correct $`XY`$ and $`XZ`$ margins, $`U-X-Y`$ and $`X-(U,Y)-Z`$. Thus $`d=I(X;U\mid Y)`$, and the two remaining conditions are exactly

```math
I(X;U\mid Y)\le kR,\qquad I(X;U\mid Y)+I(Z;U\mid X)\le k(R+S).
```

Such a witness gives vanishing mean TV at the indicated limiting rates by [the fixed-prior coding argument](i20-coins-regular-endpoint.md#attainment) on blocks, using a bounded leftover. The same holds for exact witnesses with arbitrarily small positive rate slack by diagonalization. At the uniform prior of [the six-state experiment](i20-coins-seed-region.md) at `8f3c7999a` take $`R=0.025,S=0`$. The one-site price is strictly positive by compactness and the [checked one-site sum bound](i20-check-pair.md) at `99de9eabf`. The pair price is zero by the exact noisy sign-product rule. Hence even for deciding positivity one site can give the wrong answer.

A zero **limit** in (2) is equivalent to the existence along increasing block lengths of arbitrary laws satisfying

```math
G=o(k),\qquad T=o(k),\qquad I(X;U\mid Y)\le kR+o(k),\qquad I(X;U\mid Y)+I(Z;U\mid X)\le k(R+S)+o(k). \qquad (8)
```

This follows since $`I(X;U\mid Y)=d+I(Y;U\mid X)`$ and $`I(Y;U\mid X)\le G`$. Vanishing TV implies this condition. Its immediate operational guarantee is overlap $`2^{-o(n)}`$. For example, with constant input and observation and a fair bit target, a decoder uniform on words with exactly $`\lfloor n/2\rfloor`$ ones has $`T=O(\log n)`$, other costs zero and overlap of order $`n^{-1/2}`$. Another decoder can simulate this target exactly. This only separates the accuracy of the **witnesses**.

There are regimes where zero exponent does imply vanishing-error achievability at limiting rates.

- With abundant seed use the preceding one-site reduction. At the minimum fixed-prior communication rate use [the endpoint overlap theorem](i20-coins-endpoint-overlap.md) at `09c1a6897`.
- With constant observation use $`V=(i,U,X_{\lt i},Z_{\lt i})`$ at a uniform site. Now $`I(X^k;Z^k\mid U)=o(k)`$. The sum over sites of $`I(X_i;Z_{\lt i}\mid U,X_{\lt i})+I(X_i;Z_i\mid U,X_{\lt i},Z_{\lt i})`$ is at most that block defect by the chain rule. Thus $`I(X_i;Z_i\mid V)=o(1)`$. By $`T=o(k)`$ the pooled pair converges to $`\pi B`$ and the pooled entropies of input and pair differ from normalized block entropies by $`o(1)`$ by the product cross entropy identity. Expanding in order gives $`I(X_i;V)\le I(X^k;U)/k+o(1)`$ and $`I(X_i,Z_i;V)=I(X^k,Z^k;U)/k+o(1)`$. Compress the alphabet as above and pass to a limit. This gives an exact one-site witness, the region of [Cuff, v3, Theorem II.1](https://arxiv.org/pdf/1208.4415v3#page=3).

For arbitrary decoder observations and budgets above minimum wire, the missing step is to turn the sublinear pair divergences and sublinear conditional independence defects in (8) into vanishing report TV with a legal encoder and decoder at the same limiting rates. Even the [count covariance criterion](i20-coins-regular-covariance.md) at `ccec3283e` uses legal kernels, valid support and covariance control. Normalized divergences by themselves do not justify those requirements. No general equivalence or separation of the rate regions is claimed here.

## Stress tests

**Exponentially rare agreements.** In a one-letter tilted law take independent fair bits $`X,Z`$, constant observation and $`U=(X,Z)`$, with the reference pair equal to the tilted pair. Both budgets are zero. Here $`G=T=0,d=c=1`$. At $m$ divisible by four use the balanced four-cell type. For fixed balanced $x$ there are $`A_0={m/2\choose m/4}^2`$ compatible reports and Bob has $`B_0={m\choose m/2}A_0`$ candidates. His first candidate must equal the specified pair for the retained contribution to that report. If it does, Alice chooses the same pair. Hence $`D_z`$ is exactly Bernoulli with mean $`1/B_0`$ and second moment $`1/B_0`$, far larger than its squared mean. The expected retained overlap conditional on this input is $`A_0 2^{-m}/B_0`$, of exponent two. Dropping $g$ in the last cost after (7) would predict exponent one for this retained construction. The unrestricted optimum here is trivial with constant auxiliary.

**Zero budgets and singular observations.** Use the [identity-report control](i20-coins-priorlift.md#atypical-types-change-a-nonoptimal-iid-test) with binary input of bias $p$. Input zero gives observation zero, input one gives a fair bit. Retain one maximum-posterior input at each positive-probability observation, normalize the retained law, set $`Z=X`$ and take $U$ constant. Then $`G=-\log\max(1-p/2,p)`$, $`T\le G`$ and $`d=c=0`$. This matches the exact iid optimum from independent maximum-posterior guessing, including ties and singular priors.

[Python](i20-coins-tiltexponent.py) enumerates 63 race configurations, 7,680 budget splits, 80 three-point convolution checks, 25 singular priors and the rare Bernoulli control through length 1,024. [Lean](i20-coins-tiltexponent.lean) checks `TiltPrice.converse`, `split`, `clip` and `moment` with `propext`, `Classical.choice` and `Quot.sound`. The probability, type and limiting arguments are handwritten. Independent review and priority remain open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-tiltexponent.py
python3.13 -B metrics/information-dec20/i20-coins-seed-region.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-tiltexponent.lean)
```
