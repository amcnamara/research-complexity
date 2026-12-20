# One uniform proposal has bounded cost at fixed sign error

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Starting construction](i20-depend-scale.md) at `67cb0bd8e` · [fixed-sign lower bound](i20-depend-orientation.md) at `dbcc5b19e`, [checked](i20-check-orientation.md) at `08ed8bf3b`. This proof sharpens both the normalization and collision estimates. Author derivation with partial formal checks. Priority and independent review of the new result remain open. Class obligations are unchanged.

## Answer and quantifiers

Use $r$ binary triples. Every full conditional must have atom floor $`s=1/28`$ and absolute alternating log odds at least $`d=\log(25/16)`$, including at ties. Fix preferred orientations in advance, called even after relabeling. The probability under the target that **any** exterior at the sampled word gives the wrong sign must be at most $`e^{-t}`$. Logs are natural.

For any fixed error budget $`\delta\in(0,1)`$ take $`t=\log(1/\delta)`$. For all sufficiently large $r$ there are positive targets $P$ satisfying these constraints for which the uniform visible proposal $Q$ has

```math
\sum_x P(x)^2/Q(x)\le\max_x P(x)/Q(x)\le C_0 \delta^{-257}
```

with an absolute constant $`C_0`$. Thus the reverse moment itself stays bounded in unbounded dimension. The displayed constant is large and no cost near one is asserted. There is one proposal with no hidden variables. The target may use an exponentially long list in its definition. No computational constraints or extra interaction bounds are imposed.

More generally, for $`0\le t=o(r)`$ the least **log** reverse moment and least log maximum ratio both have order $`1+t`$. This holds when $Q$ is required to be uniform or allowed to be any one visible pairwise Gibbs component. In particular both costs grow as $`\exp(\Theta(t))`$ when $`1\ll t\ll\log r`$. The earlier $`O(\log r)`$ overhead in the upper bound disappears.

## The same channel, with an optimized center

