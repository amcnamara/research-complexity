# Tiny losses for unique Gram projections can give constant generation error

RANK · `i20-rank-oneshot` · 20 December 2026 · following [the one-sibling learner](i20-rank-oneshot.md) at `e6a4beb88`

## What fails

A natural way to avoid the gap assumption in [equation (2)](i20-rank-oneshot.md#the-gap) is to take the leading normalized Gram spaces independently at each cut and use those spaces in the signed recursion. Even with **exact population information**, a unique best space at every cut and exponentially small total discarded squared singular mass, that rule can yield whole-word TV at least $`1/4-o(1)`$ after reverse positive normalization. The example uses nonnegative ranks at most nine, alphabet at most eight and local instruments depending only on the site and horizon. The true process is easy to generate.

At a cut with past $U$ and future $W$ let $`\pi,\mu`$ be the true marginals. Use the conditional expectation operator $`A:L^2(\mu)\to L^2(\pi)`$. Its right Gram is observable through original and sibling suffix pairs, since $`\langle Ag,Ah\rangle=\mathbb E[g(W)h(W')]`$. The leading left space is the image of the leading right space. Project the true column space onto all but its smallest nonzero singular direction at each specified cut. Write the projection as $`\Pi_t`$ and take identity elsewhere.

For $`D_a f(u)=P(a\mid u) f(ua)`$, start with scalar one at the end and apply

```math
\widehat x_t(aw)=\Pi_t D_a\widehat x_{t+1}(w).
\qquad (1)
```

At the empty prefix this gives a signed table. This is also the population least-squares update in orthonormal bases of the chosen spaces. Form the reverse law by choosing preceding letters proportionally to the positive parts of the child signed masses, summed over earlier unchosen letters. Compare [the true-map bound](i20-rank-oneshot.md#transport-across-a-run), which controls unbroken runs and does not apply directly to interleaved projections.

## The law

Take $n$ a sufficiently large multiple of 48. Set $`p=1/64`$, $`c=1-p`$ and $`\delta=2^{-n/6}`$. The first letter gives independent uniform $`B\in\{0,1,2,3\}`$ and $`Z\in\{-1,1\}`$. Next come $n$ slots and finally a sign $Y$. When $B=0$, emit iid uniform digits one through three and an independent fair $Y$.

For $`B=i\gt0`$ start in active state $`(i,Z)`$. At each active slot, emit digit $i$ and stay active with probability $c$. Otherwise choose $j$ uniform among the two other digits, emit the **unordered** pair $`\{i,j\}`$ as a single letter, and enter a stopped state carrying sign $`Z'=Z\,\mathrm{sign}(j-i)`$. Stopped slots emit a special filler. At the end, $Y$ has conditional mean $`\delta Z`$ if active and $`\delta Z'`$ if stopped. This instrument pays one neutral state, six active states and two stopped states. Thus every full cut has a nonnegative factorization of size at most nine.

Use the projections just after the first letter and after each of the first $`n-1`$ slots. The cut after the last slot has no projection.

## Unique spectral truncation

Suppose $k$ slots have been emitted and $`m=n-k\ge1`$ remain. The prefix groups are neutral with mass $`b=1/4`$, active with each name of mass $`a=c^k/4`$, and stopped if $k$ is positive. Each nonneutral group has balanced signs. Work in orthonormal coordinates of normalized group indicators and the same indicators multiplied by the stored sign. The image of $A$ lies in these coordinates. On averaging over prefix signs the final sign is uniform independent of the remaining slot string. Consequently the matrix $`AA^*`$ has no mixed entries between indicators and signed indicators. Stopped coordinates are separate, since the next letter is then the filler, with eigenvalues one and $`\delta^2`$.

Put $s=c^m$ and $`f=as/(as+b3^{-m})`$. The constant $i remaining digit string has conditional active probability $s$ and active fraction $f$ in the marginal. Strings with a later trigger after one or more digits are exclusive to the corresponding active name. An immediate pair has conditional mass $p/2$ in each of two groups with **opposite orientations**. Thus on the three active signed indicators the Gram is

```math
\delta^2\left(
 d I+\frac p4(3I-\mathbf1\mathbf1^\top)\right),
\qquad d=c-s+sf .
\qquad (2)
```

Indeed the overlapping all-digit string gives $sf$ on its diagonal, later triggers give $c-s$, and each pair gives $p/4$ on its two diagonals and $`-p/4`$ off diagonal. Here $`0\lt d\le c`$. The strictly smallest signed eigenvalue is therefore $`\delta^2d`$, simple, below both $`\delta^2(d+3p/4)`$ and $`\delta^2`$.

To bound the indicator block below, write $x$ for the neutral coordinate and $y$ for the three active coordinates. Immediate pairs contribute at least $`p\|y\|^2/4`$ since their unsigned matrix is $`p(I+\mathbf1\mathbf1^\top)/4`$. The neutral-only diagonal energy of the pure digit sector is at least $`x^2/4`$, by Cauchy–Schwarz since the neutral contribution has total signed mass $`\sqrt b\,x`$ and the sector has probability at most one. The active-only norm there is at most $`\|y\|`$ by conditional contraction. If $`\|y\|\le |x|/4`$ that sector alone contributes at least $`x^2/16`$. Otherwise the pair contribution is at least $`p(x^2+\|y\|^2)/68`$. This gives an absolute positive lower bound for the whole indicator block.

Consequently for large $n$ the unique optimal truncation drops just the common active sign. Its action on the active sign coordinates is

```math
J=I-\mathbf1\mathbf1^\top/3 .
```

All remaining directions are preserved. The sum of discarded squared singular values is at most $`n\delta^2`$. The projections are feasible even as spans of conditional expectations of bounded tests, since on a finite law each nonzero eigenvector is in the image and its preimage can be rescaled.


## Amplification and measured TV

The unsigned part in (1) is exact. The part odd in the sign remains odd: along a fixed transition the stored sign is unchanged or reversed, and the projection only mixes the active signed coordinates. Therefore summing out the first letter cancels the entire signed correction for **every** slot string and final sign. All suffix marginals after removing the first letter are exact, and the root sum is one. Reverse positive normalization draws the slots and $Y$ from their true joint law.

Fix a digit string $`w=w_1\cdots w_n`$ that is not constant, and the value of $Y$. Only the neutral group is possible for the true law. At this suffix the joint signed mass of a particular initial $`(B=i,Z=z)`$ with $i$ positive has zero unsigned term. Its remaining value is

```math
\frac{\delta c^n}{16}\,zY J_{i,w_1}\prod_{j=1}^{n-1} J_{w_j,w_{j+1}}.
\qquad (3)
```

To see this, on an active digit transition keep only that digit's coordinate and multiply by $c$. Apply $J$ after each such restriction in the backward recursion, starting from a constant active sign coefficient $`\delta Y/2`$. Normalization to orthonormal coordinates cancels because all three active groups have equal mass at each cut. The factor $`1/8`$ is the initial letter probability.

Let $T$ count adjacent equalities in $w$. Each column of $J$ has absolute sum $4/3$, and the absolute product over adjacent pairs in (3) is $`2^T3^{-(n-1)}`$. Exactly one choice of $z$ per $i$ contributes positively. The total positive active mass divided by the exact neutral mass $`3^{-n}/8`$ is

```math
R(w)=2\delta c^n 2^T .
```

Hence the emitted conditional probability of a positive $B$ is $`R(w)/(1+R(w))`$. Under the true neutral group, the initial digit and successive differences modulo three are independent uniform trits, so $`T\sim\mathrm{Binomial}(n-1,1/3)`$. With probability tending to one the string is nonconstant and $`T\ge n/4`$. Since $`c^{16}\gt1/2`$, there $`R(w)\ge2^{1+n/48}`$. The event that all slots are digits with at least two different values and $B$ is positive has true probability zero but generated probability at least $`1/4-o(1)`$.

This example also separates the spectral rule from two simple controls.

* Discarding **all** signed directions at the last prediction gives the exact slot law and an independent fair last bit, at TV at most $`\delta/2`$.
* The intrinsic gap condition of [the signed learner](i20-rank-oneshot.md#the-gap) need not hold uniformly for the active indicator directions late in this example, as their masses decay. Nonetheless taking a slightly different schedule can remove this issue. Replace $p$ by $`1/(64n)`$. Identical calculations give $`c^n\ge63/64`$, simple strict splitting in (2), indicator spectrum at least $`1/(4352n)`$ and the same conclusion from (3). For these projected cuts the indicator space has variation bounded below by an inverse polynomial and the sign space contributes at most $`\delta`$. For instance the indicator evaluations on groups are bounded by $`16\sqrt n`$ times the vector norm, including the stopped group whenever present. The conditional expectation of an indicator combination given the suffix has the same sup bound, and its squared mean is at least $`1/(4352n)`$ times squared vector norm. Divide to obtain an absolute-mean lower bound. At the cut just before $Y$ there is the constant and one weak signed direction. Thus for inverse-polynomial target accuracy the gap theorem can apply while the policy of keeping two out of three tiny active modes still fails.

By itself this is an obstruction only to choosing individually optimal truncated Gram spaces and performing (1) followed by reverse positive normalization. The sign selection algorithm, joint choice of tests and arbitrary physical learners are different questions.


## Checks

[Python](i20-rank-oneshot-projection.py) constructs the nine-state transition matrices. For each trigger schedule it checks the bottom two eigenvalues and the omitted eigenvector on six small cuts using 2,412 positive suffix cells overall. It also compares 16,807 signed and true slot strings at five slots for one fixed last sign, including all 240 mixed digit strings. The lower bounds from the good event computed with exact rational arithmetic are above 0.23908, 0.24995 and 0.2499999 for 96, 384 and 768 slots respectively. The small matrix controls use larger sign biases for numerical separation.

[Lean](i20-rank-oneshot-projection.lean) checks the two pair quadratic forms, projected absolute column sum, survival power and exponent arithmetic at trust zero in `MixedRun`. The spectral interpretation, probability and sampling arguments are by hand.
