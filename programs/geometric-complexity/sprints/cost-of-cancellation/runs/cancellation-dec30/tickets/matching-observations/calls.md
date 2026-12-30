# A sharp price for keeping the old matching inputs

**Candidate · BUILD.** Take the [direct triangle graph](direct.md), its original price selector $L$, and any $r$ of its $m$ blocks, $1\le r\le m$. The new feature in block $i$ is $x_i s_i t_i$, the bit times **both existing flags**. There is no third row. Even a single additional price on the sum of these $r$ features gives an exponential separation between two implementations of this tractable matching control.

* With unchanged old prices, additive edge shifts from the new prices and any monotone processing of the returned values, the exact minimum number of scalar calls is $\gamma_t(K_4^{\times r})$. This is the total domination number of the direct product, between $(4/3)^r$ and $\lceil(1+r\ln4)(4/3)^r\rceil$. It stays exactly the same for unit error on **integer** old prices of magnitude at most 24 and integer new prices of magnitude at most 12. One may subtract the old cube for free in the lower bound.
* A quantitative version still requires exponentially many calls for signed combinations with limited increase on decreasing inputs. Another version gives the sharp exponential rate as the error grows.
* On the [old graph](readings.md), one call and its cube correction suffice for every real objective. Even on the direct graph, unrestricted signed processing can evade the finite test. The bound prices the specified interface. Neither primitive graphs nor their internal gates are interchangeable units.

## Model and the four symbols

Write $p=p(Y,x)$ for an original configuration vector of dimension $D$. The exact target is

```math
H(u,d)=\max_{Y,x}\left(u\cdot p+\sum_{i=1}^r d_i x_i s_i t_i\right).
```

Allow independent $d_i$, or require them all equal. Use $M$ parallel scalar calls

```math
z_j=h_{\mathrm{PM}(G)}(L^\top u+v_j(d)),\qquad 1\le j\le M .
```

The functions $v_j$ are arbitrary and fixed before the tests. They may touch every edge and share preprocessing. Only the values return. Reusing an evaluation costs one call in total. Different evaluations count separately. The output can be any function $\Phi_d(z)$ nondecreasing in each coordinate, including arbitrary shared monotone circuitry. There is no further access to $u$. We even allow a second argument $-h_B(c)$ entering nondecreasingly, where $c$ denotes the original bit prices and $h_B(c)=\sum_i\max(0,c_i)$. The upper bound ignores this option. All tests are deterministic and worst case.

For a signed extension replace monotonicity in the matching values by the following bound at each fixed $d$ and fixed second argument, uniformly in both.

```math
z'\le z\ \Longrightarrow\ \Phi_d(z')-\Phi_d(z)\le \nu\lVert z-z'\rVert_\infty . \qquad (1)
```

Here $\nu\ge0$. The other argument still enters nondecreasingly. The case $\nu=0$ is exactly the monotone case. For a signed affine combination one may use the sum of absolute values of its negative coefficients. Taking maxima or minima of functions satisfying (1) preserves the largest such bound. This condition is on the computed function. A count of gates with negative wires alone gives no such guarantee.

