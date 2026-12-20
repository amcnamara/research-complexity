# Bounded headers at the boundary of receiver-information rates

TIMING · `i20-timing-receivedheader` · 20 December 2026 · start `0b2dc1e0f`

**A bounded header can bypass the earlier wire obstruction at its stated rates. At the minimum reverse receiver price on the same channel, every bounded header fails.** Thus fixing a bounded alphabet for the whole sequence and taking the closure of the union over such alphabets give different answers.

## Precise result

Use the explicit finite channel of [`717d2ea1e`](i20-check-header.md) checking [`2ac000801`](i20-timing-header.md). Alice knows an arbitrary input word $`x^n`$. Bob knows any request word $`s^n`$ of weight $`\lfloor n/2\rfloor`$. A short input has $`m=100000`$ bits, always revealed on request. A long input has $`N=614400000`$ bits, revealed on request with probability $`t=1/4096`$ and otherwise blank. Reveals have type labels. Bob alone reports. Require vanishing TV from the independent requested outputs and dummies elsewhere, maximized over word pairs after averaging coins.

Alice sends header $H$, Bob sends $B$, Alice sends $M$. Put $`T=(H,B,M)`$. Let $C$ be the independent shared seed, and $`R_A,R_B`$ the independent private tapes. Use [`5662ac4f7`](i20-timing-received.md) receiver charges, including all framing and the header, with **no wire cap**,

```math
 \begin{aligned}
 J_f&=\max_{s^n}\sup_\mu I_\mu(X^n;T\mid C,R_B,S^n=s^n),\\[0pt]
 J_r&=\max_{x^n}\sup_\nu I_\nu(S^n;T\mid C,R_A,X^n=x^n).
 \end{aligned}
```

Priors range over the respective sender's words independently of the tapes. Denote the limsup budgets per site in bits by $f,r$. Fix $`f=75503`$. There is a number $`0.75\lt r_*\lt0.780564`$ given by (2) such that

* With a diverging sublinear header length, the achievable reverse rates are $`r\ge r_*`$.
* With any one finite header alphabet chosen for the sequence, allowing the alphabet to depend on the rate pair, the achievable reverse rates are $`r\gt r_*`$.

In particular the wire-impossible pair $`(f,r)=(75503,0.782)`$ **is achievable** with a bounded header at these receiver prices. The gap at $`r_*`$ concerns attainment. There is no positive distance between the two sets.

## Exact one-site price

Take a fair request $S$. Write $A$ for the short indicator of $X$, with one probabilities $`a,g`$ on and off requests. Payloads are uniform within type. Set $`b=1/2,\ c=1/100`$, so $`tN=(1+b)m`$ and $`f=3+(1+b+c)m/2`$. Let $h$ denote binary entropy.

At full support consider exact one-site witnesses for the report $Z$ with first symbol $`U\mid S`$, reply $`V\mid X,U`$ and decoder $`Z\mid S,U,V`$. The prices are $`I(S;U\mid X)`$ and $`I(X;V\mid S,U)`$. These are the directional terms in [Yassaee, Gohari and Aref, v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3) with an unlimited seed and a known iid prior. The bounded preliminary header and worst-pair requirement here need additional arguments.

It suffices to consider a three-valued $U$ with rows $`(t,1-t,0)`$ on requests and $`(v,w,1-v-w)`$ otherwise, with $`v,w\ge0,\ v+w\le1`$. In the first class Alice gives the labeled letter. In the second she gives the labeled short letter and a blank for long letters. In the third she gives a constant. Bob uses the reply on requests. Put

```math
 \begin{aligned}
 R_{a,g}(v,w)&=I(S;U\mid A),\\[0pt]
 F_{a,g}(v,w)&=\tfrac12\big[h(a)+am+(1-a)tN
              +(h(g)+gm)(v+w)+(1-g)Nv\big].
 \end{aligned}
 \qquad (1)
```

