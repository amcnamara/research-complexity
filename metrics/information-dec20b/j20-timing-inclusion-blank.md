# One informative signal value suffices for an erased report with a blank input

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [the one-mark test](j20-timing-inclusion-mark.md) at `b1df5f2f7`

**At every forward rate and every positive overlap the normalized receiver and wire prices are equal for this family.** It includes all binary-output channels with a deterministic input, as well as multivalued reports with overlapping supports. The same two-word code achieves vanishing error on the wire. For the nontrivial erasures the optimal signal can deliberately leave some requested sites unmarked. This is a different operation from covering the requests.

## Family and prices

Fix a nonempty set of active input letters, a distinct blank input and a distinct blank output. On a finite set of nonblank outputs let $Q$ be a positive probability law and $`E_x`$ sets indexed by active inputs, satisfying

```math
 Q(E_x)=\theta\gt0\quad\text{for every active }x,\qquad
 \sum_{x:y\in E_x}\pi_x=\theta\quad\text{for every nonblank }y
 \qquad (1)
```

for some probability law $`\pi`$ on active inputs. Write $`W_x=Q(\cdot\mid E_x)`$. The channel $`K_e`$ reports blank at the blank input. On any active input $x$ it reports a draw from $`W_x`$ with probability $`0\lt e\le1`$ and blank otherwise. All alphabets and the channel are fixed before the length limit. Additional rows in the convex hull of these rows are allowed.

Examples include labeled payloads with common reveal probability, taking singleton sets and uniform laws. Overlap of nonblank supports is allowed. For example, use any simple regular graph of positive degree on the nonblank outputs, with its edges as active inputs and $`E_x`$ the two endpoints. Both uniform laws satisfy (1). The graph may even be a triangle disjoint from a square. Its edges do not form a transitive family. For binary outputs with one deterministic input, take that deterministic output as blank, one active row with maximal probability $e$ of the other output, and $`\theta=1`$. Every remaining row is a convex combination. The constant case costs zero.

