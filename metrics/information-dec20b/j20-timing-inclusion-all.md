# Every fixed channel has a positive overlap threshold

TIMING · `j20-timing-inclusion` · 20 December 2026 · following [the linear regime](j20-timing-inclusion-slope.md) at `565f4c165` and [the tight-row argument](j20-timing-inclusion-tight.md) at `1fc11c8f4`

**For each fixed finite report channel and each interior request density, there is a positive overlap threshold below which dividing both receiver information budgets by the required overlap always suffices for worst-path communication.** The threshold is uniform over the forward and reverse budgets. The final case concerns nonunique capacity inputs and a reverse cost of order the forward saving to the power three halves. In this regime we prove that the independent-prior and common raw prices even agree to first order, with a power bound on relative error.

## Quantifiers

Alice holds any input word for a finite channel $K$. Bob holds any binary mask of prescribed weight with limiting fraction $`0\lt\rho\lt1`$. Bob sends one word and Alice replies once with no earlier header or other side data. Shared independent coins are unlimited, private tapes independent. Bob alone must report independent outputs of $K$ on requests and dummies elsewhere. The limiting inferior overlap must be at least $`\beta`$ on the worst word pair, using one minus TV of the whole report after averaging coins.

Use closed asymptotic rates in bits per site. Let $`\mathcal W_\beta`$ bound both word lengths on every path including framing. Let $`\mathcal R_\beta`$ bound information received in each direction, conditioning on the recipient's fixed input, own tape and shared seed, with a supremum over that input and sender priors as in [the original separation](j20-timing.md#model-and-comparison). Prices are ordered reverse then forward. We obtain

```math
 \forall K,\rho\quad\exists\beta_0(K,\rho)\gt0\quad
 \forall\,0\lt\beta\le\beta_0,\qquad
 \mathcal R_\beta\subseteq\beta\mathcal W_\beta .
 \qquad (1)
```

Equivalently write $`w_\beta(f)`$ for the minimum reverse wire price at forward rate $f$ and $`b_\beta(f)`$ for the least $b$ with $`(\beta b,\beta f)\in\mathcal R_\beta`$. Then $`w_\beta(f)\le b_\beta(f)`$ for all feasible $f$ in this overlap range. The instance is fixed before the block limit. This gives no universal threshold across channels and does not decide the inclusion at every prescribed overlap. The opposite inclusion already fails for some channel at each fixed overlap strictly between zero and one by [`e98782f44`](j20-timing.md).

### Where the new argument enters

Use one-site signals about $`S\sim\mathrm{Bernoulli}(\rho)`$ with posterior $q$ and a potential response channel $D$ assigned to the signal. Require $`\mathbb E q=\rho`$ and $`\mathbb E qD=\rho K`$ on every row. For $`p=(p_0,p_1)`$ the two conditional input laws given membership, write

```math
 \begin{aligned}
 A&=\mathbb E d(q),\qquad
 F_p=\mathbb E[(1-q)I_{p_0}(D)+q I_{p_1}(D)],\\[0pt]
 t(p)&=\tfrac12\sum_x (p_0(x)-p_1(x))^2/(p_0(x)+p_1(x)),\\[0pt]
 B(v)&=\sup_{t(p)\le v}\min_{F_p\le f}A,\quad r_0=B(0),\quad R=B(1).
 \end{aligned}
```

