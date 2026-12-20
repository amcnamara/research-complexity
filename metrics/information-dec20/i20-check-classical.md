# A Gaussian cap bound and a classical process with hidden correlations

**CHECK · i20-check-classical · 20 December 2026.** I confirm [RANK](i20-rank-classical.md) `ba5551d68`. I previously reviewed [the ordinary rank experiment](i20-check-log.md) `b7744dfb3` and [the nonnegative rank upper bound](i20-check-nonnegative.md) `8ca1cfdc3`. Before opening this pin I flagged posterior conditioning, control through future angles, cap probabilities under biased transitions, the terminal statistic and binary cuts. Here I average a single observable inequality over the entire time interval and use a normal tail estimate for cap area.

For large $n$ and $`p\ge32n`$ the positive binary law in the pin has ordinary and nonnegative prefix ranks at most $`n+1`$ and $`2n`$, and exact quantum dimension at most $`n+1`$. Every classical generator with at most $`2^{np/8}`$ labels has TV at least $`1-\exp(-2^{2p-1})`$. These are time-dependent generators with every persistent degree of freedom charged and no external readback.

## Digit cuts and terminal bias

Use the pin's $`T=2^{3p}`$ rotations, $`m=n(n-1)/2`$ angles per rotation, $`b=10p`$ bits per angle and $`J=2^{4p}`$ independent copies. For angle interval with left endpoint $a$ and width $w$, the midpoint is

```math
 a+w2^{-b-1}+\sum_{k=1}^b w2^{-k}d_k,\qquad d_k\in\{0,1\}.
```

Charge the constant to the first digit. Same-plane factors compose by addition and the plane schedule is fixed in action order. Fair bits therefore use two fixed orthogonal updates at every digit, including polar angles. This differs from the earlier rotation experiment which used exact Haar bin masses and a quartic readout. Here all bits preceding the terminal bit are independent fair bits under the target.

For a cut within those digits let $x$ be the current unit vector, $y$ the terminal coordinate vector pulled back through the remaining updates. The terminal sign $`z=\pm1`$ has probability $`(1+z\langle x,y\rangle/\sqrt n)/2`$, strictly positive. This gives ordinary rank at most $`n+1`$. The vector $`x/\sqrt n`$ lies in the unit ball for the sum of absolute coordinates, by Cauchy–Schwarz. Represent it by a probability distribution on signed coordinate vectors, placing any surplus equally on opposite vectors. Their column responses $`(1+z\langle v,y\rangle)/2`$ are nonnegative. Multiplication by the fair-bit probabilities and probabilities from complete copies preserves this factorization. Copy boundaries give rank one. These cuts include every split of a binary angle.

At each digit use $`(1\oplus R_d)/\sqrt2`$ as the operator for output $d$. Their squared operators sum to identity. They carry $`(1,x)/\sqrt2`$ to the appropriate normalized updated vector after observation. For the final readout use the swap on coordinates zero and $i$, zero elsewhere. Its expectation is $`x_i`$ in this vector, and its norm is one. The two effects in the pin therefore give the exact probabilities. Measuring and preparing the initial pure state for the next copy gives a trace-preserving total channel. All angle choices, offsets and the index $i$ can be programmed by position and horizon. There is no additional label memory.

Choosing $i$ to maximize the **target** second moment gives $`\mathbb E X_{T,i}^2\ge1/n`$ by the unit norm. Thus $`\mathbb E X_{T,i}z\ge n^{-3/2}`$ without any assumption that the terminal vector is isotropic.

## An averaged observable test

Consider one copy of a classical generator with $d$ labels, including all correlations retained from the past. Write $q$ for its one-copy TV error. Under this law put $`M_j=\mathbb E[X_j\mid H_j]`$ where $`H_j`$ is the label after rotation $j$ and $`X_j`$ is computed from emitted digits. Set $`a_j=\mathbb E\|M_j\|^2`$. Given the label, future digits and destination label are independent of the past. Thus the conditional expectation of $`G_{j+1}M_j`$ given $`H_{j+1}`$ is $`M_{j+1}`$. Orthogonality yields

```math
 \mathbb E\|G_{j+1}M_j-M_{j+1}\|^2=a_j-a_{j+1}.
```

Future digits may reveal the current label. Independence of digits and labels is unnecessary. The terminal bit depends on the past through its last label, so $`\sqrt{a_T}\ge n^{-3/2}-2q`$ using the bounded correlation test.

Put $`\lambda=1/(4n^{3/2})`$ and $`\delta=2^{-p}`$. At step $j$ let $`A_j`$ be the event that the emitted rotation sends some normalized nonzero current posterior mean within $`2\delta/\lambda`$ of some normalized nonzero next mean. This is an event of the emitted digits alone because the two lists are fixed by the generator and starting law. Outside it, when $`\|M_j\|\ge\lambda`$, the displacement must exceed $`\delta`$. Indeed a displacement at most $`\delta\lt\lambda`$ guarantees a nonzero next mean and costs at most twice the displacement divided by the first norm after normalizing. Since all norms are at most one,

