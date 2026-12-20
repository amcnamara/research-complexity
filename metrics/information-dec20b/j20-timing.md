# Two-message rates have no common success-factor normalization

TIMING · `j20-timing` · 20 December 2026 · start `e27decdfb`

**At every fixed overlap $`0\lt\beta\lt1`$, some finite request channel has wire rates $`(r,f)`$ feasible at that overlap while receiver information rates $`(\beta r,\beta f)`$ are impossible at the very same overlap.** The channel may depend on $`\beta`$ and is then fixed for all lengths. This separates the regions even after accounting for a deliberate public failure switch. It leaves open the converse inclusion from receiver information to wire lengths divided by $`\beta`$.

The reason is that a lottery over first messages can cover each input pair on different outcomes. To lower bound the received information, split Bob's message price into increments before conditioning on success. Each increment then pays for its **own** accepted experiment. No common successful outcome is required, even at arbitrarily low overlap.

## Model and comparison

At length $n$, Bob has any binary request word $`s^n`$ of weight $`\lfloor n/2\rfloor`$ and Alice any input word $`x^n`$ over a fixed finite alphabet. Bob sends $B$, Alice replies with $M$, Bob alone reports $`Z^n`$. There is no preliminary header. The target is a product of a fixed finite channel on the requested sites with dummies elsewhere. Overlap is one minus maximum TV of the **whole report** over word pairs after averaging all coins. Require limiting inferior overlap at least $`\beta`$. The separations below allow strict overlap slack on the wire side.