As in [the common coding comparison](j20-timing-inclusion-posterior.md#the-two-rates-and-the-deficit), Bob has a binary request mask of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Alice has any input word. Bob speaks once, Alice replies once, and Bob produces the report. There is no preliminary header. Shared independent coins are free and private tapes are independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ at the worst word pair with the independent product of $`K_e`$ on requests and dummies elsewhere. Overlap is one minus whole-word TV after averaging coins.

Use nats, multiplying bit lengths by $`\ln2`$, and closed limiting upper rates per coordinate. Write $`w_\beta(f)`$ for the least reverse rate at forward rate $f$ with worst-path lengths including framing. Write $`b_\beta(f)`$ for the least $r$ at receiver information budgets $`(\beta r,\beta f)`$ in reverse and forward order. These charges condition on the recipient's fixed input, own tape and seed, maximizing over recipient values and sender priors separately.

Put $`M=-\ln\theta`$ and use binary entropy $h$ in nats. Define

```math
 \phi_p(z)=h(pz)-p h(z)+pz M,\qquad
 C(z)=\max_{0\le p\le1}\phi_p(z).
 \qquad (2)
```

For $`z\gt0`$ the maximizing $p$ is $`\min\{1,1/[z(1+\exp(h(z)/z-M))]\}`$ by differentiation. At $`M=0`$ compare [Montanari and Urbanke, v1, (6.5)–(6.6)](https://arxiv.org/pdf/0704.2857v1#page=38) for the ordinary Z-channel capacity, with their crossover equal to $`1-z`$. Here the relevant $z$ is chosen jointly with a request signal under an additional rate constraint.

**Formula.** For $`\rho C(e)\le f\lt C(e)`$,

```math
 \begin{aligned}
 w_\beta(f)=b_\beta(f)=w_1(f)
 &=\min_{e\le z\le1,\ \rho e C(z)\le fz}
 \left[h(m)-\rho h(e/z)-(1-\rho)h\left(\frac{m-\rho e/z}{1-\rho}\right)\right],\\[0pt]
 m&=f/C(z).
 \qquad (3)
 \end{aligned}
```

For $`f\ge C(e)`$ the reverse prices are zero and for $`f\lt\rho C(e)`$ simulation is impossible. The search in (3) is one-dimensional, including for arbitrarily many nonblank symbols. At a minimizer send a signal that marks a fraction $`e/z`$ of requests and $`(m-\rho e/z)/(1-\rho)`$ of nonrequests in probability. On marks use the potential reply channel $`K_z`$, and elsewhere output blank. The mark probability averaged over membership is $m$.

## Reduction to independent priors

The capacity of $`K_z`$ is $`C(z)`$. Indeed at active input probability $p$, the nonblank indicator gives the first two terms of (2). Conditional on nonblank, the remaining information is at most $M$ since every active row of $W$ has divergence $M$ to $Q$. Equality holds with active inputs drawn according to $`\pi`$, which gives output $Q$ on a reveal. Extra rows from the convex hull may be ignored for lower bounds. Extend every potential channel to such rows by the same convex combinations for coding. This preserves the prescribed mean channel, and cannot increase capacity by data processing.

Use [the independent bound and common signal coding](j20-timing-inclusion-mark.md#model-and-mark) at (2) there. For single membership $`S\sim\mathrm{Bernoulli}(\rho)`$, let $U$ be a signal drawn from membership, $`q=P(S=1\mid U)`$ and $`D_U`$ a potential report channel from the input at each signal. It must satisfy $`\mathbb E qD_U=\rho K_e`$. At each input prior independent of membership, both reverse prices are bounded below by the minimum $`A=h(\rho)-\mathbb E h(q)`$ subject to mean potential channel information at most $f$ for this prior. This bound permits a different rule for each prior. Conversely a common rule with forward information at most $f$ for every pair of conditional input laws achieves $`w_1(f)\le A`$. In particular a sufficient condition is that the mean of the individual channel capacities be at most $f$. With public activation of the wire code at probability $`\beta`$ we have $`b_\beta(f)\le w_1(f)`$.

Use a prior with active probability $p$ and conditional law $`\pi`$ on the active inputs. At positive posterior each $`D_U`$ is supported on the prescribed rows almost surely. At zero posterior replace it by a constant blank, which cannot cost more. Let $z$ be the mean nonblank probability over active inputs weighted by $`\pi`$ at this signal. Its information at the test prior is **at least** $`\phi_p(z)`$. Indeed first keep just the indicators of active input and nonblank output. On a nonblank outcome $y$ the conditional active input is supported on letters with $`y\in E_x`$, a set of $`\pi`$-mass $`\theta`$. Its divergence to $`\pi`$ is at least $M$. This contributes at least $`pz M`$ by the decomposition into information about the active indicator and conditional information given that indicator. The same bound holds at the endpoint priors. No symmetry of the candidate response is assumed.

Consequently work with laws $`\mu`$ on $`(q,z)\in[0,1]^2`$ satisfying

```math
 \mathbb E q=\rho,\qquad \mathbb E qz=\rho e.
 \qquad (4)
```

A lower bound on either reverse price is

```math
 r(f)=\min_\mu\left\{A:\ \max_p\mathbb E_\mu\phi_p(z)\le f\right\}.
 \qquad (5)
```

To justify simultaneous priors in (5), the measures satisfying (4) and a reverse cap are compact convex. If no member met all forward bounds, a finite subfamily would fail by compactness. Separate the compact convex vector of prices from the closed lower orthant and normalize the nonnegative separating weights. At the mixture of the corresponding values of $p$, concavity of (2) would then violate the independent bound. This is the [common minimax step](j20-timing-inclusion-posterior.md#common-coding-and-minimax) at `7175416fc`.

For any law (4) the forward maximum in (5) is at least $`\rho C(e)`$. Keep only the terms weighted by $q$ and use convexity of $`\phi_p`$ in $z$, then take a maximizing $p$ for (2) at $e$. Revealing membership attains this lower endpoint. At zero reverse price $`q=\rho`$ almost surely, so convexity forces $`f\ge C(e)`$, attained without a signal. If $`e=1`$, (4) forces $`z=1`$ at positive posterior. Use blank on zero posterior. The mean capacity then equals the maximum in (5) and the single mark indicating positive posterior suffices by averaging the positive posteriors. We treat $`0\lt e\lt1`$ next.


## Why only one informative value is needed

First let $`\rho C(e)\lt f\lt C(e)`$. The function $`r(f)`$ in (5) is convex by mixing, strictly positive here and zero at $`C(e)`$. Thus a supporting slope at this interior point is finite and strictly negative. Write it as $`-1/\lambda`$, $`\lambda\gt0`$. Any optimum in (5) minimizes $`\lambda A+\max_p\mathbb E_\mu\phi_p(z)`$ over (4). There exists a single $p$ such that the same measure minimizes $`\lambda A+\mathbb E_\mu\phi_p(z)`$ and this $p$ is maximizing at the measure. Indeed apply the separation argument for (5) to the weighted objective at values strictly below its optimum and pass to a limit of $p$.

At this $p$ the optimum is supported on maximizers of

```math
 \lambda h(q)-u q+v qz-\phi_p(z)
 \qquad (6)
```

for some finite real $`u,v`$. The required moment pair is interior to the triangle $`0\le\mathbb E qz\le\mathbb E q\le1`$. Take a supporting plane to the concave maximum of $`\mathbb E[\lambda h(q)-\phi_p(z)]`$ as a function of the moments there. Point masses give the bound (6), and optimality forces equality almost surely. No maximizer has $`q=0`$ or $`q=1`$ because the entropy term has infinite inward derivative and all other terms are affine in $q$ at fixed $z$.

The maximizing $p$ cannot be zero since $`\mathbb E z\gt0`$ and any interior $p$ has positive mean information. Also $`v\gt0`$ since otherwise the maximizer in $z$ is zero, apart from the impossible case of zero information for every used value at a maximizing $p$. If $`p=1`$ with $`M\gt0`$, maximizing over $z$ adds $`\max(0,vq-M)`$ to the first two terms of (6). An interior upward corner cannot maximize and hence $z$ is always zero or one. Some positive mass is at one by (4). But then $`\mathbb E\phi_p(z)`$ is that mass times $`h(p)+p M`$, whose maximum is interior. For $`p=1,M=0`$ mean information would vanish. Thus $`0\lt p\lt1`$.

Put $`k=v/p`$, $`R=\exp(kq-M)`$ and write $`G(q)=\max_z(vqz-\phi_p(z))`$. The derivative of $`\phi_p`$ in $z$ is

```math
 p\left[M+\ln\frac{1-pz}{p(1-z)}\right],
```

strictly increasing to infinity. Therefore the unique maximizing value is

```math
 z(q)=
 \begin{cases}
 0& R\le1/p,\\[0pt]
 (R-1/p)/(R-1)&R\gt1/p .
 \end{cases}
 \qquad (7)
```

Thus $`G'=v z(q)`$ is continuous. On the positive branch

```math
 G''(q)=(1-p)k^2\frac{R}{(R-1)^2},\qquad
 q(1-q)G''(q)\ \text{is strictly decreasing}.
 \qquad (8)
```

In fact, the derivative of the scaled curvature has the sign of

```math
 (1-2q)(R-1)-(1-q)kq(R+1).
```

This is negative since $`kq\ge\ln R\ge 1-1/R`$ and $`R\gt1`$. The factor $`q(1-q)`$ is crucial because the curvature competing with (8) is exactly $`-\lambda/[q(1-q)]`$.

It follows that $`\lambda h(q)-u q+G(q)`$ on the open positive branch is either strictly concave or first strictly convex then strictly concave. Indeed the scaled second derivative decreases to $`-\lambda`$. Hence there is at most one maximizer in that branch. On the remaining interval with $`z=0`$ strict concavity also gives at most one maximizer, including the transition point. There must be a positive branch atom by (4). A single atom overall would have $`q=\rho`$ and could not meet the assumed $`f\lt C(e)`$.

## From the supporting plane to two messages

Let $m$ be the mass at the sole positive value $z$. For this rule $`\max_p\mathbb E\phi_p=m C(z)`$. Use $`K_z`$ there and blank elsewhere. The mean of the channel capacities is now the same as the independent lower bound. Thus the common coding rule achieves both prices. More explicitly, the request mark probability is $`e/z`$ by (4), and the mark posterior exceeds the other posterior by (7). Therefore $`e\le z\le1`$, $`\rho e/z\le m\le e/z`$ and the reverse cost is the expression in (3). With free shared coins, transmit a word of independent marks by a shared race at this information rate. Send the potential report by a second race conditioned on marks and discard the nonrequested sites. The product proposals, concentration and finite rate slack in [the common implementation](j20-timing-inclusion-posterior.md#common-coding-and-minimax) give worst-pair vanishing error. Diagonal choice removes the slack.

For any $`e\le z\le1`$, convexity of capacity in the channel gives $`C(z)/z\ge C(e)/e`$. Hence $`f/C(z)\lt e/z`$. At fixed $z$ increasing $m$ toward $`e/z`$ lowers reverse cost by postprocessing the mark with independent resampling at its request probability. So take $`m=f/C(z)`$ subject to $`\rho e/z\le m`$. Conversely every feasible $z$ in (3) gives a legal mark and code. This proves (3) for the interior, including the separate case $`e=1`$ above. At $`f=\rho C(e)`$ let larger forward budgets decrease to the endpoint. A convergent subsequence of their minimizing $z$ gives a feasible mark there by continuity, and its price is necessary by monotonicity of both operational prices. This proves the endpoint too.

When $`e\lt1`$ and the forward budget is interior, the construction from (6) has both posteriors strictly positive. Its informative value satisfies $`z\gt e`$, since the unmarked outcome has positive request mass. Thus the coded mark omits some requests and compensates with a higher reveal rate on marks. For the binary Z-channel the ordinary cover $`z=e`$ even loses strictly by [the common-output obstruction](j20-timing-inclusion-mark.md#when-some-interior-mark-passes) and uniqueness of its maximizing law. No freedom to miss a requested **report** is added. The mixture on every requested row is exactly $`K_e`$.

This proof uses the fixed reveal probability and the two balancing conditions (1). It leaves open arbitrary unequal reveal probabilities and the unrestricted inclusion. The [paired counterexample](j20-timing-inclusion-pairs.md) has an additional payload branch tied to one of the two input values. The common argument here has no such branch.


## Evidence

At half density and reveal probability one half with forward budget three quarters of capacity, the simple cover costs about 0.216 nats. Testing the scalar formula on a grid gives about 0.115 nats for a Z-channel and 0.065 for the triangle and square. These are numerical upper bounds.

[Python](j20-timing-inclusion-blank.py) checks 1,024 incidence bounds, 4,696 positive branch curvature comparisons, 380,160 dual comparisons and 81 forward budgets. [Lean](j20-timing-inclusion-blank.lean) checks the response equation, log estimate, curvature sign and scalar budget implication. The four declarations use only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The entropy argument, supporting planes, differentiation and coding are handwritten. Priority and independent review remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-blank"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