Here $`d(q)`$ is binary divergence from $`\rho`$, $`I_w(D)`$ is channel information at input $w$ and zero summands are omitted. The conditional price $`A_p`$ is information about membership in this signal given the input generated independently of the signal at each membership. By [common coding and minimax](j20-timing-inclusion-posterior.md#common-coding-and-minimax), $`B(v)`$ also gives the minimum raw price for a single experiment serving its whole ball. The ball is convex, $`F_p`$ concave in $p$ and linear in the compact signal law. We have $`r_0\le b_\beta\le R`$.

For capacity $C$ equal to zero the output is input independent. Otherwise the minimum feasible scaled forward budget is $`\rho C`$ and zero reverse price suffices from $C$ upwards. [`b0093912b`](j20-timing-inclusion-minimum.md) proves a single threshold up to any fixed distance below $C$, including the minimum. For $`f=C-\delta`$ with $`\delta\downarrow0`$, the [endpoint classification](j20-timing-inclusion-endpoint.md#statement) at `478d15366`, checked at [`20b7e8592`](j20-check-endpoint.md), gives $`R\asymp\delta^\nu`$ with $`\nu\in\{1,3/2,2\}`$. The quadratic case follows from [`1fc11c8f4`](j20-timing-inclusion-tight.md). The linear case follows from [`565f4c165`](j20-timing-inclusion-slope.md) and [`fe71ac6b3`](j20-timing-inclusion-erasure.md), including [channels where independent priors lose an unbounded factor](j20-timing-inclusion-ladder.md#a-chain-of-examples).

For $`\nu=3/2`$ the [anchor criterion](j20-timing-inclusion-ladder.md#when-the-anchor-survives) gives $`r_0\asymp R\asymp\delta^{3/2}`$. We prove, with $`\tau=\delta^{1/64}`$,

```math
 0\le R-r_0\le O(\tau R).
 \qquad (2)
```

The exponent in this estimate is only used to bound the number of protocols. All constants can depend on $`K,\rho`$. The proof transfers an independent experiment to a correlated prior by a change in its channel assignment. It uses the cost of failing to preserve row sums to pay for the change.

## Matching the output and the rare rows

Write $`\Pi`$ for the maximizing input laws, $Q$ for their common output, $`\mathcal A`$ for the union of their supports and $`\pi_*`$ for a maximizing law positive on $`\mathcal A`$. Drop unused outputs, making $Q$ positive. Fix a prior pair $p$ at which the no-signal choice fails. Write

```math
 \bar p=(1-\rho)p_0+\rho p_1,\qquad
 F_p^0=(1-\rho)I_{p_0}(K)+\rho I_{p_1}(K)\gt f.
```

The two capacity gaps are $`O(\delta)`$. By [Nakiboğlu and Cheng, v5, Theorem 1 (48)](https://arxiv.org/pdf/2304.14219v5#page=6) on the input simplex there are $`\pi_0,\pi_1\in\Pi`$ within $`O(\sqrt\delta)`$ of the respective laws. In particular the two laws each put at most $`O(\sqrt\delta)`$ outside $`\mathcal A`$. The distance bound applies to the whole maximizing set and gives no estimate on the distance between the two chosen maximizers.

Take $`\eta=\delta^{3/8}`$ and use the independent input law

```math
 r=\bar p-[(1-\rho)\pi_0+\rho\pi_1]+(1-\eta)\pi_0+\eta\pi_* .
```

This is a probability vector for sufficiently small $`\delta`$. It agrees with $`\bar p`$ outside $`\mathcal A`$, and within this set the $`O(\sqrt\delta)`$ subtraction is dominated by $`\eta\pi_*`$. Moreover

```math
 r_x\gtrsim\eta\quad(x\in\mathcal A),\quad
 \|r-p_0\|_1=O(\eta),\quad rK=\bar pK,\quad I_r(K)=I_{\bar p}(K)\ge F_p^0 .
 \qquad (3)
```

Indeed both maximizing mixtures subtracted and added have output $Q$ and the same average row entropy. Use an experiment of raw cost $`A\le r_0`$ with $`\mathbb E I_r(D)\le f`$.

For any input law $w$ used below, $`wK`$ is uniformly positive. At $`q\gt0`$ the channel $D$ is supported on $K$ almost surely. Define

```math
 \begin{aligned}
 L_w(D)&=\sum_{x,y} w_x(D_x(y)-K_x(y))\log_2(K_x(y)/(wK)_y),\\[0pt]
 B_w(D)&=\min_{a_y\ge0}\sum_{x,y} w_x\phi(D_x(y),K_x(y)a_y),\\[0pt]
 \phi(u,v)&=(u\ln(u/v)-u+v)/\ln 2.
 \end{aligned}
```

Use lower semicontinuous boundary values. Write $`B_w(D)`$ with a channel argument to distinguish this remainder from the ball price. The minimizing column scales are $`(wD)_y/(wK)_y`$ and $`I_w(D)=I_w(K)+L_w(D)+B_w(D)`$ by [the projection identity](j20-timing-inclusion-ladder.md#projecting-an-arbitrary-signal). Let $`\mathbb E_+`$ restrict without normalization to $`q\gt0`$, $`h=q/\rho-1`$, and set

```math
 P=\mathbb E_+ B_r(D),\qquad J=\mathbb E_+ h L_r(D).
```

By Pinsker $`\mathbb E h^2=O(A)`$, so $`q=0`$ has mass $`O(A)`$. The moment gives $`\mathbb E_+ qL_r(D)=0`$. Consequently

```math
 J-P\ge I_r(K)-f-O(A),\qquad 0\le P\le O(\sqrt A)=O(\delta^{3/4})
 \qquad (4)
```

using boundedness of the first variation and (3).

## Repairing the active rows

On positive posteriors put $`z_y=(rD)_y/(rK)_y-1`$. Then $`z\ge-1`$ entrywise, $z$ is bounded, and $`\mathbb E_+ qz=0`$. Strong convexity of $`u\ln u`$ on bounded cells and (3) give

```math
 \max_{x\in\mathcal A}\|D_x-K_x(1+z)\|_\infty^2
 \le O(B_r(D)/\eta),
```

where row products are entrywise. By row sums this bounds $`\|K_{\mathcal A}z\|_\infty^2`$ as well. Orthogonally project $z$ to the kernel of $`K_{\mathcal A}`$, obtaining $`z^0`$ with squared error of the same order by the fixed singular values. Divide $`z^0`$ by $`\max(1,-\min_y z_y^0)`$ to obtain $`z^1\ge-1`$ still in the kernel. The extra change is at most a constant times the projection error because $z$ is bounded and already satisfies the lower constraint. Center the result by

```math
 Z=z^1-\mathbb E_+(q z^1)/\rho .
```

The subtracted vector has norm $`O(\sqrt{P/\eta})`$ by the zero moment of $z$ and Cauchy. Therefore

```math
 K_{\mathcal A} Z=0,\qquad
 \mathbb E_+ qZ=0,\qquad
 \mathbb E_+\|Z-z\|_\infty^2\le O(P/\eta),\qquad
 Z\ge -1-O(\delta^{3/16}).
 \qquad (5)
```

Let $`l=1-\tau`$. Keep the signal and replace its channel at positive posteriors by

```math
 D'_x=
 \begin{cases}
 K_x(1+lZ)&x\in\mathcal A,\\[0pt]
 lD_x+\tau K_x&x\notin\mathcal A .
 \end{cases}
```

At zero posterior use $K$. These are channels with the exact requested moment by (5) and the original constraint. In particular $`1+lZ\ge\tau/2`$ for small $`\delta`$. The common signal here only refers to using the same posterior as in the independent experiment at $r$.

### Linear variation

On the active rows the mean squared difference between $`D'`$ and $`K+l(D-K)`$ is $`O(P/\eta)`$ by (5) and the row estimate preceding it. Outside they agree on positive posteriors. The coefficients of $`L_{p_0}`$ differ from those of $`L_r`$ by $`O(\eta)`$ by (3). Hence for any fixed $`c\gt0`$,

```math
 \begin{aligned}
 |\mathbb E_+ h L_{p_0}(D')-lJ|
 &\le O(\sqrt A\,\eta+\sqrt{A P/\eta})\\[0pt]
 &\le c\tau P+O_c(\sqrt A\,\eta+A/(\eta\tau))
 \le c\tau P+O_c(\tau\delta).
 \qquad (6)
 \end{aligned}
```

The choice of $`\eta`$ is larger than $`\sqrt\delta`$ to control the projection cost and smaller than $`\delta^{1/4}`$ to control the change in the first variation.

### Charging only the inactive rows

Use the proposed scales $`1+lZ`$ in each remainder at $`D'`$. Each active row contributes zero with those scales. We need a little slack on the other rows, since an additive loss proportional to $`\tau P`$ could exceed $`\delta`$.

Consider a positive row cell $`k=K_x(y)`$ outside the active set. Write $`u=D_x(y)`$ and $`v=k(1+z_y)`$, both bounded by a constant $M$ that also bounds every $k$. There is $`c_0\gt0`$ independent of the atom and cell such that

```math
 \phi(lu+\tau k,lv+\tau k)
 \le (l-c_0\tau)\phi(u,v).
 \qquad (7)
```

For positive arguments use

```math
 \phi(u,v)=\frac{(u-v)^2}{\ln 2}\int_0^1\frac{1-t}{(1-t)v+tu}\,dt .
```

The numerator scales by $`l^2`$ and the denominator grows by a factor at least $`l+\tau k/M`$ relative to the original. Since $`l\ge1/2`$ and positive cells of $K$ have a fixed minimum, $`l^2/(l+\tau k/M)\le l-c_0\tau`$. The same bound extends to $`u=0`$ by continuity when $`v\gt0`$ and is immediate at $`v=0`$. Omit zero-weight rows in all divergence sums below.

Changing the second argument in (7) to $`k(1+lZ_y)`$ gives

```math
 \phi(lu+\tau k,k(1+lZ_y))
 \le (l-c_0\tau/2)\phi(u,v)+O(\tau^{-3}\|Z-z\|_\infty^2).
 \qquad (8)
```

Indeed the old and new arguments are at least $`\tau k/2`$ by (5). The derivative in the second variable at the old point is bounded in absolute value by $`O(|u-v|/\tau)`$ and throughout the segment the second derivative is $`O(\tau^{-2})`$. Apply Taylor's inequality, use $`|u-v|^2\le O(\phi(u,v))`$ and absorb the linear error by the square inequality at cost $`c_0\tau\phi(u,v)/2`$.

In the two forward remainders the combined weight of row $x$ is $`(1-q)p_0(x)+qp_1(x)`$. On inactive rows replace these weights by $`\bar p_x=r_x`$. The change in the sum of proposed costs is at most $`O(|q-\rho|\sqrt\delta/\tau)`$ by the inactive mass bound and the lower bound on positive proposal cells. Its expectation is $`O(\sqrt{A\delta}/\tau)=O(\tau\delta)`$. Thus (8) gives

```math
 \begin{aligned}
 &\mathbb E_+[(1-q)B_{p_0}(D')+q B_{p_1}(D')]\\[0pt]
 &\qquad\le(l-c_0\tau/2)P+O(\sqrt\delta\,P/(\eta\tau^3))+O(\tau\delta)\\[0pt]
 &\qquad\le(l-c_0\tau/4)P+O(\tau\delta).
 \qquad (9)
 \end{aligned}
```

Here the squared error in (8) is weighted only by the $`O(\sqrt\delta)`$ inactive mass. Its expectation uses (5) and $`\sqrt\delta/(\eta\tau^4)=\delta^{1/16}`$. The term involving the old divergence sums to at most $P$ before multiplication by its coefficient.

### Returning to the budget

The forward saving from the no-signal choice at $p$ is exactly $`\mathbb E_+ h L_{p_0}(D')`$ minus the left side of (9). Indeed both terms linear in $`D'-K`$ multiplied by $q$ disappear by the restored moment. The zero posterior uses $K$. Taking $`c=c_0/4`$ in (6) and applying (3)–(4), the saving is at least

```math
 l(J-P)-O(\tau\delta)
 \ge l(F_p^0-f)-O(\tau\delta).
```

Since $`0\lt F_p^0-f\le\delta`$, the forward price is at most $`f+O(\tau\delta)`$ at raw cost at most $`r_0`$. Mix this experiment with a common raw one at budget $`f-\delta`$, which by the classification has cost $`O(R)`$. A weight $`O(\tau)`$ suffices to restore $f$ exactly as an upper bound. This worked separately for every prior pair failing the no-signal test. The other pairs have zero price. Taking the supremum proves (2).

## Why a power bound suffices

Put $`b=b_\beta(f)`$ and $`x=(R-r_0)/R`$. The independent anchor premises of [`1fc11c8f4` (3)](j20-timing-inclusion-tight.md#a-scale-sensitive-lower-bound) hold throughout this regime by [`bbc6a87ce`](j20-timing-inclusion-ladder.md#when-the-anchor-survives), including nonunique maximizing inputs. Consequently the [relative reserve](j20-timing-inclusion-tight.md#a-relative-reserve), the [ball estimate](j20-timing-inclusion-tight.md#a-ball-about-independence) and the conditional price comparison there yield fixed $`c,k,M\gt0`$ with

```math
 \begin{aligned}
 &b\ge r_0+kx^2R,\quad B(v)\le r_0+MR\sqrt{v/\sqrt\delta},\\[0pt]
 &B(v)\le b+2vxR,\qquad A_p\le(1-ct(p))A .
 \end{aligned}
```

If $`x=0`$, one common experiment suffices. Otherwise one experiment on the ball of radius $`(k/M)^2x^4\sqrt\delta`$ suffices by the first two estimates and minimax. The optimizer at $`B(v)`$ serves the whole band $`v\sqrt x\le t(p)\le v`$ at prices $`A_p\le b,F_p\le f`$ for small enough $`\delta`$. Indeed its conditional discount is at least $`cv\sqrt x\,r_0\ge2vxR`$ because $`x\to0`$.

By (2), $`x\le O(\delta^{1/64})`$, whence $`x^4\sqrt\delta\gtrsim x^{36}`$. Starting at $`v=1`$ and multiplying by $`\sqrt x`$ a fixed 74 times reaches $`x^{37}`$, below the first ball's radius for all sufficiently small $`\delta`$. Thus at most 75 experiments suffice here, with no attempt to minimize their number.

Use [the two-message implementation](j20-timing-inclusion-profiles.md#from-the-menu-to-a-wire-protocol) at arbitrarily small rate slack. For each experiment Bob samples signals from membership with Alice using her word for a product proposal. Alice sends the potential reports with Bob proposing from membership and his signals. Finite mixtures of word proposals handle the assigned empirical priors, without any announcement. Shared clocks give vanishing disagreement at the indicated worst-path lengths including framing. The ideal requested rows are exact under each experiment. A uniform public choice **once for the entire word** gives overlap at least the reciprocal of the number of experiments in the limit, by concavity of overlap in the simulated law. This proves the intermediate case and completes (1).

## Scope

The conclusion concerns the communication needed to observe a requested subword in the two-message model. There is no assumption of a reusable report outside the requested sites. A prior-specific information test can be transferred to one common raw experiment up to the relative loss in (2) for the intermediate regime. For actual wire budgets at the exact receiver prices divided by overlap, the proof instead uses the bounded menu. The estimate (2) also gives first-order equivalence of the conditional prior price, both operational prices, the independent price and the common price in this regime by squeezing.

The proof leaves the comparison at larger overlap open. A channel violating receiver-to-wire inclusion for overlaps tending to zero would have to vary the channel or density along that sequence. Priority and independent verification of the new steps remain open.

## Boundary tests and verification

The [finite diagnostic](j20-timing-inclusion-all.py) includes a nonunique family for which earlier unique-input control of $`t(p)`$ fails. Take $`m=1,2,4`$, $`u=m+1`$ and $`v=m-1`$. Use the six rows

```math
 \frac1{5m}  \begin{pmatrix}  u&u&v&v&m\\  v&v&u&u&m\\  u&v&u&v&m\\  v&u&v&u&m\\  m&u&v&v&u\\  u&m&v&v&u  \end{pmatrix}.
```

The first and second pairs of rows each give the uniform output under fair mixing. All rows have the same divergence to that output by permutation, hence both disjoint input laws maximize and every row is tight. The final two rows cannot appear at the maximum because their fifth probabilities are larger. On the four active rows the kernel is spanned by $`(1,1,1,1,-4)`$ and $`(1,-1,-1,1,0)`$. The first vector has variation equal to capacity at all maximizers since the last column's log ratio vanishes. The last two rows separate these directions by a nonsingular two by two matrix. Thus the kernel on the tight rows vanishes, verifying the intermediate case including a channel with zeros.

The script checks 135 matched priors and response repairs with exact rational masses, including disjoint limiting maximizers, and exercises 391 nontrivial radial shrinks on additional row-supported atoms. The latter need no assertion of an optimal price. It also checks 768 scalar curvature cases with floating point logs. [Lean](j20-timing-inclusion-all.lean) verifies the strict integrand bound, cancellation of the two remainder allowances, budget repair and the power count. At trust zero the four declarations report only `propext`, `Classical.choice` and `Quot.sound`. The estimates preceding the scalar implications, the entropy identities and the protocol transfers are handwritten. These are author checks.

```sh
p="metrics/information-dec20b/j20-timing-inclusion-all"
python3.13 -B "$p.py"
file="$PWD/$p.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$file")
```

**Reopening test.** For larger overlap, the step paying one public guess for the whole word loses the reciprocal of the number of branches. Prove a bound meeting the specified overlap on the total probability of branches covering every empirical input pair at the normalized receiver prices, or construct a two-message channel where every joint wire strategy fails despite receiver feasibility. A failure of a particular common signal menu alone would not rule out selective decoding of different parts of one first word.

## Comparison to round-preserving compression

The closest general coding result located is [Padda and Touchette, arXiv v1, Theorem 7 (113)–(115), p. 24](https://arxiv.org/pdf/2507.13464v1#page=24). Their input includes descriptions of a fixed finite sequence of alternating noisy channels, repeated independently across positions with arbitrary input words. After swapping party names, two turns have the right order here. Their simulation targets a common transcript at both parties with a worst-input $`\ell_1`$ estimate. They bound shared randomness and the combined communication on a high-probability event using a maximum for the first round and another for later rounds, with separate all-path alphabet-based length limits. Equation (113) by itself is a sum bound. Our system leaves shared randomness unlimited and asks for two specific all-path budgets. Only Bob's report is scored, using whole-report TV after averaging all coins. There is no demand to recover the old transcript.

The substantive issue persists even granting perfect simulation at both desired directional prices for repetitions of each old protocol. The input to (1) can be a different, nonproduct pair of kernels at each length, known only to meet the fixed positive overlap requirement. On a deterministic target, suppose a block reports the right word with probability $`\beta`$ and a distinct wrong word otherwise. Independent repetition on $k$ blocks gives overlap $`\beta^k`$ against the full repeated target. This loss occurs even at zero simulation error. The example only tests the repetition argument. The new step uses prior tests on the selected mass to redesign both messages and pays for a whole-word public choice once. The one-threshold result controls those choices uniformly over budgets, including arbitrarily small positive prices.

This is a scoped implication between two operational regions. It does not establish general transcript compression beyond the cited theorem, an exponential resource barrier, or resolution of a recognized external open problem. The collection of author checks at `331fb90e5` and the linked dependencies is separate from the independent check of the endpoint classification at `20b7e8592`. No independent reconstruction of the full implication or literature-priority determination is claimed.
