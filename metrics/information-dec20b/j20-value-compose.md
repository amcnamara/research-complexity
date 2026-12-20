# One adaptive request across two experiments

**VALUE · j20-value-compose · 20 December 2026 · starting `50c4c5502`.** Yes. Even with distinct experiments and full joint redesign, choosing the second index from the first answer can raise the price from one strictly positive rate to another. We give the general two-word price and an example with all probabilities positive where

```math
0\lt R_{\rm fixed}\le 1/5000\lt1/3000\lt R_{\rm adaptive} . \qquad (1)
```

## Two words and one budget

For $`r=1,2`$ take finite state, observation and report alphabets $`\mathcal X_r,\mathcal Y_r,\mathcal V_r`$, observation rows $`A_{r,x}`$ and target rows $`C_{r,x}`$. Alice sees two arbitrary state words, each of length $n$. The two words need not agree or obey any joint law. Bob alone sees all observations, drawn independently at all positions in both experiments given the states. One advance message of $`b_n`$ bits can depend on both state words. Shared and private randomness is unlimited and initially independent. Bob prepares both report words before the first request. He can use the message and both observation words jointly.

The analyst asks for one position in word one and then one in word two. In the fixed version these positions are predetermined. In the adaptive version the second may be any function of the first answer. Indices with the same number in distinct words are allowed. Test TV of the whole transcript to the corresponding readings of independent ideal draws, worst over inputs and analysts after averaging protocol coins and observations. Other outputs are constant. Require limsup TV at most $e$ and $`b_n\le nR+o(n)`$. The rate denominator is $n$. Logs are binary. Deterministic analysts suffice by convexity. Their transcripts are determined by the two answers.

[`2a42d260a`](../information-dec20/i20-value-union.md) tests separate marginal errors on alternative full reports of one state word. Here a joint transcript can detect dependencies even if both marginals are exact. [`e5b8ddc8d` (2)](j20-value-adaptive-word.md) used one common channel on a single word. Two words permit different channels and a budget allocation that varies across branches.

## Exact price

For priors $`\pi_r`$ on the two state alphabets, a branch specifies two channels $`P_r`$. Each takes a state as input and draws a map $`F_r:\mathcal Y_r\to\mathcal V_r`$ independently of its observation given the state. Write

```math
D_r(v\mid x)=\Pr(F_r(Y_r)=v\mid X_r=x),\qquad
c_r(P_r)=I_{\pi_r}(X_r;F_r\mid Y_r).
```

For a branch lottery $`(w_j,P_{1j},P_{2j})`$, impose, for each first state $x$ and each family $`(z_a:a\in\mathcal V_1)`$ of second states,

```math
\frac12\sum_{a,b}\left|
\sum_j w_j D_{1j}(a\mid x)D_{2j}(b\mid z_a)
-C_{1,x}(a)C_{2,z_a}(b)
\right|\le e . \qquad (2)
```

For the fixed test impose this only for constant families. With $`d_r=|\mathcal X_r|`$ and $`s_r=|\mathcal V_r|`$, the exact price in either model is

```math
\boxed{\max_{\pi_1,\pi_2}\ \min_{\text{lotteries satisfying (2)}}
      \max_j\left(c_1(P_{1j})+c_2(P_{2j})\right)} . \qquad (3)
```

It suffices to use $`1+d_1s_1d_2s_2`$ branches. Only priors within individual experiments enter the formula. The converse will allow a completely joint protocol. In particular it does not assume a decomposition of its message into separate payloads.

