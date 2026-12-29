# One common coupling after signing the batches

**PRODUCT · circuit · candidate.** The [adaptive calculation](adaptive.md) has a coupling form. In the centered case and for a sufficiently small putative violation, **under one coupling** a short record of measurements must be ordered, or the raw count must rise by a logarithmic amount, on most of the relevant pairs. The point is that the measurements can use both signs of the entire earlier history. We charge the events on which they are used and specify which comparisons can be made simultaneously.

## Measurements

Use the same physical experiment with $`t=\delta_{P^5}`$, $`1\ll h=O(\ell)`$ and $`M=P`$. Use a trial through the last batch and let $`m(z),r(z),\pi(z)`$ be its midpoint, right endpoint and length. Fix a phase $`\theta`$ for which

```math
 C(z)=\lfloor Pm(z)+\theta\rfloor,\qquad
 \mathbb E_\nu C-\mathbb E_\mu C\le P d_m .\qquad (16)
```

It exists by averaging. Fix $`k\le\lfloor2\ell\rfloor`$ bits $H$ computed from the entire signed batch record, with **positive** raw bypasses allowed. The measurements are one list fixed before the coupling. In particular include both a bit and its opposite for any predicate of the signed record alone, charging two slots to force equality. Include all global compatibility and dual projections in the cost of the measurement circuit where used.

There is a coupling on the whole input words, with exceptional mass at most $t$, such that on every other pair $`(x,y)`$

```math
 \begin{aligned}
 a=|x|&\le b=|y|,\qquad c=C(x)\le d=C(y),\\[0pt]
 b-a\lt h,\quad d-c\lt h,\quad P\pi(x)\ge2h
    &\quad\Longrightarrow\quad H(x)\le H(y)
 \end{aligned} \qquad (17)
```

coordinatewise. There is also a version with the length condition on $y$ alone, with a possibly different coupling. If the bits are allowed to depend on the larger midpoint count $d$ for the first version, or on the smaller $c$ for the second, one list per value works at the same price. A different choice of lists can require a different coupling. The cost below covers $`O(P^{7/2})`$ gates for **each** such list and its batch computation, and a single selected list at each ordered count pair.

## Exposing the comparisons positively