Use $`\mathcal A=\{00,01,10,11\}`$ for the flag alphabet. A center $a\in\mathcal A^r$ covers $q$ if they differ in **every** coordinate. The least size of a covering family is precisely the total domination number above, since these are open neighborhoods. For this classical terminology and graph see [Defant and Iyer, v2, section 1 and Theorem 2.1](https://arxiv.org/pdf/1708.01305v2#page=2) and [Vemuri, v1, section 1](https://arxiv.org/pdf/1908.02445v1#page=2). We prove the needed estimates directly. Each center covers $3^r$ words. For the upper bound sample the stated number of uniform independent centers. The expected uncovered count is at most $4^r\exp(-M(3/4)^r)\lt1$. The list can be fixed offline. No random choices enter evaluation. At $r=1,2,3$ the exact costs are $2,3,4$ by using $r+1$ distinct constant words and defeating any $r$ centers by agreeing with center $i$ in position $i$.

## A pair of price tests

Set every active $d_i=d_0\gt 0$. For a word $q$ select in each active block the triple $(X_i,S_i,T_i)$ with flags $q_i=(S_i,T_i)$ and **odd** bit sum. Choose all exits to realize these flags (ordinary alternatives for zeros), and any fixed ordinary exits elsewhere. Set $u$ to pay $d_0$ per chosen exit, bit price $-d_0 S_i T_i$ on each active block and zero elsewhere. Every bit assignment on these rows ties at $Nd_0$. Changing a block can improve its bit part by at most $d_0$ and must lose at least one chosen exit for any such gain. Thus the chosen triples attain the target maximum, even with actual row pairs allowed.

By the [edge classification](readings.md#edge-coordinates), at call $j$ the change in the shift score when bit $i$ changes from zero to one is $a+b s_i+c' t_i$. The three coefficients can depend on $i,j,d$ but **not** on the word. All row couplings drop out of this difference. At the chosen flags the target has a bit tie. The gain in the call from flipping the chosen odd bit, at prices $u$, has the following four possibilities in alphabet order.

```math
g_{ji}=\big(-a,\ a+c',\ a+b,\ d_0-a-b-c'\big). \qquad \sum_{q_i\in\mathcal A}g_{ji}(q_i)=d_0 . \qquad (2)
```

At least one symbol per block has gain at least $d_0/4$. This conclusion holds no matter which rows the call actually optimizes.

Take a step $\eta\gt 0$ and $0\lt k\le r$, possibly real. Let $A_i$ indicate $x_i=X_i$ and define a penalty

```math
\ell_i=1-A_i+A_i\left((s_i\oplus S_i)+(t_i\oplus T_i)\right).
```

It vanishes at the requested triple and is one or two everywhere else. It uses only a constant and the old coordinates $x_i,s_i,t_i,x_i s_i,x_i t_i$ by expansion. Change the old price from $u$ to $u'$ to add precisely

```math
\eta\left(k-\sum_i\ell_i\right) . \qquad (3)
```

Every constant can be paid by row equations. Add row credits to all exits of that row and add both endpoint credits to each actual pair. The target increases by exactly $\eta k$, since a requested winner incurs zero penalty. All old bit prices at $u$ were nonpositive, so the optional negative cube argument cannot increase.

For each call put

```math
\lambda_{ji}(a)=\min\{1,\max(0,g_{ji}(a)/\eta)\}.
```

The call changes satisfy

```math
\eta(k-2r)\le z'_j-z_j\le \eta\left(k-\sum_i\lambda_{ji}(q_i)\right). \qquad (4)
```

The lower side follows by keeping an old maximizer. For the upper side take **any** matching at the changed prices. On blocks with the requested triple, flip its bit in the old evaluation whenever the gain is positive. The [bijection](direct.md) permits all these flips together with identical rows. Their gains add by the affine bit increments. This gives an old competitor better in old score by at least $\eta\lambda_{ji}(q_i)$ on each such block. Every other block pays at least that much penalty in (3). Adding proves (4), without identifying winners of the two calls.

If every call has total loss $\sum_i\lambda_{ji}(q_i)\ge k$, no matching value increases. By (1) even the signed output can increase by at most $\nu\eta(2r-k)$. Thus absolute error $\epsilon$ forces **some** call with loss strictly below $k$ for every word whenever

```math
k-\nu(2r-k)\gt 2\epsilon/\eta . \qquad (5)
```

In particular take $d_0=12,\eta=3,k=1,\nu=0,\epsilon=1$. Use as center of call $j$ any choice of symbols with gains at least three in (2), one per block. A single agreement already costs one in (4), so the centers must cover. These tests are integral. In (3) the constant part of each odd-triple penalty is one and all other coefficients have absolute value at most one. Distribute the constant $3(k-r)$ at three units per distinct row as needed. Even a pair gets at most six units of adjustment and every tested price has magnitude at most 24. This proves the lower bound on the small grid, hence also for exact real scores. It uses only a **single fixed new price**.

## Achieving the cover, with all ties

Use one call per center. At a block with center symbol $a$ exclude the local triple $e$ with these flags and odd sum if $d_i\ge0$, even sum otherwise. In that call replace the extra score by

```math
d_i x_i s_i t_i-\lvert d_i\rvert\,{\bf 1}_{(x_i,s_i,t_i)=e}.
```

The coefficient of the cubic monomial in the indicator is $+1$ at odd triples and $-1$ at even triples by multiplying the three literals. Thus the replacement has degree at most two. Every term is available by the edge classification, including $s_it_i=(s_i+t_i-h_i)/2$. Here $h_i$ is the parity outlet use. The sign choice can be wired by combining the two fixed replacements for unit positive and negative prices with $\max(0,d_i)$ and $\max(0,-d_i)$.

Every candidate underpays or pays exactly. Each configuration has a center avoiding all its flags, hence paying exactly. Taking the maximum over the scalar calls therefore gives $H$. Every true winner occurs in an attaining call, and every matching winner of an attaining call is a true winner. No single returned scalar identifies those witnesses.

Per call the original $D$ connections remain and $O(r)$ additional price terms suffice, with coefficients of bounded magnitude and halves. A constant term can be applied on the output or through a row equation. Using output offsets, a supplied list costs $O(Mr)$ symbols and extra arithmetic, with sign computations shared once per price. Use $M-1$ more binary maxima at depth $\lceil\log_2 M\rceil$ to combine results. Separate implementations cost $M M_G$ primitive gates plus the stated arithmetic, using $M_G$ from [the graph note](direct.md#physical-costs). A dense explicit gate list with these copies takes $O(M(M_G+E+r)\log(2M(M_G+E+r)))$ bits. For integer prices of at most $B_0$ bits, doubling clears halves and scores take $B_0+O(\log m)$ bits. The matching-time option of that note costs $M$ executions. The minimum-list assertion is nonuniform in $r$. Printing an optimal list in polynomial time is not assumed. The product of the length-one covers gives a simple uniform $2^r$ list. The lower bound counts evaluations in this interface and does **not** justify multiplying a gate lower bound by $M$ when the primitive internals themselves share work.

## Error and signed processing

1. On the same integer boxes, use $\eta=3,d_0=12,\epsilon=1$. Take $k=\lceil\alpha r\rceil$ for any fixed $2\nu/(1+\nu)\lt\alpha\lt1/4$. Then (5) holds for large $r$. Each word must agree with some center in fewer than $k$ positions. A fixed center has a binomial number of agreements with a uniform word, with success probability $1/4$. The resulting bound is exponential for every fixed $\nu\lt1/7$.
2. If old real prices are unbounded, raise chosen exit rewards until every call must take them all at both test prices. This is possible after the shifts are fixed because there are finitely many matchings, and both bit choices are still available. Now use just $1-A_i$ as penalty. With rows fixed it suffices, so $2r-k$ improves to $r-k$ in (4) and (5). This gives an exponential bound for $\nu\lt1/3$ at fixed positive $d_0$ and bounded error. This step needs a price range depending on the supplied shifts.
3. For $\nu=0$, all real $u$ and $\lvert d_i\rvert\le d_0$, let $\epsilon=\rho r d_0/2$ with $0\le\rho\lt1/4$. The sharp natural log call rate is

```math
\lim_{r\to\infty}\frac{\log M_{\min}}r= I(\rho)=\rho\log(4\rho)+(1-\rho)\log\!\left(\frac{4(1-\rho)}3\right)
```

with the zero term interpreted by continuity. Indeed use $\eta=d_0$ and $k=\alpha r$ for $\rho\lt\alpha\lt1/4$. The four clipped losses for each block have sum at least one by (2). For $t\gt 0$ convexity on the unit interval gives $\exp(-t x)\le 1-(1-e^{-t})x$. With independent uniform symbols the probability of total loss below $k$ is at most

```math
\left(e^{t\alpha}\frac{3+e^{-t}}4\right)^r .
```

Set $e^{-t}=3\alpha/(1-\alpha)$ to obtain $\exp(-r I(\alpha))$. This also supplies the binomial bound in items 1 and 2 by using indicator losses. The union must cover every word. Take $\alpha$ down to $\rho$ for the lower rate.

For the upper rate allow at most $\lfloor\rho r\rfloor$ agreements with a center. The replacement underpays by at most $2\epsilon$ for at least one center at every configuration. Add $\epsilon$ to the maximum. The random-list argument now uses the binomial lower tail through $\lfloor\rho r\rfloor$ as coverage probability. Its last term alone is $\exp(-r I(\rho)+O(\log(r+1)))$ by the factorial estimate, giving the upper rate. At $\rho\ge1/4$ a single call suffices. Average the four possible replacements separately in each block. At every triple the loss is zero or $\lvert d_i\rvert/4$, so a shift by $r d_0/8$ suffices. Approximation concerns scalar error only.

## Two escapes

**Redesign.** Keep all signed inputs and arbitrary row pairs. With the cube graph the two joint options with $x=1$ can receive each added coefficient as in [the classification](readings.md). This uses one matching call, $2r$ extra additions and the $2m$ gates of the cube correction. Thus the call lower bound fails even for monotone processing of that different matching value and the same negative cube signal.

**Signed recovery on a bounded old box.** Suppose $\lVert u\rVert_\infty\le W$. Pick $D-N+1$ affinely independent configuration vectors spanning the original hull by the reference exits, individual label changes, separate pairs and the three bit flips per block in [the dimension proof](readings.md#how-many-independent-readings-cost-extra). For clarity, include the all-zero bit baseline and all single-row and single-pair variants with bits zero. Add the bit-one version of the baseline and of each of its two single special-exit variants, separately per block. Their differences recover bit and product prices.

For each such vector $p$ use one triangle call with shift $L^\top((W+1)(2p-\mathbf 1))$. This forces $p$ uniquely since each changed binary coordinate costs at least one. Subtract its known bonus to get $u\cdot p$. Subtract the baseline value from each single-exit alternative and each pair alternative to get their prices relative to the baseline exits they replace. Differences for the bit flips give the bit price and its two sums with individual product prices. Set baseline exit prices to zero, then restore the baseline total on the final answer. These are $O(D)$ signed operations. They recover scores of **all** configurations. One can now use the preceding cube implementation as a charged downstream circuit, with $M_{\rm old}$ primitive gates besides the stated corrections. The first stage costs $D-N+1$ triangle evaluations with $O(D^2)$ explicit price wiring and additions if printed separately. For integer $W$ the shifts and bonuses take $O(\log((W+2)D))$ bits. This is a finite-box counterexample to ignoring unrestricted downstream subtraction. There is no fixed finite bonus forcing this decoding on all real old prices.

## Checks and boundary

[Python](prices.py) checks 512 paired probes with a full Hamming penalty and 512 with (3), using all four sign vectors at two blocks, all flag words and fixed seeded edge shifts. For negative prices the replay reverses the requested parity. It also checks the vanishing cubic coefficients and covers through length four. [Lean 4.19.0](Loss.lean) checks (2)'s adverse choice for integer units (`adverse`), the exact quadratic penalty table (`costs`) and the additive step of the upper side of (4) (`upper`). The first and third report `propext` and `Quot.sound`, the second no axioms. The real proof, simultaneous flips, graph assembly, circuit comparisons and rates are hand arguments.

The [earlier scalar-call count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb` allows adaptive signed DAGs and charges face incidences. The present test instead fixes how old prices enter each call and controls how far the scalar output can rise when all matching values fall. The first missing implication for unrestricted shared signed circuits is a bound on that increase, or a different invariant insensitive to the two escapes. No claim is made about arbitrary projections, correlations, general lift costs or priority.
