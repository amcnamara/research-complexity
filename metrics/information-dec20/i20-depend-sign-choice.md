# Different designated bits with a bounded average number of guesses

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [One-bit projection](i20-depend-sign-bit.md) at `b7869dd86`, [separate label scales](i20-depend-sign-walsh.md) at `94341c458`. Author argument with partial checks. Independent review and priority open. No class obligation changes.

## Statement

Take the [same target and component assumptions](i20-depend-sign-bit.md#claim-and-model), including the rectangular completion in (1), but allow **a different designated bit in every triple in every label**. Thus the pair of columns with arbitrary dependence may change with the label. The positive target $P$ has a fixed triple conditional floor $`s\gt 0`$, absolute log contrast at least $`d\gt 0`$ everywhere, and vanishing mean disagreement of the signs under conditional resampling at a fixed positive free density. The proposal is $`Q=\sum_{j=1}^K q_j`$ on all the visible bits, where $`q_j`$ includes the mixing weight. The only hidden variable is the label $J$ and sampling randomness is free. Partner assignments may have zero component mass, provided the assumed finite conditional odds formula holds on positive bit exteriors.

Suppose $`1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. Under the joint proposal the word $X$ is observed and the label is guessed in order of decreasing posterior $`q_j(X)/Q(X)`$. If the mean number of guesses until the correct label is bounded, then

```math
\log K=\Omega(r).
```

Indeed the sufficient condition below applies. It includes bounded overlap multiplicity and permits some unbounded multiplicities. The parent result with a common choice of bit needs no guessing assumption.

### Weighted guessing

Give label $j$ cost $`c_j\gt 0`$. At each word choose an ordered list of its positive labels and let $`R_j(x)`$ be the cumulative cost up through $j$. All constants below are fixed independently of the number $r$ of triples. Suppose

```math
\mathbb E_Q R_J(X)\le C,\qquad \sum_{x,j:\ P(x)c_j\ge b q_j(x)}\min(P(x),Q(x))\,\frac{q_j(x)}{Q(x)} \ge\beta\gt 0 \qquad (b\gt 0). \qquad (1)
```

Null fractions contribute zero. The expectation includes the label. Then the same exponential count is necessary. This is a condition on the laws and does not require implementing any guessing procedure.

With unit cost the second condition follows by taking $`b=\beta=a_0/2`$. If at each word of positive $Q$ all positive posteriors are within a fixed factor $D$ of their respective costs, the whole list has cost at most $D$, and (1) holds with $`b=a_0/(2D)`$ and $`\beta=a_0/2`$. For example, equal posteriors on a fixed number $m$ of labels per word allow $`c_j=1/m`$ even for growing $m$.

## Derivation

Assume for contradiction $`\log K=o(r)`$. Use the masks, eligible pins, coarse row $`u_i`$ and signed projection $`\Pi_i`$ in the [one-bit test](i20-depend-sign-bit.md#the-one-bit-projection-test). In particular choose $`n=o(r)`$ tending to infinity slowly relative to the message costs as there, take a uniform free size in $`[n,2n]`$, and test $i$ uniformly among the free sites. Write $Z$ for this choice and the pin assignments. The projection at eligible pins uses the vector

```math
w_i(t)=\pi(t) u_i(t)^{-1/2+iy}
```

for real $y$, and is zero at ineligible pins. The parity $`\pi(t)=(-1)^{|t|}`$ and this vector are invariant under consistent renaming of the three positions, regardless of which one is designated.

### What is true before aggregating the labels

The same argument as [from a mixture to the two premises](i20-depend-sign-bit.md#from-a-mixture-to-the-two-premises) gives vanishing ineligible shared mass and, for each fixed frequency $y$,

```math
\mathbb E_{S,i}\sum_j\|\Pi_i q_j^{1/2+iy}\|_2^2=o(1). \qquad (2)
```

Here $S$ is the free set, norms use counting measure and powers of zero are zero. To verify the change of quantifiers, include the label in the compressed message as in the parent. The label specifies which of the three bits is tested in each coordinate of the table. Each bounded statistic for the information comparison can depend on that choice. In the product of the conditional message and triple marginals, conditional on a message the true row is still $`u_i`$. Thus for the designated bit $A$, partner pair $`D'`$ and estimated probability table $`\widehat M`$,

```math
(A-u_i(1\mid D'))\widehat M(D')
```

still integrates to zero there. In the actual joint law the covariance calculation holds **conditioning also on the label** for the zero residual $`A-q`$, where $q$ is the full probability of the designated bit under the component. When expanding $`(A-u)q`$, one must also control the mean term $`u(q-u)`$ for $`u=u_i(1\mid D')`$. Its expectation agrees with that of $`u(A-u)`$ at the actual law, which vanishes up to $`o(1)`$ by the same product comparison, on coarse rows of floor $`s/2`$. This yields a vanishing mean squared discrepancy of $q$ from $u$ on these rows. The four-entry table comparison applies for each decoded choice of bit, hence the coarse contrast is small as in the parent. Shared floor failure is unchanged. For (2), replace the amplitudes of each positive bit pair **in its own label** by the coarse conditional amplitudes times the complex power of the pair mass. At each letter of the partner pair, cancellation with $`\overline{w_i}`$ uses the designated bit for that label. The summed squared error tends to zero by the probability estimate and uniform continuity at fixed $y$.

### Truncate by total guessing cost

For a positive integer $M$ let $`e_r(M)=\Pr_Q(R_J(X)\gt M)`$ and keep a term at a word only if $`R_j(x)\le M`$. Denote the resulting subweights by $`a_j`$. For every fixed $M$ use

```math
F_{y,M}=\sum_j c_j^{1/2-iy} a_j^{1/2+iy},\qquad \|F_{y,M}\|_2^2\le M
```

by Cauchy–Schwarz, since the retained costs at a word sum to at most $M$. For every fixed triple exterior take the union of labels kept at one or more of the eight letters. Its cost is at most $`8M`$. Apply Cauchy–Schwarz on this union **after projecting**. Thus

```math
\mathbb E_{S,i}\|\Pi_i F_{y,M}\|_2^2 \le 16 M \left(\mathbb E_{S,i}\sum_j\|\Pi_i q_j^{1/2+iy}\|_2^2+e_r(M)\right).
```

Indeed the replacement error before projection has squared norm summed over labels exactly $`e_r(M)`$. The union is constant over the letter being projected. The label truncation itself need not preserve any component model.

Pass to a subsequence on which every fixed $`e_r(M)`$ converges to $`e(M)`$. By (1), $`\sum_{M\ge1}e(M)\le C`$, first summing up to any finite limit. Therefore there are arbitrarily large $M$ along which $`M e(M)\to0`$, by the divergent harmonic series.

### Apply the height test with the retained terms

Use the [coarsely normalized signed average](i20-depend-sign-bit.md#the-signed-average-with-a-coarse-normalization). Sum over labels too, replacing the weight and height for letter $v$ and exterior $z$ by

```math
w=a_j(v,z),\qquad h_t=\log\frac{P(t,z)c_j}{u_i(t) w}.
```

Omit zero weights. As in the parent, on correct eligible exteriors the signed height contrast is at least $`d/2`$ and the range of heights is at most $`L=2\log(2/s)`$. The shared root mass from (1) loses at most $`e_r(M)`$ by truncation, $`o(1)`$ by ineligibility and $`o(1)`$ by wrong signs, since the shared law summed over labels is dominated by $P$. At these roots $`h_v\ge\log b`$. With the parent's fixed large smoothing parameter $H$, the derivative $`\phi'(h_v)`$ is at least $`1/2`$ there. The label-summed weight $w$ dominates the corresponding retained shared root mass term by term. The Taylor loss is at most $`4L^2/H`$ before division by eight, since total retained mass is at most one.

On wrong eligible exteriors use

```math
w\phi(h_t)=\sqrt{P(t,z)}\sqrt{c_j a_j(v,z)} u_i(t)^{-1/2}f(h_t),\qquad f(h)=e^{-h/2}\phi(h).
```

Cauchy–Schwarz now costs at most $`\sqrt M`$ extra in the error estimate. This still tends to zero as $r$ grows for **fixed** $M$. In particular the lower limit of the signed average is at least

```math
\frac18\left(\frac{d}{4}(\beta-e(M))-4L^2/H\right).
```

Take $H$ large once. The lower bound stays positive along the chosen large truncation levels.

In the phase calculation the new factor is precisely $`F_{y,M}`$. By the commuting projection bound in the parent, the limsup of the absolute value of its averaged inner product at any fixed frequency is at most

```math
4\sqrt{2/s}\sqrt{M e(M)}.
```

The diagonal contribution to the squared norm is at most $`2M/(sn)`$ and disappears at fixed $M$. To integrate the limsup, the function $f$ has an **absolutely integrable** Fourier density. Indeed it is continuously differentiable and piecewise twice differentiable with integrable second derivative, zero on the far left and exponentially decaying with its first derivative on the right. Two integrations by parts bound its transform by $`O((1+|y|)^{-2})`$. Inversion follows by taking the Gaussian smoothing parameter to zero in the [phase proof](i20-depend-sign-walsh.md#separating-the-two-phases). For fixed $M$ the crude inner product bound $`\sqrt{2M/s}`$ allows integration of the limsup by dominated reverse Fatou. The resulting upper bound is at most a fixed multiple of $`\sqrt{M e(M)}`$, since the density depends only on $H$. This goes to zero along the chosen levels, giving the contradiction.

## Why the extra assumption has content

A subexponential number of product components need not admit costs satisfying (1), even at exact equality $`P=Q`$ and with a fixed atom floor. This control deliberately lacks the contrast and only tests the proposed auxiliary condition.

Let $`r=k^2`$. For each of the first $k$ triples an independent fair label bit selects one of its first two positions. In that position use probability $`3/4`$ of zero, in every other position use a fair bit, independently given the labels. Thus $`K=2^k`$. Every triple has floor at least $`1/16`$. Under the joint proposal, conditional on **either** bit value of the label at one site, its posterior probability at that site is distributed as

| Posterior probability | $`1/2`$ | $`3/4`$ | $`1/4`$ |
| --- | ---: | ---: | ---: |
| Probability | $`1/2`$ | $`3/8`$ | $`1/8`$ |

Consequently $`S=-\log(q_J(X)/Q(X))`$ is a sum of $k$ independent identically distributed bounded variables with positive variance and mean $h$ per variable. The whole sum is independent of $J$. If the second part of (1) holds, Chebyshev gives a fixed $`D\gt 0`$ such that with label probability at least $`\beta/2`$,

```math
c_J\ge b\exp(-k h-D\sqrt k).
```

By the central limit theorem the event $`S\ge k h+(D+1)\sqrt k`$ has probability bounded below by a positive constant. By independence, both events occur jointly with probability bounded below. Yet at each fixed word every such label has posterior mass at most $`b^{-1}e^{-\sqrt k}c_j`$. Therefore the joint probability of these events with $`R_J(X)\le M`$ is at most $`M b^{-1}e^{-\sqrt k}`$, regardless of the ordering. Taking $`M=e^{\sqrt k/2}`$ contradicts bounded mean cost. This example concerns the given representation, without minimizing its label count.

## Checks

[Lean](i20-depend-sign-choice.lean) verifies the union bound arithmetic, the list-mass inequality and the finite harmonic selection with trust zero and standard axioms on Lean 4.19.0. [Rational checks](i20-depend-sign-choice.py) test the posterior distribution, four complete rank tails through 256 labels and 21 unions with 294 null incidences. Projection, inference and integration steps remain handwritten. The general sign-drift question for arbitrary pairwise components stays open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-choice.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-choice.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
