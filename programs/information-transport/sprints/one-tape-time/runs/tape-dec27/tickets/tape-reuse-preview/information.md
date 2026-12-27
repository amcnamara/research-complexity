# Conditional product previews and the cost of joint information

Take the [one-head machine, movement and exposure schedule](charge.md) and [parity grid](layout.md) with fixed $`0\lt \lambda\le1`$. Let $`\mu`$ be the actual law. The arrays $`X,Y`$ have $`5m,m`$ independent fair bits respectively, also independent across arrays. Preparation $`P`$ can be a random record giving the entire initial configuration as a function of the record. It can depend arbitrarily on $`X,Y`$. The uniform selector vector $`b`$ and all future coins are independent of one another and of $`(P,X,Y)`$. The machine halts almost surely under $`\mu`$ with one answer $`A`$. All information quantities below are in bits under $`\mu`$. Put

```math
J=I(P;X)+I(P;Y),\qquad D=I(X;Y\mid P).
```

Independence before preparation gives $`I(P;X,Y)=J+D`$. The following three conclusions allow arbitrary correlations within either array after conditioning.

1. If $`X,Y`$ are conditionally independent given $`P`$, success at least $`1/2+\eta`$ for fixed $`0\lt \eta\le1/2`$ and expected movement $`o(kp^2)`$ require $`J=\Omega(m)`$. In fact $`\liminf J/m\ge c\eta`$ for $`c\gt 0`$ independent of $`\eta`$.
2. This applies to a target preview with $`J=I(P;Y)`$, and to two separately generated previews with all shared randomness included. The [aligned tape](layout.md#aligned-copies-from-one-array) attains $`2\eta m`$ bits at $`O(m)`$ cost.
3. In general, at the same movement and success, if $`J=o(m)`$ then $`\liminf D\ge1-h_2(1/2+\eta)`$. The infimum limiting **total** information cost over joint previews equals this constant. The [noisy parity construction](layout.md#noise-and-information) attains it in $`O(p^2)`$ steps.

## Comparison law

Keep $`P`$ with its actual distribution. Given $`P`$, draw the entire arrays independently from the two actual conditional marginals. Supply the same independent selector and coin laws. Call this law $`\nu`$. Its unconditional data law need not be uniform. It may assign mass to inputs on which the machine fails to halt. All events involving a completed record below require finite halt. Each conditional joint atom of positive mass has positive mass in the product, so $`\mu\ll\nu`$ and the divergence in bits from $`\mu`$ to $`\nu`$ is $`D`$ by the definition of conditional mutual information. These facts use just conditional probabilities on finite data cubes. There is no bound on the number of preparations.

Let $`\delta,g,W,\gamma_k`$ be as in [the movement charge](charge.md), and choose $`0\lt \rho\le\delta/8`$ sufficiently small in terms of the machine and $`\lambda`$. Put

```math
T=\rho\delta pm/(64g),\qquad
u=\delta m/512,\qquad F=\{\text{halt and }M\le T\},\qquad
\Delta=\gamma_k+2^{-3u}+\frac{J}{u-\log_2 e}.
```

Here $`e`$ is Euler's number. For all sufficiently large $`k`$, $`T\le \rho Wm`$ and $`u\gt \log_2 e`$. The key estimate for every real weight $`|w(P,b,M,A)|\le 1`$ is

```math
\left|\mathbb E_\nu\left[\mathbf 1_F w(P,b,M,A)(-1)^{A+Q}\right]\right|
\le\Delta . \qquad (1)
```

Define the integrand to be zero outside $`F`$. No expected cost bound under $`\nu`$ is assumed.

### Truncating the two likelihood ratios

At fixed $`P`$ take the uniform data cube as reference and write

```math
L_X(x)=2^{5m}\Pr_\mu[X=x\mid P],\qquad
L_Y(y)=2^m\Pr_\mu[Y=y\mid P].
```

The product is the conditional density under $`\nu`$. Replace each factor $`L`$ by $`\widehat L=L\mathbf 1_{\{L\le2^u\}}`$ without renormalizing. For uniform reference mass $`q_0`$, the nonnegative function $`\phi(L)=L\ln L-L+1`$ is at least $`(u\ln 2-1)L`$ above the threshold. Thus

```math
(u\ln 2-1)\sum_{L\gt 2^u}q_0 L
\le\sum q_0\phi(L)=\sum q_0 L\ln L.
```

Use $`0\ln 0=0`$. This is [`Preview.tail`](Likelihood.lean). Average over $`P`$ and sum the two tail costs. The absolute change in (1) is at most $`J/(u-\log_2 e)`$ by the union bound. The estimate includes rare full disclosure of either entire array.

### Few separated targets

Choose a unique offset on each finite path. Crossing counts at the $`W`$ offsets sum to $`M`$. Bisect the ordered offset list as evenly as possible, smaller half first, and keep the half of smaller **mean** crossing count, ties first. Repeat down to one offset. Its count on $`F`$ is at most $`M/W\le\rho m`$. If at this offset $`t\lt \delta m/8`$, [the feedback argument](charge.md#feedback-and-unobserved-predictions) gives total probability at most $`\gamma_k`$ under $`\nu`$. Indeed freeze the preparation, both arrays and chronological coins before revealing the independent selectors. The forecast applies to every offset at once. Truncation can only decrease this unsigned mass. There is no conditioning on a favorable offset or on success.

## Many separated targets

We adapt the [complete record argument](../tape-reuse-inside/inside.md#signed-sum-on-the-actual-cap) at `2b05000a47210cfb7eb73ad6ca3ec81c5f86c821`. Fix $`P,b`$ and one **candidate** offset. A visit starts at entry, after each tile crossing and just after each of the $`k`$ prescribed cuts. Merge ties. Use independent coin arrays indexed by visit number and draw number within the visit. On each input the next address is fresh and chosen before the draw. This preserves the law of each path, including all other offset counts and the chance of nontermination. Fix these arrays for the following calculation.

### Product before imposing any posterior

Run on the **whole** data cube with this fixed preparation. For each halting input record the answer and all crossing directions, post-crossing states, cumulative input advances and exposed symbols through halt. At a cut record placement among crossings including ties, state, head position within the current tile and exposed input symbol. The tile sequence starts at the known head. Each bit belongs to the tile of the step advancing past it, so these cursors determine ownership, heavy choices and the resulting split labels from [the charge](charge.md#from-one-bisection-to-movement). Include the chosen tile's entire post-write snapshot at each heavy cut. The record determines $`t`$ and the label of each bit. Neither the forecast nor the long pairs are needed in the record.

For a fixed record, choose an input realizing it for each label and take just that label's bits from its chosen input. The combination reproduces the record. Indeed, induct on visits. The entering state, cursor, head position and visit number match. Its tile contents agree with its label's donor by the common preparation at first use, the same donor through returns, and the common recorded snapshot whenever that tile's label changes. A snapshot taken away from the head still agrees, since the old label's contents follow its donor until the split. The visit uses its own bits, fixed selectors, and at most the next unconsumed symbol, known at exit from the record or the permanent marker. This also covers holds and visits consuming nothing. Hence all steps up to that visit's exit agree with the donor using that visit's coin array. The record allows the lengths of different donors' visits to differ. A crossing step or a cut step belongs to its departure label, so the write precedes any switch. The next boundary and cut choices match, with the same cursor and state. The last visit halts with the common answer. This proves a product over labels even when some other inputs fail to halt.

Restricting donors to posterior support at the outset could destroy this product. Instead, use the entire record class just proved and incorporate the likelihoods in the sum.

### Direction and offset selection

For each of the $`t`$ distinct separated targets take one selected early source with different label, say first in physical order. Source bits are distinct because each occurs in at most one product. Color labels left and right. Each directed pair has chance $`1/4`$ of source left and target right in an independent fair coloring. Fix a maximizing coloring with deterministic ties, keeping all $`l\ge t/4`$ pairs in that direction. See [`Preview.directed`](Directed.lean). Grouping labels by these two sides gives a rectangle.

For each side separately, record its total moves and its sums of crossing counts over **both child intervals** of each ancestor of this candidate in the offset bisection. Assign moves to the label at departure. The donor argument fixes the full visit paths of a side given that side's bits and the record, so these additional entries are functions of one side each. Fixing them preserves a rectangle. They determine $`M`$ and every comparison needed for the candidate to win. Retain the refined classes satisfying $`F`$, choosing this candidate and having $`t\ge\delta m/8`$. The weight is constant on each. There are $`O(\log p)`$ subtotals per side bounded by $`T`$ on retained classes, costing $`O(\log^2 p)`$ bits. The selection event by itself need not be a rectangle.

### Signed mass of a refined class

Fix all bits except the $`l`$ source and $`l`$ target endpoints retained above. In the exponent $`Q`$ each free source appears just once. At a free target the other terms have fixed sources. The sign is therefore the inner-product sign times local signs. All free source bits are on the left, so **the entire** truncated factor $`\widehat L_X`$ now depends just on that side. The same holds on the right for $`\widehat L_Y`$. Separation without a common direction would not ensure this.

With $`N=2^l`$, $`U=2^u`$ and $`H_{xy}=(-1)^{x\cdot y}`$ on these endpoint vectors, put rectangle indicators, signs and truncated factors into $`a(x),d(y)`$ respectively. Both are bounded in magnitude by $`U`$. A nonzero column difference cancels by flipping a differing bit, so $`H^\top H=NI`$. Cauchy–Schwarz yields

```math
|a^\top H d|^2\le \|a\|_2^2 N\|d\|_2^2\le N^3U^4.
```

See [`Preview.clipped`](Weights.lean) using [`GridForecast.rectangle`](../tape-reuse-forecast/Sign.lean). Divide by $`N^2`$ after taking square roots and average **uniformly** over the fixed bits. The absolute contribution relative to the full cube is at most $`2^{2u-l/2}\le 2^{2u-t/8}`$, already accounting for the posterior.

### Summing records

Let $`s`$ be the number of normalized states. There are $`6m+k\le7m`$ ordinary symbols after preparation. Monotonicity of cumulative cursors and the bound $`c=\lfloor\rho m\rfloor`$ on crossings give at most

```math
(c+1)(6s)^c\binom{7m+c}{c}
```

crossing lists (directions, states and one of two bits or the marker). The binary logarithm is $`O_s(\rho(1+\log(1/\rho)))m+O(\log m)`$ by $`\binom{n}{j}\le(en/j)^j`$ for $`j\ge1`$. Cuts, answer, $`t`$, subtotals and candidate offset together take $`O_s(k\log p+\log^2 p)=o(m)`$ bits. Heavy choices follow from ownership. Choose fixed $`\rho`$ small enough that there are at most $`2^u`$ possibilities for all this information combined for large $`k`$. Snapshots use at most $`t/32`$ further bits with length determined by the other entries. The narrower tiles in [the movement proof](charge.md) leave room for this even with the directed quarter fraction.

Thus summing the bounds over retained classes including all offsets costs at most

```math
2^{u}\max_{t\ge\delta m/8} 2^{t/32+2u-t/8}=2^{-3u}
```

where the maximum may use real $`t`$. More precisely, the count before multiplying by the number of candidates is uniform at each candidate for every fixed draw array. Integrate those arrays for that candidate and then sum over candidates. Each term includes the test that its offset wins, so this computes the desired signed contribution in the actual path law under $`\nu`$. The argument is uniform in $`P,b`$. Integrating them, adding the few-separations bound and the truncated mass proves (1).

## Consequences for cost

If $`D=0`$, $`\nu=\mu`$. The sign has expectation at least $`2\eta`$ and outside $`F`$ has absolute contribution at most $`\mathbb E_\mu M/T`$. Thus

```math
2\eta\le \mathbb E_\mu M/T+\gamma_k+2^{-3u}+\frac{J}{u-\log_2 e}.
```

Since $`T`$ is a fixed positive multiple of $`kp^2`$, the asserted $`\liminf`$ bound holds with $`c=\delta/256`$. It also shows that $`J=o(m)`$ forces expected movement $`\Omega(kp^2)`$ at fixed advantage.

When $`P`$ is made from $`Y`$ alone, $`X`$ remains independent of $`(P,Y)`$. For the separate case let $`R`$ be shared independent randomness, $`U`$ made from $`X,R`$ and $`V`$ from $`Y,R`$ with conditionally independent private draws. Take $`P=(R,U,V)`$. Given $`R`$ the pairs $`(X,U)`$ and $`(Y,V)`$ are independent, so the posterior factors given $`P`$ and

```math
D=0,\qquad J=I(P;X,Y)=I(U;X\mid R)+I(V;Y\mid R).
```

This allows any configuration computed from this full record at the cut. The cost is for the full record, including the shared coins in the conditioning. Charging only the retained result of joint postprocessing is a different premise.

## Joint preparation

Let $`H`$ be the event $`F`$ with a correct answer. Equation (1) with unit weight gives $`\nu(H)\le(1+\Delta)/2`$. Also $`\mu(H)\ge 1/2+\eta-\mathbb E_\mu M/T`$. Take any $`1/2\lt \tau\lt 1`$ with $`\mu(H)\ge\tau`$. Define $`v=2\tau`$ on $`H`$ and $`v=2(1-\tau)`$ elsewhere. Apply [`Preview.test`](Likelihood.lean) to $`x=d\mu/d\nu`$,

```math
x\ln x\ge x\ln v+x-v .
```

Integrating, $`\mathbb E_\nu v\le1+(2\tau-1)\Delta`$. Also $`\mathbb E_\mu\ln v`$ is increasing in $`\mu(H)`$ at fixed $`\tau`$. Hence

```math
D\ln 2\ge \left(1-h_2(\tau)\right)\ln 2-(2\tau-1)\Delta.
```

This comparison only uses cost in the true law. If $`J=o(m)`$ and $`\mathbb E_\mu M=o(kp^2)`$, first let $`k`$ tend to infinity with any fixed $`\tau\lt 1/2+\eta`$ above chance, then increase $`\tau`$ to $`1/2+\eta`$. This proves the lower bound on $`D`$, including exact success by continuity. For arbitrary joint previews, on any subsequence with bounded total information, $`J=o(m)`$ along that subsequence. Thus $`\liminf I(P;X,Y)`$ also obeys this lower bound, matching [the construction](layout.md). This comparison is asymptotic, allowing the small bias of the prepared parity at finite sizes.

## Verification boundary

The three linked Lean files prove the density tail and tangent inequality, the directed selection and the bounded weighted sign estimate. Pasting, transfer of probability laws, path counting, orthogonality of the concrete matrix and limits are hand arguments. The [earlier visit tests](../tape-reuse-inside/visits.md) were replayed at the stated parent, including the two four-corner failures without side subtotals, 8,948 product checks and 1,915 retained rectangles. Those tests cover the underlying records on small tapes. They do not verify the weighted bound or an asymptotic machine theorem.
