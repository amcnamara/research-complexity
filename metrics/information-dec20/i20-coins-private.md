# A converse by adding reveals at random

**COINS · i20-coins-private · seat 2 · 20 December 2026.** Intermediate result following [the shared seed threshold](i20-coins-seed.md) at `c0203273c` and [the first four-label bounds](i20-coins-four.md) at `e6d0c875a`.

For four labels and independent erasures of probability $`2/3`$ seen only at the decoder, **the private rate exceeds 0.58631 bits per letter**. The earlier lower bound was approximately 0.357619. The upper bound remains $`\tfrac23\log_2(4/3)+1/3\approx0.610025`$. No shared seed is available. Alice sees the input word and sends one fixed-length message. Both parties can randomize privately. The target is uniform over words differing everywhere from the input. Only the report marginal is scored, in TV maximized over inputs after averaging masks and coins.

## A family of additional observations

Let $`r=1/3`$ be the reveal probability, $`q=1-r`$, $`\ell=\log_2 3`$, $`\lambda=\ell-1`$ and $`d=2-\ell`$. Use binary entropy $h$ in bits. Take uniform input $X$, message $J$ and report $Z$. Write $`R=n^{-1}\log_2|\mathcal J|`$ and $`j=H(J\mid X)/n`$. If worst-input error vanishes then $`H(Z\mid X,J)/n\ge\ell-j-o(1)`$ by coupling to the target, since one disagreement costs at most $`2n`$ bits beyond its indicator.

For any $`r\le t\lt1`$ draw an extended reveal set $T$ by including each site independently with probability $t$. Retain each member independently with probability $`r/t`$ to give the actual reveal set $A$. The decoder sees only $A$ and $`X_A`$ besides the message. Equivalently the analyst adds reveals to the original mask independently of everything else given $A$. Thus

```math
H(Z\mid X,J)/n\le h(r)-t h(r/t)+H(Z\mid X,J,T)/n.
```

Indeed $`I(Z;T\mid X,J)\le I(A;T\mid X,J)=n(h(r)-t h(r/t))`$. The report and original mask may be arbitrarily dependent.

For a site $i$ let $`U_i=(J,T\setminus\{i\},X_{T\setminus\{i\}})`$ and $`F(t)=n^{-1}\sum_i H(X_i\mid U_i)`$. The membership of $i$ in $T$ is independent of $`(X,U_i)`$. The chain rule at the original reveal density gives

```math
R\ge j+2q-\int_r^1 F(t)\,dt. \qquad (1)
```

To see this, assign independent uniform arrival times in the unit interval and let $A$ be the sites arriving by $r$. Reveal all remaining inputs in time order after observing $`J,A,X_A`$. The times are independent of the input and message, so specifying the times given $A$ costs no input entropy. Conditional on the time $t$ of site $i$, the preceding sites form a Bernoulli set of density $t$ on the other sites. The mean chain sum is $`n\int_r^1 F(t)\,dt=H(X\mid J,A,X_A)`$. Subtract from $`H(X\mid A,X_A)=2qn`$ and use $`H(J\mid X,A)=nj`$.

## How a large input support limits output entropy

Define

```math
a(t)=(1-t)\ell-h(r)+t h(r/t),\qquad b(t)=\begin{cases}a(t)&t\le1/2,\\ 1/3&t\gt1/2,\end{cases} \qquad z(t)=b(t)-a(t),\qquad w(t)=1-t+z(t).
```

Here $`z\ge0`$ as $a$ has maximum $`1/3`$ at $`1/2`$. We will prove

```math
\lambda(b(t)-j)\le w(t)(\ell-F(t))+o(1) \qquad (2)
```

with uniform slack.

Fix $`U_i`$. Let $P$ be the conditional input letter law. If the site is actually erased, the decoder's output law $V$ is independent of the input letter in this conditioning. Indeed the decoder gets just a random thinning of the other known letters, the message and independent coins. This law is the same whether the site lies outside $T$ or lies inside and is then removed. If actually revealed, denote the output law given the input letter $x$ by $`L_x`$.

Write $`u=r/t`$. An upper bound for the conditional contribution of this site to $`H(Z\mid X,J,T)`$, after dropping all input information except the letter and $`U_i`$, is

```math
G=(1-t)H(V)+t\sum_x P(x) H((1-u)V+u L_x).
```

When the collision probability is zero, $P$ and $V$ have disjoint supports and $`L_x`$ avoids $x$ for every $x$ with positive mass. Write $`k=|\mathrm{supp}\,P|`$. We claim

```math
\lambda(G-t\ell+z)\le w(\ell-H(P)).
```

- For $`k=3`$, $V$ is a point mass. If $`t\le1/2`$, use $`G\le t\ell`$. If $`t\gt1/2`$, the inside mixture still places at least $`1-u\gt1/3`$ on that letter. On three valid letters its entropy is at most $`h(u)+u`$, attained by splitting the remaining mass equally. Hence $`G\le t h(r/t)+r=t\ell-z`$.
- For $`k=2`$, $`H(P)\le1`$ and $`H(V)\le1`$. Thus $`G-t\ell+z\le w`$.
- For $`k=1`$, $`H(P)=0`$ and $`G-t\ell+z\le(1-t)\ell+z`$. Multiply by $`\lambda\lt1`$.

These bounds extend uniformly with vanishing slack when the conditional collision probability $`qP\cdot V+r\sum_x P(x)L_x(x)`$ vanishes, by continuity and compactness of all the finite probability simplices and $`t\in[r,1]`$. The expression for collision is averaged over membership in $T$. Its mean over $`U_i`$ is at most the worst-input TV error. Split at the square root of that error and use boundedness on the exceptional cases. Average over sites, use subadditivity and the extension information cost. Since $`h(r)-t h(r/t)+t\ell-z=\ell-b`$, this proves (2).

## Integrating the bounds

The width $w$ decreases from $`2/3`$ to $`1/3`$. Indeed $`a'(t)=-\ell-\log_2(1-r/t)`$ and $`a'(t)\ge-1`$. The function $b$ is positive and nondecreasing. Substituting (2) in (1) gives

```math
R\ge qd+\int_r^1\frac{\lambda b(t)}{w(t)}\,dt+ j\left(1-\int_r^1\frac{\lambda}{w(t)}\,dt\right)-o(1).
```

Both integrands are increasing. The [integer check](i20-coins-private.py) uses left endpoints for the first integral and right endpoints for the second, in steps of $`1/60000`$. It certifies the constant term above 0.58631 and the second integral below 0.950036. Thus charging the randomized part of the message leaves a nonnegative term. For logarithms the check removes powers of two, then bounds the natural log of a mantissa $`v\in[1,2]`$ by 21 terms of the odd power series in $`(v-1)/(v+1)`$ with a geometric tail and explicit integer rounding.

## Evidence and scope

[Lean](i20-coins-private.lean) verifies `PrivateReveal.gain` for the three support cases given their entropy bounds, and `PrivateReveal.encoderCharge` for the final sign. Both use `propext`, `Classical.choice` and `Quot.sound`. The entropy argument and integration are handwritten. No coding theorem is used in the converse. The upper bound still uses [soft covering for a paid menu](i20-coins-four.md#upper-bound-by-randomizing-the-table-index). [Joint synthesis](i20-synth.md) would impose an extra constraint. Literature priority is unclaimed.

```sh
python3.13 -B metrics/information-dec20/i20-coins-private.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-private.lean)
```

The pointwise bounds treat the extremal response laws at different densities independently. Testing whether they can arise from one decoder is the next step toward the exact private rate.
