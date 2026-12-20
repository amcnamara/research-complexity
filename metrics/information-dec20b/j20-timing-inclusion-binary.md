# A positive binary channel separates the communication prices

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [uniform low-overlap pricing](j20-timing-inclusion-profiles.md) at `5096e261a`

**At every fixed interior request density, a strictly positive two-input, two-output channel has a forward budget where the normalized receiver price is strictly higher than the wire price for all sufficiently small positive overlaps.** The inequality persists in an open neighborhood of the channel and forward budget. The examples can approach a binary symmetric channel. For each such asymmetric channel, [the default-output theorem](j20-timing-inclusion-column.md) at `d46d4a402` gives equality near the minimum forward budget for every overlap. So the comparison can change with the forward budget on the same finite channel, at the same error tolerance.

The direction of the strict inequality agrees with [`e98782f44`](j20-timing.md). That separation allowed a channel depending on any prescribed overlap. Here the mechanism uses smooth binary response probabilities throughout. There are no rare large payloads. This result leaves open whether dividing receiver prices by overlap always suffices for the wire.

## Model and the gap we need

Bob knows any request word of prescribed weight fraction tending to $`0\lt\rho\lt1`$. Alice knows any input word. Bob sends one word, Alice replies once and Bob reports independent draws of the finite channel $K$ on requests and dummies elsewhere. No earlier header is permitted. Independent shared coins are unlimited and private tapes are independent. Require limiting inferior overlap at least $`0\lt\beta\le1`$ at the worst pair, using one minus whole-report TV after averaging the coins.

Use closed limiting upper rates per site in **nats**, multiplying lengths by $`\ln2`$. At forward rate $f$ let $`w_\beta`$ denote the least reverse rate with worst-path lengths including framing. Write $`b_\beta`$ for the least $r$ at receiver information budgets $`(\beta r,\beta f)`$, reverse then forward. The charges take the supremum over recipient input values and sender priors, conditioning on the fixed recipient input, own tape and seed.

Use a posterior $q$ for single membership and a binary potential report channel $D$ at each value of the first signal. The law of $`(q,D)`$ ranges over all probability measures with

```math
 \mathbb E q=\rho,\qquad \mathbb E qD=\rho K .
 \qquad (1)
```

Let $h$ denote binary entropy in nats, $`A=h(\rho)-\mathbb E h(q)`$ and $`I_p(D)`$ channel information at probability $p$ of input one. Define

```math
 \begin{aligned}
 r_0&=\min\{ A:\max_{p}\mathbb E I_p(D)\le f\},\\[0pt]
 r_c&=\min\{ A:\max_{p_0,p_1}\mathbb E[(1-q)I_{p_0}(D)+q I_{p_1}(D)]\le f\}.
 \qquad (2)
 \end{aligned}
```

