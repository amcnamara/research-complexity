# Two persistent responses on the same graph ranks

There is a more specific obstruction inside the missing band of [equation (24)](band.md). It applies even to controls allowing arbitrarily many consecutive pivotal tree ranks. A row means the graph response at one tree word. At a fixed total of missing edges $s$, order its splits $`(i,s-i)`$ by the first count.

**Necessary structure.** For any full match in the question, at all sufficiently large lengths there is an interval of $`\Omega(x)`$ consecutive graph totals. For every such total there are three ordered blocks of consecutive splits, left, middle and right, each of length $`\Omega(x)`$, where $`x=\sqrt{s_0 L}`$. The same tree subcubes work for all these totals. One of the following must occur.

1. On every row in one tree subcube of dimension $`\Omega(x)`$ the entire left and right blocks reject and the entire middle block accepts.
2. There are two tree subcubes of dimension $`\Omega(x)`$ with the same range of tree ranks. Throughout one the left block rejects and the middle and right blocks accept. Throughout the other the right block rejects and the left and middle blocks accept. No word in one subcube is comparable by inclusion with any word in the other.

The total active weights used satisfy $`v_0-v=\Theta(x)`$. In particular a rule cannot have both of the following properties, even locally on that range.

* At fixed tree weight and fixed $s$, the sets of rejecting splits of all rows are nested by inclusion.
* In each row at fixed $s$, the rejecting splits form an interval, possibly empty.

