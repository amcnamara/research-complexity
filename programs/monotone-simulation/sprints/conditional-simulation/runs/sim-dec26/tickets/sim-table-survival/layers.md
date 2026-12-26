# Why the single upper weight matters

Here the entry can be **any** polynomial-size positive DAG on signed rails. The setting is still eventual ordinary polynomial size for HC, though this comparison does not use the assumption. Keep [the direct lift (1)–(2)](faithful.md), no challenge and independent erasure of **physical data** negatives at $`\beta\ge V^{-1+\epsilon}`$, $`0\lt\epsilon\lt1`$ fixed. Compare the requested false weight $`w+g`$ to requiring rejection at a different weight $`w+\Delta`$, with or without retaining the original requirement. Only feasible integer weights are considered.

Put
```math
 j=\lceil\log_2 v\rceil,\quad u=j^4,\quad m=\binom u2,\quad
 b=\binom j2,\quad \mu_0=\beta dr,\quad
 p_\Delta(a)=\Pr[\mathrm{Bin}(rd-a,\beta)\lt\Delta].
 \qquad (22)
```

The following controls locate the cost of a later test at the scale of the **number of erased negatives**. All asymptotic statements hold for each fixed size degree.

**Later layer.** For every fixed $`0\lt\xi\lt1`$, one uniform old subfamily makes the mean negligible for every polynomial redesign rejecting all false layouts at **any one** layer with
```math
m-b\le\Delta\le(1-\xi)\mu_0 .
\qquad (23)
```
The entry can choose the layer. Requiring rejection on all false layers is even stronger.

**A guard.** For every old subfamily, a single positive threshold of the signed inputs rejects everything on that later layer and achieves $`p_\Delta(a)`$. For $`\Delta\ge(1+\xi)\mu_0`$ this is one minus a negligible term. If an entry works at the original $g$, imposing this later layer additionally costs at most the corresponding multiplicative loss in mean and polynomially many gates.

**At smaller rates.** If $`\beta d\le 1/8`$, there is one subfamily of weight $a$ for which every polynomial entry rejecting at $`w+\Delta`$ with $`\Delta\ge m-b`$ satisfies
```math
 \Pr[\text{success}]\le (1+o(1))p_\Delta(a)+v^{-\omega(1)}.
 \qquad (24)
```
This includes $`\beta=V^{-1+\epsilon}`$ for $`p\epsilon\lt2`$. The matching threshold entry for the later layer alone gives the other inequality.

Since $`g\lt m-b`$ eventually, none of these upper bounds on acceptance rules out the requested single-layer redesign.

## The threshold

At weight $w$ the number of genuine negative rails is $`N-w`$. After the mask the number left is $`N-w-E`$ with $`E\sim\mathrm{Bin}(rd-a,\beta)`$ even conditional on the genuine lift. Require at least $`N-w-\Delta+1`$ negatives, at cost $`O(N^2)`$ including signs and binary count bank. For intersection with an existing answer pay one extra AND. Conditional on the lift, acceptance is decreasing in the erased set, as is the guard. Their joint probability is at least the product, by conditioning on one Bernoulli bit at a time (two decreasing functions of one bit have nonnegative covariance). The guard probability is constant across lifts. This proves the multiplicative statement. Use the binomial upper tail and $`\mu_0=\Omega(v^{p\epsilon}/\log v)`$ for the estimate.

## An unrestricted obstruction