Recall the [damped channel](i20-depend-scale.md#an-upper-bound-by-damping-the-log-weight). Write $`a=5/3`$, $`b=11/3`$, $`A=\log a`$, $`B=\log b`$. A center letter selects one odd triple. Give each even triple weight $a$, the selected odd triple $b$, and the other three odd triples one. The sum is $`8a`$. For a center word $j$, the raw product log weight of output $x$ is

```math
F_j(x)=(r-n)A+k_j B
```

where $n$ counts odd triples and $`k_j`$ counts matches to the center. Under the normalized raw product row the law of $`F=F_j(X)`$ is the same for all centers. Its independent summands take values $`A,B,0`$ with probabilities $`1/2,11/40,9/40`$. Their mean $`\nu`$ exceeds $A$ by the divergence of one row from uniform.

Choose $u$ to maximize

```math
Z(v)=\mathbb E\exp(-|F-v|/128).
```

A maximum exists by continuity and decay at infinity. The raw variance is at most $r$ since the single-letter range is below two. At least three quarters of the raw mass lies within $`2\sqrt r`$ of $`\nu r`$ by Chebyshev. Cover this interval by at most $`3\sqrt r`$ intervals of length two. One has mass at least $`1/(4\sqrt r)`$, so testing its midpoint shows that $`Z(u)\ge1/(8\sqrt r)`$. Also $`u=\nu r+o(r)`$. Indeed if $`|v-\nu r|\ge\epsilon r`$, then outside the Hoeffding tail of radius $`\epsilon r/2`$ the integrand is at most $`e^{-\epsilon r/256}`$. Such a $v$ cannot maximize for large $r$.

Set $`\phi(f)=f-|f-u|/128`$. The damped sending law $`D_j`$ has weights $`e^{\phi(F_j(x))}`$ and normalizer $`Z_*=(8a)^r Z(u)`$. For $`H=128(t+\log16)`$,

```math
D_j\{|F_j-u|\gt H\}\le e^{-H/128}\frac{Z(u+H)+Z(u-H)}{Z(u)} \le 2e^{-H/128}=e^{-t}/8.
```

On the upper tail, moving the center to $`u+H`$ recovers the factor $`e^{H/128}`$ exactly. On the lower tail use $`u-H`$. This avoids dividing a crude tail probability by a small normalizer.

## Conditioning on the actual output

Take the competition threshold $`y=u-H-4`$. Against any fixed output with $n$ odd triples, a random competing center with independent uniform odd letters has match count $`J\sim\mathrm{Bin}(n,1/4)`$. No averaging over a typical parity count is needed. Since $`y/r\to\nu\gt A`$, the threshold is unreachable unless

```math
n\ge \lambda r,\qquad \lambda=\frac{\nu-A}{2(B-A)}\gt 0
```

for all sufficiently large $r$, by the upper bound $`rA+n(B-A)`$.

Write $`p_k=\Pr(J=k)`$ and $`q_k=\Pr(\mathrm{Bin}(n,11/20)=k)`$. The exact tilt is

```math
p_k e^{(r-n)A+kB-rA}=q_k .
```

In fact $`b/4+3/4=a`$ and $`b/(4a)=11/20`$. The tilted atoms satisfy $`\max_k q_k\le 2/\sqrt n`$. For completeness let $`p=11/20`$. Fourier inversion bounds each atom by

```math
\frac1{2\pi}\int_{-\pi}^{\pi} \big(1-4p(1-p)\sin^2(v/2)\big)^{n/2}\,dv \le \frac1{2\pi}\int_{\mathbb R}e^{-2np(1-p)v^2/\pi^2}\,dv \le 2/\sqrt n,
```

using $`\sin(|v|/2)\ge |v|/\pi`$ on the interval. [Baillon, Cominetti and Vaisman, Theorem 1 and Remark 3, v4](https://arxiv.org/pdf/0806.2350v4#page=5) give sharper atom bounds, which are unnecessary here.

Start summing at the smallest feasible count satisfying $`(r-n)A+kB\ge y`$. Successive inverse tilt factors have ratio $`3/11`$. Therefore for $`C=3/\sqrt\lambda`$,

```math
\Pr\{(r-n)A+JB\ge y\} \le e^{rA-y}\frac{2}{\sqrt n}\frac{11}{8} \le \frac{C}{\sqrt r}e^{rA-y}.
```

If no count qualifies, use probability zero directly. The last bound holds for **every** output and is valid after conditioning on a different center and its damped output. The gain of $`1/\sqrt r`$ over Markov pays for the loss in $`Z(u)`$.

## List, cap and all conditional rows

Use

```math
M=\left\lfloor\frac{\sqrt r}{8C}\,e^{y-rA-t}\right\rfloor, \qquad K=e^{u+H+2}.
```

The unfloored size grows exponentially and $`K\ge a^r`$ eventually. Draw $M$ independent uniform center words. Choose a uniform sending index and an output under its damped law. Require $`|F_j-u|\le H`$ and every other score strictly below $y$. The two failure bounds, using a union bound for the competitors, are each at most $`e^{-t}/8`$. Fix a list with joint failure probability at most $`\epsilon=e^{-t}/4`$.

For $`m=r-n`$ even triples define the output weight by

```math
f(x)=m A+B\min\left\{\max_j k_j,\left\lfloor(\log K-m A)/B\right\rfloor\right\}, \qquad w(x)=e^{\phi(f(x))},\qquad P(x)=w(x)/\sum_z w(z).
```

The [all-exterior check](i20-depend-scale.md#the-target-and-its-conditional-constraints) is independent of $u$ and $M$. Before damping, the conditional row after common scaling has four even weights $a$ and odd weights in $`\{1,b\}`$, including at ties. This follows because the best match count and the rounded cap each change by at most one, with the even completion having the lower cap. With $j$ enhanced odd entries its contrast is $`4\log a-j\log b`$. The correction varies by less than $`1/64`$ across the row, so the contrast changes by at most $`1/16`$. The remaining absolute gap is at least $`\log(1089/625)-1/16\gt d`$ and the floor at least $`(3/64)e^{-1/64}\gt s`$.

Success determines a unique sending index. Changing one triple changes each score by less than two. Thus on the whole one-block neighborhood of a successful output the same center wins and the cap is inactive. Every conditional at the original output has exactly one enhanced odd entry and retains positive contrast.

The function $`\phi`$ is increasing. Consequently $`w\le\sum_j e^{\phi(F_j)}`$ and $`w\le K`$. At successful outputs $w$ equals the damped sending weight. Counting successful pairs without duplication gives

```math
(1-\epsilon)M Z_*\le \sum_{x\text{ successful}}w(x)\le\sum_xw(x)\le MZ_*.
```

The simultaneous true failure probability is at most $`2\epsilon\le e^{-t}`$. Using the bounds on $M$ and $`Z_*`$, and allowing a factor two for the floor in $M$,

```math
\max_x\frac{P(x)}{Q(x)} \le \frac{2K}{M a^r Z(u)} \le 256 C e^{2H+6+t}=C_0 e^{257t}, \qquad C_0=256 C e^6 16^{256}.
```

This upper bound on the full likelihood ratio suffices for the reverse moment as well.

## Lower bounds

For growing $`t=o(r)`$ the [section lower bound](i20-depend-scale.md#lower-bounds) uses only $`t\to\infty`$ to ensure the number of retained blocks $`\lfloor t/(2\log(1/s))\rfloor`$ grows. It gives a log reverse moment at least a constant times $t$ for any one visible pairwise proposal. The condition $`\log r=o(t)`$ in the earlier result came from its construction.

For all $t$, fix any one triple and condition on its exterior. A proposal lacking any target atom has infinite cost. Otherwise each proposal conditional is positive and has zero alternating log odds by pairwise factorization, also for positive limits. Its TV distance from the target conditional is at least $`s d/16`$. Indeed a distance below that would keep all atoms above $`s/2`$ and the sum of eight log discrepancies in absolute value below $d$, by the derivative bound $`2/s`$ and the coordinatewise TV bound. Pinsker and the chain rule give at least $`2(sd/16)^2`$ relative entropy globally. Jensen bounds the log reverse moment below by this divergence. This supplies the constant part of the order, with no asymptotic claim that the displayed upper constant is optimal.

## Checks

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout as in the [previous verification](i20-depend-scale.md#verification-and-prior-steps).

```sh
python3.13 -B metrics/information-dec20/i20-depend-bounded.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-bounded.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Exact checks](i20-depend-bounded.py) cover 34,691 integer thresholds for 259 parity counts including zero, the exact tilt, the atom and tail estimates and raw sender means through 64 blocks. [Lean](i20-depend-bounded.lean) checks the sender tail from the maximizing property and the finite geometric sum from the tilted atom bound. Pinned Lean 4.19.0 passed at trust zero with prebuilt libraries and standard axioms only. The rest, including the Fourier estimate and asymptotics, is handwritten.
