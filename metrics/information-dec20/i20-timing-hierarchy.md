# No universal finite alphabet for the initial header

TIMING · `i20-timing-hierarchy` · 20 December 2026 · start `ae3013869`

**For every positive integer $L$ there is a fixed finite request channel and a pair of wire rates achievable with a finite initial Alice header, yet impossible with at most $L$ header values.** The upper bound achieves exponentially small worst-pair TV. The converse excludes vanishing TV even with randomized headers depending on Alice's entire input.

Thus the regions indexed by finite header size never stabilize uniformly over channels. The channel and the larger finite alphabet may depend on $L$. This does not imply strict growth at every adjacent size or infinitely many strict inclusions for a single channel.

## Setting and strategy

Use [the one-bit setting](i20-timing-constant.md#experiment) at `8405d908c`. Bob has any request word $`s^n`$ of weight $`\lfloor n/2\rfloor`$. Alice has any input word $`x^n`$. Alice sends a header, Bob sends one word and Alice replies once. Bob alone must produce the product channel on requests and dummies elsewhere. The error is maximum over word pairs of block TV after averaging all randomness. Shared randomness is unlimited and independent of inputs. Independent private randomness is permitted. Count worst-path bits per site in each direction including all headers and framing, with sublinear overhead. There are no other observations. Use logarithms in base two for information.

Fix $`c=1/2`$ and take an integer $`b\ge3`$ large enough as specified below. The forward budget and payloads are

```math
 m=b^3,\qquad t=1/b,\qquad N=b(1+b)m,\qquad f=3+(1+b+c)m/2.
 \qquad (1)
```

A short request reveals its labeled $m$ bits. A long request reveals its labeled $N$ bits with probability $t$, otherwise a blank. Type one means short. The two alphabets are disjoint.

The [finite chain of tests](i20-timing-intersection.md#what-one-first-message-must-provide) in `b221a52b3` requires the same first record across input laws. A header spoils that argument. We recover a common record on two tests by a collision. Directly conditioning on a collision could make one type predictable from all the others, for example by fixing their parity. We therefore generate the inputs from latent types with a small amount of independent noise. The latent types are left untouched when the header is enforced. The [same-marginal resampling test](i20-timing-header.md#resampling-within-a-header) at `2ac000801` checked by [`717d2ea1e`](i20-check-header.md) motivates the change of law. Here the colliding tests can have different Alice marginals.

## Mark prices and a finite set of tests

For fair membership $S$, let $V$ be a type with one probabilities $`a,g`$ on requests and nonrequests respectively. A mark $`K_d`$ includes all requests and a fraction $d$ in probability of nonrequests, independently of $V$ given $S$. Put

```math
 F_{a,g}(d)=I(S;K_d\mid V),\qquad
 P(g)=F_{0,g}(c/g),\qquad P_*=\max_{c\le g\le1}P(g).
```

These are continuous functions on their compact domains. By [the binary entropy formula](i20-timing-constant.md#experiment),

```math
 -\frac{\partial}{\partial d} F_{0,g}(d)
 =\frac{1-g}{2}\log_2\left(1+\frac1{d(1-g)}\right).
 \qquad (2)
```

The endpoint values of $P$ are zero. Inside, conditioning on $`V=0`$ leaves both memberships possible and the mark informative. Thus a maximizer $`g_*`$ is interior, with $`P'(g_*)=0`$.

Choose $`L+1`$ points $`g_*+i\delta`$ for $`0\le i\le L`$, with $`\delta\gt0`$ sufficiently small. For **every** pair $`x\lt y`$ of these points,

```math
 P(x)+F_{0,y}(c/y)-F_{0,y}(c/x)\gt P_* .
 \qquad (3)
```

Indeed the derivative magnitude (2) has a positive lower bound on a compact neighborhood of the maximizer and its mark level. The width $`c/x-c/y`$ is at least $`c(y-x)\ge c\delta`$. The loss $`P_*-P(x)`$ is $`o(\delta)`$ uniformly over the fixed finite index set. Choose the points once, independently of $b$.

For each point $g$, draw membership uniformly at the required weight. Generate independent latent types $`V_i`$ given membership with probabilities

```math
 \Pr(V_i=1\mid S_i=1)=a_g=g/b^2,\qquad
 \Pr(V_i=1\mid S_i=0)=g .
```

Flip each latent type with probability $`\eta=b^{-3}`$ to obtain actual type $A$, then draw a uniform payload within type. Denote the whole letter by $X$ and this last channel by $`W(X\mid V)`$. It has full support, is the same at all tests and has no further dependence on membership. Write $`\bar a_g=(1-\eta)a_g+\eta(1-a_g)`$.

## A shared header value with unaltered latent types

Bundle all random choices into a finite random variable $C$ of complete deterministic strategy tables at each length. This does not change execution or charge the tables. Let $H$ be the header, a function of $`X^n,C`$. Fix common $`S^n,C`$ before drawing any types. At each test some header value has conditional probability at least $`1/L`$. Two tests have the same such value by pigeonhole. Therefore there are fixed points $`x\lt y`$ and a value $h$ such that

```math
 E=\{(S^n,C):\Pr_g(H=h\mid S^n,C)\ge1/L
                \text{ for both }g=x,y\}
```

has probability at least $`1/(L\binom{L+1}{2})`$. Pass to a subsequence fixing the pair, numbering the labels in a common set. This argument works for any use of the public and private tapes. Conditioning on $E$ costs bounded divergence from the original membership and table law.

From now on use that conditional law. Generate both latent words by first drawing the $y$ word normally and thinning its ones independently with retention $`x/y`$ to generate the $x$ word. This couples their correct conditional marginals in a chain

```math
 S^n\longrightarrow V_y^n\longrightarrow V_x^n .
```

For each test independently given the latent words and tables, draw $`X^n`$ from the product $`W^n(\cdot\mid V_g^n)`$ **conditioned on the header being $h$**. Use the protocol with that word and those tables. Both experiments have the identical record $`J=(C,h,B)`$, where $B$ is Bob's message as a function of $`S^n,C,h`$.

### Divergence of the redraw

We show that for each projection onto one test the redraw costs bounded divergence, uniformly in block length. At fixed $`s^n,C`$ in $E$ write $`D`$ for the set of words producing header $h$ and set $`p(v^n)=W^n(D\mid v^n)`$. We need

```math
 \mathbb E_{V^n}[-\log_2 p(V^n)]\le \frac{\log_2 L}{\eta}.
 \qquad (4)
```

The expectation uses the original independent latent law conditional on membership. For each coordinate let $`\pi_i`$ be that local law and $`\mu_i=\pi_i W`$. Every row of $W$ dominates $`\eta\mu_i`$, since each type has probability at least $\eta$ and payloads are uniform. Thus

```math
 W=\eta\mathbf1\mu_i+(1-\eta)R_i,\qquad \pi_i R_i=\mu_i .
```

As a map on functions this equals $`[(1-\eta){\rm Id}+\eta\mathbf1\pi_i]R_i`$. So $p$ is the product of independent refresh operators on latent letters applied to $`u=(\bigotimes_i R_i)\mathbf1_D`$. We have $`0\le u\le1`$ and $`\mathbb E u\ge1/L`$.

Apply [Mossel, Oleszkiewicz and Sen, v5, Corollary 1.11](https://arxiv.org/pdf/1108.1210v5#page=5) to the tensor of the simple semigroups for $`\pi_i`$. At time $`-\ln(1-\eta)`$ the refresh probability is $\eta$. With input exponent $\eta$ and output exponent tending to zero from above the time condition holds. Add a positive constant to $u$ first and then take it to zero. The conclusion is

```math
 \exp(\mathbb E\ln p)\ge (\mathbb E u^\eta)^{1/\eta}\ge L^{-1/\eta}.
```

This proves (4). Alternatively the [product inequality checked at `4e5ad77fd`](i20-check-rectangle.md#a-different-product-proof), suggested by the supervisor, suffices for a finite bound. Use the events $`p\le z`$ on the latent word and $D$ on the actual word. With $`k\ge2/\eta^2`$ integer, it gives $`(\Pr(p\le z)/L)^k\le z\Pr(p\le z)`$. Integrating the resulting exponential tail of the negative log yields a bound independent of $n$.

By the divergence chain rule each full marginal experiment has divergence $`O(1)`$ to its original law including the deterministic protocol. The constants can depend on $b$ and $L$. In particular any events of vanishing original probability still have vanishing probability by the binary divergence bound. Before the redraw, under the ideal report the empirical frequencies of $`S,V_g,X,Z`$ converge to their one-site law by conditional independence at fixed membership. The actual protocol preserves this convergence by worst-pair TV since the latent word is invisible and the original tables independent. Thus after redraw the law of a uniform sampled quadruple still converges to the prescribed one. Only this empirical conclusion is needed. No claim of small block TV under the redraw is used.

## A mark for each colliding test

Fix one of the two tests, suppressing its subscript, and use the redrawn law. Let $M$ be Alice's reply and $I$ a uniform independent index. Denote sampled letters by $`S,V,X,A,Z`$. Write

```math
 U=(I,J,V_{-I}),\qquad T=(U,V) .
```

The sampled latent letter $V$ is independent of $U$ given $S$, exactly. This holds because $E$ depends only on the membership and tables, the current latent draw uses only the current membership, and the common header is fixed. Also $`X^n`$ is independent of $`S^n`$ given $`J,V^n`$, by the redraw. Hence the reply channel from the sampled input given $T$ is independent of $S$, and the report law given $`M,S,T`$ does not depend further on $X$.

Write $`b_f`$ for the forward length including header. With $`Q`$ denoting the redrawn law and $`D_{\rm KL}`$ divergence in bits, (4) gives

```math
 \begin{aligned}
 O(1)&\ge \mathbb E D_{\rm KL}
 (Q_{X^n\mid J,V^n}\Vert W^n(\cdot\mid V^n))\\[0pt]
 &=n\mathbb E D_{\rm KL}(Q_{X\mid T}\Vert W(\cdot\mid V))
  + nH(X\mid T)-H(X^n\mid J,V^n).
 \end{aligned}
 \qquad (5)
```

The entropy difference is nonnegative by subadditivity, so the sampled conditional input tends in mean TV to $`W(\cdot\mid V)`$. The same difference gives

```math
 n I(X;M\mid T)\le H(M)+O(1)\le b_f+O(1).
 \qquad (6)
```

Indeed the sum of the individual conditional entropies after $M$ is at least the joint one. No independence of the actual payloads after imposing the header is assumed.

For analysis replace the sampled input kernel by $`W(\cdot\mid V)`$, retaining the law of $`S,T`$ and both subsequent kernels. This changes TV by $`o(1)`$ and the information per site in (6) by $`o(1)`$ by fixed-alphabet conditional entropy continuity. Complete null kernels arbitrarily, respecting the dependencies just established. The sampled quadruple still has the target limit.

At a context $`U=u`$ define a randomized mark with one probability

```math
 z(u)=I(X;M\mid U=u,V=1,A=1)/m
```

in this replacement, using the channel at the hypothetical short site. The mark uses only $U$ and an independent coin, even when the actual latent type is zero. The conditional information lies between zero and $m$ and is unchanged by further conditioning on membership on support. On requested sites with both types short, decoding error tends to zero. This cell has limiting mass $`a_g(1-\eta)/2\gt0`$ at fixed $b$. Data processing through the report and the entropy bound on decoding errors therefore give

```math
 \mathbb E[1-z(U)\mid S=1]=o(1).
```

Here the distribution of $U$ given membership is unchanged by imposing the two short types. Write $`q_g`$ for any subsequential limit of $`\mathbb E[z(U)\mid S=0]`$.

In (6), condition additionally on membership and actual type. Membership is independent of the input and reply given $T$, while dropping information about the type only weakens the lower bound. Keep short contributions where the latent letter is also short. For requested actual long letters at either latent type, the information is at least the limiting payload information $`tN`$ in the report on average, up to $`o(1)`$. Indeed given request and actual long type, the uniform payload is independent of $T$ in the replacement. Together $`M,T`$ can simulate the sampled report on that cell. By convergence of the sampled quadruple the limiting reveal channel is the prescribed one. Thus

```math
 \begin{aligned}
 f &\ge \frac m2\big[(1-\eta)(a_g+g q_g)+(1+b)(1-\bar a_g)\big],\\[0pt]
 q_g&\le w_g:=\min\left\{1,\frac{c+6/m+(1+b)\bar a_g-(1-\eta)a_g}
                                      {(1-\eta)g}\right\}.
 \end{aligned}
 \qquad (7)
```

Consequently $`w_g\to c/g`$ as $`b\to\infty`$. The noise is positive at every fixed $b$, while $`b\eta\to0`$.

## Both marks charge the same reverse message

The selected law of $`S^n,C`$ has bounded divergence to the original independent pair, so $`I(S^n;C)=O(1)`$. For the reverse length $`b_r`$ the common record satisfies

```math
 \begin{aligned}
 b_r+O(1)&\ge I(S^n;J)\\[0pt]
 &\ge I(V_y^n;J\mid V_x^n)+I(S^n;J\mid V_y^n).
 \end{aligned}
 \qquad (8)
```

This follows by the degraded chain and the constant header. The latent pair words in each term have divergence $`O(\log n)`$ to their iid fair-membership reference. Indeed conditioning membership to its weight costs at most $`\log_2(n+1)`$ by the binomial mode, the event $E$ costs a constant, and the latent channels are unchanged.

For a pair of words $`D^n,V^n`$ in one term of (8), with $V$ the conditioning letter, the initial deficit $`nH(D_I\mid V_I)-H(D^n\mid V^n)`$ is at most that divergence by conditional cross entropy. After conditioning on $J$, use conditional subadditivity. Hence the charge is at least

```math
 nI(D_I;I,J,V_{-I}\mid V_I)-O(\log n).
```

Apply data processing to the mark above. Given sampled membership, the sampled latent pair is independent of $`I,J,V_{-I}`$ because the chain is generated independently by coordinate given membership with the same local kernel. Thus in the limit of vanishing misses the mark is a membership kernel, and one can add false positives up to $`w_g`$. The sampled membership tends to fair by fixed weight. Passing to a subsequence with both mark probabilities converging, the first conditional price is at least $`F_{a_x,x}(w_x)-F_{a_y,y}(w_x)`$ by degradation. The second is at least $`F_{a_y,y}(w_y)`$. This is the two-test version of [the first-record decomposition](i20-timing-intersection.md#adding-the-tests-without-counting-the-seed) with bounded selection cost. In particular the reverse rate must obey

```math
 r\ge\min_{x\lt y}
 \left[F_{a_x,x}(w_x)-F_{a_y,y}(w_x)+F_{a_y,y}(w_y)\right],
 \qquad (9)
```

where the minimum ranges over the chosen points. The number of pairs is fixed. As $b$ increases the right side tends to the minimum in (3), strictly above $`P_*`$.

## A larger fixed alphabet

For an arbitrary word pair now let $`a,g`$ denote the **actual** fractions of short inputs on and off the request. Let $T$ be twice the overall short fraction. Alice sends $`\lceil bT\rceil`$ using at most $`2b+1`$ values. Define

```math
 G=\min\{1,\max\{c,(\lceil bT\rceil+1)/b\}\}.
```

Bob sends a short mark with false-positive probability $`c/G`$ and an independent long flag of probability $t$ on requests and zero elsewhere. Alice always decodes the long flag, includes long payloads there, and tries including every short payload. She uses the mark to reduce the short list if needed. As in [the one-bit construction](i20-timing-constant.md#one-deterministic-header), send two bits per site for type and presence, pad, and fall back on overflow within budget. Charge the initial header too.

For all $`n\ge b`$ we have $`|T-a-g|\le1/b`$. With short mark level $d$ the mean reply length per site before padding is

```math
 2+\frac m2[a+(1-a)(1+b)+gd]+O(1/n).
```

It fits with margin whenever $`gd\le c+ba`$. If all short payloads do not satisfy that sufficient condition then

```math
 g\gt c+ba,\qquad a\le1/b,\qquad g\le G\le g+4/b .
 \qquad (10)
```

Thus $`d=c/G`$ suffices in every case needing refinement. In that domain, uniformly as $b$ increases,

```math
 F_{a,g}(c/G)\le F_{0,G}(c/G)+o_b(1)\le P_*+o_b(1)
```

by uniform continuity. The long flag costs at most $`h(t/2)=o_b(1)`$, with $h$ here denoting binary entropy.

For precision, apply [the finite proposal construction](i20-timing-intersection.md#rate-for-each-layer) separately at every header value. For the short mark the product proposal uses the conditional law of the mark given actual type at a center in the closed region of bounds in (10). Its mean log ratio is the indicated conditional information at half density. Mix the local proposal with a small uniform component, then cover this region by finitely many neighborhoods of valid centers by continuity of the mean with proposals fixed. Alice can use the equal mixture of the product proposals without knowing the center. Its log ratio costs at most the log of their count above any one comparison. If the region is empty, no refinement is required. The flag uses product proposal of one probability $`t/2`$. The density rounding costs $`O(1/n)`$ in each mean per site.

Use separate fresh shared exponential clocks for the two labels in Bob's single word. Sender sampling minimizes the clock divided by sender probability over words and labels. The receiver minimizes within the signaled label using the proposal. Conditional disagreement at the winning word is bounded by the sender-to-proposal probability ratio divided by label count, by exponential residuals. Fixed positive rate slack and concentration of bounded independent contributions for the comparison product laws give exponentially small errors on every necessary label. If the all-short reply has sufficient mean margin, only its overflow and flag errors matter. Otherwise require correct refinement too, charging overflow of the ideal refined reply. Both checks use the same long flags regardless of stopping, so success couples to the desired product report. This argument bounds errors unconditionally for each pair. Finite shared bits suffice by approximating the finite distribution of induced strategies.

Choose a reverse rate strictly between $`P_*`$ and the minimum in (3), then a single sufficiently large $b$ with $`2b+1\gt L`$ so (9) exceeds that rate while the upper prices fit with strict slack. The alphabet size, payloads and both rates are now constants. The overhead of the initial finite header, label rounding and framing fits the margins for all sufficiently large lengths. This proves the claimed separation.

## Checks and limits

[Lean](i20-timing-hierarchy.lean) checks modal collision, the quantization estimate, the noisy payload ceiling and the mark spacing. All four declarations report only propext, Classical.choice and Quot.sound at trust zero. [Python](i20-timing-hierarchy.py) tests 336 redraws including payload-dependent headers, 5,427 required refinements and all colliding pairs in six diagnostic grids up to $`L=32`$. It uses rational masses and numerical log evaluations. The numerical maximizer is not needed in (3).

```sh
p="$PWD/metrics/information-dec20/i20-timing-hierarchy"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information, redraw and coding arguments remain hand proofs. The cited reverse hypercontractivity theorem supplies the product estimate, with a separate elementary route indicated after (4). Independent verification and priority remain open. All converse prices concern worst-path traffic. Conditioning on full strategy tables does not by itself provide a receiver-information lower bound.
