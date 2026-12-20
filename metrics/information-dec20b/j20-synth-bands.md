# Two logarithms for prescribed dyadic membership signals

SYNTH · `j20-synth-bands` · 20 December 2026 · for TIMING `j20-timing-inclusion`

**Knowing only the raw information caps in (4) of [the scale comparison](j20-timing-inclusion-scales.md) at `ad90c5c00` cannot save a logarithm by nesting the labels.** Even one arbitrary message with shared randomness needs the squared logarithm to recover these particular signals, allowing a different decoder in each band. There is no lower bound here on supplying the requested reports after changing the signals.

## A degraded chain inside the bands

Take $`J\ge2`$, $`t=2^{-J}`$, fair membership $S$ and, for $`1\le j\le J`$, put

```math
 b_j=2^{-j},\qquad q_j=2b_j/3,\qquad w_j=t/b_j.
```

Alice's binary observation $`X_j`$ is a symmetric noisy copy of $S$ with crossover $`q_j`$. Its conditional rows have overlap $`2q_j=4b_j/3`$, strictly inside the designated band. Put $`X_{J+1}=S`$ and $`q_{J+1}=0`$. Generate in descending order by independent flips of probability $`(q_j-q_{j+1})/(1-2q_{j+1})`$, giving the same marginal trials. The signal $`U_j`$ reveals $S$ with independent probability $`w_j`$ and gives a blank otherwise. Use bits and binary entropy $h$. Then

```math
 I(S;U_j)=t/b_j,\qquad I(S;U_j\mid X_j)=w_j h(q_j).
```

At an erasure observation with erasure probability $`b_j`$, the conditional price would be exactly $t$. At the symmetric observation above it exceeds $t$ by an unbounded factor as $j$ increases. For a fixed experiment at that prior the conditional cap before minimax is stronger than the raw cap after the minimax step. Here $t$ parametrizes that raw bound. It need not equal the optimized price of any one channel.

## Exact minimum for nested domination at these trials