By [independent minimax](j20-timing-inclusion-posterior.md#common-coding-and-minimax) the first agrees with the supremum of the separate independent prior minima. Both minima exist at feasible forward rates by compactness. Write $`C(K)=\max_p I_p(K)`$. It suffices to find $K$ and $`\rho C(K)\lt f\lt C(K)`$ with $`r_c\gt r_0`$. Indeed (1) and (5) of [`5096e261a`](j20-timing-inclusion-profiles.md#exact-inclusion-on-families-with-a-positive-margin), converting prices back to bits there, then give

```math
 w_\beta\lt b_\beta\qquad(0\lt\beta\le\beta_0)
 \qquad (3)
```

for some $`\beta_0\gt0`$. The wire price converges to the separate correlated prior price while the normalized receiver stays bounded strictly above that limit. This step compares all operational protocols. Inequality between the two one-letter minima alone would not justify the conclusion without that result.

## Exposing a unique independent optimizer

We construct the two posterior values and channels first. Parameterize $D$ by its output-one probabilities $`r,s`$ on input zero and one, and set $`T=(1-p)r+ps`$. Thus

```math
 I_p(D)=h(T)-(1-p)h(r)-p h(s).
```

Choose a positive constant $k$ and a small parameter $`\eta`$. Write $`p=1/2-c\eta`$ with bounded $c$ to be chosen. Use the linear functional and its optimized value

```math
 \begin{aligned}
 B(D)&=k[-(1-p)(1+\eta)r+p(1-\eta)s],\\[0pt]
 G(q)&=\max_D\{qB(D)-I_p(D)\}.
 \qquad (4)
 \end{aligned}
```

For $`q\gt0`$ the optimum is unique. In detail, for any proposed output probability $t$ the weighted mean row divergence to $t$ equals $`I_p(D)`$ plus the divergence of $T$ to $t$. Thus one may maximize jointly over the rows and $t$. Optimizing the rows by exponential tilting first gives

```math
 G(q)=\max_{0\le t\le1}
 \left[(1-p)\ln(1-t+t e^{-kq(1+\eta)})+
 p\ln(1-t+t e^{kq(1-\eta)})\right].
 \qquad (5)
```

This is strictly concave in $t$. The maximizing proposal equals the actual $T$ by the divergence decomposition. If interior, the optimizing rows satisfy

```math
 \ell(r)=\ell(T)-kq(1+\eta),\qquad
 \ell(s)=\ell(T)+kq(1-\eta),\qquad
 \ell(x)=\ln\frac{x}{1-x}.
 \qquad (6)
```

The boundary proposals give unique constant channels. Compare [Matějka and McKay, Theorem 1, (13) in the authors' 41-page version](https://alisdairmckay.com/pdfs/logit.pdf#page=15) for conditional logit choice with unconditional probabilities as weights under a mutual information cost. Here we need to select two distinct posteriors and one input prior simultaneously to enforce a channel moment and a separate forward cap.

At $`\eta=0`$ we have $`p=T=1/2`$ and $`G(q)=\ln\cosh(kq/2)`$. At each fixed $`q\gt0`$ the optimum is interior and stays smooth in a neighborhood by strict negative second derivative in (5). At $`q=0`$ only continuity of the value is used.

### Two separated maxima

For all sufficiently small $`\lambda\gt0`$, at symmetry there is a slope $u$ such that

```math
 G(q)+\lambda h(q)-u q
 \qquad (7)
```

has exactly two global maxima $`q_-\lt q_+`$, interior and with strictly negative second derivatives. They tend to zero and one respectively as $`\lambda\downarrow0`$.

To see this, when $`\lambda=0`$ the chord slope $`u_0=G(1)-G(0)`$ makes the endpoints the only maxima by strict convexity. Take small fixed disjoint endpoint neighborhoods. For $u$ sufficiently close to $`u_0`$ and $`\lambda`$ small, all maximizers lie in these neighborhoods by compactness. In each neighborhood the maximum occurs at a single interior point with strictly negative second derivative. Indeed the derivative of $`G-uq`$ has strict negative sign near zero and strict positive sign near one. At the outer endpoints the entropy derivative points inward with infinite magnitude. The scaled second derivative is

```math
 q(1-q)\frac{k^2}{4\cosh^2(kq/2)}-\lambda .
```

The first term increases strictly near zero and decreases strictly near one. Shrinking the neighborhoods first and taking small enough $`\lambda`$ proves the claimed shape and uniqueness there. The difference between the two maximum values changes sign at slopes on either side of $`u_0`$ by continuity from zero penalty. An equalizing slope exists. As $`\lambda`$ decreases to zero any limit of such slopes must equal $`u_0`$ since the limiting maxima are in distinct neighborhoods. The endpoint limits follow.

Fix small $`\lambda`$ for the rest of the construction. The equalizing slope and both maxima continue smoothly for $`(\eta,p)`$ near $`(0,1/2)`$, treating the two parameters temporarily as independent. Indeed the strict local maxima continue smoothly and the derivative of the high minus low height with respect to $u$ is $`q_- -q_+\ne0`$. The implicit function theorem gives the adjusted slope, and compactness excludes any other global maxima using uniform continuity of (5). Denote the two optimizing channels by $`D_-,D_+`$.

### One prior can balance the contacts in just one way

Write $`g(D,p)=\partial_p I_p(D)`$, differentiating at **fixed** $D$. At the symmetric point this vanishes separately at every optimizer for $`q\gt0`$. Put $`x=kq/2`$, $`m=\tanh x`$, evaluated at symmetry. The two optimal row probabilities there are $`(1-m)/2,(1+m)/2`$. On varying $`\eta`$ with $`p=1/2-c\eta`$, the first variation of $g$ evaluated at the moving optimal channel is

```math
 \frac14\frac{d}{d\eta}g(D,p)\bigg|_{\eta=0}
 =\frac{m-x(1-m^2)}m[c-c_*(x)],
 \qquad
 c_*(x)=\frac{x(x-m)(1-m^2)}{2m[m-x(1-m^2)]}.
 \qquad (8)
```

For detail the motion of $q$ has zero contribution because the unperturbed $g$ vanishes identically in a neighborhood of either $q$. At fixed $q$ the two row derivatives coincide by (6). Calling this common derivative $d$ gives

```math
 T'=d-cm,\qquad d=(1-m^2)(T'-x/2),\qquad
 d=-(1-m^2)(cm+x/2)/m^2 .
```

Differentiate $`g=-\ell(T)(s-r)+h(r)-h(s)`$. One quarter of its derivative equals $`(x-m)d+cm^2`$, which gives (8). The prefactor in (8) is positive since $`\sinh(2x)\gt2x`$. Expansion $`m=x-x^3/3+O(x^5)`$ gives $`c_*(0+)=1/4`$, and exponential decay of $`1-m^2`$ gives $`c_*(+\infty)=0`$.

Now first choose $k$ large enough that $`c_*(k/2)\lt1/8`$. Next fix $`\lambda`$ small enough that at symmetry the two thresholds in (8) are strictly ordered, the low contact's threshold larger, and $`q_-\lt\rho\lt q_+`$. Use weights $`w_-,w_+`$ positive and summing to one with $`w_-q_-+w_+q_+=\rho`$, updated as the contacts move. By smoothness,

```math
 \sum_{i\in\{-,+\}} w_i g(D_i,p)=0,\qquad
 g(D_-,p)\lt0\lt g(D_+,p)
 \qquad (9)
```

can be achieved for every sufficiently small positive $`\eta`$. Indeed the derivative of the sum at zero is the weighted sum of (8) times four, strictly increasing affine in $c$ with root strictly between the two thresholds. Choose two fixed values of $c$ strictly between the thresholds bracketing that root. The perturbed sum has opposite signs there by the first variations. The separate signs in (9) hold uniformly between them by smoothness, so the intermediate value theorem gives the result.

## From the two contacts to the operational comparison

Set

```math
 K=\rho^{-1}\sum_i w_i q_i D_i,\qquad
 f=\sum_i w_i I_p(D_i),\qquad R=h(\rho)-\sum_i w_i h(q_i).
 \qquad (10)
```

Both channels have positive entries and strictly increasing output-one probabilities. So does $K$. As $`\eta\downarrow0`$ these examples approach the binary symmetric channel given by the same formula at symmetry. The price $R$ is positive by strict entropy concavity. Equation (9) and concavity in the input prior give $`\max_\pi\sum_i w_i I_\pi(D_i)=f`$.

For any competing law in (1) the pointwise bound (4), (7) gives

```math
 \mathbb E I_p(D)+\lambda A\ge f+\lambda R .
 \qquad (11)
```

Indeed $`\mathbb E q B(D)=\rho B(K)`$ and the slope term has fixed expectation too. Both contacts attain equality. For an independent feasible law with $`A\le R`$, equality follows in (11) and $`A=R`$. Thus $`r_0=R`$. The law is unique since equality requires the two indicated posteriors, the unique optimizing channel at each and the weights fixed by the mean.

Testing the constant signal $`(\rho,K)`$ in (11) shows $`C(K)\gt f`$. For a capacity prior $`p_*`$ of $K$, necessarily interior, we also have

```math
 f\ge\sum_i w_i I_{p_*}(D_i)
 \gt \sum_i w_i q_i I_{p_*}(D_i)
 \ge \rho I_{p_*}(K)
```

by positivity of the information at both contacts and convexity in the channel. So $f$ is strictly interior as required.

With both conditional priors equal to $p$, the common forward test on this law equals $f$. Its derivative in the **requested** input prior alone equals

```math
 \sum_i w_i q_i g(D_i,p)=w_+(q_+-q_-)g(D_+,p)\gt0 .
```

Increasing that prior slightly violates the common cap. Uniqueness and compactness imply $`r_c\gt r_0`$, proving (3). In particular the channel cannot be symmetric, since a symmetric channel can average each competing law with its simultaneously relabelled version. For that average each weighted forward term is maximized at the fair prior, giving $`r_c=r_0`$.

## Persistence

Fix the density. Both minima in (2) are lower semicontinuous in $`(K,f)`$ by taking weak limits on the compact space of posterior and channel pairs. At our point $`r_0`$ is also upper semicontinuous. First mix in an arbitrarily small amount of the signal revealing membership, with channel $K$ on requests and a constant channel elsewhere. This gives strict forward slack since $`\rho C(K)\lt f`$. For an arbitrarily small fixed $`\gamma\gt0`$ write

```math
 K'=(1-\gamma)K+\gamma H
```

for all sufficiently nearby $`K'`$, where $H$ is a channel by positivity of $K$. Mixing in the signal $`(\rho,H)`$ with probability $`\gamma`$ costs at most $`\gamma\ln2`$ extra forward and cannot increase the reverse price. Take $`\gamma`$ small relative to the slack. The resulting laws work for all nearby forward budgets as well. This proves upper semicontinuity.

Consequently $`r_0`$, $`r_c-r_0`$ and $`(f-\rho C(K))/f`$ retain positive lower bounds in a neighborhood. The uniform bounds (1) and (5) of [the profile result](j20-timing-inclusion-profiles.md) give (3) there with a single overlap threshold, by taking the additive wire allowance strictly smaller than the receiver margin. No uniform threshold as the examples approach symmetry is asserted.

## Checks and limits

[Python](j20-timing-inclusion-binary.py) checks the contact equations, row derivatives, exposed values against a grid and the effects of varying the two priors separately. These are floating-point diagnostics. The existence argument uses continuity and strict inequalities. [Lean](j20-timing-inclusion-binary.lean) checks the scalar algebra of (8), the requested derivative sign from (9) and equality from (11) under the two caps. The analysis, operational transfer and stability argument are handwritten. Independent review and priority remain open.

Nine floating-point witnesses across three densities and three parameter pairs passed, including 90,000 proposed posteriors in the dual check. The four Lean declarations use only `propext`, `Classical.choice` and `Quot.sound`.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-binary"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