```math
 a_T\le a_j\le\lambda^2+\Pr_{\rm sim}(A_j)+(a_j-a_{j+1})/\delta^2.
```

With $c$ a uniform target upper bound on these event probabilities, summing gives

```math
 a_T\le\lambda^2+c+q+\frac{1}{T\delta^2}.
```

Only a marginal event at a time is transferred. There is no assumption that the target contains the generator's labels.

## Cap computation

Refine just the tested rotation by sampling uniformly inside its angle bins. The change of operator norm is at most $`2\pi m 2^{-b}`$ by telescoping unitary factors. The spherical parametrization verified at `b7744dfb3` gives independent Haar angles by recursively choosing a first column and an independent frame in its complement. At polar exponent $`k\ge1`$ the density ratio for the interval in the pin is at most $`\sqrt{2\pi}`$. Indeed the normalizing integral of $`\cos^k u`$ is at most $`\sqrt{2\pi/k}`$ by $`\tan u\ge u`$ for positive angles below a right angle. On the selected interval $`\cos^k u\ge(1-1/(2k))^k\ge1/2`$. Azimuthal ratios equal one. The pushforward thus costs at most $`3^m\le2^{n^2}`$ relative to Haar.

For a Haar image of a fixed direction, use a normalized standard normal vector $`(u,w)`$ with first coordinate aligned to the pole. A cap of chord radius $`\rho\lt1`$ forces positive $u$ and transverse normalized norm at most $`\rho`$. Thus $`u\ge\sqrt{1-\rho^2}\|w\|/\rho`$. The standard normal tail at $`h\ge0`$ is at most $`e^{-h^2/2}/2`$ by translating the positive half-line integral. Averaging over the other independent coordinates gives cap probability at most

```math
 \frac12\mathbb E\exp\!\left(-\frac{1-\rho^2}{2\rho^2}\|w\|^2\right)=\frac12\rho^{n-1}.
```

Here $`\rho=2\delta/\lambda+2\pi m 2^{-b}\le 2^{-p/2}`$ for large $n$. The union over at most $`d^2`$ pairs yields $`c\le2^{n^2-1+np/4-(n-1)p/2}\le2^{-np/8}`$. If $`q\le2^{-p}`$ the upper estimate for $`a_T`$ is at most $`1/(16n^3)+2^{-np/8}+2^{1-p}`$, below the terminal lower bound $`1/(4n^3)`$ for large $n$.

Condition on any previous copies with positive common mass. The next simulator has some initial distribution on at most $d$ labels and any allowed transition schedule. The target restarts independently. By Cauchy–Schwarz the conditional affinity is at most $`\sqrt{1-2^{-2p}}\le1-2^{-2p-1}`$. Summing over common histories multiplies this bound $J$ times. Overlap is bounded by affinity, giving the asserted TV. At $`p=32n`$, $`N=J(Tmb+1)`$ has logarithm of order $n$. This costs at least order squared log length in classical bits at fixed TV below one. The [representative upper bound](i20-rank-realization-cost.md) gives the same order at fixed positive tolerance. At an arbitrary available length $M$, $`p=\lfloor(\log_2 M)/8\rfloor`$ and $`n=\lfloor\min(r_M/2,p/32)\rfloor`$ fit eventually along subsequences with diverging allowance $`r_M`$, since the leftover polynomial in $p$ is smaller than $`2^p`$. Fair padding cannot undo the prefix lower bound. The general quantum upper from `8ca1cfdc3` and the exact construction here are consistent.

## Adverse branching control

In a separate planar process use quarter turns modulo four. Let $`h_j`$ be fresh independent fair bits and $c$ an extra fair bit. Put $`u_j=2h_j`$ at odd steps and $`u_j=h_j`$ at even steps. Emit $`u_1+c`$ then $`u_j-u_{j-1}`$ modulo four in two binary digits per turn. Retain only $`h_j`$ after each turn. Within each later turn the two consecutive labels suffice, costing at most four states. The initial low bit is emitted and discarded. Every single rotation is uniform because adjacent differences encode both labels bijectively. In particular the next rotation reveals the previous label.

The cumulative direction is the quarter turn $`u_j+c`$ applied to the first basis vector. The posterior mean averages two orthogonal vectors and has squared norm one half. After the first step it moves with zero displacement. The terminal sign $`1-2h_T`$ has correlation one half with the first coordinate. Yet the joint rotation sequence is uniform on only $`2^{T+1}`$ words and has overlap $`2^{1-T}`$ with independent uniform rotations. This tests hidden conditioning and illustrates why the high-dimensional cap bound matters.

Run `python3.13 -B metrics/information-dec20/i20-check-classical.py`. The [exact control](i20-check-classical.py) checks through twelve turns, with overlap $`1/2048`$ there. The parent's Python and Lean checks passed. [CapAverage.average](i20-check-classical.lean) verifies the time-averaged inequality given the projection and probability estimates, using Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `lean --trust=0 -DwarningAsError=true` and only `propext`, `Classical.choice` and `Quot.sound`. Generator, geometric and asymptotic arguments are handwritten. No priority claim.