To see sufficiency of this reduction, sample the potential requested report from the decoder as Alice's reply at each first symbol. This only decreases information. Where the symbol is impossible on requests, take a constant instead. On all remaining symbols short payloads must be correct and long payloads can only be correct or blank by the exact row support. Average the channels over permutations of the long payloads, simultaneously permuting input and revealed output. Convexity of mutual information in the channel and uniform payloads ensure no increase in either conditional reply cost. The long reveal probability is now constant across payloads at each symbol. Split that symbol with an independent conditional coin of this probability, using the first two deterministic rules. The first price is unchanged. At a fixed type mixture the potential report already determines type, and the long payload information is the reveal probability times $N$. Hence the split preserves the averaged forward cost. Merge each class, decreasing the reverse price and preserving the forward cost. This proves (1). The reverse conditional cost uses type alone because the payload supplies no further membership information.

Define on the entire square by these formulas, including their continuous extension at zero type masses,

```math
 r_*=\max_{0\le a,g\le1}\space
 \min_{\substack{v,w\ge0,\ v+w\le1\\[0pt] F_{a,g}(v,w)\le f}}
 R_{a,g}(v,w).
 \qquad (2)
```

The zero vector has forward cost at most $75000.5$, uniformly strictly feasible. The minimum varies continuously by compactness for the lower limit and mixing toward zero to get strict slack for the upper limit. Thus the maximum exists. Boundary points are used here only by continuity.

### The maximum occurs at a full-support correlated test

Write $`K_d`$ for the binary mark including all requests and a fraction $d$ of nonrequests, conditionally independent of type given membership. Write $`D_{a,g}(d)=I(S;K_d\mid A)`$ and $`E(d)=I(S;K_d)`$. Both decrease with $d$ by adding false positives. At $`a=0,g=1/5`$ the forward inequality gives $`v+w\le5(c+6/m)`$. Merging the first two classes gives

```math
 r_*\ge D_{0,1/5}(5(c+6/m))\gt0.75.
```