For example this excludes a common real score on the two graph counts with interval upper level sets on each split line, followed by thresholds arbitrary in the tree word and $s$. The [lexicographic compression](layers.md#1-three-integer-observations) makes the rows nested. Consequently if a full solution exists then **every such compression has the first behavior**. Compression need not preserve a row's original split intervals.

## 1. Two likely splits and an unlikely response at their center

Work along any sequence of full matches. Use the [conditional count argument, sections 1–4](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/directions.md) for the two classes. Here are the precise changes in hypotheses.

Take $`u\in[1/2,3/4]`$, $`q=(s_0-u x)/Q`$, $`\mu=Qq`$, $`g=-\ln\Pr_q(\text{graph rejection})`$ for HALF-CLIQUE, and denote rejection of the control by $F$. The prior argument uses the tree bits only via the sum of their pivotal probabilities, now available by [equation (21)](persist.md#1-bias-identities-on-the-tested-prefix). Even at the higher bias $`32/w`$ used in the upper bound on conditional tree probabilities the missing active totals have exponentially small probability. Thus the probabilities and first moments in the earlier argument agree to additive $`e^{-\Omega(w)}`$ before conditioning. This is negligible after division by $`\Pr_q(F)=e^{-L-g+o(L)}`$. The variance identity differentiated there concerns the actual conditional total of the control. It needs just the first-moment bounds at the endpoints for its integral. No tree pin enters.

Write $H$ for tree weight and $`S_1,S_2`$ for the two graph counts. For some such $u$ at each length, putting
```math
T=\sqrt{2\mu g},\qquad
\rho=\frac{\mathbb E_q[S_1+S_2\mid\text{HALF-CLIQUE rejects}]-\mu}{T},
```
we have $`g=\Theta(L)`$, $`g\le(1/2+o(1))u^2L`$, $`0\le\rho\le1-c_*`$ with fixed $`c_*\gt0`$, and the following concentration given $F$,
```math
H=rq+o_{\Pr}(x),\qquad
(S_1,S_2)=(m+d,m-d)+o_{\Pr}(x)
\quad\text{or}\quad (m-d,m+d)+o_{\Pr}(x), \qquad (29)
```
with probabilities tending to one half for the two signs. Here $`m=\lfloor(\mu+\rho T)/2\rfloor`$ is a local count center, distinct from the seed size, and $`d=\lfloor T\sqrt{1-\rho^2}/2\rfloor=\Theta(x)`$.

For clarity, the reason is that the expected upward shift of $H$ given $F$ is $`O(t)`$, with negative part of the centered variable of expectation $`O(\sqrt w)`$ by monotonicity. For the graph counts, conditioning the biased tree inequality on the split bounds the mean negative log of the tree probability by $`L+o(L)`$. The larger bias gives the reverse bound on typical splits. By binomial point masses and the polynomial number of splits, the vector with coordinates $`(S_i-N_iq)/\sqrt{2N_i q g}`$ for $`N_1=A,N_2=B`$ has norm tending to one. Integrating the conditional total variance over the bias parameter gives $`O(w)`$, so one can choose $u$ with variance $`O(w)`$ and hence $`S_1+S_2=\mu+\rho T+o_{\Pr}(x)`$. The two intersection points of this line and circle give (29). The two means agree up to $`o(x)`$ by the graph pins. Tails outside a large fixed multiple of $x$ are exponentially small in $L$ even after conditioning. This gives equal limiting masses, as in [the two-class calculation](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/geometry.md#two-classes). This argument also carries over the [necessary secant test (27)](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/curve.md) via the sphere and mean at all biases in each compact interior interval.

Take a sufficiently small fixed $`\delta\gt0`$, $`c=\lfloor\delta x\rfloor`$, and define
```math
h_0=\lfloor rq\rfloor+c,\qquad h_1=h_0+2c,\qquad
Z_\pm=(m\pm d+c,m\mp d+c),\qquad M=(m+3c,m+3c).
```
For a fixed graph split $Z$ let $`a_h(Z)`$ denote the fraction of rejecting rows at tree rank $h$. We claim
```math
a_{h_0}(Z_\pm)\ge e^{-L-o(L)},\qquad
a_{h_1}(M)\le e^{-(1+c_0)L} \qquad (30)
```
for some fixed $`c_0\gt0`$.

Indeed, for each sign a split within $`o(x)`$ of its center in (29) carries conditional mass at least $`e^{-o(L)}`$ together with $`H\le h_0`$. This follows by choosing shrinking neighborhoods sufficiently slowly, then using the polynomial number of splits. Its unconditional graph mass is $`e^{-g+o(L)}`$ by the independent binomial expansion at the two centers. Divide the joint mass by this graph mass and use monotonicity of the rank fractions and domination by $`Z_\pm`$ to get the lower bounds.

At $`p=q+4c/r`$ instead, the graph mass of $M$ is
```math
\exp\big(-\rho^2 g+O(\delta L)+o(L)\big).
```
At $q$ this is just the quadratic binomial expansion at the central displacement, with $`O(c)`$ errors in the counts. Changing the means by $`O(c)`$ costs $`O(\delta L)`$ in the exponent. The total rejection probability at $p$ is at most $`\exp(-L-g+O(\delta L)+o(L))`$ by (21). Indeed the graph cost has derivative $`O(L)`$ in $u$ from the conditional count shift $`O(x)`$, and the change in $u$ is $`O(\delta)`$. The tree weight reaches $`h_1`$ with probability tending to one. Dividing proves (30) since $`(1-\rho^2)g=\Omega(L)`$, choosing $`\delta`$ small compared with this uniform gap.

## 2. From rank fractions to subcubes

For each sign sample a uniform maximal chain of tree sets. By (30) some chain rejects at $`Z_\pm`$ at rank $`h_0`$ and accepts at $M$ at rank $`h_1`$. The signs may use different chains. Throughout each interval of tree sets between these endpoints its own sign rejects and $M$ accepts.

To obtain whole blocks of splits, test a slightly larger pair at the midpoint. At the lower endpoint of each chain the sign already rejects at $`Z_\pm`$. At the midpoint check the other sign at $`Z_\mp+(c,c)`$. If either enlarged split rejects there, take the top half as before with **both enlarged splits**. If neither does, take the lower halves with rejection at the original splits and acceptance at the opposite enlarged splits.

In the first case take graph totals $`2m+5c\le s\le2m+5c+\lfloor c/2\rfloor`$. At each sign add between zero and $c$ to the first coordinate of the enlarged split and put the remaining excess in the other coordinate. The interval $`s-(m+3c)\le i\le m+3c`$ gives at least $`c/2`$ central splits.

In the second case take $`2m+3c\le s\le2m+3c+\lfloor c/2\rfloor`$. At each sign distribute the excess above the original split with **both** additions between zero and $c$. This gives at least $`c/2`$ choices, each dominated by the enlarged split of that sign. Use $`m+c\le i\le m+2c`$ in the middle. The opposite values on the sides imply cross-incomparability of all tree words by increasingness.

All blocks are separated for $`d\gt10c`$, which we may ensure from the outset. The tested active weights are $`(1+r/Q)(s_0-u x)+\rho T+O(c+1)`$. Since $`T\le(1+o(1))u x`$, $`r/Q\ge1-o(1)`$ and $`u\ge1/2`$, the weights have the claimed location. These two alternatives are necessary patterns only. No obstruction here rules out arbitrary disconnected rows.
