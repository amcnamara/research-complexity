# One frequency bit changes the vanishing-error wire region

TIMING · `i20-timing-constant` · 20 December 2026 · start `8696a7d39`

**One bit from Alice before Bob speaks can strictly lower the reverse wire rate at the same limiting forward budget.** For the fixed finite channel below, a deterministic first bit permits exponentially small worst-pair TV at reverse rate $`3/20`$. Without the bit, vanishing TV requires reverse rate above $`0.152`$.

The [sample vote](i20-supervisor-header.md) at `f068de6b4` improves fixed-error performance. Here Alice uses a statistic of her entire word. In [`2ac000801`](i20-timing-header.md) matching Alice marginals obstruct every constant header on a different channel. The new bit need not distinguish all correlations at the same marginal. At high overall short frequency, whenever Alice actually needs a refinement, short letters are concentrated off the request. At low frequency she can always omit the finest layers. These two different savings yield a strict gap.

## Experiment

As in [`b221a52b3`](i20-timing-intersection.md), Bob holds any request word $`s^n`$ of weight $`\lfloor n/2\rfloor`$ and Alice any word $`x^n`$ of short or long payloads. Set

```math
 b=65536,\quad c=1/2,\quad m=b^3,\quad t=1/b,\quad N=b(1+b)m,
 \qquad r=3/20,\quad f=3+(1+b+c)m/2.
 \qquad (1)
```

A request reveals a labeled short payload of $m$ bits deterministically. A long payload of $N$ bits is revealed with probability $t$, otherwise blank. Bob alone reports, with dummy answers off the request. Require vanishing TV from the product target over the whole word, averaged over all coins at each pair and maximized over pairs. There is no other observation. Unlimited independent shared coins and independent private tapes are allowed. Charge the limsup worst-path bits per site including all headers and framing, reverse $r$ and forward $f$. The two protocols have Bob's single word and Alice's reply. Only the upper bound adds Alice's initial one-bit word, counted in $f$.

Write $`a,g`$ for the short fractions on requests and nonrequests. Let $`S,A`$ denote a fair request bit and short indicator with conditional probabilities $`a,g`$ at $`S=1,0`$. A mark $`K_v`$ is certain on requests and includes a nonrequest with probability $v$ independently of the type given $S$. Use bits and define

```math
 F_{a,g}(v)=I(S;K_v\mid A)
 =\frac12\left[
 (a+g)h\left(\frac{a+vg}{a+g}\right)
 +(2-a-g)h\left(\frac{1-a+v(1-g)}{2-a-g}\right)-h(v)\right]
```

with $h$ binary entropy and zero-mass terms omitted. Differentiating, the negative derivative is

```math
 \frac g2\log_2(1+a/(vg))+\frac{1-g}{2}\log_2(1+(1-a)/(v(1-g))) .
 \qquad (2)
```

Use continuous limits at endpoints.

## Bob first cannot meet (1)