For an upper bound set $`v=0`$ and $`w=d=\min\{1,(c+ba)/g\}`$, taking one at $`g=0`$. The forward price is at most $`f-2`$. The first symbol is generated by a binary mark and a reveal flag, independent of the mark given membership, of marginal probability $`t/2`$. Thus the reverse price is bounded by $`D_{a,g}(d)+h(t/2)`$. The [187-rectangle certificate](i20-check-header.md#explicit-test-of-the-gap) gives the uniform bound $`0.780564`$ strictly. If $`d\ge1/5`$, even $`E(1/5)+h(t/2)\lt0.75`$. Therefore every maximizing point has

```math
 g\gt1/20,\qquad a\lt0.38,\qquad a\lt g .
```

Indeed $`c+ba\lt g/5`$. If $`g=1`$, the conditional entropy $`H(S\mid A)\le(1+a)/2\lt0.69`$ rules out the maximum.

For $`0\le a\lt g\lt1`$ with $`g\gt0`$, the function $`R_{a,g}`$ is strictly convex in $`(v,w)`$. Conditional on a long letter the two membership probabilities are positive. In the entropy expression for mutual information each of the first two columns has a fixed positive request entry $x$ and variable nonrequest entry $y$, both weighted by these membership probabilities. Its nonlinear term is $`y\log_2 y-(x+y)\log_2(x+y)`$, strictly convex including the endpoint by continuity and positive second derivative inside. Other conditional terms are convex. The unique unconstrained minimum is at $`(t,1-t)`$ with price zero. At a positive constrained minimum the forward bound is therefore active, by moving toward that vector.

If a maximizing point had $`a=0`$, increasing $a$ slightly with $g$ fixed strictly increases the constant part of $F$ by $`[h(a)-bma]/2\gt0`$ for sufficiently small positive $a$. This shrinks the feasible set, excluding the original unique minimizer. At every fixed vector the reverse cost can only increase, since the new type observation is obtained by replacing the old one with an independent Bernoulli of mean $g$ with probability $`a/g`$. This contradicts maximality. Fix an interior maximizer henceforth. Its joint law $P$ on $`X,S`$ has full support and $`u=(a+g)/2\gt1/40`$.

At this $P$ a useful consequence is **saturation under splitting**. Suppose two pairs of price bounds, each dominating (1) at some vector, average with strictly positive weights to at most $`(f,r_*)`$ in forward and reverse order. Mix the two vectors. Affinity of $F$ and convexity of $R$ imply it attains the minimum in (2) for this test. Strict convexity forces the vectors to coincide, and the active forward constraint forces both pairs of price bounds to equal $`(f,r_*)`$.

## Coding and the strict-interior bypass

We recall the [finite menu construction](i20-timing-universal.md#universal-coding) at `d8528aa56`. At each pair of type proportions choose a vector in (2). Bob sends the first symbols via shared clocks with receiver proposals conditional on type at the center. Alice sends the deterministic potential reports via fresh clocks with proposals conditional on membership and first symbol at the center, uniform within each possible payload class. At the center the mean log ratios per site are (1), in the appropriate directions, **for any payload word**. This follows because every proposed payload probability within type is equal. Use arbitrary proposals at null contexts and smooth by a small uniform part. For fixed rules and proposals the means are affine in the joint type frequencies and bounded. For any fixed positive slack a finite menu of neighborhoods covers the square, with closures of smaller covering neighborhoods inside the coding ones. One may choose a common positive estimation radius within which the selected rule is safe. Rounding the weight costs $`O(1/n)`$ per site.

Specifically, for a sender law and a proposal on words, share independent exponential clocks of mean one for each possible word and each label. The sender minimizes clock divided by sender probability and transmits the winning label. The receiver minimizes within it using proposal probabilities. The winning word has the sender law. Conditional disagreement at that word is at most the sender-to-proposal ratio divided by the number of labels by exponential residuals. Thus rates above mean log ratios with fixed margins give exponentially small disagreement by concentration across independent sites, using true earlier symbols for the ideal comparison. The product target is realized on agreement with those symbols. Both sends can use padded fixed words. The choice index costs a constant for each fixed menu. All seed choices can be rounded to finite fair coins with vanishing TV loss.

With diverging sublinear header length Alice sends her types at that many public random positions sampled with replacement. Bob estimates both type proportions using his membership, chooses a safe rule except with vanishing probability, and includes its index in his word. This yields rates $`f,r_*`$ by letting the slack decrease slowly, choosing successively finer fixed menus only once length and sample size suffice. Path lengths upper-bound the receiver charges, including the initial sample.

For $`r\gt r_*`$, scale the vectors uniformly slightly toward zero. Uniform continuity and the strict forward slack there give a finite menu with common main-word rates at most $`f-\sigma,r-\sigma`$ for some $`\sigma\gt0`$. Choose a sufficiently large **constant** first sample. Bob sends his chosen index and main word, and includes membership bits at an independent growing sublinear public sample. Alice now estimates both proportions herself. If her estimate is safely inside the announced coding neighborhood she uses the main reply. Otherwise she sends the whole input word and Bob samples the target directly. Include a branch bit.

More explicitly choose a radius $`\lambda\gt0`$ such that at every point a menu rule is safe on the entire relative ball of radius $`4\lambda`$. Bob picks such a rule at his estimate. Alice uses it when the relative ball of radius $`2\lambda`$ at her estimate is in its coding neighborhood. If both estimates are within $\lambda$ of the true point she uses the main reply. When Alice uses the announced rule, accuracy of her own estimate alone ensures safety. Estimate coordinates by joint sample frequencies divided by known group fractions and clip to the square. By concentration, Bob's estimation failure can be made at most any fixed $`\delta\gt0`$ and Alice's is $`o(1)`$, uniformly on word pairs. The sample and rule decisions are independent of the fresh code randomness. Thus the total error vanishes, and the whole-word branch has probability at most $`\delta+o(1)`$.

Bob's information from the initial header is at most its constant length. His outgoing data give no further information conditional on his input, seed, tape and header. The reply contributes at most one bit plus its branch-weighted log alphabet sizes. Consequently

```math
 J_f/n\le f-\sigma+(\delta+o(1))\log_2|\mathcal X|+o(1).
 \qquad (3)
```

The uniform branch bound allows every prior in the receiver supremum. Choose $`\delta\log_2|\mathcal X|\lt\sigma`$. The reverse path itself fits rate $r$. This proves the bypass. Under a worst-path forward cap the whole-word branch could not use its probability in (3). In a receiver converse, resampling a header as in [`2ac000801`](i20-timing-header.md#resampling-within-a-header) need not preserve the forward information bound. For instance a public fair coin can switch between a constant reply and sending the input. Conditioning on the latter doubles the information cost for a uniform input.

## The correlated law and stable conditioning

We now prove the converse. Let $`\mathbb P`$ denote the following input experiment. Sample iid $`(X_i,D_i)`$ with law $P$ above, using $D$ as the preliminary membership. Flip a uniformly chosen subset of the excess ones or zeros in $`D^n`$ to obtain the required weight in $`S^n`$. This is solely a choice of test inputs. The resulting membership is uniform on that class, the Alice marginal is exactly $`P_X^n`$ and

```math
 D_{\rm KL}(\mathbb P_{X^n S^n}\Vert P^{\otimes n})=o(n).
 \qquad (4)
```

The membership divergence is at most $`\log_2(n+1)`$. Given adjusted membership, bound the input divergence by convexity over the original membership words. Each altered position costs at most a fixed constant since both conditional input laws have full support. The expected number altered is $`O(\sqrt n)`$.

Let $`\mathbb Q`$ have the same two word marginals independently. Under both laws the seed and private tapes are independent of the inputs. For a bounded header alphabet of size $L$, the two laws on $`(S^n,C,H)`$ are **mutually contiguous**. That is, a sequence of events there has vanishing probability under either law if and only if it does under the other. The statement extends on adding any common conditional kernel, in particular Bob's message and an independent uniform coordinate.

To verify this, fix a seed and a label $h_0$. Let $`p(X^n)\in[0,1]`$ be the conditional probability of that header, and $`q(D^n)\in[0,1]`$ the probability over the adjustment that $`(S^n,C,h_0)`$ belongs to the event. The contributions are $`\mathbb E[pq]`$ under $\mathbb P$ and $`\mathbb E p\,\mathbb E q`$ under $\mathbb Q$. The former is at most the square root of the latter. Since $P$ dominates $`\gamma P_XP_S`$ for some fixed $`0\lt\gamma\lt1`$, the [product estimate](i20-check-rectangle.md#a-different-product-proof) at `4e5ad77fd` gives the lower bound $`(\mathbb E p\,\mathbb E q)^k`$ for integer $`k\ge2/\gamma^2`$. Equivalently use the full-support refresh method of [`4e2158725`](i20-timing-hierarchy.md#divergence-of-the-redraw). Summing and averaging the bounds by Jensen and Cauchy gives

```math
 L^{1-k}\mathbb Q(E)^k\le\mathbb P(E)\le\sqrt{L\mathbb Q(E)}.
 \qquad (5)
```

For a common kernel use its event probability instead of the indicator in the definition of $q$. Adjusting membership **after** the iid draw avoids a polynomial loss in (5), important for arbitrarily slow vanishing of probabilities.

## The two information budgets after splitting the experiment

Put $`J=(C,H,B)`$. The following argument up to the bounded-header step uses only a sublinear header length. On $\mathbb P$ define

```math
 \mathcal R=I(S^n;J\mid X^n),\qquad
 \mathcal F=I(X^n;M\mid S^n,J).
```

We have $`\mathcal R\le J_r`$ and $`\mathcal F\le J_f`$. For the first, average the receiver inequalities at fixed Alice inputs using the corresponding conditional membership prior. Include the independent Alice tape as part of the observation and then discard it and the last reply. For the second average at fixed memberships and discard Bob's tape, then drop the nonnegative information of the earlier record. No other party's tape is added to the conditioning data.

For any event $E$ on $`(S^n,C,H)`$ of probability bounded below under $\mathbb P$, let $`\mathcal R_E,\mathcal F_E`$ be the same expressions computed on that conditional law. We claim that every limit pair $`(\mathcal F_E/n,\mathcal R_E/n)`$ dominates (1) at some feasible probability vector, meaning nonnegative entries with sum at most one. For the unconditional event this already implies $`r\ge r_*`$.

### Proof of the claim

Conditioning on $E$ preserves $`o(n)`$ divergence of input words to the product reference by (4) and the information chain rule with one event flag. More generally, for any random variable $Y$ the two event-weighted divergences of its conditional laws to a common reference sum to its unconditioned divergence plus at most one bit. The weight of the chosen event is bounded below. The same reasoning, or the mutual information chain rule, gives $`I_E(X^n;J\mid S^n)=o(n)`$, since before conditioning this costs at most the header length. Here and until the end of this claim all information quantities use the conditional law.

The report at a uniform independent index $I$ has the target joint limit with input and membership. Before conditioning this follows from (4), exponential concentration of empirical frequencies under product inputs and ideal reports, and vanishing worst-pair TV. Indeed binary divergence bounds the probability of any fixed deviation by $`(1+o(n))/\Omega(n)`$. The bounded-below event preserves convergence in probability. The reply kernel depends only on $`X^n,J`$, and the report kernel only on $`S^n,J,M`$. To see this with reused private tapes, conditioning on the first two messages restricts the two independent tapes separately given inputs and seed. The header restricts Alice's tape, Bob's word restricts his own tape given that header. Further imposing the reply only restricts Alice's tape. The event involves no residual tapes.

For sampled letters $`X,S,Z`$ put $`U=(I,J,X_{\lt I},S_{\gt I})`$ and $`V=M`$. For $`W=J`$ or $`W=(J,M)`$ put $`U_W=(I,W,X_{\lt I},S_{\gt I})`$. The opposite-order identity of [`87c6e85f3`](i20-synth-firstturn.md#paying-for-the-first-auxiliary) gives

```math
 D_W=nH(X\mid S,U_W)-H(X^n\mid S^n,W)
     =nH(S\mid X,U_W)-H(S^n\mid X^n,W)\ge0 .
```

Equality follows by telescoping the entropies of hybrid words, and the sign by dropping conditioning in the chain rule. The initial conditional entropy deficits $`x=nH(X\mid S)-H(X^n\mid S^n)`$ and $`y=nH(S\mid X)-H(S^n\mid X^n)`$ are $`o(n)`$ by conditional cross entropy against the product reference. Thus

```math
 \begin{aligned}
 nI(X;U\mid S)&=x+I_E(X^n;J\mid S^n)-D_J,\\[0pt]
 nI(S;V\mid X,U)&=D_J-D_{J,M},\\[0pt]
 nI(X;Z\mid S,U,V)&\le D_{J,M},\\[0pt]
 nI(S;U\mid X)&\le y+\mathcal R_E,\\[0pt]
 nI(X;V\mid S,U)&\le \mathcal F_E+D_J .
 \end{aligned}
 \qquad (6)
```

In the third line condition the residual entropy further on all memberships and use the output kernel, then expand forward. The second line uses the reply kernel. The first three defects sum to $`o(n)`$ and $`D_J=o(n)`$. Replacing the sampled law by its successive kernels $`U\mid S`$, $`V\mid X,U`$ and $`Z\mid S,U,V`$ at its own input law costs the sum of the unscaled defects in divergence. Thus TV tends to zero. Replace the input law by $P$ as well. Information costs change by $`o(1)`$ per site by continuity of conditional entropy on fixed input alphabets. No transcript entropy estimate is used.

For completeness, fold the requested output into the reply as in the reduction above. At each first symbol retain its membership posterior and potential reply channel. Averages of this posterior, the requested input-output masses, the conditional entropy of membership given input and first symbol, and the conditional forward information suffice. These are averages of continuous functions on compact finite-dimensional sets, using the fixed input laws given membership. Finite convex reduction bounds the number of first symbols independently of block size. This also works for general seeds by integration. Taking a limit yields an exact witness since $P$ has full support. Apply the reduction to (1), proving the claim.

### Saturation at the boundary

Suppose now $`r=r_*`$. The two weighted conditional values for **each** of $\mathcal F$ and $\mathcal R$ differ in sum from its unconditioned value by at most one bit, by the chain rule for the event flag. Thus if both event probabilities stay bounded below, any subsequential limiting split obeys the saturation property following (2). If the complement probability tends to zero its contribution per site vanishes because input alphabets are fixed. Taking subsequences establishes in all cases

```math
 \mathcal R_E/n\longrightarrow r_*,\qquad
 \mathcal F_E/n\longrightarrow f .
 \qquad (7)
```

This step uses both prices. Applying an unconditioned receiver cap directly to an arbitrary rare branch would be invalid.

## The local reverse cost under the independent law

From here take $L$ fixed. Write $`W_{s,c',h_0}`$ for the law of $B$ at fixed membership word, seed and header. Let $`\overline W_{c',h_0}`$ average that kernel over the uniform membership word. With $`s`$ here denoting the whole membership word, put

```math
 \ell(s,c',h_0)=\frac1nD_{\rm KL}(W_{s,c',h_0}\Vert\overline W_{c',h_0}).
```

This variable lies in $`[0,1]`$ since the uniform mixture includes every word with weight at least $`2^{-n}`$. Under $\mathbb Q$, membership is independent of the seed and header, so

```math
 n\mathbb E_{\mathbb Q}\ell
 = I_{\mathbb Q}(S^n;B\mid C,H)\le J_r.
 \qquad (8)
```

For the inequality, take the independent membership prior at each fixed Alice word and include that word and her tape as further observations before discarding them. Equivalently, $`S^n`$ is independent of those data even given $`C,H`$, and the conditional word kernel depends on them only through $`C,H`$.

On each event as in (7), the conditional expectation $`n\mathbb E_{\mathbb P}[\ell\mid E]`$ is at least $`I_E(S^n;B\mid C,H)`$, since using another reference mixture adds a nonnegative divergence. Also $`I_E(S^n;C,H)=O(1)`$ by the header size, initial seed independence and the event flag. Thus

```math
 n\mathbb E_{\mathbb P}[\ell\mid E]
 \ge I_E(S^n;J)-O(1)
 \ge \mathcal R_E+I_E(X^n;J)-o(n).
 \qquad (9)
```

The second inequality uses $`I_E(X^n;J\mid S^n)=o(n)`$.

For any fixed positive $\delta$, the event $`\ell\lt r_*-\delta`$ must have vanishing probability under $\mathbb P$ by (7)–(9), hence also under $\mathbb Q$ by (5). By (8) and boundedness, the upper tail $`\ell\gt r_*+\delta`$ must now vanish under $\mathbb Q$ and therefore under $\mathbb P$. In particular $`\mathbb E_{\mathbb P}\ell\to r_*`$. Taking the full event in (9) yields

```math
 I_{\mathbb P}(X^n;J)=o(n).
 \qquad (10)
```

## An omitted short payload contradicts (10)

Under $\mathbb Q$, the two words are independent given $J$ because the first two message kernels factor. Put $`U_0=(I,J)`$. Membership and the sampled input are conditionally independent given $`U_0`$, the reply kernel uses the sampled input and $`U_0`$ alone, and the output kernel uses sampled membership, $`U_0`$ and reply. Indeed the remaining memberships are independent of the input and its reply given $J$. The iid input marginal and $`I_{\mathbb Q}(X^n;J)\le\log_2 L`$ give

```math
 \begin{aligned}
 nI_{\mathbb Q}(X_I;U_0)&\le\log_2 L,\\[0pt]
 nI_{\mathbb Q}(X_I;M\mid S_I,U_0)
 &\le I_{\mathbb Q}(X^n;M\mid J)+\log_2 L
 \le J_f+\log_2 L .
 \end{aligned}
```

Here the first inequality in the second line uses subadditivity after the reply. The remaining membership word is independent of the input and reply given $J$, so the block reply cost can equally be conditioned on membership, where the receiver comparison applies.

Replace the sampled input by its independent marginal $`P_X`$ given $`S_I,U_0`$ and retain both kernels. This costs vanishing TV, so the triple still tends to the independent-input target and the scaled forward budget remains $`f+o(1)`$. As in [the short-mark bound](i20-timing-received.md#forward-information-forces-a-mark), at a context $`U_0`$ set the mark probability equal to the information in the reply about a hypothetical uniform short payload divided by $m$. The mark uses only $`I,J`$ and a fresh coin. Its miss probability on requests tends to zero since the requested short answer is recovered with vanishing error. Its information cost on nonrequested shorts is the same function of context because the reply kernel does not see membership. The long requested report requires $`tN-o(1)`$ bits on that cell by the limiting reveal probability, the vanishing wrong-reveal probability and the independence of payload and context. Therefore every limiting nonrequest mark probability $q$ obeys

```math
 m[u+(1-u)(1+b)+uq]/2\le f,\qquad
 q\le b+(c+6/m)/u\lt0.903 .
```

Thus the omission event $O$ of mark zero has positive limiting inferior probability under $\mathbb Q$ and $`\mathbb Q(O,S_I=1)\to0`$. Both statements transfer to $\mathbb P$ by (5), since this same mark depends only on the record, index and independent coin.

Under $\mathbb P$, the Alice input remains iid. Consequently $`nI_{\mathbb P}(X_I;U_0)\le I_{\mathbb P}(X^n;J)=o(n)`$. Also $`I_{\mathbb P}(X_I;U_0\mid S_I)=o(1)`$ by the first line of (6) or by dropping the histories there. Writing $`A_I`$ for the sampled short indicator, Pinsker and the limiting input law give simultaneously

```math
 \begin{aligned}
 \mathbb P(A_I=1,O)&=u\,\mathbb P(O)+o(1),\\[0pt]
 \mathbb P(A_I=1,O)&=g\,\mathbb P(O)+o(1).
 \end{aligned}
```

The second equality uses the vanishing request mass of $O$. Since $`u\lt g`$, this is impossible. This proves the boundary separation.

## Checks and limits

[Lean](i20-timing-receivedheader.lean) checks the event saturation arithmetic, two-tail estimate, independent mark ceiling and final detection inequality. Each declaration reports only propext, Classical.choice and Quot.sound at trust zero. [Python](i20-timing-receivedheader.py) replays the 187-rectangle bound from [the header check](i20-check-header.py), verifies the strict interior comparisons by integer powers and tests 32 conditional local prices after exact balancing. The finite laws use rational masses with numerical divergence diagnostics. The rescue calculation is also checked for a fixed small branch probability.

```sh
p="$PWD/metrics/information-dec20/i20-timing-receivedheader"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

All information, coding, convexity and asymptotic arguments remain hand proofs. Independent review and literature priority are open. The result concerns this specific finite channel at the fixed forward cap, with a bounded number of **possible** initial header values. It leaves a general boundary characterization and models with unbounded header alphabet but bounded entropy open.