Use [the supervisor's selector embedding](https://github.com/amcnamara/research-complexity/blob/bfcfe2e10563864c362e346dc29c8dd9fb3f4f52/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/reports/2026-12-26-225218-hour-09.md#first-placement-and-the-test-distribution) with $j$ selector parts on $u$ names. We ask for a $j$-clique on the smaller graph. Per edge use two private parts of

```math
 l=\left\lceil\frac{\log_2 v}{\sqrt{\beta d}}\right\rceil
 \qquad (25)
```
real vertices apiece and two left skips. Each skip is incompatible with selectors of its own endpoint. Distinct selector parts require distinct names. All edges across parts are present except these exclusions and the variable slots between corresponding real parts. A selected pair requires a present slot. This core has $`P=j+2m`$ parts on $`t=ju+2m(l+1)=o(v)`$ vertices, since $`\beta dr`$ grows at least as a positive power of $v$.

For (23) fill the remaining vertices by $`k-P`$ independent parts of sizes from one to three, completely joined to the core and across parts. Their average size tends to two. Each clique of size $k$ takes one per part, so the smaller predicate is exact. All but $`O(t^2+v)=o(r)`$ old edges are fixed high **outside the core pairs**, meaning pairs with at least one endpoint outside the core. These give a pool of $`(1-o(1))rd`$ physical zeros in already high groups.

Use a uniform minimum true source graph (the edges of a single $j$-clique) and one independent uniform slot edge for each present edge. This is uniform on distinct old graphs at one weight, since exactly $b$ slots are occupied and each flag array decodes uniquely. Apply the actual physical lift. Use the comparison seed of [the physical comparison](population.md#the-physical-comparison) with no markers, one live slot and physical position per source edge, and all live negatives blank. Its positive weight on an arbitrary source input $y$ is $`w+|y|-b`$. The probability that some required low switch is missed in the coupling is at most $`m e^{-\beta d l^2}=v^{-\omega(1)}`$.

Independently blank each negative in the indicated exterior pool with the same rate, coupling identically to the actual mask there. Except on a negligible event, there are at least $`(1-\xi)\mu_0+b`$ blanks by a binomial lower tail. On such a seed, for **every** false source input, raising $`\Delta+b-|y|`$ such blanks and restoring all other genuine signs gives a dominating genuine false layout at the required weight. This uses both endpoints in (23). If all false layers have to be rejected, omit the pool blanks and just restore the live negatives. No marks are then necessary.

After fixing a good seed the signed entry becomes a positive test on $y$ sound on the **entire** false cube. Its mean on minimum true source graphs must be negligible. Otherwise along a subsequence polynomially many permuted copies cover that orbit. Indeed at fraction $`\tau`$ use $`\lceil(u+1)/\tau\rceil`$ independent copies, a union bound over at most $`2^u`$ graphs and one paid OR. Positivity now gives the full smaller clique function. This contradicts [Cavalar, Kumar and Rossman v2, Theorem 3.23](https://arxiv.org/pdf/2012.03883v2#page=20) with their parameter $`1/12`$, giving $`u^{\Omega(j)}=v^{\omega(1)}`$ monotone size. The conclusion is uniform in good seeds by the same bound. Averaging and adding the two negligible errors proves (23).

## Matching the count threshold in the sparse regime

For (24) instead use joined singleton padding and isolate all remaining vertices. Again the core is the only variable old part. Keep the live comparison inside it. Outside its internal pairs blank independently at the actual rate in **all** data groups, coupling identically. This now includes low groups. To use those blanks safely, first examine the graph of old edges incident to isolates that can be raised. Each such edge occurs independently with probability $`1-(1-\beta)^d\le1/8`$. The probability that any isolate can reach degree $`k-1`$ after arbitrary such raises is $`e^{-\Omega(v)}`$, by a binomial tail and union bound. Otherwise no isolate enters a $k$-clique. Every other outside group is already high. This gives safety simultaneously for all raises and every source graph.

Write $`E_{\rm out}`$ for the exterior blank count. If the degree test passes and $`E_{\rm out}\ge\Delta+b`$, the preceding argument again yields full-cube rejection after substitution, hence negligible mean. Both events depend only on the seed and exterior randomness. The remaining probability is bounded using the **actual** total erased-negative count $E$. The actual internal count has conditional mean at most
```math
 \beta d\binom t2=O((\log v)^{18})
```
by (25), $`m=O((\log v)^8)`$ and $`\beta d\le1/8`$. Thus, for $`L=\lceil(\log v)^{20}\rceil`$, the probability of more than $`L-b`$ internal erasures is negligible by the binomial upper tail. Since $`E-E_{\rm out}`$ is exactly that count, the total success probability is at most $`p_{\Delta+L}(a)+v^{-\omega(1)}`$. This upper bound never conditions the live-slot coupling on an accepting proof.

Finally put $`z=rd-a`$, $`\mu=\beta z=\Theta(\mu_0)`$. If $`\Delta\lt\mu-\sqrt{\mu}\log v`$, even the shifted tail is negligible. Otherwise take $`D_0=\lfloor\mu^{1/4}\rfloor`$. For every index $`i\ge\Delta-D_0`$ within the support the successive point probabilities have ratio

```math
 \frac{(z-i)\beta}{(i+1)(1-\beta)}
 \le 1+O((\log v)/\sqrt{\mu}).
 \qquad (26)
```

Each of the next $L$ terms starting at $`\Delta`$ is therefore at most $`1+o(1)`$ times each of the preceding $`D_0`$ terms, since $`(L+D_0)\log v=o(\sqrt{\mu})`$. Ignore terms above $z$, with the claim trivial for $`\Delta\gt z`$. The extra sum is at most $`(1+o(1))L/D_0`$ times the original tail, proving (24).

This comparison uses [SYNTH's minimum-word and later-layer argument (20)–(22)](https://github.com/amcnamara/research-complexity/blob/fd37c144062ebc018315b3bec494d48888b902f3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-supply/copies.md#a-single-later-false-layer-rules-out-the-mean). Here the slots and pool are in the direct lift. Dense padding pays for (23), and the sparse exterior degree test recovers almost the entire count distribution in (24). They are two different subfamilies. This is a control on the soundness quantifier. The first missing ordinary-size implication remains at the single layer $`w+g`$.
