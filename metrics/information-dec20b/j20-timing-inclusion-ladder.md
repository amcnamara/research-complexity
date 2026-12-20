# What independent requests can certify near capacity

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [the relative reserve argument](j20-timing-inclusion-tight.md) at `1fc11c8f4`

**Independent priors can underestimate both operational prices by an unbounded factor on one fixed channel.** Their optimal lower test always follows a rational power law. The exponent can take infinitely many values across finite channels even though the operational exponents take only three. This identifies exactly when the independent price has the right order for the reserve argument.

## Setting and statement

Use [the same two-message model](j20-timing-inclusion-tight.md#statement-and-prior-prices). Bob has a request mask of prescribed weight fraction tending to $`0\lt\rho\lt1`$ and Alice an input word. Bob sends once, Alice replies once and Bob produces independent outputs of a fixed finite channel $K$ on requests, with dummies elsewhere. There are no other observations or headers. Independent shared coins are free and private tapes independent. Use limiting inferior overlap $`\beta\in(0,1]`$ on every word pair after averaging coins, in one minus whole-report TV. With forward budget $f$, $`w_\beta`$ denotes least worst-path reverse bits per site including framing. Write $`b_\beta`$ for the least $b$ at receiver information rates $`(\beta b,\beta f)`$, reverse then forward. These charge information in the arriving word given fixed receiver input, seed and receiver tape, maximized over that input and priors on the sender word. Use closed limiting rates and bits.

In the single-letter tests a signal about membership $`S\sim\mathrm{Bernoulli}(\rho)`$ has posterior $q$ and associated potential response channel $D$ with $`\mathbb E q=\rho`$ and $`\mathbb E qD=\rho K`$ on all rows. Its raw cost is $`A=h(\rho)-\mathbb E h(q)`$, using binary entropy. With $`I_p(D)`$ channel information at input $p$, define

```math
 \begin{aligned}
 r_0&=\sup_p\min_{\mathbb E I_p(D)\le f} A,\\[0pt]
 R&=\sup_{p_0,p_1}\min_{\mathbb E[(1-q)I_{p_0}(D)+qI_{p_1}(D)]\le f} A .
 \end{aligned}
```

Here $`p_s`$ can depend on membership. Thus $`r_0`$ tests independent priors only. Each optimization permits an entire redesign for the prior. By minimax the same costs allow one experiment simultaneously over the indicated priors, as in [common coding](j20-timing-inclusion-posterior.md#common-coding-and-minimax). The [capacity classification](j20-timing-inclusion-endpoint.md#statement) at `478d15366`, checked at [`20b7e8592`](j20-check-endpoint.md), gives

```math
 r_0\le\min(b_\beta,w_\beta)\le\max(b_\beta,w_\beta)\le w_1\le R,\qquad
 b_\beta\asymp w_\beta\asymp R\asymp\delta^\nu
```

at $`f=C-\delta`$ for $`\delta\downarrow0`$ after the block limit, $`C=\max_p I_p(K)\gt0`$, $`\nu\in\{1,3/2,2\}`$. Constants may depend on $`K,\rho`$ and are uniform in overlap. The same comparison with $R$ holds for the separate correlated-prior test charging conditional signal information.

Let $Q$ be the common maximizing output, positive after dropping unused columns. Put $`d_x=D_{\rm KL}(K_x\Vert Q)`$, with divergences in bits. Omit zero summands. For an input law $p$ and real output vector $z$ define

```math
 \begin{aligned}
 G(p)&=\sum_x p_x(C-d_x)+\|pK-Q\|_2^2,\\[0pt]
 H_p(z)&=\sum_{x,y}p_x K_x(y)z_y\log_2(K_x(y)/Q_y),\\[0pt]
 T(p,z)&=\sum_x p_x(K_x z)^2,\\[0pt]
 M(p,s)&=\max_{\|z\|_\infty\le1,\ T(p,z)\le s} H_p(z),\qquad
 m(s)=\min_{G(p)\le s} M(p,s).
 \end{aligned}
```

Thus the same prior weights the information variation and the squared error in preserving the row sums. We obtain

```math
 r_0(C-\delta)\asymp\frac{\delta^2}{\delta+m(\delta)^2}.
 \qquad (1)
```

In particular $`r_0\asymp\delta^\alpha`$ for a rational $`\nu\le\alpha\le2`$. The two premises in [the independent anchor bound (3)](j20-timing-inclusion-tight.md#a-scale-sensitive-lower-bound) hold together exactly as follows.

* For $`\nu=2`$ or $`3/2`$ they always hold.
* For $`\nu=1`$ they hold if and only if some maximizing input $`\pi`$ satisfies
```math
 H_\pi(z)=0\quad\text{whenever }K_x z=0\text{ for all }x\in\mathrm{supp}(\pi).
 \qquad (2)
```

This decides the anchor step, leaving the rest of the inclusion proof to check separately. In particular the output separation used at the end of `1fc11c8f4` need not follow.

## Reduction to a power

The capacity deficit $`g(p)=C-I_p(K)`$ equals the linear term of $G$ plus $`D_{\rm KL}(pK\Vert Q)`$ by expansion. Hence $`g\asymp G`$ by Pinsker and the chi-squared upper bound since $Q$ is positive. This is the gap identity used in [the endpoint proof](j20-timing-inclusion-endpoint.md#geometry-of-the-maximizing-laws). The distance estimate of [Nakiboğlu and Cheng, v5, Theorem 1 (48)](https://arxiv.org/pdf/2304.14219v5#page=6) controls proximity to the maximizing set. It leaves open how a changing prior penalizes a column perturbation through $T$.

For $`s\gt0`$ the maximum defining $M$ is continuous in $p$ by compactness and the ability to shrink any admissible $z$ slightly for strict feasibility. The minimum is attained. Since the logs in $H$ and $G$ enter only as fixed real coefficients, $`s+m(s)^2`$ is a positive semialgebraic function by projection and complementation. Apply [Kim, Phạm and Tuyen, v3, Theorem 2.1, Remark 2.1 and Lemma 2.2](https://arxiv.org/pdf/1611.07108v3#page=4) to this function on a right neighborhood of zero. Its leading power is rational and lies in $`[0,1]`$ by boundedness and the lower bound $s$. In particular replacing $s$ by any fixed positive multiple changes its order by at most constant factors. This use of semialgebraic growth concerns the finite real optimization above. No such property of the operational rate functions is assumed.

## Projecting an arbitrary signal

Take $`s=c\delta`$ for fixed $c$ small enough that $`G(p)\le s`$ implies $`g(p)\le\delta/2`$, and take a minimizing $p$. Then $`P=pK`$ is uniformly positive. At $`q\gt0`$ the support of each $`D_x`$ lies in that of $`K_x`$ almost surely by the moment constraint. Use the expansion

```math
 \begin{aligned}
 I_p(D)&=I_p(K)+L_p(D)+B_p(D),\\[0pt]
 L_p(D)&=\sum_{x,y}p_x(D_x(y)-K_x(y))\log_2(K_x(y)/P_y),\\[0pt]
 B_p(D)&=\sum_{x,y}p_x\phi(D_x(y),K_x(y)r_y),\quad
 r_y=(pD)_y/P_y,\qquad
 \phi(a,b)=(a\ln(a/b)-a+b)/\ln 2 .
 \end{aligned}
```

Use the lower semicontinuous extension at the boundary and discard rows of zero weight. Indeed the remainder is the average row divergence minus output divergence. Here $r$ stays bounded. On bounded nonnegative cells $`\phi(a,b)\ge c_1(a-b)^2`$ for fixed $`c_1\gt0`$ by the curvature of $`a\ln a`$. With $`z=r-1`$ this gives

```math
 T(p,z)\le O(B_p(D)),\qquad
 |L_p(D)-H_p(z)|\le O(\sqrt{B_p(D)}+\sqrt s).
```

For the first statement sum the cell differences in each row. For the second replace $`D_x`$ by $`K_x r`$ entrywise, use weighted Cauchy with bounded log coefficients on the support, then replace $P$ by $Q$. This keeps the weights linear even on arbitrarily rare rows. Rescaling $z$ into the feasible set for $M$ gives

```math
 |L_p(D)|\le O\left((m(s)+\sqrt s)(1+\sqrt{B_p(D)/s})\right).
 \qquad (3)
```

Write $`\mathbb E_+`$ for restriction to $`q\gt0`$ without normalization. Since $`\mathbb E_+ q L_p(D)=0`$, a feasible experiment satisfies

```math
 \begin{aligned}
 \delta/2&\le I_p(K)-\mathbb E I_p(D)\\[0pt]
 &\le O(A)+\mathbb E_+[(q/\rho-1)L_p(D)-B_p(D)]\\[0pt]
 &\le O\left(A+(m(s)+\sqrt s)\sqrt A+(m(s)+\sqrt s)^2 A/s\right).
 \end{aligned}
```

Here $`\mathbb E(q-\rho)^2=O(A)`$ by Pinsker, so $`q=0`$ costs only $`O(A)`$. Complete the square in the square root of the remainder for the last bound. Taking $A$ smaller than a sufficiently small constant times $`s^2/(s+m(s)^2)`$ contradicts this estimate. This proves the lower half of (1).

## Centering a binary perturbation

Take $`s=c'\delta`$ for fixed $`c'`$ large enough that $`g(p)\le\delta`$ implies $`G(p)\le s`$. If $`m(s)=O(\sqrt s)`$, mixing membership disclosure with no signal costs $`O(\delta)`$ and suffices. Otherwise $`m(s)/\sqrt s\to\infty`$ by the power comparison.

Any prior with $`g(p)\ge\delta`$ needs no signal. At any other $p$ take an optimizer $z$ for $`M(p,s)`$. Use signs $`\sigma=\pm1`$, fair on requests and with probabilities $`(1-\sigma u)/2`$ on nonrequests. For fixed $`a=1/4`$ let

```math
 D_{\sigma,x}(y)=K_x(y)(1+\sigma a(z_y-K_x z)).
```

These are stochastic and average exactly to $K$ on requests. The first variation is $`\sigma a(H_p(z)+O(\sqrt s))`$. Indeed changing $Q$ to $P$ costs $`O(\sqrt s)`$ and the centering costs at most a constant times $`\sum_xp_x|K_x z|\le\sqrt s`$.

The remainder for either sign satisfies $`B_p(D_\sigma)\le O(s)`$. In its cell expression replace $r$ by $`1+\sigma a z`$. This can only increase the sum since the minimizing scale in each column is precisely the output ratio. Every nonzero proposal cell lies between fixed positive multiples of $`K_x(y)`$, and the discrepancy is $`-\sigma a K_x(y)K_x z`$. The chi-squared upper bound on $`\phi`$ therefore gives the claim. Consequently

```math
 \mathbb E I_p(D_\sigma)
 \le I_p(K)+O(s)-(1-\rho)ua(M(p,s)-O(\sqrt s)).
```

Taking $`u=L\delta/m(s)`$ for a large fixed $L$ gives a saving of at least $`\delta`$ for every such prior, at $`A=O(u^2)`$. This proves (1).

## When the anchor survives

Whenever $`r_0\asymp R`$, use the minimizing prior of (3). That estimate and the subsequent completion show $`\mathbb E I_p(D)\ge f-O(\delta)`$ for every $`A\le R`$, since $`R\asymp s^2/(s+m(s)^2)`$. The other anchor premise is $`r_0\gtrsim R`$ itself. When $`\nu=2`$, boundedness of $m$ suffices.

For $`\nu=3/2`$, there is no useful vector on the tight rows $`J=\{x:d_x=C\}`$ by [the capacity classification](j20-timing-inclusion-endpoint.md#statement). Hence some maximizing $`\pi`$ has $`H_\pi`$ annihilating the nullspace of $`K_J`$, by separation of the compact convex family of restricted linear forms from zero if none did. Mix $`\pi`$ with weight $`l\sqrt s`$ of the uniform law on $J$, for sufficiently small fixed positive $l$, obtaining $p$ with $`G(p)\le s`$. Then $`T(p,z)\le s`$ forces $`\|K_J z\|_2=O(s^{1/4})`$. As $`H_\pi`$ is in the span of the tight rows, this bounds $`H_\pi(z)`$ in absolute value by the same order. Passing to $`H_p`$ costs only $`O(\sqrt s)`$ for bounded $z$. Now (1) gives $`r_0\gtrsim\delta^{3/2}`$.

For $`\nu=1`$, if (2) holds, take $`p=\pi`$ to get $`m(s)=O(\sqrt s)`$ by the same span argument. Conversely if $`m(s)=O(\sqrt s)`$, extract a limit $`\pi`$ of minimizing priors. It maximizes channel information. For any fixed $z$, scaling to the defining constraints gives

```math
 |H_p(z)|\le O(\sqrt s\|z\|_\infty+\sqrt{T(p,z)}).
```

Pass to the limit to get (2). This completes the anchor criterion. It also shows that the [relative reserve (4)](j20-timing-inclusion-tight.md#a-relative-reserve) follows for every channel satisfying the criterion, since that step uses only the two anchor premises and $`R(C-2\delta)=O(R(C-\delta))`$.

## A chain of examples

Fix any integer $`L\ge2`$. Under the reference output $Q$, take independent fair flags $`G_1,\ldots,G_L`$ and independent uniform labels $`J_1,\ldots,J_L`$ independent of the flags. The first label takes sixteen values and each other label four. Here the indexed flags are unrelated to the function $G$ above.

* Class one has inputs $j$ from the first alphabet. Set $`J_1=j`$ when $`G_1=1`$.
* Class $`i\ge2`$ has inputs $`(b,j)`$ with one bit and one label from alphabet $i$. Set $`G_{i-1}=b`$ and set $`J_i=j`$ when $`G_i=1`$.

Each row samples from $Q$ and makes only the indicated replacements. On its support the log ratio to $Q$ is $`c_i+d_i' G_i`$, with $`(c_i,d_i')=(0,4)`$ at the first class and $`(1,2)`$ elsewhere. All row divergences equal two. The uniform law $`\pi_i`$ on each class produces $Q$, hence $`C=2`$ and every row is active. If $`Kz=0`$, averaging class two at each fixed bit gives $`\mathbb E_Q[z\mid G_1]=0`$, so $`H_{\pi_1}(z)=0`$. Thus no useful vector exists on the active rows and the operational prices are linear in $`\delta`$. Yet

```math
 r_0(2-\delta)\asymp\delta^{\,2^L/(2^L-1)} .
 \qquad (4)
```

To prove this, write $`s=h^{2^L-1}`$, $`a_i=h^{2^{i-1}-1}`$ and $`a=a_L`$ for $`0\lt h\lt1`$. Then $`a_i^2=h^{-1} a_{i+1}`$ for $`i\lt L`$ and $`a^2=s/h`$. We show $`m(s)\asymp a`$.

For the upper bound take $`p=\sum_i v_i\pi_i`$ with $`v_i=a_i/\sum_j a_j`$. This gives $`G(p)=0`$. For a feasible perturbation $z$ the mean under $Q$ is at most $`\sqrt s`$ in absolute value by Cauchy. Also for $`i\lt L`$, averaging the next class with bit one bounds $`|\mathbb E_Q[G_i z]|`$ by $`O(\sqrt{s/v_{i+1}})`$. Hence

```math
 |H_p(z)|\le O\left(\sqrt s+v_L+\sum_{i\lt L}v_i\sqrt{s/v_{i+1}}\right)=O(a).
```

For the lower bound take any prior satisfying $`G(p)\le s`$ with class masses $`v_i`$ and use $`z_i=2G_i-1`$. Its row means vanish outside class $`i+1`$, where they are signs. By independence across flags and the row log ratios,

```math
 T(p,z_i)=v_{i+1},\qquad H_p(z_i)-2(pK)z_i=d_i'v_i/2
 \qquad (v_{L+1}=0).
```

The subtraction removes the signed contribution from the class fixing the flag, which can matter for a nonuniform input. Since $`Q z_i=0`$, its size is at most $`2\|z_i\|_2\sqrt s`$. Put $`M'=M(p,s)+2\max_i\|z_i\|_2\sqrt s`$. Scaling the vector therefore gives $`v_i\le M'\max(1,\sqrt{v_{i+1}/s})`$ for every $i$. If $`M'\le\epsilon a`$ with $`0\lt\epsilon\lt1/L`$, start at $`v_L\le\epsilon a_L`$ and work backward. The identities $`a_i\ge a`$ and $`a^2a_{i+1}=s a_i^2`$ give $`v_i\le\epsilon a_i`$ at every step. This contradicts unit total mass. Thus $`M'\gtrsim a`$ and the same holds for $`M(p,s)`$ since $`\sqrt s=o(a)`$. Substitution in (1) proves (4).

The construction fixes all alphabets before either limit. For $`L=1`$ alone the fair flag is useful, giving a quadratic price throughout. Already $`L=2`$ forces a factor of order $`\delta^{-1/3}`$ between the independent test and either operational price. This rules out extending the independent lower premise of `1fc11c8f4` to all fixed channels. It gives no separation between $`b_\beta`$ and $`w_\beta`$ themselves.

## Verification and scope

Author derivation and finite checks. The first direct enumeration detected the class fixing the preceding flag in the uncentered variation. The corrected identity above subtracts its full contribution before using the output error bound. The [Python check](j20-timing-inclusion-ladder.py) enumerates 72,192 row cells for the first three lengths, tests the centered identity on individual rows, checks 162 exact parameter sets and tests 2,000 perturbed channels numerically. The [Lean file](j20-timing-inclusion-ladder.lean) checks the scalar completion, price implication and one backward induction step over the reals. It does not formalize information identities, the power theorem or the channel models. The three declarations use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-inclusion-ladder.py
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-ladder.lean"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

The claims concern the communication comparison alone. Independent review and literature priority remain open. A proof of general receiver-to-wire inclusion via the earlier reserve still needs an alternative when (2) fails in the linear regime and a way to cover priors on dependent faces. The chain shows why a uniform replacement by independent-prior optimization cannot supply the missing price.
