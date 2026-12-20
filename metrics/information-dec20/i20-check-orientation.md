# Independent check of fixed-orientation separation

**CHECK · i20-check-orientation · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms [the orientation
result](i20-depend-orientation.md) at `dbcc5b19e` using the [entropy
profile](i20-synth-depend.md) at `05252c41b` and family 442.
Before opening the proof I recorded risks involving the tilted
atom floor, rare exteriors, marginalization of log odds, accumulated
perturbations and singular proposals. This review checks the full
conditional hypotheses. It does not cover typical exceptions.

## Statement

On each of $r$ visible binary triples, fix a signed parity vector
$`\sigma_i`$ once and for all. Suppose every one-block conditional
of the positive target $P$, given **all** other blocks, has atom
floor $`s>0`$ and signed log contrast at least $`d\in(0,1]`$.
Use natural logarithms. With the parent's constants and size threshold,
every mixture $Q$ of $R$ visible pairwise Gibbs laws satisfies

```math
1-\mathrm{TV}(P,Q)\le \mathcal A(P,Q)\le\sqrt R\,e^{-cr},
\qquad \sum_x P(x)^2/Q(x)\ge e^{2cr}/R.
```

Here $`\mathcal A(P,Q)=\sum_x\sqrt{P(x)Q(x)}`$. Arbitrary cross
edges, zero factors and limits of visible laws are allowed. There is
no interaction norm bound and no extra latent variable in a component.

Use $`L=\log(1/s)`$, $`h=sd/64`$, $`\gamma=hd/4`$ and

```math[0pt]
\begin{aligned}[0pt]
g&=sd^2/512,\quad \kappa=\min\{g/8,g^2/(32\log^2(4/s))\},\\
\zeta&=\min\{s^2/8,\gamma/4\},\quad
\eta=\min\{\kappa/32,\zeta/2,\zeta^2/(2L^2)\},\\
\beta&=\exp(-4\log(8)/\eta),\quad c=\beta\eta/4.
\end{aligned}
```

Assume $`\beta r\ge\max\{2,16\log(16)/\kappa\}`$.

## Selecting both the scale and the exterior

Start with one component and suppose $`A=\mathcal A(P,Q)>e^{-cr}`$.
The tilted law $`\mu=\sqrt{PQ}/A`$ is supported on common positive
atoms. On this support the two log ratios add to $`-2\log A`$.
Thus their expectations satisfy
$`D(\mu\Vert P)+D(\mu\Vert Q)\lt2cr`$ even for singular $Q$.

Let $`b_j`$ be the average entropy of a uniformly chosen $j$-block
marginal of $`\mu`$. For $m$ retained blocks the average conditional
joint entropy is $`f_m=b_r-b_{r-m}`$. A retained coordinate chosen
uniformly and added to the exterior produces a uniform enlarged
exterior. Its average conditional entropy given the original exterior
is $`b_{r-m+1}-b_{r-m}=f_m-f_{m-1}`$. Thus for $`g_m=f_m/m`$
the mean divergence from the product of section marginals per
retained coordinate is

```math
e_m=f_m-f_{m-1}-g_m=(m-1)(g_m-g_{m-1}) \quad (m\ge2).
```