Let $`T_j`$ denote all the information in a prefix of a signal drawn from $S$ independently of the observations given $S$, starting at a constant $`T_0`$. Require $`T_j`$ to Blackwell dominate $`U_j`$, meaning that a random postprocessing independent of membership can recover the two rows of $`U_j`$. The [posterior order argument](j20-timing-inclusion-base.md#selecting-the-two-tails) at `fc5117ec5` permits precisely this comparison. For binary membership an increase in posterior convex order gives such a postprocessing by [Leskelä and Vihola, v1, Theorem 3(ii)](https://arxiv.org/pdf/1404.0999v1#page=2). Couple the coarser posterior to the finer one with the former equal to the conditional mean of the latter, then draw the coarse label conditional on its posterior. Only the postprocessing property is needed below.

With $`A_j(T)=I(S;T\mid X_j)`$ we have $`A_j(T)-A_{j+1}(T)=I(T;X_{j+1}\mid X_j)`$ by degradation. Hence

```math
\begin{aligned}
 \sum_{j=1}^J I(S;T_j\mid X_j,T_{j-1})
 &=\sum_{j=1}^J [A_j(T_j)-A_j(T_{j-1})]\\[0pt]
 &=\sum_{j=1}^J I(T_j;X_{j+1}\mid X_j)
 \ \ge\ \sum_{j=1}^J w_j[h(q_j)-h(q_{j+1})]=:L_J . \qquad (1)
\end{aligned}
```

The inequality is conditional data processing and independent thinning. Equality holds by sharing a uniform reveal time, revealing at threshold $`w_j`$ and retaining earlier records. Given a reveal the state is known, and in its absence the prefix is constant. A supremum charge per layer over all intended decoder priors is at least its displayed charge.

Since $`h'(q_j)=\log_2((1-q_j)/q_j)\ge j`$ and $`q_j-q_{j+1}\ge b_j/3`$, concavity gives

```math
 tJ(J+1)/6\le L_J\le \sum_{j=1}^J w_j h(q_j)
 \le (2t/3)\sum_{j=1}^J (j+3). \qquad (2)
```

The upper estimate uses $`h(q)\le q(\log_2(1/q)+2)`$. Even binary **output** labels suffice for half the lower bound. Merge the blank and revealed zero. Their raw cost cannot increase. In $`I(U_j;X_{j+1}\mid X_j)`$ for the merged label, keep just the conditional divergence contribution from output one. It is $`w_j/2`$ times the mean divergence of the next observation given the current one and $`S=1`$ from that given the current one. By bit symmetry this divergence averaged over the current observation given $`S=1`$ equals $`h(q_j)-h(q_{j+1})`$.

## One common Bob word, separate decoders

Fix $J$ before the word limit. At even length $n$ let $`S^n`$ be uniform of weight $`n/2`$ and use the product observation chain conditional on it. Let $M$ be any message drawn from the request and independent coins, including a public seed $C$. Let $`B=(C,M)`$. Trial $j$ can use its own decoder and independent coins, returning $`V_j^n`$ from $`B,X_j^n`$. Require limiting inferior overlap at least $`\beta\gt0`$ in each trial between the actual $`(S^n,X_j^n,V_j^n)`$ and the law with the same request and observation and product $`U_j`$ given the request. Then

```math
 \liminf_{n\to\infty} n^{-1} I(S^n;M\mid C)
 \ \ge\ \beta L_J . \qquad (3)
```

In particular the worst-path bit price is at least this much, allowing a sublinear length description. Couple the trials by degradation. The chain rule gives

```math
 I(S^n;M\mid C)\ge I(S^n;B\mid X_1^n)
 =\sum_{j=1}^J I(B;X_{j+1}^n\mid X_j^n).
```

Within summand $j$, write $`X=X_j`$, $`Y=X_{j+1}`$, $`V=V_j`$. By processing $B$ given $`X^n`$ we can keep $`V^n`$. Retain the pointwise overlap with an independent randomized test of $`(S^n,X^n,V^n)`$ only, with success probability $`\gamma_j`$ the overlap. Write $Q$ for this trial's conditional law given retention. Appending that flag costs at most one bit, so

```math
 I(B;Y^n\mid X^n)\ge \gamma_j I_Q(V^n;Y^n\mid X^n)-1 .
```

No simultaneous success event is required. The conditional kernel of $`Y^n`$ given the triple is still the product bridge given $`S^n,X^n`$, because the decoder never saw $`Y^n`$ and neither did the test. Let $P$ be the one-site target on $`(S,X,Y,U_j)`$. Thus $Q$ on the four words is dominated by $`P^{\otimes n}`$ times $`(n+1)/\gamma_j`$, since the fair binomial central atom is at least $`1/(n+1)`$. Its divergence to this product is $`O(\log n)`$. For a uniform independent site $I$, subadditivity and convexity therefore give $`D(Q_I\Vert P)=o(1)`$ where $`Q_I`$ is the averaged one-site law. Also

```math
 \begin{aligned}
 H_Q(Y^n\mid X^n)&\ge n\mathbb E_{Q_I}[-\log_2 P(Y\mid X)]-O(\log n)
 =nH_P(Y\mid X)-o(n),\\[0pt]
 H_Q(Y^n\mid X^n,V^n)&\le nH_{Q_I}(Y\mid X,V)
 =nH_P(Y\mid X,U_j)+o(n).
 \end{aligned}
```

The first line uses the conditional divergence bound and bounded cross entropy on the fixed support. The second uses conditioning and concavity. Summation proves (3). For unit asymptotic success even convergence of the averaged $`(S,X,V)`$ site law in each trial suffices. Omit retention, use the original fixed-weight observation law for the first entropy and the same bridge for the second.

### Interface and controls

At the displayed symmetric trials the unit-success lower price is attainable. Use public independent reveal times by site. At level $j$ bin only the newly revealed membership bits at rate $`(w_j-w_{j-1})h(q_j)`$ per original site plus slack, taking $`w_0=0`$. A decoder from any later level $`k\ge j`$ has at most crossover $`q_j`$. For fixed positive slack the number of new sites concentrates about $`n(w_j-w_{j-1})`$, and the number of errors there concentrates at most at the level-$j$ mean up to arbitrarily small linear slack. Bin by an independent public uniformly random assignment. The candidate ball about the observed substring with relative radius $`q_j+\delta`$ has size at most $`2^{m h(q_j+\delta)}`$ at length $m$ for small $`\delta\gt0`$. The collision probability vanishes by choosing the two slacks inside the rate margin. Pad the labels and use one reverse word. Summation gives $`L_J`$ by parts. This achievability tests just the designated trials.

For the full bands the [separate-label construction](j20-timing-inclusion-scales.md#one-word-per-direction) already gives the matching order for these signals by (4) there. Conversely the lower bound applies to its interface even allowing an arbitrary common encoding of the labels. In each trial the empirical row overlap is in the interior of the designated band with probability tending to one. A consistent sublinear pilot selects that band with the same guarantee. Simulating a dominating prefix and garbling at Alice, or jointly decoding the chosen prescribed signal, supplies the marginal test in (3). Any necessary sample header is included in $M$. Agreement on the report alone need not supply that test. Even a constant report channel can be paired with these signals and constant continuations, while its optimal reverse price is zero.

[Tian and Diggavi, v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) characterize cumulative charges under prescribed expected distortion on a memoryless degraded chain. The [local degraded-chain converse](../information-dec20/i20-timing-constant.md) derives a required mark from a payload test. We instead prescribe the signal and test its whole-word distribution at fixed weight. The trialwise overlap and bridge calculation above supply the transfer directly. This leaves open changing the minimax witnesses using additional forward constraints, and the general receiver-to-wire inclusion.

TIMING proposed isolating endpoint posteriors and accepted this obstruction to compressing the fixed raw witnesses. The distinction from a conditional cap on every tested prior is essential. This is recipient uptake. Priority and independent verification remain open.

## Reproduction

[Python](j20-synth-bands.py) evaluates entropies numerically from exact rational laws at 528 dyadic tests and checks the bridge on 24,576 fixed-weight atoms with retention mass $`35/96`$. [Lean](j20-synth-bands.lean) checks the telescope, increment arithmetic, sum and binary flag charge at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The information inequalities and coding proof are handwritten.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-bands"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
