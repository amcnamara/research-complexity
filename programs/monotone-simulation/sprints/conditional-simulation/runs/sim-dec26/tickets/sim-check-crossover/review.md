# CHECK · Exact positive bands at the crossover

**Confirmed for both forward width claims.** I checked [range (1)–(3)](https://github.com/amcnamara/research-complexity/blob/98cc42ecb3592a90f81931b20ead186a476a6ac0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/range.md), [marking and transfer (4)–(10)](https://github.com/amcnamara/research-complexity/blob/98cc42ecb3592a90f81931b20ead186a476a6ac0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/marked.md) and the [laws-to-bands step](https://github.com/amcnamara/research-complexity/blob/98cc42ecb3592a90f81931b20ead186a476a6ac0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-crossover/result.md) at `98cc42ecb3592a90f81931b20ead186a476a6ac0`. All 11 pinned hashes matched `git show`, including the result record. This verdict excludes clipped bounds, converses, separate applications and subsequent extensions.

**Prior exposure.** The freeze records earlier reviews of this program, the [raw continuation argument](https://github.com/amcnamara/research-complexity/blob/095e8d74f56b923ade0c137cf8547351cd291862/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-raw/review.md), related searches and a glimpse of the crossover question. I knew the switching, anchoring and signed read methods. The claim I checked here is whether the smaller factor survives selection of an adaptive suffix and gives the two widths below. I compared the cited [bands](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/bands.md), [reads](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/reads.md) and [anchor](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md) bytes at `4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d` with the parent of that previous review at `4b8c94fe1a20272c0f9f31ad64899180ee2e0e98`. All three were identical. I check the hypotheses of that transfer again below because a set of marks need not certify a transcript.

## Statement and adverse test

Use labelled HALF-CLIQUE with threshold $`\lceil V/2\rceil`$. Put $`N=\binom V2`$, $`L=\log_2 N`$ and fix any integer schedule $`1\le q=q(N)\le K L`$ for a fixed $`K\gt0`$. Write

```math
a=\min(q,\lfloor\log_2 L\rfloor),\qquad
M=2^a-1,\qquad r=q-a,\qquad C=M+L\sqrt r .
```

At every sufficiently large order assume one finite input-independent law on single-output DAGs. Charge binary AND and OR and each unary NOT once, including input NOTs, with free wires, constants and fan-out. Each draw has at most $q$ NOTs. In some topological order each NOT input, after any earlier output prefix is fixed, has a positive unbounded fan-in depth-at-most-two AND/OR description. Mean actual size and mean total description size over all prefixes, including unreachable ones, have common polynomial bounds. The final positive computation has unrestricted depth.

On each word of weight from $`\lceil N/3\rceil`$ to $`\lfloor 2N/3\rfloor`$ require success at least $`(1+\gamma_N)/2`$. If $`R_N=N\gamma_N/C`$ tends to infinity, a common width $`d_n`$ tending to infinity works at every sufficiently large target order $v$, $`n=\binom v2`$. If $`R_N=\Omega(L^\alpha)`$ for fixed $`\alpha\ge0`$, one may take $`d_n=\max(1,\lfloor c(\log_2 n)^\alpha\rfloor)`$ for some $`c\gt0`$. In either case each start in $`[0,n+1-d_n]`$ has one exact positive binary circuit throughout its band, with a common polynomial bound, no off-band requirement and no ordinary-size premise.

The frozen test targets $`r=0,1`$ and $`r\to\infty`$ with $`r=o(\log L)`$ near the crossover. A prefix could locate a rare region and then reuse the same bits. Paying $`L\sqrt q`$ for all tests or enumerating $`2^q`$ branches can both be too costly. I used two separate checks, counting all source-prefix pairs with a weight depending on their spread, and bounding changes under many sparse updates to avoid assuming that the merged marks form a query path.

## Prefix range and the suffix code

Pad each draw with constant answers, recording NOT **inputs** and freezing the complementary outputs. The tree has fewer than $`2^{q+1}\le 2N^K`$ nodes. Choose an integer $A$ after the polynomial bounds and $K$ so the combined mean after padding is at most $`V^{A-10}`$. Replace draws of combined cost above $`V^A`$ by zero. Markov costs at most $`V^{-10}`$ on every word. Make all choices of descriptions and orders independently of the data and analytical bias.

Use $m$ for the number of pool edges, $`m=\Theta(N)`$. With the off-pool pins fixed, sample $p$ uniformly on $`I=[5/32,7/32]`$ and the pool word $X$ at independent bias $p$. Let $P$ be the ordinal of the first $a$ inputs, most significant first. For comparable inputs their first disagreement occurs at the same frozen node, so the ordinal is increasing. The individual later answers can decrease.

In the [two-stage restriction](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/bias.md#switching-the-tests), retain independently at rates $`1/4096`$ and $`\xi=1/(4096w)`$ with $`w=\lceil c_A L\rceil`$ for sufficiently large fixed $`c_A`$. Reveal fixed values from $X$. Total retention is $`\theta=1/(4096^2w)`$. A first-stage bottom gate is a width-one DNF or CNF before restricting. The [single-test case of (14)](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/influence.md#switching-along-the-path) bounds its depth failure at $w$ by $`8\cdot32^{-w}`$. A union bound over the truncated descriptions costs $`O(N^{-6})`$. Use accepting or rejecting paths to get width-$w$ representations of every frozen guard on success. On failure still sample the second mask and read all live positions when evaluating a nonempty suffix. The first-stage estimate holds uniformly for $`p\in[1/8,1/4]`$.

For the final restriction $`\rho`$, let $`\mathcal T=[P(\rho^-),P(\rho^+)]\cap\mathbb Z`$ with the superscripts filling all live bits low and high. Put $`D=P(\rho^+)-P(\rho^-)`$ and $`k=D+1`$. Every possible ordinal lies in this interval. For $`F(p)=\mathbb E_p P(X)`$ the two endpoint means evaluate $F$ at $`(1-\theta)p`$ and $`(1-\theta)p+\theta`$. Subtract and integrate before conditioning on any success. Translation cancels the overlap and $`0\le F\le M`$, so

```math
\mathbb E D\le\frac{\theta M}{(1-\theta)|I|}=O(1).
```

This proves (1) using $`M\le L`$. A fixed-bias version with the same small bound is unnecessary.

**Check of (3).** Fix a successful first stage and bias. For each $`t\in\mathcal T`$ start the suffix with no prefix read history. In each DNF stop when resolved, otherwise query every remaining position in its first viable term, retaining answers across suffix tests. Evaluate a CNF by the complementary DNF and reverse its answer. Denote the maximum live read count at prefix $t$ by $`H_t`$ and the maximum over the interval by $H$.

Choose a witness for $`H\ge j`$ and stop at the end of the block reaching $j$. The number $u$ of distinct reads satisfies $`j\le u\le j+w-1`$. Fix these positions in the image to satisfy their first queried literal. Record the suffix answers padded to $r$ bits, block counts in unary with stops padded to $`r+u`$ bits, and the positions within terms, block-end flags and path answers. There are at most $`4^r(8w)^u`$ ordinary records for fixed $u$.

With $t$ known, the first satisfied term identifies each block. Every earlier term remains falsified by a fixed or already restored bit. The intended term has all its newly queried literals satisfied. Restore path answers before moving on and unset the recovered positions at the end. This inverse works for repeated variables across tests, empty tests and unreachable prefixes. Remove repeats and contradictions within terms initially.

For fixed image and ordinary record, $t$ therefore identifies the source. The lower image completion has ordinal $z$ in the **source** interval because the image only refines it. Hence $`|t-z|\le D`$, even when the image cannot realize $t$. There are at most $`2B+1`$ such sources with $`D\le B`$. The probability gain per newly fixed bit is at least $`(1-\xi)/(8\xi)\ge1/(16\xi)`$. Summing image masses under the original second-stage product law gives

```math
\Pr(H\ge j,\ D\le B\mid p,\text{first stage})
\le(2B+1)4^r\sum_{u=j}^{j+w-1}32^{-u}.
```

With $`B=M`$ this gives failure $`O(N^{-6})`$ above a sufficiently large fixed multiple of $L$, also after adding first-stage failure. With $`B=2^j`$, (1) and Markov give the averaged tail $`O(N^{-6}+2^{-j}+4^r16^{-j})`$. Sum the trivial bound up to $r$, then the tail through $m$. This proves (2) for $`r\ge1`$. For $`r=0`$ the length is identically zero.

**Independent mean check.** For every source and every $`t\in\mathcal T`$ with $`H_t\gt0`$ take a full path of maximum length, with deterministic tie breaking. Group pairs by image and ordinary record, omitting the prefix. Weight each by $`1/(k(k+1))`$. Within a group each signed distance $`t-z`$ occurs at most once. At distance $d$ in absolute value the weight is at most $`1/((d+1)(d+2))`$. The sum over both signs is at most two by telescoping. Thus on a successful first stage, for each fixed bias,

```math
\mathbb E\left[\sum_{t\in\mathcal T,\ H_t\gt0}
 \frac{8^{H_t}}{4^r k(k+1)}\ \middle|\ p,\text{first stage}\right]
\le 2\sum_{u\ge1}(8/32)^u=\frac23 .
```

For $`H\gt0`$ the maximum contributes one of these terms. Pointwise,

```math
H\le r+k+\frac{8^H}{4^r k(k+1)} .
```

Indeed $`k(k+1)\le4^k`$ and $`8^s\ge s`$ for integer excess $`s=H-r-k\gt0`$. Average on success using the unconditional mean of $k$ as an upper bound for its contribution with the success indicator. Charge $`O(mN^{-6})`$ for failure. This independently yields $`O(r)`$ for positive $r$, without a cutoff on $D$. [Fiber.lean](Fiber.lean) verifies the bounded count, the weighted sum and the pointwise depth conversion assuming the within-prefix inverse and the distance bound.

## Selected queries and the signed estimate

Let $U$ consist of the live edges $e$ where the two values at $e$ give different prefix ordinals with everything else fixed. Write $`Q_t`$ for the fresh suffix path's read set, $T$ for the full transcript and

```math
Q=U\cup Q_{P(X)},\qquad b_e=\Pr(e\in Q\mid X,p,\text{draw})/\theta .
```

The frozen concern is real. With first input $x$ and next guard $`x\lor\neg x`$ implemented via the first NOT, the frozen guard is one at prefix zero and $x$ at prefix one. A retained bit is read by the selected suffix only when it equals one. At $`p=1/4`$ its conditional squared centered value is $`9/16`$ against variance $`3/16`$.

For (5), when a bit is fixed it is absent. If live and flipping it changes the prefix, it belongs to the union at both values. Otherwise the same suffix procedure runs until it asks that bit or both paths stop without it. Thus membership is invariant under flipping the bit. A change in $T$ forces membership for every mask retaining it, including fallback, so $`b_e=1`$ then and always $`0\le b_e\le1`$.

For (6), every live prefix pivot must occur on the path of a separate exact prefix tree run from scratch. Use (14) for that tree with $a$ tests, and the fixed-bias maximum tail above for the suffix. Their union has size $`O(L)`$ except on $`O(N^{-6})`$ mass, uniformly for $`p\in[1/8,1/4]`$. Since $`|Q|\le m`$ its mean is $`O(L)`$ there too. For (7), differentiating the finite product polynomial $F$ sums the expected one-bit increments of $P$. Each nonzero increment is at least one. Retention is independent, so

```math
\mathbb E|U|\le\frac{\theta}{|I|}(F(7/32)-F(5/32))
\le\theta M/|I|,\qquad
\mathbb E\sum_e b_e\le O(M+r/\theta).
```

This gives the unsigned quantity in (4). To check the saving in (8), condition on the bias, draw, masks and revealed bits, **before** learning the selected prefix. For each fixed $t$, the [stopped variance identity](https://github.com/amcnamara/research-complexity/blob/28671e5f1665534ec0cc6654c357d9a27845a4c8/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-advantage/Bias.lean) gives

```math
Z_t=\sum_{e\in Q_t}(X_e-p),\qquad
\mathbb E_\rho Z_t^2=p(1-p)\mathbb E_\rho|Q_t|\le H/4.
```

Successive distinct reads are fresh under this conditioning and cross terms vanish by stopping with zero increments. This also covers the all-live fallback. The selected square is bounded by the sum of the squares over the interval. Divide by the known $k$ before removing the conditioning. Cauchy–Schwarz gives

```math
\mathbb E[Z_{P(X)}^2/k]\le\mathbb E H/4,\qquad
(\mathbb E|Z_{P(X)}|)^2\le(\mathbb E k)(\mathbb E H)/4=O(r).
```

There is no independence assumption on $k$ and $H$. The score on the union differs by at most $`|U|`$, because shared reads are counted once. At fixed bias and draw pair the two settings of each edge using membership invariance. For any mask-independent response $Y$ conditional on the input, bias and draw, with $`|Y|\le t_0`$ and $`\Delta_e Y=Y(X^{e=1})-Y(X^{e=0})`$, this yields

```math
\theta p(1-p)\mathbb E_X\sum_e b_e\Delta_e Y
=\mathbb E_{X,\mathrm{masks}}\left[Y(X)\sum_{e\in Q}(X_e-p)\right].
```

Take absolute value at fixed bias and draw and then average. As $`p(1-p)`$ is bounded below, the result is $`O(t_0(M+\sqrt r/\theta))=O(t_0 C)`$, exactly (9). A bounded multiplier varying by at most $`O(t_0/m_0)`$ per unit of weight costs at most $`O(t_0(M+Lr)/m_0)`$ by (7) for a response in $`[0,1]`$. This follows by evaluating the multiplier at the actual setting of $e$ and changing only the other setting in the difference. No separate application is used.

## Transfer of the marks to (10)

Use the [two-anchor parameters](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md#parameters-and-comparison) for the fixed $A$. Put $`\delta=V^{-\lambda}`$, $`\beta=\lambda/16`$ and $`V=v^{1/\beta}`$. In that notation $`1/\beta=1024s(s+2)^2`$ with $`s=4(A+8)`$, so each target order uses an integer larger order with $`N=\Theta(n^{1/\beta})`$. After the NOT outputs are frozen, the actual truncated answer has form $`y(x)=G_{T(x)}(x)`$ with every $`G_t`$ positive of cost at most $`V^A`$.

Use a pool of $`b=\lfloor V/4\rfloor`$ vertices and join a forced clique of size $`h=\lceil V/2\rceil-\lceil v/2\rceil`$ to it. Isolate the rest. The endpoint weights $`\binom h2+hb`$ and $`\binom{h+b}2`$ have limiting fractions $`1/2`$ and $`9/16`$. Both integer middle-third cutoffs therefore hold for every filling. Choose a uniform $v$-set $S$ in the pool independently of $X$, the draw and marks. Use the values of $X$ on $`E(S)`$ only as an auxiliary completion. The probability some outside pool vertex has more than $`v/3`$ neighbors in $S$ or the exterior pool clique number exceeds $`v/8`$ is bounded by

```math
b\exp(-v/72)+b^j4^{-\binom j2},\qquad j=\lfloor v/8\rfloor+1,
```

by Hoeffding and a union bound. This beats every inverse power of $V$. Otherwise a pool clique meeting the exterior has size at most $`v/3+v/8\lt\lceil v/2\rceil`$. With the forced clique, the good restriction preserves the smaller label on the entire cube for either parity. Defer conditioning on it.

**Joint exception.** For $`e\in E(S)`$ let $`A_e`$ indicate variation on $`E(S)\setminus\{e\}`$ of the continuation frozen at $`T(X^{e=i})`$ with $e$ pinned to $i$ for some setting $i$. The following bound is the place where the new marks must support the [earlier resampling proof](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/reads.md#the-continuation-at-a-queried-edge). For an independent product set $Z$ of pool edges of rate $`\delta`$ write

```math
g(x)=\mathbb E_Z[G_{T(x)}(x\cup Z)-G_{T(x)}(x\setminus Z)],\qquad
J=\mathbb E\sum_{e\in E(S)} b_e A_e .
```

Given the graph and marks, edge incidence has probability $`n/m`$ and leaves $S$ uniform with both endpoints present. Freeze each continuation before comparing its extreme fillings. Its fixed background, two pinned vertices, positive gates and truncated cost meet [comparison (2)](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/anchor.md). There the pure test requires edges to both anchors, including for singleton terms. Compressing to a common core leaves disjoint additional edge requirements under product noise. The deletion bound follows by positive duality. Both estimates are uniform in the fixed branch and background.

At each setting the extreme difference equals the indicator of variation. The two settings and two directions cost $`4V^{-1/2}`$ in total. Enlarge the noise to include the marked edge by positivity. The remaining terms are $`g(X)+g(X^{\oplus e})`$ where the superscript flips $e$. Membership in the marks survives that flip, whose change of input mass has ratio at most seven. Thus (6) gives

```math
\begin{aligned}
J&\le\frac{n}{m\theta}
 \left(4V^{-1/2}\mathbb E|Q|+8\mathbb E[|Q|g(X)]\right),\\[0pt]
\mathbb E[|Q|g(X)]&\le O(L)\mathbb E g(X)+O(mN^{-6}).
\end{aligned}
```

In particular the second line uses a tail bound, allowing full correlation.

**Why individual pivots suffice.** The merged set cannot be used as a certificate of stability under a whole sprinkle. With the prefix AND of two live bits at $`00`$ and empty suffix there are no marks, yet $`11`$ changes the transcript. At each fixed bias in $`[1/8,1/4]`$, (5) and (6) do give a sum of transcript pivot probabilities at most $`\mathbb E_p|Q|/\theta=O(L^2)`$. The parent's uniform arrival argument is valid. At each edge's arrival time the other edges are independent at that bias. Integrating the sum over an interval of length at most $`\delta`$ bounds the probability of any transcript change in each ordered pair.

I also checked this step with a finite coupling. For each direction separately take $`u=m^2`$ rounds and in each round independently attempt each edge with probability $`w_*`$ satisfying $`(1-w_*)^u=1-\delta`$. Set attempted bits high for additions or low for deletions. The union has exactly the product sprinkle law independently of the initial word. Each intermediate word has product bias between the endpoint biases, in $`[1/8,1/4]`$ eventually. A changed transcript in one round requires attempting a current pivot or at least two distinct positions. The fresh attempts are independent of current pivots. Sum over rounds to bound the probability by

```math
u w_* O(L^2) + u m^2 w_*^2=O(\delta L^2).
```

Indeed $`\delta=w_*\sum_{j=0}^{u-1}(1-w_*)^j\ge u w_*(1-\delta)`$. [Steps.lean](Steps.lean) proves the per-round charge, averaging under the specified one- and two-position estimates and the chain union bound.

Replacing the frozen endpoint outputs by actual answers costs at most these two change probabilities. The remaining signed difference averages to at most $`\delta/((1-\delta)|I|)`$ by translating the bias interval as in (1), using the same response function at all biases. Thus $`\mathbb E g(X)=O(\delta L^2)`$ and $`J=O((n/m)\delta L^4)`$. In particular $`nJ=o(1/N)`$ since $`4\beta\lt\lambda`$.

**Restriction and correction.** Each actual transcript bit is a fixed-depth signed circuit by expanding over prefixes, with an OR of conjunctions of prescribed earlier outcomes and the frozen test. Pushing complements to leaves gives depth at most four. Polynomial size holds even for $`q\gt L`$ by the fixed cap coefficient. Apply the [vertex support estimate](https://github.com/amcnamara/research-complexity/blob/9a99866c5e800af2857eca8ea9f3e911494447ee/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-shallow/switching.md#iteration-and-the-support-bound) down to $`U_0=\lfloor bV^{-1/8}\rfloor`$ with the size exponent enlarged if necessary. Except on mass at most $`2V^{-6}`$, each bit then depends on at most $`V^{1/100}`$ edges. A further uniform $v$-set has the original restriction law and two surviving edges need at least three vertices. The probability $`\eta`$ of at least two relevant transcript edges is bounded by

```math
\eta\le2V^{-6}+(qV^{1/100})^2(v/U_0)^3.
```

After multiplying by $n$ the exponent of $V$ in the second term is $`2/100+5\beta-21/8\lt-2`$ up to logs. Hence $`n\eta=o(1/N)`$.

Discard to zero if there are at least two relevant transcript edges or one such edge $e$ with a multi-edge answer. In the latter case flipping it always changes the restricted transcript, and on at least one setting the answer still varies. Thus $`b_e=A_e=1`$ and the discard probability is at most $`\eta+J`$. Keep constants. On a remaining rise $`x_e`$ replace by zero with probability $`b_e`$, even for a constant transcript. On a fall $`1-x_e`$ use one, since positivity forces a transcript change and $`b_e=1`$. The signed coefficient $z$ subtracted against $`x_e`$ in mean is $`b_e`$ on a rise, $`-1`$ on a fall and zero otherwise. All other retained outputs use a fixed positive continuation.

For $`W=\sum_{e\in E(S)} b_e\Delta_e y`$ we have $`W=z`$ on retained literals and constants, $`|W|\le n`$ on discards, and $`A_e=1`$ for every edge of a retained multi-edge answer since fixing any one edge leaves variation on at least one side. Consequently

```math
\mathbb E|W-z|\le n(\eta+J)+J=o(1/N),\qquad
|\mathbb E z|=O(nC/N).
```

The second bound uses (9) and independent incidence. Since $`|z|\le1`$, conditioning now on a good embedding preserves the order of both the slope and discard bounds. An independent final uniform vertex bijection makes each distinguished edge uniform, so the corrected acceptance mean differs from the original good-embedding mean by

```math
-\frac{\mathbb E[z\mid\mathrm{good}]}n|x|-e(x),\qquad
0\le e(x)\le V^{-10}+\Pr(\mathrm{discard}\mid\mathrm{good})=o(1/N).
```

This correction is fixed before seeing the data. The unmodified law separates any two opposite labels by at least $`\gamma_N`$. Choose $`c_0\gt0`$ so $`(d-1)C\le c_0 N\gamma_N`$ limits adverse drift on any $d$-weight band to $`\gamma_N/4`$. The remaining gap is at least $`\gamma_N/2`$ eventually when $`\gamma_N\ge c_1/N`$ for any fixed $`c_1\gt0`$. This includes (10) and the small-constant endpoint in the result.

## One degree across starts and fluctuating caps

Take $`s_0=\lceil1024(n+1)/\gamma_N^2\rceil`$ independent positive draws. The probability of an empirical error above $`\gamma_N/8`$ anywhere on the band is at most $`2^{n+1}\exp(-s_0\gamma_N^2/32)\lt1`$ by Hoeffding. Fix a successful list. The empirical gap is at least $`\gamma_N/4`$. Use the smallest yes count as an integer threshold, or use a constant for a one-label band. Counting up to each threshold after each prefix of the list uses one AND and one OR per interior table entry. No random coins or real parameters survive. Since $`s_0=O((n+1)N^2)`$, the cost $`O(s_0(V^A+1)+s_0^2)`$ is bounded by $`n^{B}`$ eventually with a fixed degree, for example $`B=(4+A)/\beta+6`$.

* When $`R_N\to\infty`$, take $`d_n=\min(n+1,1+\lfloor c_0 R_N\rfloor)`$. Both arguments of the minimum diverge, however slowly the ratio grows.
* When $`R_N\ge b_0 L^\alpha`$ eventually for fixed $`b_0\gt0`$, take $`c=\min(1,c_0 b_0)`$. Then $`d_n=\max(1,\lfloor c(\log_2 n)^\alpha\rfloor)`$ eventually fits and $`d_n-1\le c_0 R_N`$. Since $`C\ge1`$, the margin is at least $`b_0/N`$ even at $`\alpha=0`$.

Only the cap at $`N=\binom{v^{1/\beta}}2`$ is used. This covers every sufficiently large $v$ without comparing $`q(n)`$ to $`q(N)`$. In particular $`q=1`$ gives $`C=1`$ with an empty suffix. Near the crossover $`M=\Theta(L)`$ once $`a=\lfloor\log_2 L\rfloor`$. The signed term scales with $`\sqrt r`$ even for slowly growing $r$. The argument supplies a necessary consequence of the stated law. Whether ordinary size alone supplies growing positive bands remains open here.

## Reproduction and prior work

At the pinned revision I replayed `ranges.py` with the [adaptive decoder](https://github.com/amcnamara/research-complexity/blob/dc9018452b80c90e65647525126fa18dd97fe2f2/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-adaptive/switching.py) and `marked.py`, and ran `Range.lean` and `Marked.lean`. The decoder file matched the version at the parent pin. The parent scripts verified 8,800 recoveries, 24 integrated identities, 1,296 conditional cases and 2,048 toggles, with 316 unstable memberships before merging. All nine parent axiom reports passed.

[Independent tests](stress.py) group complete records directly and integrate by exact rational moments on the specified density interval. Seven four-bit examples use overlapping guards, gaps, an empty suffix and both DNF and CNF tests. The two retention rates give 1,134 subcube cases. Of 503 groups, 175 contain several source-prefix pairs. There are 286 unattained choices with positive query count. Counting each oriented toggle once across the two rates, 360 change membership before merging and none afterward. In 38 cases the merged set fails to certify the transcript for simultaneous changes. All 3,584 single-round charges and the exact union law for 16 rounds passed. These finite checks exercise the identities without assuming the asymptotics at four bits.

From the repository root with a built Mathlib project at `../math`, run

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-crossover
python3 -B "$dir/stress.py"
sh "$dir/check-lean.sh" ../math
```

The [Lean replay](check-lean.sh) adds eight printed declarations. All 17 reports use only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The general decoder, independent-bit hypotheses, integration, asymptotics, graph restriction and final selection remain hand arguments.

[Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) supply the monotone query tree associated with few negations. [Rossman, Lemmas 4.1–4.3](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=3) give switching results for fixed circuit classes. [Chen and Flum v1, Lemmas 4.4–4.5](https://arxiv.org/pdf/1606.08014v1#page=14) give vertex switching and its iteration. This check separately treats a suffix selected on the same live bits, and an unrestricted final response.

I compared the program and historical indexes and searched the academic graph for monotone decision trees and switching. Programs and papers included semantic matches. Some historical vectors were stale. Discovery covered S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 with metadata updates through 2026-12-25 and Crossref to arXiv through 2026-07. I checked citations and references for arXiv `2301.00136` and DOI `10.1007/978-3-030-58150-3_23`, and for arXiv `1606.08014` and DOI `10.48550/arXiv.1606.08014`. Reference lists were incomplete, especially for the vertex restriction, and edition mappings remain partial. The linked texts govern the comparison. Priority remains open.
