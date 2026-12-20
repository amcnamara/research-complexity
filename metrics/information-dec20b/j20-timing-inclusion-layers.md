# Two-message compression for rare reports with unequal payloads

TIMING · `j20-timing-inclusion` · 20 December 2026 · family test after [`7175416fc`](j20-timing-inclusion-posterior.md)

**At each fixed positive error below one, dividing receiver prices by the required overlap suffices for the family below once the payloads are sufficiently large and the long reveal sufficiently rare.** In fact the first wire price can be strictly smaller. The proof covers every positive capacity gap bounded away from zero, including arbitrarily large gaps. It does not assume the sublinear posterior total correlation condition in `7175416fc`. The fixed finite channel is chosen before taking block lengths to infinity.

## Rates

Use [the two-message regions](j20-timing-inclusion-posterior.md#the-two-rates-and-the-deficit) with $`0\lt\rho\lt1`$. Bob sees any membership of prescribed weight tending in fraction to $`\rho`$. Alice sees the word of inputs. Bob sends one word, Alice replies once and Bob reports. There is no header before Bob speaks. All shared coins are independent and free. Private tapes are independent. On each request a short input reveals its labeled $m$ bits, while a long input reveals its labeled $N$ bits with probability $t$ and otherwise returns a blank. The target is a product with dummies off requests. The requirement is limiting inferior worst-pair overlap at least $`\beta`$, using one minus whole-report TV after averaging coins.

Let $`\mathcal W_\beta`$ denote worst-path bit rates per site, including all framing. Let $`\mathcal R_\beta`$ denote rates for information received with receiver input fixed, its tape and seed conditioned on, maximizing over the fixed input and all priors on the other word separately in each direction. Rates are in reverse then forward order. Put

```math
 b=\frac{\rho(tN-m)}{(1-\rho)m}\gt0,\qquad
 f(c)=\rho tN+(1-\rho)mc,\qquad 0\lt c\lt1 .
 \qquad (1)
```

For $`0\lt\beta\le1`$ define $`L_\beta(c)`$ as the infimum of $r$ with $`(\beta r,\beta f(c))\in\mathcal R_\beta`$. Define $`W_\beta(c)`$ as the infimum of $r$ with $`(r,f(c))\in\mathcal W_\beta`$. Let $h$ be binary entropy. For a continuous function $`R(\rho,b,c)`$ specified in (4), we prove the finite-channel comparisons

```math
 \begin{aligned}
 R(\rho,b,c)&\le L_\beta(c)\le W_1(c),\\[0pt]
 W_1(c)&\le R(\rho,b,c')+h(\rho t)
 \quad\text{if }0\lt c'\lt c,\quad (1-\rho)m(c-c')\gt2.
 \end{aligned}
 \qquad (2)
```

The first line uses public activation for the upper bound. For **each fixed** $`0\lt\beta\lt1`$ there is also a strict saving

```math
 W_\beta(c)\lt R(\rho,b,c)\le L_\beta(c)
 \qquad (3)
```

for all sufficiently large $m$ and sufficiently small $`t\gt0`$. This holds uniformly when $`\rho,c`$ range in compact subintervals of $`(0,1)`$ and $`b\ge b_0\gt0`$. In particular along these parameter ranges $`L_\beta(c)`$ and $`W_1(c)`$ both differ from $`R(\rho,b,c)`$ by terms vanishing as $`m\to\infty`$ and $`t\to0`$. The saving in (3) can be uniform and positive. We take the block limit first at each fixed choice of parameters. No growing-alphabet coding theorem is assumed.

The same comparisons hold if there are several disjoint labeled short classes with bit sizes at most $m$ and several long classes all using probability $t$ with sizes at most $N$, provided both maxima occur. Replace 2 in (2) by the number of bits needed for a class label plus a presence bit. For (3) bound this overhead by $`o(m)`$. Restrict to the two maximizing classes for a lower bound and pad the payloads for the upper bound.

## The price of a refinement

Let $S$ be a membership bit of mean $`\rho`$, and $V$ the short indicator in a test with one probabilities $`a,g`$ given request and nonrequest. Use a binary mark $`K_d`$ including all requests and fraction $d$ in probability of the nonrequests, independently of $V$ given $S$. Put $`F_{a,g}(d)=I(S;K_d\mid V)`$ and $`k=(1-\rho)/\rho`$. The slope and the price are

```math
 \begin{aligned}
 G_{a,g}(u)&=-F'_{a,g}(u)
 =(1-\rho)\sum_{i=0}^1 y_i\log_2(1+x_i/(ku y_i)),\\[0pt]
 M(u,d)&=\max_{0\le a,g\le1,\ dg-ba\ge c} G_{a,g}(u),\\[0pt]
 R(\rho,b,c)&=\int_c^1 M(u,u)\,du .
 \end{aligned}
 \qquad (4)
```

Here $`(x_1,y_1)=(a,g)`$ and $`(x_0,y_0)=(1-a,1-g)`$. Set a zero-weight term to zero. The slope follows by differentiating the entropy of the mark given the test and subtracting $`(1-\rho)h(u)`$ before differentiation. It is continuous up to the type boundaries and has its left value at one.

For $`c\le d\le1`$ the maximization is continuous in all parameters including the limit $`b\to\infty`$, understood with $`a=0`$ there. Indeed take $`g\in[c/d,1]`$ and $`a\in[0,\min(1,(dg-c)/b)]`$ by rescaling two unit intervals. This gives continuity also of the integral and uniform continuity on the compact ranges above using $`1/b`$ as parameter.

At half density and infinite limiting gap this is [the earlier limiting integral](../information-dec20/i20-timing-intersection.md#what-one-first-message-must-provide) of `b221a52b3` checked at [`c43c15223`](../information-dec20/i20-check-intersection.md). In general different levels can have distinct optimizing tests with two nontrivial likelihood ratios. We need to combine their lower bounds on the same first message. [Tian and Diggavi, v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) address refinement under a given degradation order. The order here must follow from the price optimization.

## The hardest tests are ordered

For finite $b$, one can choose maximizers at $`M(d,d)`$ for all $`c\le d\le1`$ such that **decreasing $d$ makes the test more informative**. That is, every earlier, weaker observation is obtainable by random postprocessing of a stronger one, independent of $S$ given the stronger observation.

It is useful to study the same formula up to $`d=b+c`$ even when this exceeds one, purely as an optimization. For $`d\ge b+c`$, choose $`a=g=c/(d-b)`$. This attains the Jensen bound for the strictly concave logarithm with equal likelihood ratios. For $`c\lt d\lt b+c`$ every feasible pair has $`g\gt a`$. A maximum has $`dg-ba=c`$. Indeed at fixed $a$ decreasing $g$ toward $a$ concentrates the likelihood ratios around their mean one and strictly increases the objective. Equivalently the derivative with respect to $g$ is the difference in the tangent intercepts at the lower and higher likelihood ratios, negative by strict concavity. This includes the endpoints by continuity. At $`d=c`$ only $`(0,1)`$ is possible, revealing membership.

On the tight line $`g=(c+ba)/d`$ write

```math
 x=a/g,\qquad y=(1-a)/(1-g),\qquad
 H(z)=\ln(k+z)+(1/b-z)/(k+z).
```

The endpoint $`g=1`$ cannot maximize at interior $d$. Along the line the derivative with respect to $a$, apart from a positive factor, is

```math
 H(x/d)-H(y/d),\qquad H'(z)=(z-1/b)/(k+z)^2 .
 \qquad (5)
```

As $a$ increases, $`x/d`$ increases strictly below $`1/b`$, while $`y/d`$ increases strictly above $`1/b`$ and tends to infinity at the upper endpoint. Thus the derivative sign crosses at most once, from positive to negative, and the optimum is unique. At $`a=0`$ the second argument is $`1/(d-c)`$. Let $`v_*\gt1/b`$ be the unique solution of $`H(v_*)=H(0)`$. Up to $`d_*=c+1/v_*`$ the optimum has $`a=0`$, $`g=c/d`$, and $`y=d/(d-c)`$. As $d$ decreases this already gives nested intervals $`[x,y]`$.

For $`d_*\lt d\lt b+c`$ put $`\xi=x/d`$, $`\zeta=y/d`$ and $`u=\ln((k+\zeta)/(k+\xi))\gt0`$. Equal heights in (5) give

```math
 k+\xi=(k+1/b)\frac{1-e^{-u}}u,\qquad
 k+\zeta=(k+1/b)\frac{e^u-1}u .
```

The mean-one constraint and tight budget give

```math
 y=1+\frac cb\left(1+\frac{\zeta-1/b}{1/b-\xi}\right)
  =1+\frac cb\left(1+\frac{e^u-1-u}{e^{-u}-1+u}\right),
 \qquad d=y/\zeta .
 \qquad (6)
```

In particular $u$ determines $d$. The optimum is continuous in the open interval by uniqueness and compactness of the varying segment. Thus $u$ is continuous and injective there. It tends to zero as $`d\uparrow b+c`$. Indeed the unique limiting maximizer at $`b+c`$ is $`a=g=1`$ by the Jensen bound, hence $`\xi\to1/b`$ and the equal heights force $`\zeta\to1/b`$. It follows that $u$ increases as $d$ decreases. In (6) the last ratio increases strictly with $u$. Its numerator and denominator are integrals from zero to $u$ of $`e^v-1`$ and $`1-e^{-v}`$, with strictly increasing integrand ratio $`e^v`$. Also $`(1-e^{-u})/u`$ decreases strictly. Therefore $y$ grows and $`x=d\xi`$ decreases as the demand strengthens. Continuity joins the boundary at $`d_*`$.

To see the claimed postprocessing directly, under nonrequests let $`x,y`$ be the stronger likelihood ratios. For each weaker ratio $`z\in[x,y]`$ of mass $p$ assign to it masses $`p(y-z)/(y-x)`$ and $`p(z-x)/(y-x)`$ from the two stronger atoms. These have the desired request mass $`zp`$ and exhaust the available nonrequest masses by the mean constraint. Constant observations and a fully informative observation are immediate separately. This proves the order. At infinite gap the maximizing choice $`a=0,g=c/d`$ is ordered directly.

## Receiver lower bound

Fix a grid $`1=d_0\gt d_1\gt\cdots\gt d_L=c`$. At $`d_j`$ take the maximizing test just constructed. Represent their joint law as the degradation chain $`S\to V_L\to\cdots\to V_1`$. Every test satisfies $`g_jd_j=c+ba_j`$.

The [separate-retention bound](j20-timing.md#a-bound-for-any-finite-chain) of `e98782f44` applies with the following direct density change. The one-site prior has mean $`\rho`$ in the limit. In the reference comparison use iid density $`l_n/n`$, at which the specified weight is a binomial mode. The original total correlation bound is unchanged. In the proof of (9) there the requested and nonrequested terms now have respective coefficients $`\rho`$ and $`1-\rho`$ in place of one half. Therefore after removing the auxiliary noise, any scaled receiver pair at forward budget $`f(c)`$ has a no-miss mark in each test with nonrequest probability $`q_j`$ satisfying

```math
 f(c)\ge \rho[ma_j+Nt(1-a_j)]+(1-\rho)m g_j q_j .
```

This is exactly $`q_j\le d_j`$. For tests with zero request probability of short inputs, first flip the membership bit with a small fixed positive probability **before the whole chain**. This keeps the degradation order, and each resulting short probability is positive since $`g_j\gt0`$. Use the perturbed ceiling $`\min(1,(c+ba'_j)/g'_j)`$ in the separate-retention theorem. Taking the flip probability down to zero after block length yields the original ceilings by continuity.

Put $`F_j=F_{a_j,g_j}`$ and $`F_{L+1}=0`$. Applying the bound and shifting indices gives

```math
 \begin{aligned}
 r&\ge\sum_{j=1}^L [F_j(d_j)-F_{j+1}(d_j)]\\[0pt]
 &=\sum_{j=1}^L [F_j(d_j)-F_j(d_{j-1})]
 =\sum_{j=1}^L\int_{d_j}^{d_{j-1}}G_{a_j,g_j}(u)\,du .
 \end{aligned}
```

This uses $`F_1(1)=0`$. Uniform continuity in $u$ makes the right side converge to (4) as the mesh goes to zero. Each grid is fixed before the block limit. There is no need to intersect the acceptance events even on a very fine grid. This proves the first inequality in (2).

## Coding one word and one reply

For the moment use demand parameter $`c'`$ as in (2) instead of $c$, and replace $c$ by $`c'`$ in (4). Denote these functions by $`M',R'`$. For a fixed word pair let $`a,g`$ denote the actual fractions short on requests and nonrequests. Define

```math
 D=\min\{1,(c'+ba)/g\},
```

using one at $`g=0`$. A short mark with nonrequest probability $`d\le D`$ suffices. The expected reply length per site including two label bits is at most

```math
 2+\rho[ma+Nt(1-a)]+(1-\rho)mgd+o(1)
 \le 2+f(c')+o(1)\lt f(c).
```

Here density changes the estimate by a uniform $`o(1)`$ at the fixed channel. Each ideal reply includes every indicated short payload and each long payload with an independent long flag, one with probability $t$ on requests and zero off them. Contributions are bounded independently across sites at a fixed mark level.

Use the [nested marks and shared clocks](../information-dec20/i20-timing-intersection.md#rate-for-each-layer) at `b221a52b3` with this density. For clarity, each level refines a coarse mark $`K_v`$ to a finer mark $`K_w`$, $`w\lt v`$, retaining all requests and thinning marked nonrequests with probability $`w/v`$ of retention. The reverse generation of the coarse mark turns zeros to ones with probability $`(v-w)/(1-w)`$ independently of membership. Consequently

```math
 I(S;K_w\mid V,K_v)=F_{a,g}(w)-F_{a,g}(v)
 =\int_w^v G_{a,g}(u)\,du .
```

Use a grid from one to $`c'`$ with adjacent levels $`v\gt w`$. Bob encodes every level plus the long flag in one word. A level is needed only if $`D\lt v`$, hence $`vg-ba\ge c'`$. For that level a rate of $`\int_w^v M'(u,v)\,du`$ plus any slack suffices.

Indeed, for a test center in this closed constraint set the word proposal at Alice is the product law of the next mark given type and previous mark there. The sender uses the true conditional law given membership and previous mark. At center frequencies the mean log ratio per site is the conditional information above. Smooth proposals by a small uniform part at each site and fill null rows arbitrarily. The expected log ratios become affine in the true frequencies and bounded at fixed proposals, with arbitrarily small increase at the center. A finite set of centers covers the required domain with any fixed positive slack. Use the uniform mixture of **whole word** proposals at the decoder, paying at most the log number of centers compared with any one. The long flag separately costs at most $`h(\rho t)`$ plus slack by its product marginal proposal.

The [finite exponential race](../information-dec20/i20-timing-common.md#shared-clock-rule) gives conditional disagreement at a word of sender probability $P$ and proposal probability $Q$ at most $`\min\{1,P/(2^\ell Q)\}`$ with $`\ell`$ label bits. Independent clocks for the levels and flag give vanishing disagreement for all needed labels by concentration of ideal bounded site log ratios against a suitable center. Alice tries levels from coarsest to finest, sending the first reply fitting the budget. Each reply describes type and presence at every position and the selected payloads in order. Use a padded default on overflow. With high probability the first sufficient ideal level fits and the flag and all labels through that level agree. This comparison uses true earlier marks throughout the ideal experiment and never conditions the estimates on earlier decoding success. Stopping earlier still transmits all requested short payloads and uses the very same long flags. Hence Bob obtains the product report up to vanishing TV uniformly on word pairs. All framing is included in the fixed words and finite tables induced by the shared clocks can be rounded to finite coin distributions.

Refining the grid after the block limit gives total first rate at most $`R' +h(\rho t)`$ in closure by continuity. This proves (2).

## Why fixed error absorbs both overheads

Fix an integer $`k_0`$ with $`1-1/k_0\gt\beta`$. First consider (4) with the original $c$. Choose $`k_0`$ disjoint closed intervals of positive length in $`(c,\min\{1,c+b\})`$. At any one of them, $`[p,q]`$, the quantity

```math
 \Delta(p,q)=\int_p^q [M(u,u)-M(u,p)]\,du
 \qquad (7)
```

is strictly positive. For $`p\lt u\lt q`$ the feasible set at $p$ excludes every maximizer at $u$, since the latter satisfy $`ug-ba=c`$ and $`g\gt0`$. This argument also holds in the limit $`b\to\infty`$ with $`a=0`$ and unique maximizer $`g=c/u`$.

For uniformity place the intervals at fixed disjoint relative positions in the displayed open interval, for instance the even pieces in a subdivision into $`2k_0+1`$ equal pieces. Continuity in $`\rho,c,1/b`$ proves a strictly positive common minimum of (7) over the stated compact ranges and the finite arms. Choose $`c'\lt c`$ sufficiently close uniformly that the change in $R$ is less than one quarter this minimum and the corresponding interval savings at $`c'`$ exceed three quarters of it. Take $m$ sufficiently large to absorb the label overhead at this $`c'`$, and $t$ sufficiently small that $`h(\rho t)`$ costs less than another quarter of the minimum.

Run the preceding construction with an independently chosen uniform arm. That arm need only succeed when the actual $D$ at $`c'`$ lies outside its associated interval $`[p,q]`$. Include the interval endpoints as grid points. A layer starting at $`p\lt v\le q`$ is now needed in the required domain only when $`D\lt p`$. Consequently charge $`M'(u,p)`$ in place of $`M'(u,v)`$ throughout that layer. The same clock proof applies on this smaller closed constraint set. As the mesh decreases the first rate saves precisely (7) evaluated at the new parameters. The slack and grid errors can be made smaller than the remaining margin. Pad all arms to their maximum rates.

At most one arm excludes any given word pair. The mixture therefore has worst-pair overlap at least $`1-1/k_0-o(1)`$. This proves (3). It covers the large-gap limit behind the earlier obstruction and the finite interior where two nontrivial likelihood ratios are required. The argument does not settle arbitrary finite payload sizes, frequent long reveals, or general stochastic channels. In particular the unrestricted inclusion remains open.

## Checks

[Python](j20-timing-inclusion-layers.py) tests the optimizing curve and the actual stochastic garbling of consecutive finite experiments on 45 parameter triples with 332,100 alternative slope evaluations. It also evaluates omitted intervals with the constrained optimum recalculated at each quadrature point. These are floating-point diagnostics. [Lean](j20-timing-inclusion-layers.lean) checks the budget identity, normalized ratio identity, strict interval ratio step and the two-mass garbling calculation. All four declarations report only propext, Classical.choice and Quot.sound at trust zero. The optimizer, integral, probability limits and protocol are hand proofs. Independent verification and priority are open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-layers"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
