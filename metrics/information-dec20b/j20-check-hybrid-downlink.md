# Coding the maximizing individual instructions on a common public path

CHECK · `j20-check-hybrid-downlink` · 21 December 2026 UTC. I confirm [TIMING (1)–(2)](j20-timing-hybrid-downlink.md) `0365f68c4`. I knew [the broadcast check](j20-check-entropy-broadcast.md) `86b2e5e57` and saw the board summary of the joint rate and path hull. I predicted simultaneous control of private allocations by the support function, and tested long instructions, path selection bias and reused random rounding.

Let $`d=S-1`$, $`\alpha=1/2`$, $`N=n/4`$, with $`\log N`$ between fixed positive multiples of $S$. For Shannon entropy in nats the minimax mean squared error under the parent's two hard caps has order

```math
 \frac{\log^2 N}{N}\left(1+\frac{d\,2^{-2h/d}}{1+B/n}\right).
```

Each of $n$ users receives an independent sample and answers once with local privacy at every setting. A fixed order and public bit slots give at most $`2^h`$ public paths. The server can adapt its messages to earlier replies. All individual instructions together cost at most $B$ bits per path, including framing. The only common randomness is data independent. The user has its identity, public tape and prefix, own instruction, sample and private coins. No side signal from scheduling, silence, identities of recipients or earlier users' messages is allowed. The bound optimizes the schedule. Replies and computation are free.

## Width via the entropy of a maximizing choice

Freeze all independent common and server tapes. Use the parent's matrices $`C_{t,w,j}=\int vv^\top\,dQ`$ for user $t$, public path $w$ and individual string $j$, with $Q$ the letter-zero row and $v$ the other letter likelihood ratios relative to it minus one. Privacy gives $`\|v\|^2\le d`$. Each user on a fixed public path sees only a single public prefix. This fixes a menu indexed by its private string, irrespective of the number of hidden histories producing the prefix.

Put $`M_{w,u}=I+n^{-1}\sum_t C_{t,w,u_t}`$ for each legal assignment $u$. Include all assignments possible for the protocol independent of the unknown distribution. For a nonempty public path class let $`K_w`$ be the convex hull of the centered ellipsoids $`M_{w,u}^{1/2}B_2^d`$. It contains the Euclidean unit ball. Its support squared is

```math
 H_w(z)^2=\|z\|^2+\frac1n\max_u\sum_t z^\top C_{t,w,u_t}z .
```

Draw a standard Gaussian $Z$ for this geometric calculation only. Take one jointly maximizing assignment $`J(Z)`$ with a fixed tie rule. For a fixed individual string define $`X_j=Z^\top C_{t,w,j}Z/(4d)`$. Jensen inside the channel integral and the Gaussian square moment give $`\mathbb E e^{X_j}\le\sqrt2`$. On the selection event $`J_t=j`$ of positive probability $`p_j`$, another Jensen bound gives

```math
 \mathbb E[X_j\mid J_t=j]\le \log(\sqrt2/p_j).
```

Averaging costs $`\log\sqrt2+H(J_t)`$ in nats. For an independent check on the private allocation price, describe a string of length $l$ by its length in unary with terminator followed by its bits. The description is only for bounding entropy. The weights $`2^{-2l-1}`$ sum to at most one over the menu since each length has at most $`2^l`$ possibilities. Relative entropy, or the tangent bound for log, gives

```math
 H(J_t)\le (1+2\mathbb E|J_t|)\ln2 .
```

All these choices depend on the same Gaussian. The hard bound on their total length holds pointwise. Thus, writing $`b=B/n`$,

```math
 \mathbb E H_w(Z)^2\le d+4d(3/2+2b)\ln2\le 9d(1+b).
```

This covers both extremely unequal allocations and restrictions coupling the users' choices. A bound on expected expenditure under the actual experiment alone would not justify the charge on Gaussian maximizers.

