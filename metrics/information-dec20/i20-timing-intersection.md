# Majority overlap does not imply vanishing error in two messages

TIMING · `i20-timing-intersection` · 20 December 2026 · start `0c991430b`

**For every integer $`k\ge3`$ there is one finite report channel and one pair of directional wire rates with the following properties.**

1. Worst-pair block overlap at least $`1-1/k-o(1)`$ is achievable.
2. Some fixed strictly positive TV tolerance below $`1/k`$ is impossible. In particular vanishing TV is impossible.
3. A finite collection of input laws already obstructs vanishing TV, yet any $`k-1`$ of them can be served together with vanishing TV at those rates.

Thus there is no universal overlap threshold below one for amplification. For example, given any positive tolerance, choose $k$ with its reciprocal strictly smaller. The channel may depend on $k$ but is then fixed for the entire sequence of block lengths. This leaves open how the region of **one given channel** varies near zero error.

## Model and comparison

Use [the two-message model](i20-timing-tolerance.md#model-and-channel) of `a4d53e6ad` checked in [`ab4cfc30a`](i20-check-tolerance.md). Bob has any binary request word $`s^n`$ of weight $`\lfloor n/2\rfloor`$. Alice has any input word $`x^n`$. Bob sends one word and Alice replies once. All shared randomness is independent of the inputs and unlimited. Private tapes are independent. Bob has no other observation. The target is a product of the report channel over requests with dummies elsewhere. Measure TV of the entire report after averaging all randomness at each fixed word pair. Worst-pair overlap is one minus maximum TV. The rates $`r,f`$ bound the limsup of respective worst-path bits per site, Bob first, including all framing. Logs are base two.

The [two-law joint selection argument](i20-timing-tolerance.md#a-common-selected-law-at-majority-overlap) forces simultaneous service of two tests under positive majority. Here a public lottery has an option serving any two tests, while serving all would require a longer first message. We use a chain of increasingly informative input types, related to [Tian and Diggavi, v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) on successive refinement with degraded decoder observations. Their theorem gives cumulative rates for prescribed distortion tests on a memoryless source. We need to **derive** a mark from the cost of Alice's reply, preserve a common first word, and code for adversarial word pairs with a stochastic product target. The argument below derives the bounds directly.

## Payloads and mark prices

Put $`c=1/2`$. For a large integer $b$ let

```math
 m=b^3,\qquad t=1/b,\qquad N=b(1+b)m,\qquad f=3+(1+b+c)m/2 .
 \qquad (1)
```

A short letter has $m$ payload bits, always reported on request. A long letter has $N$ payload bits, reported on request with probability $t$ and blank otherwise. Reveals carry type labels. Write $`A=1`$ for short and $`S=1`$ for requested. For word pairs write $`\alpha,\gamma`$ for the fractions short among requests and nonrequests. For one-letter prices take fair $S$ with these short probabilities given $`S=1,0`$, respectively.

A binary mark $`K_d`$ always includes requests and includes a nonrequest with probability $d$, independently of $A$ given $S$. Define

```math
 F_{\alpha,\gamma}(d)=I(S;K_d\mid A),\qquad
 \phi(u,y)=\frac y2\log_2\left(1+\frac1{uy}\right),\qquad \phi(u,0)=0 .
```

Write $`x_a=P(A=a\mid S=1)`$ and $`y_a=P(A=a\mid S=0)`$. For $`c\le u\le1`$ the marginal cost of decreasing the false positive probability is

```math
 g_{\alpha,\gamma}(u)
 =-\frac{d}{du}F_{\alpha,\gamma}(u)
 =\frac12\sum_{a=0}^1
 y_a\log_2\left(1+\frac{x_a}{uy_a}\right).
 \qquad (2)
```

Interpret zero weights by continuity. Indeed $`F(d)`$ is the sum of $`(x_a+y_a)h((x_a+y_a d)/(x_a+y_a))/2`$ over these terms minus $`h(d)/2`$, with $h$ binary entropy. Differentiating in the interior gives (2), with a continuous extension at the endpoints. The function $`\phi(u,y)`$ is continuous and strictly increasing in $y$ for fixed $u$ by strict concavity of log.

Fix a decreasing grid $`1=d_0\gt d_1\gt\cdots\gt d_L=c`$. A refinement from $`v=d_{j-1}`$ to $`w=d_j`$ thins marked nonrequests with retention $`w/v`$, retaining every request. The coarser mark can also be generated from the finer by turning zeros to ones with probability $`(v-w)/(1-w)`$, independently of $`S,A`$. Hence

```math
 I(S;K_w\mid A,K_v)=F_{\alpha,\gamma}(w)-F_{\alpha,\gamma}(v)
 =\int_w^v g_{\alpha,\gamma}(u)\,du .
 \qquad (3)
```

## What one first message must provide

Use uniform membership at the specified weight. For each grid index $`j=1,\ldots,L`$ test a law with independent types given membership and independent uniform payloads within type. Set

```math
 \gamma_j=c/d_j,\qquad \alpha_j=\gamma_j/b^2 .
```

We may couple the types as a chain $`S^n=A_{L+1}^n\to A_L^n\to\cdots\to A_1^n`$. Generate the last tested type from membership, then thin ones independently by $`\gamma_j/\gamma_{j+1}`$ between tested types. The seed and Bob word together form $J$, generated from membership alone in every experiment. Assume for this lower bound that mean conditional block TV goes to zero under each of the $L$ tests. Even separate reply and output rules per test are allowed with this same first record.

### A hypothetical short payload

Fix a test $j$ and suppress $j$ on its type word. Given $`J,A^n,S^n`$ the payloads are independent. The reply $M$ therefore costs at least the sum over positions of their individual conditional informations in $M$, since joint conditional entropy after the reply is at most the sum of marginal ones. Moreover the reply channel from a single payload given $`J,A^n,S^n`$ depends only on $`J,A^n`$. The other payloads are uniform and independent and Alice sees no further information about membership. Bob's remaining tape is independent of the payloads and reply given this conditioning, by the order of the two sends.

For each index $i$ and $`U_i=(J,A_{-i})`$, where the subscript omits position $i$, insert a uniform **short** payload at $i$ and generate the other payloads as above. Define $`z_i(U_i)`$ as the information of this payload in the reply divided by $m$ at the given context. This number belongs to $`[0,1]`$ and is defined by the actual reply kernel, even for a hypothetical substitution. Draw a mark $`D_i`$ with this probability using fresh randomness. Since the current type is independent of $`U_i`$ given $`S_i`$, the short contribution per site averaged at a uniform independent index $I$ is exactly

```math
 m\big[\rho_n\alpha_j(1-e_j)+(1-\rho_n)\gamma_j q_j\big],\qquad
 e_j=P(D_I=0\mid S_I=1),\quad q_j=P(D_I=1\mid S_I=0),
```

where $`\rho_n=\lfloor n/2\rfloor/n`$ and the two probabilities can depend on $n$.

On requested short sites the payload is recovered with mean error tending to zero, since their probability is bounded away from zero at fixed $b$ and the block TV tends to zero in mean. Thus $`e_j=o(1)`$ by the entropy bound for recovery errors and data processing. On requested long sites the probability of a correct reveal tends to $t$ and wrong nonblank probability tends to zero. Given the output, append a bit telling whether a nonblank is wrong. Its entropy tends to zero, and the payload costs at most $N$ additional bits except on correct reveals. Thus this second contribution per site is at least $`\rho_n(1-\alpha_j)tN-o(1)`$. All these estimates average over the context and index, with the payload alphabet fixed as $n$ grows.

Using (1), every accumulation point of $`q_j`$ satisfies

```math
 \frac m2[\alpha_j+(1-\alpha_j)(1+b)+\gamma_j q_j]\le f,
 \qquad q_j\le w_j:=\min\{1,d_j+1/b+6/(m\gamma_j)\}.
 \qquad (4)
```

Here and below an accumulation point in an inequality is denoted by the same symbol. The short probability on requests is positive **before** sending $b$ to infinity. Setting it equal to zero at the outset would invalidate this test.

### Adding the tests without counting the seed

Write $`F_j=F_{\alpha_j,\gamma_j}`$ and use $`F_{L+1}=0`$ because that observation is membership itself. The chain and independence of the seed give, with $`b_r`$ the first bit budget,

```math
 b_r\ge I(S^n;J)
 = I(A_1^n;J)+\sum_{j=1}^L I(A_{j+1}^n;J\mid A_j^n).
 \qquad (5)
```

Public fixed framing is understood, with at most one extra bit for a variable word of bounded length. An arbitrary public tape can be treated by conditioning, or reduced to the finite distribution of full deterministic strategy tables at each length for wire bounds.

For one summand put $`A=A_j`$ and $`B=A_{j+1}`$. Then

```math
 I(B^n;J\mid A^n)\ge
 \sum_i I(B_i;J,A_{-i}\mid A_i)-\log_2(n+1)
 \ge nI(B_I;D_I\mid A_I)-\log_2(n+1).
 \qquad (6)
```

For the first inequality the shortfall of $`H(B^n\mid A^n)`$ from the sum of the individual conditional entropies is bounded by the total correlation of the pairs. This is at most that of membership by independent local channels, hence at most $`\log_2(n+1)`$ by the binomial mode bound. The subtracted block entropy given $J$ is bounded above by conditional subadditivity. For the second inequality $`(B_I,A_I)`$ has the same law at each index, so the sum divided by $n$ gives the conditional information with $`(I,U_I)`$. Apply data processing.

The sampled mark is independent of $`(A_I,B_I)`$ given $`S_I`$ because the type chain is local and the other sites and $J$ depend on the current chain only through membership. Take a subsequence on which the finitely many mark probabilities converge. By (4) the limiting mark can be degraded to $`K_{w_j}`$ by adding false positives. At fair membership the conditional information with this degraded mark is $`F_j(w_j)-F_{j+1}(w_j)`$, by the chain $`K_{w_j}\leftarrow S\to B\to A`$. Dropping the first term of (5) therefore gives

```math
 r\ge R_-(b)=\sum_{j=1}^L [F_j(w_j)-F_{j+1}(w_j)]
 =\sum_{j=1}^L [F_j(w_j)-F_j(w_{j-1})],\qquad w_0=1 .
 \qquad (7)
```

This shift uses only $`F_1(1)=0`$ and $`F_{L+1}=0`$. No common one-letter mark across tests was assumed.

First let $b$ tend to infinity at fixed grid in the **bound** (7). The result by (2)–(3) is

```math
 \sum_{j=1}^L \int_{d_j}^{d_{j-1}}\phi(u,1-c/d_j)\,du .
```

As the mesh tends to zero this converges by uniform continuity to

```math
 R_*=\int_c^1 \phi(u,1-c/u)\,du .
 \qquad (8)
```

## A lottery of cheaper first messages

Choose $k$ pairwise disjoint closed intervals of positive length strictly inside $`(c,1)`$. For example split $`[c,1]`$ into $`2k+1`$ equal pieces and take the even-numbered ones starting from piece one. Use grids containing their endpoints. Put

```math
 D=\min\{1,(c+b\alpha)/\gamma\}
```

with value one when $`\gamma=0`$. For each interval $`[p,q]`$ we construct one arm that works uniformly when $`D\notin[p,q]`$. Its first word depends on the arm and the request, without knowing $D$.

Bob generates the nested marks (3) from $`K_1=1`$ using fresh independent randomness at each stage and site, and an independent long reveal flag, Bernoulli $t$ on requests and zero elsewhere. He encodes all layers and the flag in one word. Alice uses the long flag to include long payloads and the current mark to include short payloads. She tries levels in order, starting at $`d_0`$, and sends the first reply that fits. She uses two bits per site for type and presence plus the indicated payloads in order. She pads or uses a fixed fallback on total overflow. Bob can read all requested short payloads on correct decoding, and uses his own long flags for the requested long reports.

At ideal marks of level $d$ the mean reply length per site is

```math
 2+\frac m2[\alpha+(1-\alpha)(1+b)+\gamma d]+O(1/n)
 \le f-1+O(1/n)\quad\text{if }d\le D .
```

All constants can depend on the fixed channel. The first such level fits except with exponentially small probability by concentration of independent bounded site contributions. For a fixed word pair it suffices that the flag and every refinement down to this level decode correctly. This is an unconditional comparison using the ideal marks. Stopping early preserves every requested short letter, and the same independent long flags supply the target in every case.

### Rate for each layer

A transition from $`v=d_{j-1}`$ to $`w=d_j`$ is needed only when $`D\lt v`$. On the arm's required domain put

```math
 a(v)=\begin{cases}p& p\le v\le q,\\ v&\text{otherwise}.\end{cases}
```

Then $`D\le a(v)`$ whenever the transition is needed. In particular $`\gamma\ge c/a(v)`$ and $`\alpha\le1/b`$. For these pairs (2) gives throughout the layer

```math
 g_{\alpha,\gamma}(u)\le
 \phi(u,1-c/a(v))+\tfrac12\log_2(1+1/(bc)).
 \qquad (9)
```

For the short term use $`\gamma\log_2(1+\alpha/(u\gamma))\le\log_2(1+\alpha/u)`$ by concavity. For the long term use $`1-\alpha\le1`$ and monotonicity in $`1-\gamma`$.

Thus the following reverse rate plus any positive slack suffices, with $h$ accounting for the long flag.

```math
 R_+(b;p,q)= h(1/(2b))
 +\frac{1-c}{2}\log_2(1+1/(bc))
 +\sum_{j=1}^L \int_{d_j}^{d_{j-1}}\phi(u,1-c/a(d_{j-1}))\,du .
 \qquad (10)
```

To verify the coding step use the [finite clock rule](i20-timing-common.md#shared-clock-rule) of `893034e1f` for each layer separately. With sender word law $P$, proposal $Q$ at the recipient and $M$ labels, share independent mean-one exponential clocks for every candidate word and label. Minimize the clock divided by $P$ at the sender, send its label, and minimize within that label using $Q$ at the decoder. The winning word $z$ has law $P$. Given it, failure is at most $`\min\{1,P(z)/(M Q(z))\}`$ since the winning scaled time has mean $`1/M`$ and the competing clocks have independent exponential residuals. Use fresh clocks on every layer, conditioning the sender on his true previous marks and analyzing Alice with these same previous marks. Both parties use the known rule, and the physical communication is only the concatenated labels and one padded reply.

For a center $`(\alpha,\gamma)`$ the layer proposal is the product of conditional laws of $`K_w`$ given $`A,K_v`$ there. Use any law at null contexts. The expected log ratio per site at the center, computed with the true previous mark, is (3) at half density. Mix each local proposal with a small positive uniform part to ensure bounded log ratios on sender support, increasing this mean by arbitrarily little. For fixed proposals the mean is affine in the short proportions at fixed density. By compactness a finite family suffices within any positive slack throughout the closed rectangle of bounds preceding (9). Alice need not know which center works. Use the uniform mixture of these **whole word** proposals, paying at most the log family size in the log ratio for every word. For each pair compare with a suitable individual product proposal. Actual density changes its mean per site by $`O(1/n)`$. The ideal log ratio for this product proposal concentrates exponentially by independence across sites, including the previous marks. The clock error bound with fixed slack follows. The long flag uses product proposal of one probability $`1/(2b)`$, with mean log ratio at most its entropy at half density. Rounding lengths upward, summing the finitely many errors and approximating the distribution of the induced finite strategy tables by shared bits to exponentially small TV all preserve the claim.

## Strict saving and order of choices

In (10) first take $b$ large and then refine the grid as in (8). The limit is

```math
 R_*-\Delta_{p,q},\qquad
 \Delta_{p,q}=\int_p^q
 [\phi(u,1-c/u)-\phi(u,1-c/p)]\,du\gt0 .
 \qquad (11)
```

The integrand is strictly positive for $`p\lt u\lt q`$. Only the endpoints can cause jumps in the use of $a$, which has no effect on the integral. The minimum saving over the fixed finite set of arms is positive. Consequently choose **first a finite grid** fine enough in the limiting comparisons, and **then one finite integer** $b$ large enough that

```math
 \max_{[p,q]}R_+(b;p,q)\lt r\lt R_-(b)
```

for some $r$. Freeze these choices before varying $n$. Every arm fits the same reverse budget with strict slack. Choose an arm uniformly using public coins, approximating its probabilities to exponentially small error if needed. At most one arm excludes any pair. Convexity of TV gives the first assertion. This charges every first label even when Alice will stop early.

For any $`k-1`$ homogeneous tests, evaluate $D$ at their population proportions. At least one closed interval avoids all these values. Under that arm empirical proportions converge to the population ones with vanishing error, and $D$ is continuous even at $`\gamma=0`$ under the given convention. This proves simultaneous vanishing **mean** TV for those tests. In fact any $`k-1`$ fixed word pairs also have a common working arm at their empirical values. Yet (7) precludes vanishing error on the full finite set of tests. If arbitrarily small positive errors were feasible at these rates, selecting increasing lengths with both errors and rate excesses tending to zero would contradict the same subsequence bound (7). This proves the second and third assertions.

One extra initial Alice message of sublinear length suffices on this construction. Send the types at a growing sublinear number of independent public sample positions. Bob knows their memberships and thus estimates the two short proportions uniformly in probability. He picks the interval farthest from the estimated $D$ and includes the arm index in his word. By disjointness and compactness the maximum distance to an interval has a positive minimum over possible $D$. Fresh coding randomness then gives vanishing TV. This explains why the [unrestricted type selection](i20-timing-universal.md#universal-coding) at `d8528aa56` can avoid the obstruction.

## Checks and limits

[Lean](i20-timing-intersection.lean) checks the price shift in (7), the uncapped ceiling in (4) and strict growth for the positive arguments in (11). All three declarations use only propext, Classical.choice and Quot.sound at trust zero. [Python](i20-timing-intersection.py) evaluates (7) and (10) on grids for $`k=3,4,8`$, checks the derivative at 648 points, and tests the fixed-weight entropy decomposition on 28 stochastic first records. Entropies are numerical diagnostics. The proof of strict separation uses (11) independently of those computations.

```sh
p="$PWD/metrics/information-dec20/i20-timing-intersection"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The probability, information and limiting arguments are hand proofs. Independent checking and priority remain open. This is a separation in worst-path wire rates. Incoming information is bounded by the corresponding wire length with the receiver's coins conditioned on, but (5) alone gives no converse for the full pair of receiver prices. The optimal fixed-error curve and the minimum useful initial header size remain open here.