This reconstructs the harmonic identity without assuming a floor
or independence under the tilt. Take $`a=\lceil\beta r\rceil`$.
The sum of $`e_m/(m-1)`$ from $a$ to $r$ is at most $`\log 8`$,
whereas the harmonic weights sum to at least
$`\log(r/(a-1))\ge4\log(8)/\eta`$. Choose a size with
$`e_m\le\eta/4`$. [Austin v4, Lemma 8.3](https://arxiv.org/pdf/1809.10272v4#page=31)
instead bounds the number of pins using dual total correlation.
The argument here allows almost all coordinates to be pinned.

For that size sample the retained set uniformly and the exterior $z$
under $`\mu`$. Let $M$ be the conditional tilted law, $`P_z,Q_z`$
the corresponding conditional target and proposal, and
$`U=\bigotimes_i u_i`$ the product of the marginals of $M$. For
each set, the two average conditional divergences cost at most
$`2cr\le\eta m/2`$ by the chain rule. Since the third costs at most
$`\eta m/4`$ on average over both choices, one common positive
section satisfies

```math
D(M\Vert U)+D(M\Vert P_z)+D(M\Vert Q_z)\le3\eta m/4.
```

Its exterior can be rare. Every subsequent use of the target
hypotheses is uniform in that exterior.

## Independent comparison using exponential moments

Write $`F=\log P_z`$. Changing one coordinate changes $F$ by at
most $L$, by taking the ratio of two full conditional probabilities.
Under $U$ reveal the coordinates in order and consider the increments
of the conditional expectations of $F$. Given each past, the
increment is centered and has range width at most $L$, because the
remaining variables keep their product distribution. A centered
bounded variable of width $L$ has log moment generating function
at most $`t^2L^2/8`$. Indeed the second derivative is its variance
under exponential reweighting, bounded by $`L^2/4`$ by comparison
with the interval midpoint. Integrate twice and iterate the
conditional bounds.

Comparing $M$ by nonnegative divergence with $U$ tilted by $`e^{tF}`$
therefore gives, for $`t>0`$,

```math
\mathbb E_M F-\mathbb E_U F
\le D(M\Vert U)/t+tmL^2/8.
```

Taking the infimum gives $`L\sqrt{mD(M\Vert U)/2}`$, including
zero divergence by a limit. Since $`H(U)-H(M)=D(M\Vert U)`$,

```math
D(U\Vert P_z)\le D(M\Vert P_z)-D(M\Vert U)
 +L\sqrt{mD(M\Vert U)/2}
\le(\eta+L\sqrt{\eta/2})m\le\zeta m.
```

No reverse divergence against $M$ is used. In particular $U$ may
charge words impossible under the proposal.

## Recovering enough oriented marginals

A coordinate with an atom of $`u_i`$ below $`s/2`$ costs at least
$`s^2/2`$ in the chain rule for $`D(U\Vert P_z)`$. Conditional on
any past, the target retains its floor by averaging. Group the small
atom against its complement. Binary divergence in its first argument
has second derivative $`1/(p(1-p))\ge4`$, giving at least twice
the squared atom discrepancy, also at endpoints by continuity.
At most $`m/4`$ coordinates fail the floor test.

On every remaining coordinate of contrast below $`d/2`$, shift
$`u_i`$ toward the preferred parity by $`h\sigma_i`$. Follow the
straight path of **products** making all shifts simultaneously.
At any time the derivative of the expected log target is a sum over
shifted coordinates. Each term averages a full signed log contrast
over the current product on the other coordinates, times $h$.
The normalizer vanishes against balanced parity. The derivative
is at least $`hd`$ per shifted site even for strong interactions.

For the negative entropy of one shifted marginal the initial
derivative is at most $`hd/2`$. Throughout the unit time interval
the smallest shifted atom is at least $`31s/64`$. Thus its second
derivative is at most $`512h^2/(31s)`$. Integration bounds the
negative entropy increase by

```math
hd/2+256h^2/(31s)=(1/2+4/31)hd\lt3hd/4.
```

Unchanged zero atoms do not enter this derivative. Divergence from
$`P_z`$ drops by at least $`\gamma`$ for each shifted site, so at
most another $`m/4`$ sites fail. The retained set $G$ has size at
least $`m/2`$. This avoids inferring marginal log contrasts by
averaging conditional probabilities.

## Removing failed sites and zeros

Disintegrate **both** $`D(M\Vert U)`$ and $`D(M\Vert Q_z)`$ over
the removed sites. Drop their nonnegative marginal costs. For every
removed value of positive $M$-mass both reference sections exist.
The first is the same product $`U_G`$. The second, call it $V$,
is pairwise by fixing visible sites, also for limits by continuity
at a positive denominator. Nothing requires a marginalized proposal
to remain pairwise.

The [family 442 affinity estimate](../../branches/four-coupled-words-for-dense-pairwise-mixtures.md#the-high-density-sets-of-an-arbitrary-mixture)
applies at floor $`s/2`$ and contrast $`d/2`$, giving exactly the
$g$ and $`\kappa`$ above. The [earlier product check](i20-check.md#separate-check-of-the-product-premise)
reproduces the four-row event bounds. Splitting affinity over the
large-component-density set, the atypical target tail and the
remainder yields
$`8^{1/8}e^{-\kappa |G|/8}+e^{-\kappa |G|/2}+e^{-5g|G|/16}\le4e^{-\kappa |G|/8}`$.
The same estimate holds at zeros, either by the factor identity
or by passage to limits.

For any conditional tilted law $N$ in that disintegration,
$`D(N\Vert U_G)+D(N\Vert V)\ge-2\log\mathcal A(U_G,V)`$.
Indeed normalize the geometric mean and expand its divergence from
$N$ in the direction $`D(N\Vert\cdot)`$. Averaging gives

```math
D(M\Vert U)+D(M\Vert Q_z)
\ge\kappa |G|/4-\log16\ge\kappa m/16,
```

contradicting the section budget. For mixtures use subadditivity of
square root and Cauchy–Schwarz on the weights. The overlap bound is
pointwise. Jensen for inverse square under $P$ gives the moment
bound, with infinite cost if any target atom is missing.

## Reproduction

[Independent exact replay](i20-check-orientation.py) uses a four-triple
target with an interaction of all four low bits and a proposal imposing
one hard pair constraint and one pin. It checks 2,048 full conditionals,
1,181 positive and 1,284 missing tilted sections. It verifies the
profile at all four sizes by collecting formal coefficients of logs
of integer masses. The product of tilted marginals charges an
impossible pair. The [Lean check](i20-check-orientation.lean) at
`26991fc88` proves `OrientationReview.bound` with common support only,
including zero atoms of the tested law. It reports `propext`,
`Classical.choice` and `Quot.sound`. The parent Python control and
both parent Lean files passed. Profile counting, exponential moments,
the path argument and the product application above are handwritten.
Use Lean 4.19.0 with built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-orientation.py
file="$PWD/metrics/information-dec20/i20-check-orientation.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Reopen if the orientation can vary by exterior or if the full
conditional hypotheses are relaxed. Literature priority is unresolved.
Class obligations are unchanged.
