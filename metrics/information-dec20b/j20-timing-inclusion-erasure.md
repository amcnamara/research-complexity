# A reserve from revealing a few requests

TIMING · `j20-timing-inclusion` · 20 December 2026 · following [the failure of the independent anchor](j20-timing-inclusion-ladder.md) at `bbc6a87ce`

**Every fixed channel where the independent price loses an unbounded factor near capacity admits one positive overlap threshold for the full range of forward budgets.** This includes all the linked flag examples. The new lower bound counts information in the first record about any appreciably correlated input test. The observation used to force that information is a separate experiment. Neither player receives an extra observation.

## Setting and implication

Take the [same model](j20-timing-inclusion-ladder.md#setting-and-statement). Alice has an arbitrary input word and Bob a binary mask of prescribed weight fraction approaching $`0\lt\rho\lt1`$. Bob sends one word, Alice one reply. There is no header or other side data. Independent shared coins are free and private tapes independent. Bob alone reports the outputs of a fixed finite channel $K$ independently on requests with dummies elsewhere. After averaging coins require limiting inferior overlap $`0\lt\beta\le1`$ at the worst word pair, in one minus TV of the whole report. With forward budget $f$ let $`w_\beta`$ be minimum reverse worst-path bits per site including framing. Write $`b_\beta`$ for the least $b$ at receiver information rates $`(\beta b,\beta f)`$, reverse then forward. Each information is conditional on the receiver's own fixed input, own tape and seed, maximized over that input and all sender priors. Use closed limiting rates and bits.

At one site let $`S\sim\mathrm{Bernoulli}(\rho)`$ and let $`p=(p_0,p_1)`$ specify arbitrary conditional input laws. Use a signal from $S$ with posterior $q$ and potential response channel $D$ satisfying $`\mathbb E qD=\rho K`$ on every row. Given $S$, the input $V$ of law $`p_S`$ is independent of the signal. With binary entropy $h$ and channel information $`I_v(D)`$ at input law $v$ set

```math
 \begin{aligned}
 A&=h(\rho)-\mathbb E h(q),\quad A_p=I(S;\text{signal}\mid V),\\[0pt]
 F_p&=\mathbb E[(1-q) I_{p_0}(D)+q I_{p_1}(D)],\\[0pt]
 L_p&=\min_{F_p\le f} A,\quad L'_p=\min_{F_p\le f} A_p,\quad
 R=\max_p L_p,\quad r_0=\max_v L_{(v,v)},\\[0pt]
 t(p)&=\tfrac12\sum_x (p_0(x)-p_1(x))^2/(p_0(x)+p_1(x)).
 \end{aligned}
```

Omit zero summands. Assume positive capacity $C$ and put $`f=C-\delta`$. The [capacity classification](j20-timing-inclusion-endpoint.md#statement) (`478d15366`, checked at [`20b7e8592`](j20-check-endpoint.md)) gives $`R\asymp b_\beta\asymp w_\beta\asymp\delta^\nu`$ near capacity uniformly in overlap. When $`\nu=1`$ we prove for every $`\tau\gt0`$ and sufficiently small $`\delta\gt0`$,

```math
 t(p)\ge\tau\quad\Longrightarrow\quad b_\beta\ge L'_p+c_\tau\delta .
 \qquad (1)
```

Constants may depend on $`K,\rho`$ and $`\tau`$, independently of overlap. For an independent anchor comparable to $R$ this follows from [the common base](j20-timing-inclusion-base.md#claim). We allow $`r_0=o(R)`$. In that case we show

```math
 \exists\beta_0(K,\rho)\gt0\quad
 \forall\,0\lt\beta\le\beta_0,\quad
 \forall\,f\ge\rho C,\qquad w_\beta(f)\le b_\beta(f).
 \qquad (2)
```

By [`bbc6a87ce` (1)–(2)](j20-timing-inclusion-ladder.md#setting-and-statement), $`r_0=o(R)`$ occurs exactly in the linear regime when no maximizing input annihilates the information variations on its own support, as made precise below. In particular this is a fixed-channel statement even when the maximizing input is nonunique. We do not deduce the comparison at arbitrary overlap.

## Comparing product observations at fixed weight

Let $`S^n`$ be uniform on the given weight class. Let $J$ be any randomized record from it. Write $`E_a^n`$ for a memoryless erasure observation revealing each bit with probability $a$, independently across sites. Generate $`V^n`$ by the product of the rows $p$ from membership. All observation randomness is fresh given membership. For fixed $`\tau\in(0,1]`$ there is $`a\in(0,1/4)`$ depending only on $`\rho,\tau`$ such that

```math
 t(p)\ge\tau\quad\Longrightarrow\quad
 I(J;V^n)\ge I(J;E_{2a}^n)-o(n) .
 \qquad (3)
```

Compare [Polyanskiy and Wu, v4, Definition 2 and Proposition 16](https://arxiv.org/pdf/1508.06025v4#page=18). Their tensorization uses a comparison at all input laws. Even a fixed strictly positive binary channel with distinct rows cannot dominate a positive reveal rate for all priors. As the input one probability tends to zero, its information is at most linear by the finite divergence between rows, whereas a reveal obtains the same fraction of binary entropy. For (3) it suffices to keep the reference prior in a compact interior interval during a hybrid argument.

First independently erase each letter of $V$ with probability one half to obtain $B$. At a reference one probability $`u\in[d,1-d]`$ with $`d=\min(\rho,1-\rho)/2`$, let $`B_v`$ denote the output law at probability $v$. For all $`v\in[0,1]`$, Pinsker and the chi-squared bound give

```math
 D_{\rm KL}(B_v\Vert B_u)
 \ge (v-u)^2\mathrm{TV}(p_0,p_1)^2/\ln 2
 \ge 2a D_{\rm KL}(\mathrm{Bern}(v)\Vert\mathrm{Bern}(u))
```

if $`2a\le d(1-d)\tau^2`$, using $`\mathrm{TV}(p_0,p_1)\ge t(p)`$. Here erasure multiplies divergence by one half. The last expression is precisely the divergence at the erasure observation with reveal probability $`2a`$.

Replace erasure observations by $B$ in order, writing $W$ for all the other observation symbols at a step. Except on a set of probability $`o(1)`$, the reference $`u=P(S_i=1\mid W)`$ lies in the indicated interval. Indeed each other observation is a degradation of revealing the membership with probability one half. Given that larger observation, the posterior is the fraction of ones left among the hidden sites including $i$. The hidden count and hidden one count, each divided by $n$, converge in mean square to $`1/2`$ and $`\rho/2`$ by independent erasures on any fixed word. The bounded ratio therefore converges in mean square to $`\rho`$, and conditioning down to $W$ preserves this convergence uniformly in the step. On the good set average the divergence comparison with $`v=P(S_i=1\mid W,J)`$. This bounds the difference of the two conditional informations about $J$ from below by zero. On the exception lose at most one bit. Summation and data processing give (3).

A further inequality will be useful. Put $`Y^n=E_a^n`$ by thinning $`E_{2a}^n`$. For a uniform independent site $I$ let $`U=(I,J,Y_{-I})`$ and $`S=S_I`$ for now at the actual density. Then

```math
 I(J;E_{2a}^n)\ge a n I(S;U)-\log_2(n+1).
 \qquad (4)
```

Indeed condition on $`Y^n`$ and use the chain rule. Since thinning is fresh, the block information is at least

```math
 H(E_{2a}^n\mid Y^n)-H(E_{2a}^n\mid Y^n,J)
 \ge \sum_i [H(E_{2a,i}\mid Y_i)-H(E_{2a,i}\mid Y^n,J)]-\log_2(n+1).
```

The first entropy loses at most the total correlation of the observation pairs, by subtracting the total correlation of the weaker observations. This is at most the total correlation of membership by data processing through the product channel, bounded by the displayed log via the binomial mode estimate. Use subadditivity for the second entropy. When the current weak observation is erased, the stronger reveals that bit with probability $`a/(1-a)`$ independently of the rest. Otherwise the stronger adds nothing. Thus each bracket equals $`a I(S_i;J,Y_{-i})`$, giving (4) since all membership marginals agree.

## The test that forces information into the first record

For the rest of the proof write $J$ for the shared seed and Bob's first word before any success selection. Use a protocol with the stated receiver caps and overlap. Only the [finite kernel reduction and two original information bounds](j20-timing.md#model-and-comparison) are needed. In particular the forward charge bounds $`I(X^n;M\mid S^n,J)`$ for the reply $M$ under any test generating an input word from membership independently of $J$ at fixed membership. The conditional decoder is a kernel of membership, $J$ and $M$. This integrates Bob's remaining private randomness.

For two full-support input laws $`v,w`$ generate a test word $`X^n`$ from $`Y^n=E_a^n`$. Use law $w$ at revealed requests and $v$ on every other symbol. Let $`G_a(v,w)`$ denote the least raw price $A$ subject to the same requested row moment as before and

```math
 \mathbb E[(1-aq)I_v(D)+aq I_w(D)]\le f .
 \qquad (5)
```

We claim

```math
 \liminf_n I(J;E_{2a}^n)/n\ge a\beta G_a(v,w).
 \qquad (6)
```

The proof adapts [the noisy observation argument](j20-timing-inclusion-precursor.md#one-actual-record-and-several-tests) at `31d30905a`. The key change is to retain conditional information within each observation cell. A fixed fractional loss on forward information would swamp the small saving $`\delta`$.

Write $P$ for the original test law, $`P^*`$ for the law conditioned on a retention bit $B$ of probability $`\beta_n\to\beta`$ at every word pair. Take the pointwise minimum of actual and ideal report laws at each pair and thin to the same mass as in [`7175416fc` (6)](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap). This uses only membership, inputs, report and fresh coins. Thus input and membership words keep their joint law. The selected law has divergence at most $`d_n=\log_2(1/\beta_n)`$ to $P$. Its membership, input and report marginal has divergence at most $`d_n+\log_2(n+1)`$ to the iid target at the actual density. In particular a uniform site's triple converges to its intended law by subadditivity and Pinsker. Also

```math
 I_{P^*}(X^n;M\mid S^n,J)\le nf+o(n)
```

by paying one bit to adjoin $B$, dropping the discarded term and dividing by $`\beta_n`$.

Append to $J$ fixed membership pins as in the noisy observation argument, writing $W$ for this augmented record. The block information between membership and $`(X^n,M,B)`$ given $`J,Y^n`$ is at most one bit before selection because without $B$ it vanishes. Whenever a site has more than $`n^{-1/2}`$ bits of that conditional information given the current record and observation word, append that bit. This decreases the block information by more than $`n^{-1/2}`$. Thus $`W`$ uses only $`O(\sqrt n)`$ extra bits and qualifies for (4) in place of $J$. Put

```math
 U_i=(W,Y_{-i}),\quad T_i=(X_{\lt i},M),\quad U=(I,U_I),\quad T=T_I .
```

The hybrid divergence step is as follows. For $N$ constant or $M$, use conditioning $`C_i=(S^n,W,Y_{-i},X_{\lt i},N)`$. Under $`P^*`$ take the expected divergences $`d_i,e_i`$ of the conditional $`X_i,Y_i`$ laws given $`C_i`$ to the original rows given $`S_i`$. Use $`D_X,D_Y`$ for the corresponding block divergences given $`S^n,W,N`$ to product rows. The reverse channel to $`Y_i`$ given $`S_i,X_i`$ stays fresh under selection. Thus [the hybrid telescope (5)](j20-timing-inclusion-precursor.md#a-hybrid-entropy-calculation) gives

```math
 \sum_i(d_i-e_i)=D_X-D_Y\le D_X,\qquad
 d_i-e_i=\mathbb E_{P^*}D_{\rm KL}(P^*_{X_i\mid C_i,Y_i}\Vert P_{X_i\mid Y_i}).
 \qquad (7)
```

Indeed past observations in $`C_i`$ can be dropped given past inputs and all memberships. The divergence differences telescope from the observation word to the input word by replacing one coordinate at a time. The second equality follows by the chain rule applied in either order to the paired conditional law. With a constant $N$ we have $`D_X\le d_n`$ and with the reply $`D_X\le d_n+nf+o(n)`$. In particular by dropping conditioning from the subtracted entropies in (7) with the reply,

```math
 I_{P^*}(X;T\mid S,U,Y)\le f+o(1).
 \qquad (8)
```

Here and below unindexed letters refer to the uniform site. The positive entropy is bounded by cross entropy against the original input law given $Y$.

For completeness, the [projection and posterior estimates (7)–(9)](j20-timing-inclusion-precursor.md#projecting-to-one-site) apply with this observation. At each fixed membership the reverse channel from $X$ to $Y$ has a positive common mass on the erasure symbol. This is also true from membership to $Y$ at each fixed input. Both follow from full support and $`a\lt1`$. For either channel, conditioning on its output retains at least the common fraction of information with another variable whenever the channel draw is fresh. This follows by disclosing the mixture flag for common versus residual output and using data processing. In particular $`d_i-e_i\ge c d_i`$ for fixed $`c\gt0`$ by the corresponding relative entropy inequality, obtained by adjoining the same flag and applying divergence contraction to the residual. These observations give

```math
 I_{P^*}(X;U\mid S)+I_{P^*}(S;T\mid X,U)+I_{P^*}(X;Z\mid S,U,T)=o(1)
 \qquad (9)
```

for the actual report $Z$. The first term uses (7) without the reply. For the second the pin bound gives $`I_P(S_i;B,T_i\mid X_i,U_i,Y_i)\le n^{-1/2}`$ by the chain rule. Remove $`Y_i`$ by the common mass and condition on retention. For the third, before selection the inputs are independent of membership and reports given $`W,Y^n,M`$. The corresponding selected conditional information is at most $`d_n`$. Expand along the inputs, condition also on the current membership by dropping its nonnegative term, and remove the current observation again by its common mass.

Project to the original one-site $`S,X`$ followed by the selected kernels of $`U\mid S,T\mid X,U,Z\mid S,U,T`$ in order. The divergence cost is (9). Append $Y$ via the unchanged reverse draw from $`S,X`$ on both laws, so (8) survives by conditional entropy continuity for finite $X$. Under the projection, given $S$ one can equivalently draw $U$ independently of $Y$ and draw $X$ from its test row at $Y$. Compose the reply with the requested decoder at every signal to get $D$. Conditional data processing at each $`S,U,Y`$ now gives exactly the left of (5) up to vanishing errors. The requested channel moment follows in the limit by full support and the selected triple law.

Finally the same pin bound gives $`I_P(S;B\mid X,U)=o(1)`$. Applying (7) under $P$ with $`N=B`$ and $`D_X\le1`$ gives $`I_P(X;B\mid S,U)=o(1)`$. Thus the selected posterior at $U$ differs in vanishing selected mean absolute error from $`P(S=1\mid U)`$. Indeed by Pinsker the acceptance probability given $`S,X,U`$ is close in mean to its versions given both $`S,U`$ alone and $`X,U`$ alone. Restrict the latter comparison to a fixed letter occurring with uniformly positive probability at both memberships given $U$, which exists by full support under $P$. This makes the probability given $`S,U`$ close to a function of $U$ alone and hence to the probability given $U$. Reweighting by acceptance proves the posterior assertion.

The original posterior law dominates $`\beta_n`$ times its distribution under retention. Integrate nonnegative divergence of that posterior from the actual density, use continuity and take subsequential limits of the selected posterior and channel on their compact spaces. Equations (5), (8) and the requested row moment give

```math
 \liminf_n I_P(S;U)\ge\beta G_a(v,w).
```

Apply (4) to $W$ and drop its sublinear pins. This proves (6). Taking full-support approximations and compact limits of minimizing experiments extends (6) to arbitrary $`v,w`$, since the left side uses only membership and the first record, independent of this choice.

## The reserve for informative input laws

Write $`\Pi`$ for the maximizing input laws, $Q$ for their common output after dropping unused columns and $`\mathcal A`$ for the union of their supports. Write

```math
 H_\pi(z)=\sum_{x,y}\pi_x K_x(y)z_y\log_2(K_x(y)/Q_y).
```

In the linear regime there is a maximizing $`\pi`$ with $`H_\pi`$ vanishing on the kernel of $`K_{\mathcal A}`$ by [the separation in the endpoint proof](j20-timing-inclusion-endpoint.md#what-a-saving-requires). Choose a maximizing $`\bar\pi`$ positive throughout $`\mathcal A`$ by finite averaging. Then

```math
 G_a(\pi,\bar\pi)\ge c a\delta
 \qquad (10)
```

for a constant $`c\gt0`$ independent of $`a\in(0,1/4)`$. To see this use [the expansion and projection (6)–(7)](j20-timing-inclusion-endpoint.md#what-a-saving-requires) there. For $`q\gt0`$ write $`I_v(D)=I_v(K)+L_v(D)+B_v(D)`$ with linear variation and nonnegative remainder as in [`bbc6a87ce`](j20-timing-inclusion-ladder.md#projecting-an-arbitrary-signal). Then $`L_\pi(D)^2\le O(B_{\bar\pi}(D))`$ by that projection and positivity on the active rows. The input-law subscript on this variation always has an explicit channel argument here.

In (5), all terms linear in $D-K$ multiplied by $q$ average to zero. Thus a saving of $`\delta`$ requires

```math
 \delta\le O(A)+\mathbb E_{q\ge\rho/2}
 [(q/\rho-1)L_\pi(D)-a q B_{\bar\pi}(D)]\le O(A/a).
```

Restriction is without normalization. The omitted range costs $`O(A)`$ by bounded variation on supported rows and Pinsker, with $`q=0`$ handled separately by bounded information. The last bound completes the square and uses $`\mathbb E(q-\rho)^2=O(A)`$. This proves (10).

Now fix a fresh test $p$ with $`t(p)\ge\tau`$ and use its input $`V^n`$ in the actual protocol. By (3), (6) and (10),

```math
 \liminf_n I_P(J;V^n)/n\ge c a^2\beta\delta .
 \qquad (11)
```

This is information before selecting on this fresh test. In the original law $`J,S^n,V^n`$ form a Markov chain in that order. Hence the remaining information satisfies

```math
 I_P(S^n;J\mid V^n)=I_P(S^n;J)-I_P(J;V^n).
```

After selecting with the same overlap rule on this new test the left side, plus one bit, bounds $`\beta_n`$ times its selected counterpart. For full-support $p$ the mixed history $`(I,J,V_{\lt I},S_{\gt I})`$ therefore yields a limiting signal with $`F_p\le f`$ and $`A_p\le b_\beta-ca^2\delta`$ by [the selected projection (8)](j20-timing-inclusion-posterior.md#prices-after-retaining-overlap). Explicitly the conditional entropy of membership at this site given the input and mixed history is at least the selected block entropy $`H(S^n\mid V^n,J)/n`$ by reverse expansion and dropping conditions. Without the record, the difference between single-letter and normalized block conditional entropy is at most $`\log_2(n+1)/n`$ by the original word law. Thus the selected conditional price supplies precisely the claimed bound. The forward information and requested row moment follow as in that projection, integrating the local reply and decoder. Full-support approximation using $`\tau/2`$ in place of $`\tau`$ and compactness cover the boundary. This proves (1), taking rate limits as usual.

## Covering the whole range of budgets

Suppose $`r_0=o(R)`$. By the anchor criterion we are in the linear regime, and for **every** $`\pi\in\Pi`$ there exists a bounded vector $z$ with

```math
 K_x z=0\ (x\in\mathrm{supp}(\pi)),\qquad H_\pi(z)\gt0 .
```

We first show that for every $`\epsilon\gt0`$, some fixed $`\tau\gt0`$ gives

```math
 t(p)\le\tau\quad\Longrightarrow\quad L_p\le\epsilon\delta
 \qquad (12)
```

for all sufficiently small $`\delta`$. Otherwise take a violating sequence with both $`\delta`$ and $`t(p)`$ tending to zero. If the no-signal choice fails, both input gaps to capacity tend to zero, so along a subsequence both rows converge to the same maximizing $`\pi`$. Normalize the indicated vector to maximum absolute entry one. Use signs $`\sigma=\pm1`$ fair on requests and of probabilities $`(1-\sigma u)/2`$ on nonrequests, where $`u=k\sqrt\delta`$ and $k$ is small enough that the raw price $`O(u^2)`$ is at most $`\epsilon\delta`$. Use

```math
 D_{\sigma,x}(y)=K_x(y)(1+\sigma L\sqrt\delta\,1_{\{\pi_x\gt0\}} z_y)
```

with a large fixed $L$. The channels are eventually stochastic with exact request mean. At each of the two input laws the excess of mean information under fair signs over the original is $`O(L^2\delta)`$ times the mass outside the support of $`\pi`$, by [the label posterior bound (8)](j20-timing-inclusion-endpoint.md#a-common-signal-suffices-at-each-scale) applied on this support. That proof needs only row preservation there. The half difference at $`p_0`$ is $`L\sqrt\delta(H_\pi(z)+o(1))`$ by the same expansion. Thus

```math
 F_p\le C-(1-\rho)k L\delta H_\pi(z)+o(\delta).
```

Taking $L$ large enough contradicts violation of (12).

By the linear classification choose $`k_0\gt0`$ with $`b_\beta\ge k_0\delta`$. Use (12) with $`\epsilon=k_0/2`$. The set $`t(p)\le\tau`$ is convex by weighted Cauchy. Minimax for the raw cap gives one experiment on this set, since the feasible signal laws are compact convex, the forward cost linear in them and concave in the prior pair. The conditional price is at most the raw one.

For $`t(p)\ge\tau`$ use (1). The following details keep the total number of experiments bounded as $`\delta\downarrow0`$. At any posterior $q$ let $`g_p(q)`$ be divergence of $`(1-q)p_0+q p_1`$ from $`(1-\rho)p_0+\rho p_1`$ divided by $`d(q)=D_{\rm KL}(\mathrm{Bern}(q)\Vert\mathrm{Bern}(\rho))`$. Use the continuous extension at $`q=\rho`$. As in [the profile calculation (6)](j20-timing-inclusion-tight.md#a-fixed-number-of-choices-per-factor-of-two),

```math
 A_p=\mathbb E[d(q)(1-g_p(q))].
```

The function $`g_p(q)`$ is jointly continuous on the compact product including zero cells. It equals one for disjoint supports. Thus if $`1-\mathrm{TV}(p_0,p_1)`$ is below a small fixed positive threshold, the common raw optimizer at $`R=O(\delta)`$ serves the entire set at conditional price at most $`k_0\delta`$. For the remaining priors use finitely many small closed convex cells with $`t(p)\ge\tau/2`$ and common mass bounded below. Each conditional optimizer has $`A=O(\delta)`$ there by $`A_p\ge(1-\mathrm{TV}(p_0,p_1))A`$ and $`L'_p\le R`$. Uniform continuity permits cells small enough that each such optimizer satisfies every reverse cap in its cell by (1). Apply minimax on each cell with all these reverse inequalities imposed simultaneously to get a single signal and channel assignment serving that cell. Cell sizes can be fixed before taking the budget limit.

This gives boundedly many experiments covering all prior pairs at the required two prices. Use [the conditional proposal construction](j20-timing-inclusion-profiles.md#from-the-menu-to-a-wire-protocol) at fixed rate slack and take a public uniform choice once for the whole word. Each designated experiment uses two messages with the same path caps including framing. Neither party needs the prior in advance. Its ideal requested rows are exact and the shared clock disagreements vanish on the designated empirical set. Thus the whole-report overlap is at least the reciprocal of the number of experiments in the limit. Take rate slack to zero. Outside this neighborhood of capacity, [`b0093912b`](j20-timing-inclusion-minimum.md) gives a single positive threshold down to the minimum forward budget. At and above capacity no reverse price is needed. This proves (2).

## Checks and remaining question

The [finite diagnostic](j20-timing-inclusion-erasure.py) checks 1,071 interior reference comparisons, an extreme prior where the comparison fails, 496 fixed-weight posterior variances and 16,000 selected atoms for the erasure and hybrid entropy calculations. It uses exact rational masses and floating point logs. The selection depends on a parity involving the first record with constant retention probability at each input pair. The [Lean file](j20-timing-inclusion-erasure.lean) checks the scalar reference comparison after the two divergence bounds, the thinning identity, square completion and subtraction before retention. All four declarations at trust zero report only `propext`, `Classical.choice` and `Quot.sound`. The information arguments, limiting steps and coding are handwritten. These are author checks. Independent verification and priority are open.

```sh
p="metrics/information-dec20b/j20-timing-inclusion-erasure"
python3.13 -B "$p.py"
file="$PWD/$p.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$file")
```

The obstruction in [`bbc6a87ce` (4)](j20-timing-inclusion-ladder.md#a-chain-of-examples) survives for the independent price. The information counted by (11) supplies a separate reserve, even though none of the sites is actually revealed to the protocol. What remains for a single threshold on other dependent faces is to control correlated priors at vanishing but widely varying $`t(p)`$ when $`r_0`$ is comparable to $R$. A bounded menu alone still leaves receiver-to-wire inclusion at larger overlap unresolved.