Run [the decoder (11)](adaptive.md#one-positive-circuit) for a fixed integer $q$ instead of $`j-|z|`$. Comparisons with the fixed $q$ use only the decoded signed metadata. Give the output one below or at the rounded left endpoint of the actual leaf, zero above its rounded right endpoint, and the prescribed continuation otherwise. This is a positive circuit with the same early exits. Signed arithmetic is confined to the live branch.

For each $`q=1,\ldots,P`$, use as a continuation $`[C(z)\ge q]`$ to compute that exact threshold everywhere, and in parallel compute the specified measurements as continuations. Let the resulting positive measurement list be $`B_q`$. Extend it at $`q=P+1`$ by zeros and at $`q=0`$ by ones.

For fixed ordered $`(a,b,c,d)`$ in the short gaps in (17), ask for order of $`B_{d+1}`$ on this pair. Since $`d+1\gt C(y)`$, this list on $y$ is either the real one or the zero vector. On an eligible $x$, the right half of the leaf contains at least $h$ integer steps after $c$, so $`c\lt d+1\le c+h`$ is inside it. Therefore $`B_{d+1}(x)=H(x)`$ on that event. This implies (17). For the other version use $`q=c`$. On $x$ the list is real or all ones. When $`P\pi(y)\ge 2h`$, the rounded left endpoint for $y$ is at most $`d-h\lt c`$, so the measurement on $y$ is real. This is why $q$ can be determined by a single endpoint of the ordered pair.

## One matching at the actual price

Take the relation imposing both count orders, and in short gaps imposing the stated order on **actual positive wires** $`B_q`$, without checking eligibility. By the [finite flow argument](../l3-local-orders/orders.md#the-observation-game) at `5c87e834860b77ca2c0d562d780947540e4290c3` it suffices to separate every forbidden rectangle by a single size-$`P^5`$ positive test. Indeed a maximum allowed flow misses the maximum of $`\mu(A)+\nu(B)-1`$ over forbidden rectangles $`A\times B`$, including empty sides.

Fix one such rectangle. For every ordered choice of the four counts take its row and column pools in the rectangle. For long gaps one pool must be empty, so a constant separates. In short gaps use the upward closure of the row list values on $`B_q`$. It rejects every column in the corresponding pool by forbiddenness. This costs $`O((k+1)2^k)`$ gates, including for empty pools. Denote the separator at the four counts by $`G_{a,b,c,d}`$. Use a single positive output

```math
 \bigvee_{a,c}\left(
 [|z|\ge a]\land[C(z)\ge c]\land
 \bigwedge_{b\ge a,\, d\ge c}G_{a,b,c,d}(z)\right).
```

A row uses its own two counts and meets every requirement. For a column, each eligible term includes its own two upper counts. This proves the claim.

There are $`O(P^4)`$ choices, only $`O(P^2h^2)`$ having both gaps short. The combination costs $`O(P^4+P^2 h^2(k+1)2^k)=o(P^5)`$. For each $q$, produce all the lists and the one threshold through one copy of the decoder, repeating the final wrappers per bit. Require $`O(P^{7/2})`$ gates per $q$, including the circuits choosing observations and measurements from the signed records. This gives $`O(P^{9/2})`$ more in total. For instance allow $`O(P)`$ batches each with $`O(P)`$ outputs and short rational splits as in [the cost calculation](adaptive.md#physical-budget), with the other gates totaling $`O(P^{7/2})`$ per $q$. Here compare to only **one fixed cutoff** at each endpoint. Thus products by the phase use $`O(P^3\ell^2)`$ work over the stages and the other comparison costs are within the same bound. Repeating the wrappers costs $`O(Pk)`$. The raw count table fits as well. There is room for a separate inside-price removal producer of cost $`P^5/2`$ under the same conditions applied to surviving laws.

## Raw rise or rejection

On the coupling just proved, except on mass at most

```math
                  t+\frac{P d_m+Pt}{h},\qquad (18)
```

an eligible pair either has $`b-a\ge h`$ or meets the list order of (17). Indeed the negative contribution to the mean midpoint difference on the exceptional mass is at worst $`-Pt`$, so the nonexceptional mass with $`d-c\ge h`$ is at most $`(P d_m+Pt)/h`$. This argues on the single matching, without reconditioning it.

In particular suppose that under **every** coupling, mass at least $`\rho`$ is eligible and either fails one of these comparisons or has $`b-a\ge h`$. Here failure can include a reversed count or a reversed signed measurement, with measurements used only at ordered counts. Then on the displayed matching the mass having raw count rise at least $h$ is at least $`\rho`$ minus (18). Also $`D\ge h`$ times the nonexceptional mass having that rise, by the raw count range. It follows that

```math
 D\ge h(\rho-t)-Pd_m-Pt,\qquad
 D\ge\frac{h\rho-Pd_m}{17+h/v}.
```

Thus if $`Pd_m\le h\rho/4`$ and a putative violation has $`D\lt h\rho/100`$, (18) is less than $`\rho/2`$ eventually, forcing raw rise on at least $`\rho/2`$ of this common coupling and contradicting the violation. This achieves the requested mass scale at $`\rho=\Omega(1/\sqrt\ell)`$ and $`h=\Theta(\ell)`$ **if** an admissible trial forces such events. A signed-record decision identifying that mass or detecting disagreement between two proposed local solutions can be a measurement, with its full producer charged. We have no proof forcing the events for all residual laws. Equal local probabilities by themselves do not identify the entire joint record, and forcing agreement of polynomially many arbitrary signed-record bits simultaneously is outside this estimate.