Write $`\mathcal W_\beta`$ for the achievable pairs of upper rates per site in bits on every path, reverse then forward, including framing. Write $`\mathcal R_\beta`$ for the pairs bounding the respective limsups of $`J_r/n,J_f/n`$ with no length caps. With $`T=(B,M)`$, unlimited independent shared seed $C$ and independent private tapes $`R_A,R_B`$, these are [the fixed-input charges](../information-dec20/i20-timing-received.md#charge-and-experiment) of `5662ac4f7`,

```math
 \begin{aligned}
 J_r&=\max_{x^n}\sup_\nu I_\nu(S^n;T\mid C,R_A,X^n=x^n),\\[0pt]
 J_f&=\max_{s^n}\sup_\mu I_\mu(X^n;T\mid C,R_B,S^n=s^n).
 \end{aligned}
```

Priors range over all sender words independently of the coins. For any joint input law independent of those coins put $`J=(C,B)`$. By the order of moves,

```math
 J_r\ge I(S^n;J),\qquad J_f\ge I(X^n;M\mid S^n,J).
 \qquad (1)
```

Indeed $J$ comes from membership alone. At each fixed membership use its conditional input law to charge the reply. Conditional on membership and $J$, Bob's remaining tape is independent of the input and reply. Thus there is a report kernel from membership, $J$ and $M$. [The channel reduction](../information-dec20/i20-timing-compress.md#first-reduce-one-block-to-two-channels) at `3cdd23283` permits finite records with arbitrarily small changes in TV and information. Giving either party the other's full private strategy table could change these prices.

At vanishing TV, `3cdd23283` proves $`\mathcal W_1=\mathcal R_1`$. Activating a vanishing-error protocol with public probability $`\beta`$ and sending constants otherwise gives $`\beta\mathcal W_1\subseteq\mathcal R_\beta`$. [The transitive result](../information-dec20/i20-timing-interact.md#result-and-charges) at `14126a207` gives $`\mathcal R_\beta=\beta\mathcal W_\beta`$ for input-transitive channels. In particular a binary identity channel forces this scalar in any universal equality. Its minimum forward wire rate with unrestricted reverse is $`1/2`$ and the minimum forward receiver rate is $`\beta/2`$, also by guessing and the entropy bound for recovery errors on a uniform requested string. Here we prove

```math
 \beta\mathcal W_\beta\not\subseteq\mathcal R_\beta
 \quad\text{for some channel at each fixed }0\lt\beta\lt1 .
 \qquad (2)
```

[Braverman and Rao, v1, Theorem 2.3](https://arxiv.org/pdf/1106.3595v1#page=5) compare an internal information sum to amortized communication on a given distribution with separate copy errors. This problem has two suprema, one block TV test and a single first message across different input laws. [Tian and Diggavi, v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) price successive refinements for prescribed distortion at degraded observations. We use a degraded chain to derive a necessary mark from the **other direction's** information after separate selections. The [two likelihood thresholds](README.md#supervisor-check-of-what-fixed-error-compression-must-preserve) at `879eaed12` characterize wire overlap up to sublinear overhead. The present test excludes all receiver strategies at the scaled rates, including strategies with different first records.

## A bound for any finite chain

Use two labeled payload classes. A requested short input reveals its $m$ bits, and a requested long input reveals its $N$ bits with probability $t$, otherwise a blank. Take positive integer lengths $m,N$ and $`0\le t\le1`$. A fair membership bit $S$ starts a chain

```math
 S=V_{L+1}\longrightarrow V_L\longrightarrow\cdots\longrightarrow V_1 .
```

For $`1\le j\le L`$, each $`V_j`$ is binary with probabilities $`a_j,g_j\gt0`$ of one on requests and nonrequests respectively. For $`0\le d\le1`$ the mark $`K_d`$ includes all requests and includes a nonrequest with probability $d$, independently of the chain given $S$. Put $`F_j(d)=I(S;K_d\mid V_j)`$, so $`F_{L+1}=0`$.

For **any** $`0\lt\beta\le1`$, if $`(\beta r,\beta f)\in\mathcal R_\beta`$, then for each test $`2f\ge ma_j+Nt(1-a_j)`$ and

```math
 \begin{aligned}
 w_j&=\min\left\{1,\frac{2f-ma_j-Nt(1-a_j)}{m g_j}\right\},\\[0pt]
 r&\ge\sum_{j=1}^L [F_j(w_j)-F_{j+1}(w_j)] .
 \end{aligned}
 \qquad (3)
```

At vanishing error this recovers the chain bound of [`5662ac4f7`](../information-dec20/i20-timing-received.md#one-reverse-information-budget-covers-the-chain). The extension to fixed error needs to control a parity problem created by selection.

### Split the first price before selecting

Take uniform membership of the prescribed weight, with the above chain drawn independently by site given membership, independently of $J$ at fixed membership. Before any selection,

```math
 J_r\ge I(S^n;J)
 = I(V_1^n;J)+\sum_{j=1}^L I(V_{j+1}^n;J\mid V_j^n).
 \qquad (4)
```

Fix a summand, abbreviating the two words as $`D^n=V_{j+1}^n`$ and $`V^n=V_j^n`$. Flip each latent $V$ bit independently with probability $`0\lt\eta\lt1/2`$ to get actual short indicator $A$. Generate independent uniform payloads within type, forming $`X^n`$. Use the original protocol on this input. The small noise is held fixed until after the block limit.

Accept by retaining the pointwise overlap of the actual and ideal report laws at each fixed word pair. This uses just $`S^n,X^n,Z^n`$ and fresh randomness, comparing the coin-averaged report law with the target. Thin further to probability $`\beta_n`$ at each pair, where $`\beta_n`$ is the minimum of $`\beta`$ and worst-pair overlap, so $`\beta_n\to\beta`$. Let $P$ denote the original trial law and $Q$ its law conditioned on acceptance. Put $`d_*=\log_2(1/\beta_n)=O(1)`$. We work at large enough lengths that $`\beta_n\gt0`$.

The selected law has divergence at most $`d_*`$ from the trial, and its input, membership and report triple has the same bound against the ideal law. The latter reference can be changed to iid fair memberships at cost at most $`\log_2(n+1)`$ by the binomial mode bound. Thus the triple at a uniform independent site tends to the one-letter ideal by conditional divergence, subadditivity and convexity. The joint input and membership law is unchanged. Since acceptance does not use the latent chain given the words and report, and the report uses no latent information given the words, the marginal on membership, latent words and input also stays unchanged.

For any variables, appending one acceptance bit increases conditional mutual information on its observed side by at most one bit. Expanding with that bit first and dropping the discarded term gives

```math
 \begin{aligned}
 I_P(D^n;J\mid V^n)+1&\ge\beta_n I_Q(D^n;J\mid V^n),\\[0pt]
 J_f+1&\ge\beta_n I_Q(X^n;M\mid S^n,J).
 \end{aligned}
 \qquad (5)
```

Different summands in (4) can use different $Q$. The forward bound is used separately in each trial.

### A noisy observation protects the current coordinate

Write $I$ for a uniform independent index. For any record $W$ consisting of $J$ and fixed membership pins, use $`U=(I,W,V_{-I})`$, omitting the current latent bit. Under $Q$ the joint law of $`S_I,U,D_I,V_I`$ differs by $`o(1)`$ in TV from drawing $`S_I,U`$ as under $Q$ and then the original one-site chain pair given $`S_I`$. Here is why the other latent sites can all be included.

Conditional on $`S^n,J,X^n`$ the latent pairs under $Q$ are still drawn by the original product posterior. The kernel $`P(V_i\mid S_i,X_i)`$ has a common component of mass $`\delta=\eta`$ with law $`P(V_i\mid S_i)`$. Indeed the likelihood of the observed type given the latent type is at least $`\eta`$ while its probability given membership is at most one. The uniform payload cancels. This argument includes deterministic latent rows.

Fix $`S^n,J`$ and let $`P_i=P(X_i\mid S_i)`$. To draw the other latent bits, independently mark each position concealed with probability $`\delta`$. On concealed positions draw latent bits from the common component law, and elsewhere use the residual channel on the revealed inputs. Let $`\Gamma`$ be the set of revealed positions. For each $i$, conditional on concealment at $i$, the other latent bits have exactly their required joint law with $`X_i`$. By data processing their average conditional divergence for $`X_i`$ relative to $`P_i`$ is bounded by that using $`\Gamma,X_\Gamma`$ instead. For a fixed revealed set, the sum over concealed inputs is bounded by the joint divergence by conditional subadditivity. Thus at fixed membership and record,

```math
 \begin{aligned}
 \delta\sum_i \mathbb E_Q D_{\rm KL}(Q_{X_i\mid V_{-i}}\Vert P_i)
 &\le \mathbb E_\Gamma\sum_{i\notin\Gamma}
       \mathbb E_Q D_{\rm KL}(Q_{X_i\mid X_\Gamma}\Vert P_i)\\[0pt]
 &\le D_{\rm KL}(Q_{X^n}\Vert\textstyle\prod_i P_i).
 \end{aligned}
 \qquad (6)
```

Restoring conditioning on $`S^n,J`$ and averaging bounds the right side by $`d_*`$. Pins are known given membership. Draw the current latent pair from its posterior at the current letter. Replacing that letter by its original conditional draw costs at most $`\sqrt{d_*\ln(2)/(2n\delta)}`$ in mean TV by Pinsker. This proves the assertion about $U$. Without noise, an even-parity selection on independent fair letters would cost one bit and leave each letter determined by all others.

### The selected reply yields a mark

All quantities until the return to (5) use $Q$. Conditional on $`J,V^n`$ before selection, $`(X^n,M)`$ is independent of membership. Thus

```math
 I(S^n;X^n,M\mid J,V^n)\le d_* .
```

While some bit has conditional information above $`n^{-1/2}`$ about $`(X^n,M)`$ given the present record and $`V^n`$, append that membership bit to the record. By the chain rule the residual block information decreases by more than $`n^{-1/2}`$ each time. This chooses fixed indices, at most $`d_*\sqrt n`$ of them. Write $W$ for the resulting record including $J$. At the sampled site use $`U=(I,W,V_{-I})`$, $`T'=(U,V_I)`$ and $`L'=(M,X_{\lt I})`$. Suppress index $I$ on individual letters. We have

```math
 \begin{aligned}
 I(S;X,L'\mid T')&\le n^{-1/2},\\[0pt]
 I(X;Z\mid S,T',L')&\le 2d_*/n .
 \end{aligned}
 \qquad (7)
```

For the second bound first add all memberships to the observation $Z$. The sum of the membership terms is at most $`I(X^n;S^n\mid W,V^n,M)\le d_*`$ by the forward input chain. With memberships known, enlarge each output to the entire report. The sum is then at most $`I(X^n;Z^n\mid S^n,W,V^n,M)\le d_*`$, since before conditioning the decoder used only membership and the two-message record with the seed. This proves (7) without exposing Bob's tape.

Let $Y$ denote the sampled payload and let $`m_A`$ be its bit length. In the original law given $`S^n,W,V^n,A^n`$ the payloads are independent and uniform. In the selected law their joint entropy under that conditioning is at least $`n\mathbb E m_A-d_*`$ by divergence. Moreover $`V^n`$ is independent of the reply given $`S^n,J,X^n`$ even after selection, by the latent posterior property used in (6). Therefore

```math
 \begin{aligned}
 I(X^n;M\mid S^n,J)
 &\ge I(Y^n;M\mid S^n,W,V^n,A^n)\\[0pt]
 &\ge n[\mathbb E m_A-H(Y\mid A,S,T',L')]-d_* .
 \end{aligned}
 \qquad (8)
```

The last step expands the posterior entropy in input order and drops unused conditioning.

On requested long inputs the contribution inside the brackets tends in lower limit to at least $`(1-\bar a)Nt/2`$, where $`\bar a=(1-\eta)a_j+\eta(1-a_j)`$. Indeed (7) bounds the gain from adding $Z$ by $`o(1)`$ in the weighted entropy, even when split by type since type is a function of $X$. Then drop everything except type, membership and report. The sampled triple limit is the prescribed erasure channel. All individual letter alphabets are fixed.

Keep short inputs only when $`V=1`$. At $`U=u`$ define

```math
 z(u)=1-\frac{H(Y\mid U=u,V=1,A=1,L')}{m} .
```

Use zero on null cells. Draw a mark with this probability from $U$ alone. In (8), the weighted residual entropy on this short cell, separately at each membership value, can be computed up to $`o(1)`$ as if $S$ and $`(X,L')`$ were independent given $`T'`$. This follows from (7) by Pinsker and conditional entropy continuity on the fixed payload alphabet. For weighted entropies replace the payload by a dummy outside the cell and keep the cell indicator in the conditioning. At TV $u$ the continuity cost is at most $`h(u)+u\log_2|\mathcal Y|`$ for the enlarged alphabet by splitting off the common mass. The context size does not enter.

Under this replacement the conditional entropy at $`V=A=1`$ for a given $U$ is $`m(1-z(U))`$ on support. The probability of $`A=1`$ given $`T'`$ on $`V=1`$ differs in mean by $`o(1)`$ from $`1-\eta`$, by the divergence bound $`d_*`$ to the original product input conditional on $`W,V^n`$ and conditional subadditivity. Finally (6) decouples the current $V$ from $U$ given $S$. Consequently the weighted residual on each such cell is

```math
 \frac{m(1-\eta)}2
 \begin{cases}
 a_j(1-\mathbb E[z(U)\mid S=1]) & \text{on requests},\\[0pt]
 g_j(1-\mathbb E[z(U)\mid S=0]) & \text{on nonrequests}
 \end{cases}
 +o(1).
```

The first residual tends to zero by (7) and correct requested short reports, since the selected triple is supported on the ideal report support. Thus the mark misses a vanishing fraction of requests. For any limit $q$ of its nonrequest inclusion probability, (5) and (8) give

```math
 2f\ge m(1-\eta)(a_j+g_j q)+Nt(1-\bar a).
 \qquad (9)
```

### Return to the unselected first price

Appending the pins costs $`o(n)`$ bits. Before subtracting the entropy given $W$, the conditional entropy $`H_Q(D^n\mid V^n)`$ differs from $`nH_Q(D\mid V)`$ by at most $`\log_2(n+1)`$. Indeed the membership and latent law is unchanged. Its pair total correlation is at most that of the fixed-weight membership by sitewise generation, and every local pair has the same distribution. After conditioning on $W$ apply conditional subadditivity, retaining all other latent bits. By data processing with the randomized mark $K$,

```math
 I_Q(D^n;J\mid V^n)\ge nI_Q(D;U\mid V)-o(n)
 \ge nI_Q(D;K\mid V)-o(n).
```

By (6), along any subsequence with nonrequest probability tending to $q$, the mark has the limiting law of $`K_q`$ jointly with the original fair membership and latent pair. This yields $`I(D;K_q\mid V)=F_j(q)-F_{j+1}(q)`$ by the one-site Markov chain. Increasing $q$ only decreases this difference, since one can turn additional zeros into ones without knowing the membership.

Use (5) on this summand of (4). First let $n$ tend to infinity with $`\eta`$ fixed. The nonnegative $q$ in (9) is bounded above by the solution of its corresponding equality capped at one. Now let $`\eta`$ decrease to zero. Continuity gives the forward feasibility condition in (3) and the ceiling $`w_j`$ there. Each unselected summand divided by $n$ thus has lower limit at least $`\beta[F_j(w_j)-F_{j+1}(w_j)]`$. Adding the finitely many estimates proves (3).

## Consequences for the wire comparison

**Two tests.** Take [the half-overlap channel](../information-dec20/i20-timing-tolerance.md#model-and-channel) of `a4d53e6ad` checked at [`ab4cfc30a`](../information-dec20/i20-check-tolerance.md). It has $`m=100000`$, $`N=101800\cdot8192`$, $`t=1/8192`$. Its wire pair $`(0.955,51004)`$ achieves overlap at least $`1/2-o(1)`$. Take $`V_1=1`$ always and $`(a_2,g_2)=(1/1000,1/3)`$. At $`f=51004`$ the ceilings are $`0.02008`$ and $`0.006294`$. Formula (3) gives

```math
 r\ge F_1(0.02008)-F_2(0.02008)+F_2(0.006294)
 \gt 0.96126962 .
```

This holds for all positive overlaps at the corresponding scaled receiver budgets. For $`\beta`$ below half it gives (2) with strict wire overlap slack.

**Arbitrarily high overlap.** Choose $`k\ge3`$ with $`1-1/k\gt\beta`$. Use [the finite menu](../information-dec20/i20-timing-intersection.md#a-lottery-of-cheaper-first-messages) of `b221a52b3` checked at [`c43c15223`](../information-dec20/i20-check-intersection.md). Its choices are $`c=1/2`$, large integer $b$, $`m=b^3`$, $`N=b(1+b)m`$, $`t=1/b`$, $`f=3+(1+b+c)m/2`$. For a decreasing grid $`1=d_0\gt\cdots\gt d_L=c`$ take $`g_j=c/d_j`$ and $`a_j=g_j/b^2`$. Given membership first draw $`V_L`$ with the stated probabilities. For each smaller index $j$ thin the ones of $`V_{j+1}`$ independently with retention $`g_j/g_{j+1}`$. Formula (3) gives exactly the earlier vanishing-error lower bound (7) there, with $`w_j=\min\{1,d_j+1/b+6/(mg_j)\}`$.

For clarity the strict margin comes from the following operation in that construction. The full grid bound, first sending $b$ to infinity and then mesh to zero, tends to

```math
 \int_c^1\phi(u,1-c/u)\,du,\qquad
 \phi(u,y)=\tfrac y2\log_2(1+1/(uy)),\quad \phi(u,0)=0 .
```

The public lottery uses $k$ disjoint closed subintervals inside $`(c,1)`$. Each arm omits tests in one interval $`[p,q]`$ and sends nested marks with proposals using Alice's type observations. At most one arm can omit any word pair. By (9)–(11) there the limiting first-word saving for this arm is the integral over $`[p,q]`$ of $`\phi(u,1-c/u)-\phi(u,1-c/p)`$, strictly positive. Taking the grid sufficiently fine and then $b$ sufficiently large fixes one finite channel and wire rate $r$ strictly below (3) for all arms. That construction supplies a protocol with these two padded lengths and worst-pair overlap at least $`1-1/k-o(1)`$. This proves (2).

## Scope and replay

The new converse uses separate selections, the noisy observation estimate (6) and pins for the reply under those selections. The wire protocols are earlier results. This answers the equality question for a universal success scalar. For the distinct compression implication $`\mathcal R_\beta\subseteq\beta\mathcal W_\beta`$, one would still need a way to replace average charges by simultaneous path budgets without losing report overlap. The separate tests do not supply such a construction.

[Python](j20-timing.py) certifies the displayed two-test comparison by rational series bounds. It tests 4,094 pairs of disjoint acceptances and 765 noisy conditional divergence cases with rational laws and numerical entropies, including an even-parity control. [Lean](j20-timing.lean) checks the weighted concealment sum in (6), the separate flag accounting, the final payload rearrangement and a scalar gap. All four declarations report only propext, Classical.choice and Quot.sound at trust zero. The probabilistic reductions and limit argument are hand proofs. Independent checking and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
