# A paid decrease and the obstruction across sampled weights

## Decision for partition

Use the [actual order, trial, price and errors](correction.md#timing-ranges-and-price) of the signed K3 construction. Assume a polynomial-size exact signed family with $`P=2^q=n^{1-o(1)}=o(n)`$. All conclusions are structural and nonuniform. The classifier can stay exact. The following quantities answer different questions about the fresh positive correction.

1. **Mean decrease.** At span $R$ the optimum at each noncollision setup is $`R\Delta_s`$, where $`\Delta_s`$ is the best yes-minus-no gap of a single positive ballot test of price $s$. See [equation (2)](correction.md#the-amount-of-decrease).
2. **Covering the rise within a drawn pair.** One polynomial correction pays the entire increase on every equal-weight pair simultaneously. This includes the hard laws below. Thus the clipped decrease charge in [the former bound (34)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/filled.md#separate-lists-and-the-cost-at-the-endpoints) may saturate.
3. **One offset before the pair.** At $`I(\Sigma;V)=o(H\log p)`$ and $`W=o(n)`$ the minimum loss including omitted pivot mass is $`1-\Delta_s+o(1)`$ by [equations (1)–(6)](correction.md). One swap or one weight is easy. With the [external sparse matching input](#where-hard-laws-exist), two equally likely weights at any prescribed superlogarithmic gap $`d=p^{o(1)}`$ can force loss $`1/2-o(1)`$. A growing number of weights can force loss $`1-o(1)`$. Each individual pair differs by exchanging two incident edges.

For the second assertion write $g$ for the native ballot bit, $x$ for its current word. Ignore the outer enable and set
```math
B=(D+C)(|x|+g(x)). \qquad (10)
```
At each layer $l$ the cut of the parenthesis at $`l+1`$ is true above $l$, false below and agrees with $g$ at $l$. Compute the ordinary circuit of size $t$ by dual rails on that layer, using threshold $l$ on the other inputs for each complement. Guard with the two weight tests. This costs $`O(t+m^3)`$ per cut, or $`O((m+1)(t+m^3))`$ for the entire list. Scaling just repeats a cut. Even unary counting over $`(m+1)(D+C)`$ occurrences has polynomial cost. Use the original signed source for $g$ by the small restriction in [the schedule](swaps.md#a-family-test-on-a-restricted-class-of-laws).

Both endpoints have answer zero. The addresses in [(29)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/filled.md#paired-occupancy-and-deletion) differ by at most $`D+C`$ even across all choices of the two words. Between zero-labelled endpoints there is at most one fall per unit of address increase, also when recounting or discarding keys. Within a same-weight pair (10) drops exactly $`D+C`$. Its contribution to the clipped term is one on every noncollision, including at $`U=0`$ with a constant message. But the correction levels now move with the weight. In the hard examples it is the **same offset across the possible weights** that creates a loss, even if one changes (10) to any other correction with polynomial positive cuts.

## The first saving from a bounded number of bits per cell

Use [the staged swap law (8)–(9)](swaps.md#a-chain-of-swaps) with fixed $`k\ge2`$, gap $`d=p^{o(1)}`$, $`p=1+\binom v2`$, $`n=p^{E_0}`$ and $`H=\Theta(n/p^3)`$. Write
```math
r_*=3-2\sqrt{2},\quad \rho_k=1-1/k,\quad
\eta=n^{-2},\quad s_0=(n+1)(2s+2).
```
For this refinement require an increasing integer predictor $`U\in[0,W]`$, with positive cuts of size $s$ on the array. Only the values on the joint endpoint supports are prescribed for the positive cuts of the fresh $B$ at price $s$. Its magnitude may be arbitrary. Use $`W\le n`$ for necessity. For sufficiency a sublinear range will do.

Suppose the **inner** pair law has gap at most $`\eta`$ for every positive test of cost at most $`s_0`$. For fixed $`\kappa\ge0`$, subject to $`I(\Sigma;V)\le\kappa H`$ bits, the optimal loss is
```math
\inf\mathcal L
=\rho_k\left(1-\frac{2r_*\kappa}{\log_2 p}\right)
  +o(1/\log p). \qquad (11)
```
The upper bound needs $s$ to cover singleton layers and a counter on $H$ bits. It works on every uniform mixture over $k$ distinct weights with same-weight pairs. The lower bound also allows trimming before the spare count. At **zero** information its error term can be bounded by $`p^{-3/2+o(1)}`$. The scope of (11) is optimization with an allowed sublinear range, without a smaller prescribed cap on that range.

### Construction

Use the original full rank $E$ with $M$ runs and the true classifier $`A=E+F_\Sigma`$. Let $T$ be the singleton test for the lowest weight, accepting all higher weights, with gap $`1/k`$. Whenever we use $T$ take $`B=(W+M)T`$ and offset $`1-M`$. These choices give at most $`\rho_k`$ expected errors even with a previously fixed $U$, by (2). In the silent branch just take $`U=0`$.

With independent probability
```math
\theta=\frac{\kappa}{(3-r_*)\log_2 p}
```
use [the unlabelled address code (40)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/rate.md#an-address-whose-role-is-hidden). Include the branch choice in $V$. In each cell report the enable position with probability $`1-r_*`$ and otherwise the position of a uniform data role. The report gives no role label. Per cell this branch costs
$`3\log_2 p-h_2(r_*)-r_*\log_2(p-1)\le(3-r_*)\log_2 p`$
eventually, with binary entropy $`h_2`$. Count the ones in the $H$ reported positions and scale by $`D+C`$. Then $`W=H(D+C)=o(n)`$. All cuts together use $`O(H^2)`$ positive gates by insertion.

On a noncollision with the actual enable reported, the start value of $U$ is fixed and its gain is $`D+C`$. Use $`B=0`$ and offset $`U(X^-)-\min E(X^-)`$, taking the minimum over possible starts. The address bound from (10) gives both tests. When a data role was reported, the independently sampled reserve hits that report with probability $`1-r_*`$, since either kind of report has the same uniform marginal. If there is no collision, use the correction with $T$. The setup knows the measured injection here. It never changes the predictor chosen from the message. The branch costs at most $`r_*^2\rho_k`$ in loss. Mixing gives (11) from $`1-r_*^2=2r_*(3-r_*)`$.

### Link consecutive stages before measuring information

Let $`J=(i,V,\Sigma_{\lt i})`$, $`\pi=\Sigma_i`$. As in [(6)](correction.md#controlling-oscillation-without-a-gap-assumption), use their actual joint law $`\mathsf P`$ and the replacement law $`\mathsf Q`$ with the same context and an independent uniform good injection. Their divergence in bits is $`I(\Sigma;V)/H`$. Use the same independent posterior reserve and random filling rules.

Fix a noncollision and filling. For each $`j\lt k`$ compare the **start** with $`Y_j`$ to the **end** with $`N_{j+1}`$. Condition on the common relabelling and the other panels. On the selected panel leave the inner word random. For this link define
```math
g_j=\min\left(1,
\frac{\mathbb E[U(X^+(N_{j+1}))-U(X^-(Y_j))]+\eta W}{h}\right). \qquad (12)
```
Here $h$ is the [short window length (4)](correction.md#a-short-window-inside-the-filled-order). Use the measured injection for both arrays. For any positive circuit applied to these arrays, pin the common outer enable **high**, pin the selected spare prefix to length $d$ and leave the selected inner flags free. This raises the left inputs and lowers the right inputs weakly. The selected panel enable is the same on both. Thus the left-minus-right acceptance gap is at most $`\eta`$ at price $`s_0`$. In particular (12) is nonnegative by summing cuts of $U$, even on unrestricted injections without the bucket condition.

Let $`g_0(J,\pi)`$ be the average of (12) over the $`k-1`$ links, permutations, other panels, reserve and fills, counting zero on collision. Let $`x(J,\pi)`$ be the conditional collision probability. Importantly, $`0\le g_0\le1-x`$ and both quantities are observable from $`J,\pi`$. No list, future program, offset or new comparison is needed to form them.

Under the actual law fix all choices through $B$ and the offset. For each link any upper set of the values $`(U,B)`$ is tested on the two supports by at most $`n+1`$ conjunctions. At each integer row use the corresponding lower threshold on $U$ and the least accepted threshold on $B$, skipping empty rows. OR the results. This costs at most $`s_0`$. The pin argument applies to the resulting positive circuit even if its values at the pinned words have no specified interpretation. The joint law on the left can therefore be coupled to the right with both coordinates nondecreasing except on mass at most $`\eta`$. Indeed in the finite flow from left atoms to weakly higher right atoms any collection of left atoms has deficit at most the excess on its upward closure. Complete any unsent mass arbitrarily and lift to words conditional on the two values. See also [the earlier joint comparison](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/rate.md#extracting-an-observable-mark-despite-arbitrary-corrections).

Write $z$ for the scaled spare count and $`m_z`$ for missing addresses in (4). Off $`z\lt h+C`$, for **every** combination of words the rank rises by at least $`h-1-m_z`$. On a nondecreasing link where both tests succeed the rise of $U$ is therefore at least $`h-5/4-m_z`$. On the other nondecreasing links the gain is nonnegative, and $`\eta W`$ covers negative gains in expectation on the rest. If $`f_j^-,f_{j+1}^+`$ are the two marginal failure probabilities at this comparison, then
```math
g_j\ge1-\eta-f_j^--f_{j+1}^+-(m_z+5/4)/h.
```
Every start and end appears at most once when summing over links. Thus the average charge for their failures is at most $`\mathbb E e_2/\rho_k`$. Put $`\xi=\mathbb E_{\mathsf P}(x+g_0)`$. By (4), $`\mathbb E m_z/h\le(\beta/\alpha)\mu`$, whence
```math
\mathcal L\ge
\rho_k\left(1-\xi-\eta-(h+C)\beta-\frac{5}{4h}\right)
   +(1-\rho_k\beta/\alpha)\mu. \qquad (13)
```
The coefficient of omitted mass is eventually positive for fixed $k$.

Under $`\mathsf Q`$ first allow arbitrary uniform injections avoiding the reserve. For each link and fixed words the high sets in the current cell at spare count $t'$ have uniform marginals on the unreserved slots. Their sizes are $`t'+w+(j-1)d`$ and $`t'+1+w+jd`$. Summing over $t'$ crosses each rise of the uniform mean at most $`d+1`$ times. The mean full-cell rise is at most $`W/H`$ because the reserve completes the actual prefix in distribution. As in (6), conditioning on good buckets costs at most a factor of two, using nonnegativity of (12) before conditioning. There is no contribution on collisions. Thus
```math
\mathbb E_{\mathsf Q} g_0\le z_*=
\frac2h\left(\frac{(d+1)W}{H(b-p)}+\eta W\right)
\le p^{-3+o(1)}. \qquad (14)
```
For $`I=0`$ use $`\mathsf P=\mathsf Q`$ directly and change the window in (4) to $`h=\lfloor p^{3/2}\rfloor`$. Now (14) costs at most $`p^{-3/2+o(1)}`$, as do $`(h+C)\beta`$ and $`1/h`$. Collision costs at most $`2p/b`$. This proves the claimed zero-information error in (13).

### Pricing the collision and the mark to less than one bit of error

Return to $`h=\lfloor D/L^2\rfloor`$, $`L=\lceil\log_2 p\rceil`$. In [the posterior calculation (43)–(46)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/rate.md#pricing-collisions-without-treating-them-as-successes-under-the-comparison-law) the error was $`o(\log p)`$ bits per cell. Here it must be $`o(1)`$.

In context $J$ write $`r_j`$ for the probability of enable position $j$. Take $`K=L^2`$, $`A_*=\{j:r_j\ge 1/K\}`$ and $`\lambda=\sum_{j\in\mathrm{image}(\pi)\setminus A_*} r_j`$. Then $`|A_*|\le K`$ and $`x=\sum_{j\in\mathrm{image}(\pi)}r_j`$. For a positive function $f$, Jensen on the actual support gives
```math
\mathbb E_{\mathsf P}\log_2 f\le \kappa+\log_2\mathbb E_{\mathsf Q} f .
```
Under $`\mathsf Q`$ generate the $p$ positions with replacement then condition on distinct buckets, an event of probability at least $`1/2`$. Before conditioning the individual light weights $`Kr_j[j\notin A_*]`$ are in $`[0,1]`$ and have mean at most $`K/b`$. The chord bound $`p^a\le1+(p-1)a`$ gives
```math
\mathbb E_{\mathsf Q}p^{K\lambda}\le2(1+(p-1)K/b)^p\le2\exp(K/p).
```
Hence $`\mathbb E_{\mathsf P}\lambda\le(\kappa+O(1))/(K\log_2 p)`$.

Give price $`l=3`$ to an injection with enable in $`A_*`$ or $`g_0\ge1/K`$. Of the rest give price two to those hitting $`A_*`$ on data and zero to the others. The null probabilities at prices three and two are at most $`K/b+Kz_*`$ and $`pK/b`$ respectively. The smaller base
```math
R_*=\frac{p}{K(2+p^3z_*)}=p^{1-o(1)}
```
gives $`\mathbb E_{\mathsf Q}R_*^l\le1+O(1/K)`$. Jensen now yields
$`\mathbb E_{\mathsf P}l\le \kappa/\log_2 p+o(1/\log p)`$.

Let $t,w_0$ denote the actual conditional masses of prices two and zero given $J$. The actual enable mass on $`A_*`$ is at most $`1-t-w_0`$. At price two the probability of avoiding collision is at least $`t+w_0-\lambda`$, at price zero it is $`1-\lambda`$. On both $`g_0\lt1/K`$. Therefore
```math
1-\xi\ge\mathbb E_{\mathsf P}[w_0+t(t+w_0)]-\mathbb E_{\mathsf P}\lambda-1/K .
```
By (46),
```math
2r_*(3-t-3w_0)+w_0+t(t+w_0)\ge1.
```
Indeed the surplus is affine in $`w_0`$, with endpoint values $`(t-r_*)^2`$ and $`4r_*t`$. The parenthesis in the first term is the conditional mean price. Hence $`\xi\le 2r_*\kappa/\log_2 p+o(1/\log p)`$. In (13), $`(h+C)\beta=O(L^{-3})`$. This proves (11).

## Where hard laws exist

For this paragraph use the external [degree-three matching bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94) of Anthropic and Artsemyeu, at Cslib Frontier revision `377e003c2f0a2316cacab66131eab604dc40ad76`. The statement is nonuniform. For every large side size $r$ there is a bipartite host with at most $`3r`$ edges requiring positive size $`2^{\Omega(r)}`$ to decide perfect matching on its subgraphs. Reading just the actual edges gives a circuit on the all-pairs promise with at most polynomial overhead for inputs and constants. The full host must have a perfect matching. I checked the statement, using [the prior model audit](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#external-inputs) for context. I did not rebuild that external development.

Fix any $`d/\log p\to\infty`$, $`d=p^{o(1)}`$. Choose $`r=\lfloor d/3\rfloor`$. Pad the actual edge list by unused flags to length $`m_0=d`$, keeping the extra flags zero on the law. Use the matching core of [(9)](swaps.md#host-dimensions-and-counts) on the actual edges only, with $`a=0`$. Extra flags need no host edges because they are constants on both supports. Its vertex and weight inequalities hold for every $`k=p^{o(1)}`$, $`k\ge2`$. All costs and all weights in the inner comparison can be counted on the actual edges or bounded using $d$.

To see that a **single law sequence** suffices for all polynomial prices, reduce the lower exponent if necessary to obtain $`2^{\gamma r}`$ for fixed $`\gamma\gt0`$. Let $`S=\lfloor2^{\gamma r/8}\rfloor`$, $`\delta=2^{-\gamma r/8}`$. If every law had gap at least $`\delta`$ at price $S$, [pair rounding (3)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/mass.md#a-sufficient-condition-with-losses) would give a decision at cost
```math
TS+T(T-1),\qquad T=\lceil 8(d+1)/\delta^2\rceil .
```
This is below $`2^{\gamma r}`$ eventually. So one law defeats all those tests. Here $S$ exceeds every fixed polynomial in $n$, and $`\delta\le n^{-2}`$ eventually. No sampler is required. Apply (8) and (1) to the resulting symmetrized swap law. For fixed $k$ its loss is $`\rho_k+o(1)`$ at small information and obeys (11) at bounded bits per cell. Even $`k=\lceil\log_2 p\rceil`$, $`d=\lceil\log_2 p\rceil^2`$ works in (1) and (8), giving loss tending to one. The entire ballot span in this example is polylogarithmic. Formula (10) still pays every individual rise.

## A sharper family test and its limit

Under the signed premise the following are alternative sufficient conditions, each also necessary with freedom to choose a growing gap as in [(7)](swaps.md#a-family-test-on-a-restricted-class-of-laws). Keep just the two prescribed weights, uniform choice between them, one incident swap and joint relabelling symmetry. Require one polynomial degree for every law and all large $v$.

* At $`I\le\kappa H`$ for fixed $`\kappa\ge0`$, require $`\mathcal L\le1/2-(r_*\kappa+\epsilon)/\log_2 p`$ for some fixed $`\epsilon\gt0`$.
* At $`I=0`$ it suffices to require $`\mathcal L\le1/2-1/p`$.

Use the cut and range conditions of (11). If the positive answer on any of the inner HALF-CLIQUE bands used in [the reduction](swaps.md#why-7-suffices) exceeded
```math
T s_0+T(T-1),\qquad T=8(m_0+1)n^4,
```
rounding would supply an inner law satisfying the hardness hypothesis of (11). Apply the lower bound there with $`k=2`$, or its zero-information estimate. Both contradict the respective tests eventually. The bounds are uniform over inner laws. This gives growing native bands, hence a **different** exact global K3 order with $`o(N)`$ runs and one run per layer at every large target length $N$. The converse uses the same growing-band test for the correction as in (7), with zero loss.

This equivalence needs no matching lower bound. It concerns the same family conclusion as [condition (37)](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/result.md#a-different-sufficient-test-and-its-converse). In (37) the counts are free to change, the experiment charges classification errors too and there is a width factor on the range. Here the order is supplied and the ballot laws have a special form. The equivalence is through exact native answers. The hard examples above leave open a suitably slow growing gap, in particular the required uniform improvement on that gap under the signed premise. They give no impossibility for a redesigned circuit.

## Prior comparison and verification

The [earlier rate calculation](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/rate.md) already gave the coefficient $`r_*`$ and the address code. Its hard-law argument required small gap on the **observed** law, which fails on the two-weight mixture since one layer already gives gap $`1/2`$. Here the critical comparisons are between stages. The [two-weight host bound](https://github.com/amcnamara/research-complexity/blob/7d0ef7f643fbd75ccf0eb697af65cfc22969b7d6/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/scale.md#one-family-fixed-before-the-gap) and [four-law comparison](https://github.com/amcnamara/research-complexity/blob/7d0ef7f643fbd75ccf0eb697af65cfc22969b7d6/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-middle/gain.md) also move a matching decision between levels. In the present test every sampled pair has equal weight and one incident swap, while the hidden inner law enters only through a comparison between successive stages. The separate [Cavalar et al. v2 abstract](https://arxiv.org/abs/2507.16105v2) gives a general monotone matching lower bound. The degree and linear exponent above come from the pinned external theorem. See [the source comparison for the underlying band transfer](https://github.com/amcnamara/research-complexity/blob/02d14552902c09075c57d8235b0511002d6b5868/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-redesign/result.md#alignment-attribution-and-remaining-decision). Shared-index and partial academic searches do not establish priority.

[Price.lean](Price.lean) checks the singleton cut, scaled drop, link payments, clipping, failure accounting, price classes and moment identity. Lean 4.19.0 at trust zero reported only subsets of `propext`, `Classical.choice` and `Quot.sound`. [price.py](price.py) checked the counts on 25,860 equal-weight pairs, 96 seeded posteriors, 13,125 link trials and 7,120 mixtures. See [correction checks](correction.md#checks) and [swap checks](swaps.md#checks) for the other files. The general probabilistic, graph, circuit and asymptotic arguments are hand proofs pending independent review.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-correction
for name in Correction Swaps Price
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/$name.lean")
done
for name in correction swaps price
do
  python3 -B "$dir/$name.py"
done
for name in correction swaps result
do
  node graph/github_math.cjs "$dir/$name.md"
done
```