**Upper bound.** Send both input types in logarithmically many bits. Use their lottery, drawing one branch by independent shared coins. For each side use [the type coding construction](j20-value-word.md#one-word-attaining-the-price) of `b15f44e97`, independently given this choice. With payload $`\lceil nc_r(P_{rj})+2n^{3/4}\rceil`$ bits the full map word is coupled to the ideal independent draw at Alice up to uniformly vanishing mismatch. The proof uses a bounded second moment of conditional surprisal averaged at the type, including small type frequencies. See the independent [race integral check](j20-check-word.md#direct-race-integral) at `a4079ddcb` and [Li and Anantharam v2, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5) for the related one-shot excess distortion problem. Both parties know the split from types and branch. Pad the concatenation to a single fixed cap from (3) plus the sublinear overhead and approximate the finite strategy lotteries by dyadic weights with vanishing TV. On the ideal pair of draws the transcript has exactly the mixed law in (2). Any path can be read after preparing the words, and coupling to both full words costs only the sum of the two disagreement probabilities.

### Lower bound for a joint encoder

Fix full-support priors and feed independent iid sources with these priors. Use bold letters for the pair of words of length $n, and $`G_r=\pi_r A_r`$ for the one-site joint laws. Pool all random tapes in $S$ and put $`J=(S,M)`$ with the message $M$. The tapes may be pooled as a finite choice of deterministic tables. Tilt the entire execution by conditioning on **both** empirical tables of state and answer, $`t_1,t_2`$. If the event has mass $a$, the tilted law $Q$ pays divergence $`nh=\log(1/a)`$. Entropies below use $Q$.

For side $r$ use $`J_r=(J,Y_{3-r}^n)`$. Before conditioning, given its own states the observation word on side $r$ is independent of $`J_r`$, and its answer word is determined by $`J_r,Y_r^n`$. Marginalizing the joint tilt thus gives

```math
D(Q_{X_r^n Y_r^n}\Vert G_r^{\otimes n})+
I(J_r;Y_r^n\mid X_r^n)+I(V_r^n;X_r^n\mid J_r,Y_r^n)\le nh .
```

Use the mixed history $`U_{ri}=(J_r,X_{r,\lt i},Y_{r,\gt i})`$, and $`U_r=(I,U_{rI})`$ with an independent uniform position $I$ on that side. Unindexed site variables are at this position. The one-site repair of [`b15f44e97` (4)](j20-value-word.md#condition-on-the-realized-table) applies to the preceding inequality. Specifically,

```math
D(Q_{X_r Y_r U_r V_r}\Vert
G_r Q_{U_r\mid X_r} Q_{V_r\mid U_r,Y_r})\le h .
```

The telescoping difference uses $`H(X_r^n\mid J_r)-H(Y_r^n\mid J_r)`$, replacing observations by states one at a time. The opposite observation word is in $`J_r`$ throughout. Adding all *same-side* past observations could invalidate the telescope. Compare [Tyagi and Watanabe v2, Theorem 4](https://arxiv.org/pdf/1805.04625v2#page=11) for a single source under excess distortion. Here no closeness to the ideal answer table is assumed on either side under this tilt.

By the root-density and entropy bounds of that repair, sampling a map from the legal decoder kernel gives a channel $`P_r`$ with

```math
\mathrm{TV}(t_r,\pi_r D_r)\le\sqrt h,\qquad
c_r(P_r)\le I_Q(X_r;U_r\mid Y_r)+6\sqrt{d_r h}.
```

Here $`\pi_r D_r`$ denotes the joint state-answer table. The crucial point is to bound the two information terms **together**. The independent tape before conditioning and the fixed message cap give

```math
D(Q_{\mathbf X\mathbf Y}\Vert G_1^{\otimes n}\otimes G_2^{\otimes n})
+ I(\mathbf X;J\mid\mathbf Y)\le nh+b_n .
```

Indeed the contribution with $S$ alone fits inside the tilt by the chain rule, and the message adds at most $`b_n`$. Drop the observation marginal divergence. What remains on the left is

```math
\sum_{r=1}^2 n\,\mathbb E_Q[-\log G_r(X_r\mid Y_r)]
      -H(\mathbf X\mid J,\mathbf Y).
```

Each cross entropy per site is at least $`H(X_r\mid Y_r)`$. For the subtracted term, use conditional subadditivity between words, then the chain rule inside each word and drop its past observations. This gives

```math
H(\mathbf X\mid J,\mathbf Y)
\le\sum_{r,i}H(X_{ri}\mid U_{ri},Y_{ri})
=n\sum_r H(X_r\mid U_r,Y_r).
```

Consequently the sum of the two repaired charges in this branch is at most

```math
b_n/n+h+6(\sqrt{d_1}+\sqrt{d_2})\sqrt h . \qquad (4)
```

This step would fail if we charged the entire common message a second time in the other word's repair.

### From branches to transcripts

Set $`h_n=(d_1s_1+d_2s_2+1)\log(n+1)/n`$. Use one branch per empirical pair with $`h\le h_n`$ and its original probability. Replace discarded mass, at most $`1/(n+1)`$, by a constant branch. For the adaptive test sample one uniform position on side one and independently a uniform injection of $`l=s_1`$ continuation nodes into side two. For the fixed test use $`l=1`$. Take $`n\ge l`$.

Conditional on the entire realized words, the sampled array of state and answer pairs has TV distance at most $`l(l-1)/(2n)`$ from the independent sample $`t_1\otimes t_2^{\otimes l}`$. This follows by coupling until the second-side sample repeats. Thus the actual array is within

```math
\frac{l(l-1)}{2n}+\frac1{n+1}+(1+l)\sqrt{h_n}
```

of the mixture of independent repaired samples in the branches of (4). The state marginal is precisely $`\pi_1\otimes\pi_2^{\otimes l}`$ at both endpoints. Condition on any assignment to these nodes at a cost of at most the reciprocal of its fixed positive probability in the TV estimate. Read just the requested entries. In the original protocol averaging over injections and compatible state words preserves its worst-input error. In the repaired array the branch weights are unchanged by the assignment, and the path law is exactly the one in (2). This yields (2) up to vanishing slack.

Preserve the mixed table at all fixed pairs of states and answers by Carathéodory. Each adaptive transcript entry selects an entry in this table, so the stated support bound suffices. Fill unused slots by copies. Pass to a subsequence at each fixed prior using compactness. At the limiting tolerance the feasible set is compact, independent of the priors and nonempty by drawing constant maps with the target row probabilities. Uniform continuity of the maximum branch charge therefore extends the price to all prior pairs, proving (3).

## Distinct positive experiments

All alphabets have symbols $`0,1,2`$. Use these two underlying target tables in order.

```math
B_1=\tfrac1{18}\begin{pmatrix}0&0&18\\[0pt]0&12&6\\[0pt]5&8&5\end{pmatrix},\qquad
B_2=\tfrac1{18}\begin{pmatrix}0&0&18\\[0pt]0&12&6\\[0pt]6&6&6\end{pmatrix}.
```

Their third rows have TV $`1/9`$. For the uniform ternary law $U$ take

```math
C_{r,x}=(1-\eta)B_{r,x}+\eta U,\qquad
A_{r,x}=(1-\beta)U+\beta\delta_x,\qquad
\eta=10^{-7},\quad\beta=10^{-12},\quad e=1/2-5\cdot10^{-6}.
```

Changing both ideal rows from the underlying tables costs at most $`2\eta`$ in transcript TV by coupling until the first changed answer.

### A fixed code with different branch kernels

Use the pair law from [`83fcc7d27`](../information-dec20/i20-value-adaptive.md#a-strict-example),

```math
Q=\tfrac1{18}\begin{pmatrix}0&0&1\\[0pt]0&1&3\\[0pt]1&3&9\end{pmatrix}.
```

Draw the pair once and copy its first entry throughout word one and its second throughout word two. This is legal with separate words. It could not be a mixture of two independent draws from the same branch distribution since $`Q(00)=0`$ but $`Q(02)\gt0`$. Its nine fixed distances to $`B_{1,x}\otimes B_{2,z}`$, multiplied by 108 in row order, are

```math
\begin{pmatrix}54&54&48\\[0pt]54&54&54\\[0pt]54&52&54\end{pmatrix}.
```

Its second marginal $`(1,4,13)/18`$ has maximum distance $`4/9`$ from the second table. Independently mark each site of word one with probability $`\alpha=1/10000`$ by public randomness. Send the marked states in order with two bits each. Reserve $`\lceil n\alpha+n^{3/4}\rceil`$ slots, pad and fall back on overflow, which both parties know and which has probability tending to zero by Chebyshev. At marked sites use fresh independent draws from their underlying first rows. All answers are stored before the requests. The worst fixed error excluding vanishing overflow is at most

```math
(1-\alpha)/2+4\alpha/9+2\eta\lt e .
```

This proves $`R_{\rm fixed}\le2\alpha`$. Here only the first word needs any payload in the upper bound.

### Tests against joint redesign

Adapt the disjoint classification tests from [`83fcc7d27`](../information-dec20/i20-value-adaptive.md). For a fixed test use one site of each word. For the adaptive test use a site of word one and two specified sites of word two. In the triple $`(x,y,z)`$ ask for the site of state $y$ if the first answer is one, and the site of state $z$ otherwise. The rule uses positions only. The last column below uses the underlying target laws.

| Test | States | Event identifying the class | Probability |
|---|---|---|---|
| Fixed | 00 | 22 | $1$ |
| Fixed | 10 | 12 | $`2/3`$ |
| Fixed | 01 | 21 | $`2/3`$ |
| Fixed | 22 | remainder | $`2/3`$ |
| Adaptive | 000 | 22 | $1$ |
| Adaptive | 101 | 12 or 21 | $`8/9`$ |
| Adaptive | 212 | remainder | $`2/3`$ |

For instance the last row contributes $`5/18+(8/18)(2/3)+(5/18)(1/3)=2/3`$. With uniform classes the mean ideal advantage over chance is at least $`a-2\eta`$, where $`a=1/2`$ for fixed and $`a=14/27`$ for adaptive.

Pack $`N=n`$ independent uniform classes in disjoint fixed groups or $`N=\lfloor n/2\rfloor`$ in disjoint adaptive groups. Fill unused inputs by constants. Write $`W_i`$ for a class and $`O_i`$ for the answer pair if its group is tested. Each hypothetical test uses the same stored words. With worst error $`e_n`$ the correct classification probability exceeds that of independent class and answer marginals by at least $`a-2\eta-e_n`$. Pinsker in bits with the weaker coefficient two, followed by class independence, gives

```math
2N[a-2\eta-e_n]_+^2
\le \sum_i I(W_i;O_i)
\le I(W^N;S,\mathbf Y,M)\le b_n+4n\beta .
```

Indeed reveal the independent flags of the truthful observation draws. At most $`\log_2 3`$ bits per truthful site are available in expectation, with $`2n`$ sites. No decomposition of the encoder or decoder was imposed. Taking limits proves

```math
R_{\rm fixed}\ge2(1/2-2\eta-e)^2-4\beta\gt0,\qquad
R_{\rm adaptive}\ge(14/27-2\eta-e)^2-4\beta\gt1/3000 .
```

The same separation holds with $`\eta=\beta=0`$. For deterministic target rows there is equality for every protocol, since the adaptive ideal transcript has probability one on one path and success is exactly matching the fixed pair on that path.

## Reproduction and scope

[Python](j20-value-compose.py) checks the code and classifiers exactly in both settings. It checks (4)'s shared information step numerically under 73 joint empirical tilts of 162 records. A parity message crosses both words, the two observation laws have different survival probabilities and every answer depends on the opposite observation word. [Lean](j20-value-compose.lean) verifies the scalar budget combination, lookup in a mixed table and numerical gap implications at trust zero with warnings as errors. The three lemmas use only `propext`, `Classical.choice` and `Quot.sound`. The information inequalities, empirical repair and coding are mathematical arguments, with independent review and priority open.

This result prices one index in each of two stored words with separate state inputs. No law is imposed on unrequested entries. Correlated observation noise between the two words could invalidate the conditional independence used to repair each side.
