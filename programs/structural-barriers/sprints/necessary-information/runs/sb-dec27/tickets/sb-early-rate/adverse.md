# Two checks on the information requirement

The [lower bound (13)](necessity.md#from-fractional-counts-to-a-closed-half) changes the question into approximation of an indicator of some closed half $Y$ by first-design weights $`u\in[0,1]^n`$. The half can be chosen after the first design using the entire matching. The tests below allow even this dependence.

## A probability bound without entropy conditioning

Fix a tape and an early value, hence a possible vector $u$. For $`0\lt t\lt1`$ the exact exponential sum over the binary cube is

```math
\sum_{y\in\{0,1\}^n} t^{\lVert u-y\rVert_1}
=\prod_{j=1}^n(t^{u_j}+t^{1-u_j})
\le (1+t)^n. \qquad (22)
```

Each factor is a convex function of its weight on the unit interval with equal endpoint values. Thus at most $`t^{-\delta n}(1+t)^n`$ binary vectors lie within distance $`\delta n`$. For $`0\lt\delta\lt1/2`$, use $`t=\delta/(1-\delta)`$ to give $`2^{n H_2(\delta)}`$. For $`\delta=0`$ at most one vector qualifies.

Only indicators of halves count. Each fixed half is closed on a fraction $`p_0`$ of uniform matchings. Before observing the label, take a union bound over **all** possible early values for this tape and the nearby indicator vectors for each. Then average over the tape. From [the exact probability (1)](cover.md#the-probability-of-closure),

```math
\Pr\!\left(\exists\,\text{closed half with indicator }y:
\lVert u(A,P)-y\rVert_1\le\delta n\right)
\le 2^{1+s-n/2+n H_2(\delta)} . \qquad (23)
```

This needs only the early range and the uniform prior on $M$ at fixed tape. Using the prior after observing the label could be wrong. For every subcritical $r$ and every $`\delta`$ with $`H_2(\delta)\lt1/2-r`$ in this interval, the probability is exponentially small. Thus $`D_*`$ in (13) has inner lower limit at least $`\delta`$. Letting $`\delta`$ increase proves the same limiting gap as (17) independently of (14)–(16). The entropy proof additionally bounds the information the first label actually carries.

At $`r=0.49`$, $`H_2(1/1200)\lt0.01`$ follows by the integer comparison $`1200^{1200}\lt2^{12}1199^{1199}`$. Thus the iterated lower price exceeds $C$ by more than $`0.00006066832`$ using the [verified score bounds](verification.md#read-price).

## Tightness of the isolated information step

Consider the relation whose inputs are perfect matchings and whose legal outputs are indicators of closed halves. For each half the compatible inputs form a set of size $`p_0 P_n`$. Choosing a legal output at random is a channel whose output specifies one such set containing the input. Complementary halves specify the same set. If one only names the set, a fixed representative half can be used. In either representation the minimum mutual information for a uniform matching is exactly

```math
\min_{Y:\,Y\ {\rm legal\ for}\ M} I(M;Y)=\log_2(1/p_0). \qquad (24)
```

The lower bound is (14) without the tape. For equality choose a uniformly random $`a/2`$-subset of the $a$ edges, then output its endpoints. Every matching compatible with a given output has the same prior and the same likelihood $`1/\binom a{a/2}`$. The posterior is uniform on the compatible set and the conditional entropy attains its log size. This is the simple symmetric case of [the hypergraph information comparison](sources.md#sets-of-possible-inputs).

Equality of information does not produce the required first alphabet. The channel just described uses all $`\binom{2a}a`$ halves, exponentially more than $`2^a`$. Conversely, unused or random bits can fill the first alphabet without carrying any matching information. The [two-crossing construction](cover.md#allow-two-crossings) meets the separate range constraints by asking the second label to supply the few missing partners. It makes no assumption that exact closure can always be encoded in $a$ bits.