Apply [the first-record bound (4)–(7)](i20-timing-intersection.md#what-one-first-message-must-provide) on this finite grid of eight tests,

```math
 d_j=1-j/16,\quad g_j=c/d_j,\quad a_j=g_j/b^2,\quad
 w_j=\min\{1,d_j+1/b+6/(mg_j)\},\qquad 1\le j\le8,\quad w_0=1 .
```

The bound on any limiting reverse budget at forward budget $f$ is

```math
 \sum_{j=1}^8 [F_{a_j,g_j}(w_j)-F_{a_j,g_j}(w_{j-1})]\gt0.152 .
 \qquad (3)
```

For clarity, sample a uniform request of the fixed weight and conditionally independent types according to each test, with uniform independent payloads. The type words couple as $`S^n=A_9^n\to A_8^n\to\cdots\to A_1^n`$ by thinning short indicators. The seed and Bob word together give a common record $J$. At position $i$ in test $j$, given $J$ and the other types, try a uniform short payload and mark the position with probability equal to its information in the reply divided by $m$. The reply channel in this experiment does not depend further on membership. Vanishing error on short requests forces vanishing misses, since $`a_j\gt0`$ is fixed. The reply pays at least the sum of the individual payload informations given the types, membership and first record by conditional independence of those payloads. Long requests contribute at least $`tN-o(1)`$ bits each on average by recovery on reveals. Thus the limiting false positive rate $q$ obeys

```math
 m[a_j+(1-a_j)(1+b)+g_j q]/2\le f,
```

which gives $`q\le w_j`$.

The chain rule charges at least the sum of $`I(A_{j+1}^n;J\mid A_j^n)`$ to the reverse message. Conditional subadditivity after $J$ permits keeping only the local mark computed with the other types in the subtracted entropy. The original pair entropy deficit is at most $`\log_2(n+1)`$ per test by the weight constraint. Therefore at a uniform coordinate the conditional information between the next type and the mark given the current type is charged up to vanishing rate. The mark depends on the two current types only through membership, so we can add false positives up to $`w_j`$. The resulting price is $`F_{a_j,g_j}(w_j)-F_{a_{j+1},g_{j+1}}(w_j)`$, using zero as the final function at membership itself. Shifting the sum gives (3). This use of a chain of observations is related to [Tian and Diggavi, v2, Theorem 1 (13)–(14)](https://arxiv.org/pdf/cs/0605001v2#page=6). Their decoder distortion constraints are specified in advance. Here the short mark follows from the forward price.

## One deterministic header

Let $`T`$ be twice the fraction of short letters in Alice's entire word. Her bit selects one of the following decreasing sequences of mark probabilities.

| Header | Levels starting at the all-one mark | Additional lower bound on $g$ when a refinement is needed |
|---|---|---|
| $`T\le7/9`$ | $`1,7/8,3/4,9/14`$ | $0$ |
| $`T\gt7/9`$ | $`1,9/14,3/5,11/20,1/2`$ | $`7/9-2/b`$ |

For an ideal mark of level $v$, include all marked short payloads and all flagged long payloads. Bob draws independent long flags with probability $t$ on requests and zero elsewhere, conditionally independent of all short marks. With two bits per site for type and payload presence the ideal expected reply length per site is

```math
 2+\frac m2[a+(1-a)(1+b)+gv]+O(1/n).
```

It is at most $`f-1+O(1/n)`$ as soon as $`gv\le c+ba`$. Alice tries levels from the start and uses the first reply that fits, falling back within budget if none fits. At every level the ideal marks retain every request. The same long flags control Bob's reveals regardless of the stopping decision.

Here is the uniform check for both header values. For $`n\ge b`$ write $`T=(1-u)a+(1+u)g`$ with $`0\le u\le1/n`$. The low branch gives $`g\le T\le7/9`$, so the last level suffices. On the high branch the last level always suffices. A transition from $v$ to the next $w$ need be decoded only if

```math
 gv\gt c+ba,\qquad\text{which implies}\qquad g\gt c/v,\quad a\le1/b .
 \qquad (4)
```

In that case $`T\le a+g+1/b`$ gives the high-branch lower bound in the table. These statements hold for every placement of types with the given frequency. Even identical Alice words can face different requests.

### All labels fit one reverse word

For each transition let $G$ be the maximum of $`c/v`$ and the last column of the table. Conditional on a marked nonrequest Bob retains it with probability $`w/v`$ and he retains every request. The price of this transition at fixed $`a,g`$ is $`F_{a,g}(w)-F_{a,g}(v)`$, since the coarser mark can be generated by adding false positives to the finer one independently of type and request. For all pairs needing the layer, (2)–(4) bound this price by

```math
 F_{0,G}(w)-F_{0,G}(v)+\frac{v-w}{2}\log_2(1+1/(bc)).
 \qquad (5)
```

Indeed at current level $`z\in[w,v]`$ the first term of (2) is at most half the log in (5) by concavity. The second term is maximized at zero requested short fraction and the lowest permitted nonrequest fraction, by monotonicity of $`y\log_2(1+1/(zy))`$ in $y$.

Use [the finite proposal construction](i20-timing-intersection.md#rate-for-each-layer) with separate independent shared clocks for the flag and each transition. For each label Bob samples the sender law using the minimum exponential clock divided by sender probability over candidate words and labels. Alice minimizes within the signaled label after dividing by her proposal probability. Conditional on the winning word, exponential residuals bound disagreement by the sender-to-proposal ratio divided by label count. For a transition the center proposal is the product conditional law of the new mark given type and previous mark. Smooth it slightly. The mean log ratio at the center is within arbitrary slack of the price above. For fixed proposals this mean is affine in type fractions, so a finite cover of the rectangle $`a\le1/b,\ g\ge G`$ suffices. Use a uniform mixture of these word proposals, costing at most the logarithm of the cover size per block above the best individual log ratio. Actual density changes the per-site means by $`O(1/n)`$.

Use a product long-flag proposal of one probability $`t/2`$ costing at most $`h(t/2)`$ per site at half density. Bob concatenates all the labels on his branch, with no acknowledgment. The sum of (5) over that branch plus $`h(t/2)`$ is strictly below $`0.148`$ on each branch. Allocate the remaining positive slack within $`3/20`$ to smoothing, coding margins and rounding. The true previous marks give independent bounded contributions across sites for each product log ratio. Concentration and the clock bound give exponentially small disagreement on all needed transitions. The first level with $`gv\le c+ba`$ has exponentially small overflow probability by the same bounded-sum estimate. No conditioning on the actual stopping decision is used. The reply is padded and the one initial bit fits inside the forward margin. Rounding the finite induced distribution of strategies to shared fair bits can have exponentially small TV cost. This proves the separation.

## Exact comparisons and scope

[Python](i20-timing-constant.py) encloses the low and high upper bounds respectively in $`(0.147046,0.147047)`$ and $`(0.146844,0.146845)`$, and the lower bound in $`(0.152864,0.152865)`$. It removes powers of two from each log argument, reducing to $`1\le x\le2`$. For $`z=(x-1)/(x+1)`$ it sums $`2z^j/j`$ for odd $`j\le31`$ and bounds the remaining natural log tail by $`2z^{33}/(33(1-z^2))`$. All interval operations use rationals and outward rounding. The script also tests 22,375 frequency pairs. [Lean](i20-timing-constant.lean) checks the branch and layer inequalities and final scalar separation at trust zero with only propext, Classical.choice and Quot.sound.

```sh
p="$PWD/metrics/information-dec20/i20-timing-constant"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The entropy and coding steps are hand proofs. Independent replication and priority remain open. The example concerns worst-path wire rates. It gives no corresponding separation for receiver information alone. It leaves open the full sequence of regions as the number of permitted header values varies.