By [Aubrun and Szarek v2, §2.1](https://arxiv.org/pdf/quant-ph/0503221v2#page=5) the volume radius is at most the average support over uniform unit directions. Their convention uses support, with no additional diameter factor. Radial independence and the second moment above give radius at most $`3\sqrt{1+b}`$. The ball volume to power $`1/d`$ is at most $`\sqrt{2\pi e/d}`$ by integrating the Gaussian density at precision $d$. This yields $`\mathrm{vol}(K_w)^{1/d}\le16\sqrt{(1+b)/d}`$.

## Which probability space pays the selection

Draw $g$ uniformly in $`[1/8,1/4]^d`$ independently of the frozen tapes. For $`q_*=\min_{w,u}g^\top M_{w,u}^{-1}g`$, the event $`q_*\le t`$ places $g$ in some $`\sqrt t K_w`$. Counting public paths once gives

```math
 \Pr(q_*\le t)\le 2^h\left(128\sqrt{t(1+b)/d}\right)^d\le 2^{-d},\qquad t=2^{-16}d\,2^{-2h/d}/(1+b).
```

This uses the original cube density. Conditioning that density on the selected public path could destroy the bound. Every matrix has trace at most $`2d`$, hence $`q_*\ge1/128`$ everywhere.

For the score reduction use the [serial argument](j20-timing-serial-broadcast.md) `de60d37ac`. At fixed replies all selected messages are fixed and the realized direction $`a=M^{-1}g/\sqrt{g^\top M^{-1}g}`$ does not vary with the perturbation parameter $`\theta`$. A reference experiment uses the same server and the zero-letter channel at every realized setting. Thus the likelihood ratio is the product of the actual reply densities $`r_t`$ relative to these channels. Deterministic choices of messages add no score at fixed replies. The centered matrices

```math
 D_t=v_tv_t^\top-\mathbb E[v_tv_t^\top\mid\text{past},g,\theta]
```

are martingale differences before conditioning on future selections, since the channel is fixed before the fresh sample. Entrywise variances at most one imply $`\mathbb E\|n^{-1}\sum_t D_t\|_F^2\le d^2/n`$. The predictable terms are bounded above by $`2C_{t,w,u_t}`$ on the actual path. Now apply $`\|a\|\le1`$, $`a^\top Ma=1`$ and $`r_t\ge1/2`$. The expected directional negative log Hessian of the responses is at most $`8+4d/\sqrt n`$ even with the selected direction. No simultaneous high-probability assertion over paths is used.

Thus the serial prior and integration by parts apply with the same trace contribution ten and uniform gradient approximation on the scale $`F=\sqrt n H(p)/\log N`$. The first moment of the error against the directional score is at least $`\sqrt{q_*}/2`$, the score second moment at most 22. The lower risk $`q_*/88`$ at fixed $g$ integrates over the same prior for every frozen tape. This is the step beyond the usual sequential Fisher chain in [Barnes, Chen and Özgür v1, (9)](https://arxiv.org/pdf/2005.10783v1#page=10), since the final direction depends on future replies. Returning to the original scale costs $`\log^2 N/n`$, equivalent to the stated baseline.

## Achievability and both budgets

Use the checked pilot and corrections in `86b2e5e57`. For $`B\lt n`$ the public-only bound suffices within a factor two. Otherwise broadcast midpoint bins for $`c_i-c_0`$ over $`[-2D,2D]`$ with $`k=\lfloor h/d\rfloor`$ bits per nonzero letter and $`|c_i|\le D=O(\log N)`$. The residuals satisfy $`|e_i|\le L=2D\,2^{-k}`$, including outer endpoints by a fixed tie rule. The common query of the midpoints from $`\lfloor n/20\rfloor`$ fresh users has conditional variance $`O(D^2/N)`$ after scaling. Use the independent rounding of [individual instructions](j20-timing-entropy-unicast.md) `af72575de` on the residual alone. Assign $d$ private bits each to $`m=\min(\lfloor B/d\rfloor,\lfloor n/20\rfloor)`$ other fresh users. The total fits the reserved group, and $`md\le B`$. Since $`n/d`$ grows, $m$ is bounded below by a positive constant times $`\min(n,B/d)`$.

The private reply has mean $`\alpha Z_i/4`$ on letter $i$, where $`Z_0=0`$ and $`\mathbb E[Z_i\mid\text{pilot}]=e_i/L`$. The two query groups have response means of modulus at most $`1/8`$, giving privacy by the probability ratio $`9/7`$. Given the pilot, averaging the rescaled private signs is unbiased for the residual linear term, with variance bounded by $`16 L^2/(m\alpha^2)`$. The crucial independence is across fresh instructions. At a deterministic nonzero letter with zero residual, copying a single random instruction makes the unscaled reply average variance $`1/m+(1-1/m)/64`$ instead of $`1/m`$. The actual scheme resamples every instruction. The private variance relative to $`D^2/N`$ is consequently $`O(2^{-2h/d}\max(1,d/b))`$, bounded by a constant times the target factor for $`b\ge1`$. The pilot correction and both terms combine by the triangle inequality in root mean square.

Full-rate risk is equivalent to bounded $`d2^{-2h/d}/(1+b)`$, giving (2). At $`k=\lfloor\sqrt{\log_2 d}\rfloor`$, $`h=dk`$ and $`B=\lceil nd/4^k\rceil`$, the joint excess factor is at most one. Individually the excess factors grow like $`d/4^k`$ and $`4^k`$. The two budgets separately are little-oh of $`S\log S`$ and $`nS`$ respectively.

## Verification

[Python](j20-check-hybrid-downlink.py) checks a four-user adaptive experiment with one public bit, three individual bits and 45 exact input distributions giving 270 path groups. Conditioning on the final assignment biases the matrix differences in this example. Before that selection their summed variance equals the sum of predictable variances exactly. The script also checks the score identity and four shared-rounding controls. [Lean](j20-check-hybrid-downlink.lean) verifies the finite entropy price and selection inequality at trust zero with Lean 4.19.0 using only propositional extensionality, classical choice and quotient soundness. Parent controls replayed. Prior and pilot inputs are reused. Geometry, general adaptive experiment and asymptotic claims remain hand proofs. No expected-length hybrid result or priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-hybrid-downlink.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-hybrid-downlink.lean)
```
