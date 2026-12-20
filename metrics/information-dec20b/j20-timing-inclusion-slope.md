# A uniform overlap threshold in the linear regime

TIMING · `j20-timing-inclusion` · 20 December 2026 · following [the erasure comparison](j20-timing-inclusion-erasure.md) at `fe71ac6b3` and [the anchor criterion](j20-timing-inclusion-ladder.md) at `bbc6a87ce`

**For every fixed channel whose reverse price is linear near capacity, the receiver-to-wire implication holds at all sufficiently small overlaps, with one threshold for every forward budget.** The remaining linear case needs a rate of convergence as input and membership become independent. We obtain it from a formula for the initial slope of the independent price, allowing arbitrarily small weights on a nonunique maximizing face.

## Model and theorem

Use the [same setting and prices](j20-timing-inclusion-erasure.md#setting-and-implication). Bob has a mask of prescribed weight fraction tending to $`0\lt\rho\lt1`$ and Alice has an arbitrary input word. Bob sends one word and Alice replies once, without an earlier header or other side data. Independent shared coins are free and private tapes independent. Bob reports independent outputs of a fixed finite channel $K$ on the requested sites with dummies elsewhere. Require limiting inferior overlap $`0\lt\beta\le1`$ at the worst word pair, using one minus TV on the entire report after averaging randomness. At forward budget $f$ let $`w_\beta`$ be the minimum reverse rate for worst-path bits including framing. Write $`b_\beta`$ for the least $b$ at receiver information budgets $`(\beta b,\beta f)`$, reverse then forward. Each direction conditions on recipient's fixed input, tape and shared seed, maximizing over that fixed input and sender priors. These are closed limiting rates in bits per site.

Suppose $K$ has positive capacity $C$. Write $`\Pi`$ for the maximizing input laws, $Q$ for the common maximizing output and $`\mathcal A`$ for the union of maximizing supports. Remove unused outputs. For $`\pi\in\Pi`$ define

```math
 H_\pi(z)=\sum_{x,y}\pi_xK_x(y)z_y\log_2(K_x(y)/Q_y).
```

Omit null summands. Assume some maximizing law annihilates all perturbations with $`K_{\mathcal A} z=0`$ under this linear form. This is exactly the linear regime by [`478d15366` (3)](j20-timing-inclusion-endpoint.md#statement). Then

```math
 \exists \beta_0(K,\rho)\gt0\quad
 \forall\,0\lt\beta\le\beta_0,\quad
 \forall\,f\ge\rho C,\qquad w_\beta(f)\le b_\beta(f).
 \qquad (1)
```

If no maximizing law satisfies the stronger condition

```math
 H_\pi(z)=0\quad\text{for every }z\text{ with }K_{\mathrm{supp}(\pi)} z=0 ,
 \qquad (2)
```

then (1) is [`fe71ac6b3` (2)](j20-timing-inclusion-erasure.md#setting-and-implication) by the anchor criterion. From here on suppose at least one maximizing law satisfies (2). Only $`f=C-\delta`$ for $`\delta\downarrow0`$ after the block limit remains by [`b0093912b`](j20-timing-inclusion-minimum.md). Use constants depending on the fixed channel and density.

## The price at near-independent priors

Use a signal from $`S\sim\mathrm{Bernoulli}(\rho)`$ with posterior $q$ and associated channel $D$ satisfying $`\mathbb E qD=\rho K`$ on all rows. Write $`d(q)`$ for binary divergence from $`\rho`$. For input laws $`p=(p_0,p_1)`$ conditional on membership, let

```math
 \begin{aligned}
 A&=\mathbb E d(q),\quad F_p=\mathbb E[(1-q)I_{p_0}(D)+q I_{p_1}(D)],\\[0pt]
 t(p)&=\tfrac12\sum_x(p_0(x)-p_1(x))^2/(p_0(x)+p_1(x)),\\[0pt]
 B(v)&=\sup_{t(p)\le v}\min_{F_p\le f} A,\quad r_0=B(0),\quad R=B(1).
 \end{aligned}
```

Here $`I_p`$ at a single input law denotes channel information. By the [anchor criterion](j20-timing-inclusion-ladder.md#when-the-anchor-survives) $`r_0\asymp R\asymp\delta`$. We prove there are constants $`\kappa\in(0,\infty)`$ and $`\theta\gt0`$ such that

```math
 0\le r_0-\delta/\kappa\le O(\delta^{1+\theta}),\qquad
 0\le B(v)-r_0\le O(R v^\theta) \quad (0\le v\le1).
 \qquad (3)
```

The second estimate is uniform in the budget near capacity. The earlier [bound (5)](j20-timing-inclusion-tight.md#a-ball-about-independence) at `1fc11c8f4` gave $`O(R\sqrt{v/\delta})`$ under the same anchor premises. It leaves the range $`\delta\ll v\ll1`$ uncontrolled on channels with dependent tight rows.

## The one-atom slope

An atom consists of $`0\le q\le1`$ and a potential channel $D$. At $`q\gt0`$ the channel must be supported on the corresponding rows of $K$. At $`q=0`$ allow any channel. For $`\pi\in\Pi`$ set

```math
 \begin{aligned}
 L_\pi(D)&=\sum_{x,y}\pi_x(D_x(y)-K_x(y))\log_2(K_x(y)/Q_y),\\[0pt]
 W_\pi(q,D)&=C-I_\pi(D)+(q/\rho)L_\pi(D),\\[0pt]
 \kappa_\pi&=\sup_{q\ne\rho,D} W_\pi(q,D)/d(q),\qquad
 \kappa=\inf_{\pi\in\Pi}\kappa_\pi .
 \end{aligned}
```

At $`q=0`$ omit the linear term entirely. The gain is the information saving after compensating for the requested channel moment. At $`q\gt0`$ it equals

```math
 W_\pi(q,D)=(q/\rho-1)L_\pi(D)-B_\pi(D),\qquad
 B_\pi(D)=\sum_{x,y}\pi_x\phi(D_x(y),K_x(y)r_y),
 \quad r_y=(\pi D)_y/Q_y
```

where $`\phi(a,b)=(a\ln(a/b)-a+b)/\ln 2`$ with the lower semicontinuous convention. This is the [information expansion](j20-timing-inclusion-ladder.md#projecting-an-arbitrary-signal). In particular at $`q=\rho`$ the gain is nonpositive. Averaging any feasible signal at the independent pair $`(\pi,\pi)`$ gives $`\mathbb E W_\pi=C-F_{(\pi,\pi)}`$, hence $`r_0\ge\delta/\kappa`$. Taking a constant response at zero gives $`\kappa\ge C/d(0)\gt0`$. Finiteness follows using (2) and the projection bound below.

Compare the normalized divergence formula of [Verdú, IEEE Transactions on Information Theory, 1990, Theorem 3 (5)](https://web.mit.edu/6.441/www/reading/verdu_unitcost.pdf#page=4) with a zero-cost input. Here a zero-cost posterior has a constrained mean channel and the slope is tested uniformly over a moving face of input laws. The following estimate handles the compensation and uniformity.

## A polynomial lower bound on the posterior displacement

For all sufficiently small $`\epsilon\gt0`$, every $`\pi\in\Pi`$ has an atom with

```math
 |q-\rho|\ge\epsilon^N,\qquad W_\pi(q,D)\ge(\kappa-O(\epsilon))d(q)
 \qquad (4)
```

for some fixed integer $N$. We prove this in three steps.

### On a support satisfying the cancellation

Write $J$ for the support of $`\pi`$, $m$ for a positive lower bound on its masses there, and suppose (2) holds. We work on $J$ and leave all other rows equal to $K$ whenever we change a supported atom. Let $`h=q-\rho`$. For $`q\gt0`$, decompose the supported row perturbation as

```math
 D_x=K_x(1+z)+N_x\quad(x\in J),\qquad K_J z=0,\qquad
 \|N\|_\infty\le O(\sqrt{B_\pi(D)/m}).
 \qquad (5)
```

Products in the first expression are entrywise. Indeed $`r_y`$ is uniformly bounded and strong convexity on bounded cells controls $`D_x-K_x r`$ in maximum norm by the displayed bound. The vector $`K_J(r-1)`$ is bounded by the same order by row sums. Orthogonally project $`r-1`$ onto the kernel of $`K_J`$, using the smallest nonzero singular value for the error. Constants are uniform since the row sets are finite. Thus $`L_\pi`$ acts only on $N$ by (2), giving $`|L_\pi(D)|\le O(\sqrt{B_\pi(D)/m})`$. Completing the square gives $`W_\pi\le O(h^2/m)`$, proving the claimed finiteness for this $`\pi`$. Whenever $`W_\pi\gt0`$ we have

```math
 B_\pi(D)\le O(h^2/m),\qquad \|N\|_\infty\le O(|h|/m).
 \qquad (6)
```

Start with gain ratio above $`\kappa-\epsilon`$. If $`|h|\ge\epsilon^2m^2`$ we are done. Otherwise replace $D$ by $`D^0=(1-\epsilon)D+\epsilon K`$. Convexity of information in the channel gives $`W_\pi(q,D^0)\ge(1-\epsilon)W_\pi(q,D)`$. Use (5)–(6) for $`D^0`$. Set $`h'=\mathrm{sign}(h)\epsilon^2m^2`$, $`\lambda=h'/h`$, and replace $N$ by $`\lambda N`$ in (5) to get $`D'`$. There is no change to row sums and the change of any cell is $`O(\epsilon^2m)`$. All cells on the support of $K$ started at least a fixed positive multiple of $`\epsilon`$ since $K$ is fixed, so positivity holds.

The residuals $`D_x-K_x r`$ scale exactly by $`\lambda`$ in passing from $`D^0`$ to $`D'`$, since the first term of (5) alone has zero residual. Each argument of each nonzero $`\phi`$ changes by relative $`O(\epsilon m)`$. For the second argument use $`\pi D^0\ge\epsilon Q`$. By integrating the curvature of $`x\ln x`$,

```math
 \phi(a,b)=\frac{(a-b)^2}{\ln 2}\int_0^1\frac{1-u}{(1-u)b+ua}\,du\qquad (a,b\gt0).
```

Hence $`B_\pi(D')\le\lambda^2(1+O(\epsilon m))B_\pi(D^0)`$. The linear variation scales exactly by $`\lambda`$. Apply (6) to get

```math
 W_\pi(\rho+h',D')\ge\lambda^2 W_\pi(q,D^0)-O(\epsilon (h')^2).
```

The divergence $`d(\rho+h)`$ is a fixed positive constant times $`h^2(1+O(|h|))`$ at zero displacement. Thus the new gain ratio is at least $`\kappa-O(\epsilon)`$.

### On an arbitrary fixed support

Let $g$ be the norm of the restriction of $`H_\pi`$ to the kernel of $`K_J`$ for the unit maximum-norm ball. If $`g\ge(\epsilon m)^{16}`$, take a maximizing $z$ there and use $`D_x=K_x(1+z/2)`$ on $J$, unchanged elsewhere. This has zero remainder and $`L_\pi(D)=g/2`$. Use $`h=cg`$ for a sufficiently small fixed $`c\gt0`$. Since $g$ is bounded, $`q\lt1`$ and the gain ratio is at least $`\kappa`$.

If $`g\lt(\epsilon m)^{16}`$, we can move $`\pi`$ by $`O(g)`$ to a maximizing law satisfying (2) on the same support. Indeed on the affine space of weights on $J$ with sum one and output $Q$, the restriction is a linear map of the weights. Its image is a closed affine space. If zero is absent its distance is bounded below for this fixed $J$, so this case is excluded for small $`\epsilon`$ uniformly over the finitely many supports. Otherwise a bounded linear right inverse on the parallel image gives the required correction. All masses stay above $`m/2`$ and the rows are tight, so the new law maximizes. Apply the preceding step at this law. Changing back to $`\pi`$ changes $W$ by $`O(\sqrt g)`$ uniformly over atoms by entropy continuity on finite alphabets and bounded linear coefficients. Here one can use the bounded derivative of $`u^2\ln u^2`$ on the unit interval for the square-root estimate. Since the denominator is at least a fixed multiple of $`(\epsilon m)^4`$, the ratio loss is $`O(\epsilon)`$. In both cases we have (4) with displacement at least $`c'(\epsilon m)^{16}`$ for a constant $`c'\gt0`$.

### Removing the mass lower bound

The maximizing laws form a fixed polytope of weights on tight rows giving output $Q$. Use a convex decomposition of $`\pi`$ in its $k$ vertices. Of the $`k+1`$ disjoint intervals $`[\epsilon^{200l},\epsilon^l)`$ for $`l=1,200,\ldots,200^k`$, one contains no vertex weight. Discard weights below $`\epsilon^{200l}`$ and renormalize. The law changes by $`O(\epsilon^{200l})`$ and its remaining positive entries are bounded below by a fixed positive multiple of $`\epsilon^l`$ by finiteness of the vertices. Thus we get an atom at displacement at least a fixed multiple of $`\epsilon^{16(l+1)}`$. Moving the prior back costs $`O(\epsilon^{100l-32(l+1)})`$ in gain ratio by the same entropy bound. The exponent is at least 36. The displacement still has a fixed polynomial lower bound. This proves (4).

## Restoring the moment and pricing nearby priors

Write $`s=\max(v,\delta)`$ and consider small $s$. For $`t(p)\le v`$ it suffices to treat the case where the no-signal choice fails. Both rows then have capacity gap $`O(\delta)`$. Hence they are within $`O(\sqrt s)`$ of one common maximizing input $`\pi`$ by the [capacity gap theorem of Nakiboğlu and Cheng, v5, Theorem 1 (48)](https://arxiv.org/pdf/2304.14219v5#page=6) applied to the first row on the input simplex, and $`\mathrm{TV}(p_0,p_1)\le\sqrt{t(p)}`$.

Use (4) with $`\epsilon=s^\gamma`$ for a fixed $`0\lt\gamma\lt 1/(32(N+1))`$. Give this atom mass $`\lambda`$ and give the remaining mass to the backup

```math
 q'=\frac{\rho-\lambda q}{1-\lambda},\qquad
 D'=K-\frac{\lambda q}{\rho-\lambda q}(D-K).
```

For small $`\lambda`$ this is well defined and stochastic on every row by support when $`q\gt0`$ and by the zero multiplier otherwise. Both signal moments hold exactly. The reverse cost is $`\lambda d(q)+O(\lambda^2)`$. The forward saving from the no-signal law is at least

```math
 \lambda\big(W_\pi(q,D)-O(s^{1/4})\big)-O(\lambda^2).
 \qquad (7)
```

Indeed at the primary atom, replacing each prior by $`\pi`$ costs $`O(s^{1/4})`$ by finite entropy continuity. At the backup, expand $`I_{p_i}(D')`$ at $K$ for each row prior. The second-order error is $`O(\lambda^2)`$ since all nonzero row cells have a fixed positive minimum at $K$ and both output laws are near positive $Q$. The first variations on the supported perturbation differ from $`L_\pi`$ by $`O(\sqrt s)`$ in coefficients. Multiplication by the backup mass gives the term $`\lambda(q/\rho)L_\pi(D)`$ up to the stated errors. When $`q=0`$ the backup channel is exactly $K$, and the linear term is omitted. In subtracting no-signal information the two membership coefficients average back to their original values.

Take $`\lambda=\delta/[(\kappa-C_1\epsilon)d(q)]`$ for a large fixed $`C_1`$. Since $`d(q)\gtrsim\epsilon^{2N}`$, we have

```math
 s^{1/4}/d(q)+\lambda/d(q)=o(\epsilon).
```

Thus (7) saves at least $`\delta`$ at reverse price at most $`\delta/\kappa+O(\delta s^\gamma)`$. This proves the first bound of (3) and $`B(v)-r_0\le O(R\max(v,\delta)^\gamma)`$, extending to larger $v$ by $`B(v)\le R`$. For $`v\le\delta`$ also use $`B(v)-r_0\le O(R\sqrt{v/\delta})`$ from [`1fc11c8f4` (5)](j20-timing-inclusion-tight.md#a-ball-about-independence), whose anchor premises hold by (2) and `bbc6a87ce`. Take the smaller bound, splitting at $`v=\delta^{1+2\gamma}`$. This proves (3) with $`\theta=\gamma/(1+2\gamma)`$.

## How the power bound yields one threshold

Write $`x=(R-r_0)/R`$ and $`b=b_\beta`$. The [relative reserve and profile estimates](j20-timing-inclusion-tight.md#a-relative-reserve) at `1fc11c8f4` give for fixed positive constants $k,c$,

```math
 b\ge r_0+k x^2R,\qquad B(v)\le b+2vxR,\qquad A_p\le (1-ct(p))A .
 \qquad (8)
```

Here $`A_p`$ is signal information conditional on the input drawn via the two rows $p$ given membership and independently of the signal at fixed membership. The earlier [bounded covering argument for one factor of two](j20-timing-inclusion-tight.md#a-fixed-number-of-choices-per-factor-of-two) also applies since $`r_0\gtrsim R`$. It uses the stronger conditional reserve $`b\ge\min_{F_p\le f} A_p+ct(p)r_0`$ from the common base and the compact family of normalized discount profiles. In particular each band $`u\le t(p)\le2u`$ can be served with boundedly many experiments at exact prices $`A_p\le b`$, $`F_p\le f`$ uniformly in the budget and overlap.

For $`x=0`$ the common raw optimizer suffices. Otherwise by (3) and (8) a single raw optimizer on $`t(p)\le c_0 x^{2/\theta}`$ suffices for fixed small $`c_0\gt0`$. Minimax applies on every such ball by convexity of $t$ and concavity of the forward price in $p$. For $x$ bounded away from zero, boundedly many factors of two cover the rest. For sufficiently small $x$, the optimizer at $`B(v)`$ serves all $`v\sqrt x\le t(p)\le v`$. Indeed its conditional discount is at least $`cv\sqrt x\,r_0\ge2vxR`$. Starting at $`v=1`$ and multiplying by $`\sqrt x`$ a fixed integer number of times greater than $`4/\theta`$ reaches the first ball for all sufficiently small $x$.

A bounded number of experiments thus suffices on the entire prior domain. The [conditional proposal implementation](j20-timing-inclusion-profiles.md#from-the-menu-to-a-wire-protocol) uses one reverse word followed by one forward word with the same worst-path caps at arbitrarily small slack. Alice uses her input word as side information for the signal. Bob uses the membership and decoded branch's true signal as side information for the potential reports. Mixtures of word proposals cover the designated priors without a preliminary announcement. The requested ideal report is correct by the moment. Choosing one experiment publicly once for the whole word gives overlap at least the reciprocal of their number in the limit. This proves (1).

## Verification scope

[Python](j20-timing-inclusion-slope.py) checks 486 perturbations with a nontrivial column kernel and nonunique maximizing inputs, 8,918 exact cell compensations including support zeros, and the scale-gap arithmetic. It uses rational rows and floating point information. [Lean](j20-timing-inclusion-slope.lean) verifies the scalar remainder bound, displacement enlargement, compensation identity and band arithmetic. The four declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The projections, information estimates, compactness and protocol reductions are handwritten. These are author checks. Independent verification and priority remain open.

```sh
p="metrics/information-dec20b/j20-timing-inclusion-slope"
python3.13 -B "$p.py"
file="$PWD/$p.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$file")
```

Together with [`1fc11c8f4`](j20-timing-inclusion-tight.md) this leaves the intermediate capacity power with nonunique maximizing inputs for the uniform small-overlap comparison. The inclusion at general fixed overlap needs more than a bounded menu.
