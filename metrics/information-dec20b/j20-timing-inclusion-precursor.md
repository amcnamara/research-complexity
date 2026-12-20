# Extracting a common signal with noisy observations at the other sites

TIMING · `j20-timing-inclusion` · 20 December 2026 · after [the paired obstruction](j20-timing-inclusion-pairs.md) at `9e704766f` and [the common base](j20-timing-inclusion-base.md) at `fc5117ec5`

**Access to the other input letters can distort the one-site reply price. Replace those letters by noisy observations from which the inputs are generated. A weighted forward cap then survives, and the weight loss can be confined to nonrequests.** This lets us bound the remaining membership dependence after revealing an arbitrarily small fixed fraction of the nonrequests. The bound is uniform in the required overlap. No physical protocol gets an extra observation.

## Experiment and result

Use [the two-message model and prices](j20-timing-inclusion-uniform.md#task-and-claim) at `eca65428b`. Alice has any input word. Bob knows any request word of fixed weight fraction tending to $`0\lt\rho\lt1`$. Bob sends one word, Alice one reply and Bob reports a fixed finite channel $K$ independently on requests with dummies elsewhere. No earlier header, unlimited independent shared coins and independent private tapes. The worst-pair limiting inferior overlap with the whole product report after averaging coins is at least $`0\lt\beta\le1`$. Assume limiting upper receiver information budgets $`(\beta b,\beta f)`$, reverse then forward, in bits per coordinate. In each direction fix the recipient input, condition on that input, own tape and seed, and maximize over that input and sender priors. Write $C$ for channel capacity, $h$ for binary entropy in bits.

For $`S\sim\mathrm{Bernoulli}(\rho)`$ a first signal has posterior $q$ and potential report channel $D$ at each value. Use the laws satisfying $`\mathbb E q=\rho,\ \mathbb E qD=\rho K`$ on all rows. Write

```math
 \begin{aligned}
 A&=h(\rho)-\mathbb E h(q),\qquad
 F_p=\mathbb E[(1-q)I_{p_0}(D)+qI_{p_1}(D)],\\[0pt]
 L_p&=\min_{F_p\le f} A,\qquad
 t(p)=\tfrac12\sum_x\frac{(p_0(x)-p_1(x))^2}{p_0(x)+p_1(x)} ,
 \end{aligned}
```

where $`p=(p_0,p_1)`$ specifies the conditional input laws, $`I_v`$ denotes channel information and $`0/0=0`$ in the sum.

Fix $`0\lt\alpha\le1/2`$, put $`z=\alpha/2`$, let $u$ be uniform on the inputs and set $`k=1/(24\ln(1/z))`$. Define $G$ as the least raw price $A$ for **one** law meeting

```math
 \mathbb E\left[q I_a(D)+ k(1-q)I_{(1-z)a+zu}(D)\right]\le f
 \quad\text{for all input laws }a .
 \qquad (1)
```

Then

```math
 \begin{aligned}
 b&\ge(1-\alpha)G ,\\[0pt]
 L_p&\le b+h(\alpha)+4t(p)[b-(1-\alpha)G]
 \qquad (2)
 \end{aligned}
```

for every $p$ with $`t(p)\le1/4`$. In the second line the fixed cost $`h(\alpha)`$ is paid **after** retaining success, so it is not divided by $`\beta`$. If $`f=\rho C+e`$, testing (1) at a capacity input and using convexity gives

```math
 \mathbb E (1-q) I_u(D) \le e/(kz) .
 \qquad (3)
```

Meanwhile the same law has $`\max_a \mathbb E q I_a(D)\le f`$. This is useful when $e$ is small compared with $`\alpha/\ln(1/\alpha)`$. The proof allows nonunique capacity laws and unused inputs.

## The noisy observation

Let $Y$ be zero on requests and Bernoulli of parameter $`\alpha`$ on nonrequests. To test a full-support $a$, draw the input $X$ from $a$ when $`Y=0`$, and from $`(a+u)/2`$ when $`Y=1`$. Thus $`S\to Y\to X`$ and the input rows are those in (1). Two distinct contraction statements will be needed.

First, at fixed $`S=0`$ let $B$ be the indicator of using the uniform draw, of mean $z$. In the reverse channel $`X\to B\to Y`$, $`Y=1`$ on $`B=1`$ and otherwise has one probability $`z/(1-z)`$. For any change of input law from $`p_0=(1-z)a+zu`$ to $v$, denote the resulting $Y$ law through this reverse channel by $`vT_0`$. Then

```math
 D_{\rm KL}(vT_0\Vert p_0 T_0)\le (1-k) D_{\rm KL}(v\Vert p_0).
 \qquad (4)
```

For a proof work in natural units and let $x$ and $y$ be the changed probabilities of one for $B$ and $Y$. The divergence to the original law cannot increase at the first step. At the second the loss is at least

```math
 y\,d(x/y\Vert1/2)\ge\frac{(2x-y)^2}{2y}
 \ge\frac{(x-z)^2}{4(x+z)},
```

where $d$ denotes binary divergence. The first bound uses the original fair posterior of $B$ on observing one. The last uses $`(1-z)(2x-y)=x-z`$ and $`y\le x+2z`$. For $`x\le2z`$, use $`d(x\Vert z)\le(x-z)^2/[z(1-z)]`$. For $`x\ge2z`$, use $`d(x\Vert z)\le x\ln(1/z)`$ and $`x(x+z)\le6(x-z)^2`$. Both give (4). At $`S=1`$ the corresponding coefficient is zero.

Compare [Polyanskiy and Wu, v4, Theorem 4 (18)](https://arxiv.org/pdf/1508.06025v4#page=7) for the fixed-input KL coefficient and its information interpretation. We use the actual reference $`p_0`$ even after success selection. Replacing the reference by an arbitrary conditional input law could lose the logarithmic bound.

Second, with $S$ fixed the channel from $X$ to $Y$ has a strictly positive common output mass over all $X$. With $X$ fixed the channel from $S$ to $Y$ also has strictly positive common mass. This follows directly from full support of $a$ and $u$, using output zero. For either channel with common mass $`\xi\gt0`$, any information about the channel input remains at least a fraction $`\xi`$ as large after conditioning additionally on the output, provided that the channel draw is conditionally independent given its input. Indeed generate the output by a mixture of a common distribution and a residual channel, then apply data processing. These constants need only be positive for each fixed test.

## One actual record and several tests

Start with finitely many full-support tests. Use uniform membership $`S^n`$ of the prescribed weight. Write $J$ for the public coins and first message, $M$ for the reply and $`Z^n`$ for the report. The prices bound $`I(S^n;J)`$ and $`I(X^n;M\mid S^n,J)`$ under each of these input laws as in [the protocol factorization](j20-timing.md#model-and-comparison). Private randomness is integrated into the three kernels. Use the finite-record approximation there.

Draw $`Y^n`$ independently by site given membership, independently of $J$. Generate each test's inputs from the observations and run the reply and decoder. The observation law is common to all tests. Write $P$ for the unselected law in a given test. Retain the pointwise overlap of the report with its target and thin further to a common probability $`\beta_n\to\beta`$ at every input and membership pair. The event $E$ can be determined using only the words, report and fresh randomness. This gives $`Q=P(\cdot\mid E)`$ with divergence $`d_n=\log_2(1/\beta_n)=O(1)`$ to $P$. The input words have their original joint law. The selected membership, input and report have divergence at most $`d_n+\log_2(n+1)`$ to the iid target at the actual density. In particular their joint law at a random site tends to the target by conditional subadditivity and Pinsker.

Augment $J$ to $W$ by common fixed membership pins. Initially

```math
 I_P(S^n;X^n,M,E\mid J,Y^n)\le1
```

since before adjoining $E$ the variables are independent given the conditioning. While an individual membership bit in some test has conditional information above $`n^{-1/2}`$ with this tuple given $`W,Y^n`$, pin that bit in all tests. The sum of block informations decreases by at least this threshold by the chain rule. There are $`O(\sqrt n)`$ pins. The protocols ignore them.

Set $`U_i=(W,Y_{-i})`$, $`V_i=(X_{\lt i},M)`$. One issue is that selection can introduce high-order dependencies. A direct sum of the conditional divergences of $`X_i`$ given all the other input letters need not be small. This is where the noise in $Y$ is used.

### A hybrid entropy calculation

On the selected law define $`C_i=(S^n,W,Y_{-i},X_{\lt i})`$. For $N$ either constant or $M$, let $`d_i(N)`$ be the expected divergence of the law of $`X_i`$ given $`C_i,N`$ to the original row $`p_{S_i}`$. Let $`e_i(N)`$ be its counterpart for $`Y_i`$, with reference the original observation row. The reverse channel at the site is unchanged. Indeed given membership and the input word, observations are generated by a product reverse kernel independent of messages, output and selection. So by (4),

```math
 e_i(N)\le (1-k)\,d_{i,0}(N),
```

where the extra subscript means the expectation restricted to $`S_i=0`$ without normalization.

Write $`D_X(N),D_Y(N)`$ for the two expected block divergences given $`S^n,W,N`$ to the original product rows. Then

```math
 \sum_i [d_i(N)-e_i(N)]\le D_X(N)-D_Y(N).
 \qquad (5)
```

To check the inequality, replace $`Y_{-i}`$ in $`C_i`$ by just $`Y_{\gt i}`$. This changes neither conditional law, since past observations are fresh reverse draws once past inputs and memberships are given. The cross entropies telescope trivially, and the entropy differences telescope between consecutive hybrid words $`(X_{\lt i},Y_{\ge i})`$ and $`(X_{\le i},Y_{\gt i})`$. In fact (5) holds with equality. Thus

```math
 \sum_i[d_{i,1}(N)+k d_{i,0}(N)]\le D_X(N) .
 \qquad (6)
```

Here $`D_X(\text{constant})\le d_n`$ by conditioning the divergence to $P$. With the reply added the increment is $`I_Q(X^n;M\mid S^n,W)\le nf+o(n)`$ by adjoining the flag to the original price, dropping the discarded contribution and dividing by $`\beta_n`$. Pins are fixed by membership. Therefore (6) without $M$ bounds the total local input distortion by $`O(1/k)`$ and with $M$ bounds the weighted information.

### Projecting to one site

Use a uniformly random independent site $I$ and write $`U=(I,U_I), V=V_I`$, omitting the subscript on single letters. We show under $Q$ that

```math
 I(X;U\mid S)+I(S;V\mid X,U)+I(X;Z\mid S,U,V)=o(1).
 \qquad (7)
```

The first term follows from (6) without $M$. For the second use the pin bound under $P$, first conditioning also on $`X_i`$ by the chain rule. Remove $`Y_i`$ using the strictly positive common mass of the channel from $`S_i`$ to $`Y_i`$ at this fixed input. This gives

```math
 I_P(S_i;E,V_i\mid X_i,U_i)=O(n^{-1/2}).
 \qquad (8)
```

Indeed $`Y_i`$ is a fresh reverse draw given $`S_i,X_i`$, even with the flag, other observations and reply present. Conditioning the flag on success proves the second term of (7) on averaging.

For the third term, conditional on $`W,Y^n,M`$ under $P$, the inputs are independent of $`S^n,Z^n`$. Here the decoder uses the membership, first record and reply, whereas the inputs are drawn from the observations and the reply kernel sees only inputs and the first record. The conditional information under $Q$ is at most $`d_n`$ by divergence. Expand along the input word and condition also on $`S_i`$ in the term with index $i$ by dropping that part from the second argument. Remove $`Y_i`$ using the positive common mass at fixed membership for the channel from $`X_i`$ to $`Y_i`$. This costs a fixed factor. The resulting sum bounds the third term times $n$.

Furthermore $`n I_Q(X;V\mid S,U)`$, weighting the two memberships by $1$ on requests and $k$ on nonrequests, is at most the left side of (6) with $`N=M`$. Indeed the positive entropy is bounded by cross entropy at $`p_{S_i}`$, and the subtracted entropy only decreases on giving all other memberships. Thus the weighted charge is at most $`f+o(1)`$ per site.

Project to the original one-site law of membership and input followed by the selected kernels of $`U\mid S,V\mid X,U,Z\mid S,U,V`$ in that order. Equation (7) is the divergence of the projection step. The change in TV is vanishing and the charge is continuous uniformly in the auxiliary alphabets by the fixed input size. Composing the reply with the requested decoder gives a potential $D$ from $X$ at $U$. By data processing the weighted price does not increase. Full support gives the requested row equalities up to vanishing error because the one-site law converges to target.

### A common posterior for all these prices

At a given $U$ the selected posterior must still be compared with the unselected one. We have both

```math
 I_P(S;E\mid U,X)=o(1),\qquad I_P(X;E\mid S,U)=o(1).
```

The first term follows from (8). For the second apply (6) under $P$ with $N$ the flag. Its right side is at most one and the proof is unchanged because the reverse kernel is unchanged. This controls the second term after dropping the extra conditioning variables inside the local divergences.

By Pinsker the conditional probability of the event given $`S,X,U`$ is close in mean absolute difference both to its value given $`S,U`$ and to its value given $`X,U`$. Under $P$, given $`S,U`$, the input has the fixed full-support row $`p_S`$. Restrict the comparison to any one fixed input letter, losing at most a constant factor since the two row probabilities there are positive. The conditional probability given $`S,U`$ is therefore close in mean to a function of $U$ alone, and hence to the probability given $U$. Thus the law given success differs by vanishing TV on $`S,U`$ from reweighting by the acceptance probability given $U$ only. Replacing the selected posterior by the unselected one costs vanishing mean absolute error.

Let $m$ be the unselected law of $`P(S=1\mid U)`$, the same for all tests. The selected distribution of this number, multiplied by $`\beta_n`$, is a submeasure of $m$. In the limit every selected law has mean $`\rho`$. Take simultaneous subsequential limits on the compact posterior and channel spaces, preserving all prices and moments. Delete a middle quantile interval from the limiting $m$ so the remaining mass is $`\beta`$ and the mean stays $`\rho`$. Split atoms if necessary. The normalized remainder dominates all the selected posterior laws in convex order by the secant argument in [the common base proof](j20-timing-inclusion-base.md#selecting-the-two-tails). A dominated posterior is simulated from the larger signal by a martingale coupling. For general measures this uses [Leskelä and Vihola, v1, Theorem 3](https://arxiv.org/pdf/1404.0999v1#page=2). Draw the old channel given its old posterior. This branching is independent of membership given the new signal, so averaging the channels there preserves the requested moment and cannot increase the weighted charge by convexity.

Consequently the same new posterior supports (1) for each of the finitely many tests with separate continuations. Require the raw price cap $`\lim A(m)/\beta`$ along that subsequence, valid by nonnegativity of the posterior divergence integrated over the deleted part. To pass to all tests take finite full-support nets of increasing resolution and then a diagonal limit, making the pin count sublinear and all preceding errors vanish for each fixed test on a countable dense set. Continuity and compactness include boundary tests. At this fixed base, the same minimax argument as in [the uniform comparison](j20-timing-inclusion-uniform.md#one-letter-tests-and-common-coding) gives one channel assignment for all $a$ because the two input rows are affine in $a$. Therefore for suitable pins

```math
 \liminf_n A(m)\ge\beta G .
 \qquad (9)
```

Here $`A(m)`$ uses the actual density before taking limits. For clarity the diagonal choice can use the first $j$ tests in a dense sequence at every length in a sufficiently late interval, increasing $j$ slowly. If (9) failed along any subsequence, compactness and the countable limits just described on that subsequence would give a common law cheaper than $G$.

## Residual dependence and a fresh test

Augment $W$ to $`W'=(W,Y^n)`$ and set

```math
 T_P(W')=\sum_i H_P(S_i\mid W')-H_P(S^n\mid W').
```

The key accounting is

```math
 T_P(W')\le n\beta b+o(n) - n(1-\alpha)A(m).
 \qquad (10)
```

To see this, expand in terms of block information minus summed site informations, adding the initial total correlation of at most $`\log_2(n+1)`$. The block information from $W$ is at most the original charge plus sublinear pins. The extra block information from $`Y^n`$ given $W$ is at most $`\sum_i I(S_i;Y_i)`$ by conditional product structure. That term cancels against part of the summed site informations. The remainder subtracted is $`\sum_i I(S_i;U_i\mid Y_i)`$, at least $`(1-\alpha)nA(m)`$ by the common-mass argument. Thus (9)–(10) give the first assertion in (2) and

```math
 \limsup_n T_P(W')/(n\beta)\le b-(1-\alpha)G.
```

Now draw a **fresh** full-support test $p$ directly from membership, independently of $`Y^n`$ given membership. Use the original reply and decoder, ignoring all pins and observations. The unselected law of membership and $`W'`$ stays the same. Retain the report overlap at the same mass as before. The selected raw block information from $W$ is at most $`nb+o(n)`$, by adjoining the flag to the original information bound. The observations in this fresh trial were ignored and can equally be drawn after selection from membership. Their extra selected information is at most $`nh(\alpha)`$ by entropy subadditivity. Moreover

```math
 \beta_n T_Q(W')\le T_P(W')+1
```

by conditioning the site entropies on the flag, paying the one-bit increase for the subtracted block term and dropping the discarded nonnegative total correlation.

Use the [mixed-context proof, (8)–(10)](j20-timing-inclusion-posterior.md#what-correlation-can-pay-for) at `7175416fc` with base $`U_0=(I,W')`$ and refinement $`U'=(U_0,X_{\lt I},S_{\gt I})`$. Those three estimates need only a record sampled from the first record and membership, the selected information bounds, and bounded selection divergence. They do not need the observation word to have sublinear length. More explicitly the input and membership mixed conditional entropy deficits agree by telescoping, so their initial value is bounded by the input divergence. Appending the reply changes the membership deficit by at most the selected dependence of the reply on membership given inputs and record, also bounded. Thus the one-site projection and forward bound hold unchanged. The raw estimate adds the selected total correlation to the base price. The conditional refinement cost is at most that total correlation per site plus vanishing input divergence per site. In a subsequential limit this gives a law meeting $`F_p\le f`$ and, with $`\tau=\lim T_Q(W')/n`$,

```math
 A(U_0)+\tau\le b+h(\alpha),\qquad
 A_p(U')-A_p(U_0)\le\tau ,
```

where $`A_p`$ is the signal information about membership given the input. By [the refinement bound (4)](j20-timing-inclusion-uniform.md#measuring-the-dependence-that-can-lower-the-price), the raw price increment is at most $`\tau/(1-2t(p))`$. Subtracting $`\tau`$ gives the second estimate in (2) since $`2t/(1-2t)\le4t`$ in the stated range. Full-support approximation and compactness extend it to boundary priors.

## Limits and checks

The common signal extracted in (9) is a converse tool. Alice does not physically have the observations, and this statement alone gives no implementation at the original prices. The weight $k$ applies to nonrequested information. It cannot be discarded by reading the paired example as a product protocol. Without the positive common masses the removal of a single observed symbol can fail, for instance if conditioning on that symbol reveals the input exactly. Data processing also precludes a constant retention coefficient in (4) as $`z\downarrow0`$ for the selector step itself. Changing the selector to always one gives divergence ratio $`\ln(1/(2z))/\ln(1/z)`$.

[Python](j20-timing-inclusion-precursor.py) tests the logarithmic contraction, conditional divergence telescope under parity selection, and cancellation in (10). [Lean](j20-timing-inclusion-precursor.lean) checks the selector displacement, rare-side inequality, weighted telescope arithmetic, cancellation and residual estimate. The five declarations at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. The information, projection and compactness steps are handwritten. Independent verification and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-precursor"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
