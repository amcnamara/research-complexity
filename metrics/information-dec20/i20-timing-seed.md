# Optimal erasure traffic requires the entropy of the requested flags in shared bits

TIMING · `i20-timing-seed` · 20 December 2026 · starting revision `83eb98afd`

**At every point of the unrestricted erasure traffic boundary, the sharp external seed rate is $`\rho H(t)`$ bits per input site.** Here $\rho$ is the requested fraction and $t$ the reveal probability. Two messages suffice. The lower bound permits private tapes and arbitrarily many finite rounds. Fixed positive TV error below one gives no discount on this fixed seed length.

For half the sites requested and half the requested bits erased, the minimum sum of the two wire rates is about 0.422599. Retaining that traffic requires another **0.5 shared bits per site**. Thus charging seed and both words at that point gives 0.922599. This is a price for keeping the wire optimum. Jointly minimizing all three resources is a different question.

## Model, boundary and previous results

Use [the interactive model](i20-timing-interact.md#result-and-charges) at `14126a207`. Alice has a bit word $`x^n`$ and Bob a membership vector $`s^n`$ of weight $l$, where $`l/n\to\rho\in(0,1)`$. There are no side observations. Each requested bit must be output correctly with probability $`t\in(0,1]`$ and as a blank otherwise, independently across the request. Unrequested sites use a fixed dummy. For every word pair require TV at most fixed $`\varepsilon\in(0,1)`$ from the joint target after averaging the coins. No mask is given externally. The indicator of a reveal is read directly from Bob's output.

Allow independent private tapes for free. The only shared randomness is an input-independent seed $C$ of at most $`b_0`$ fair bits. Charge forward and reverse path bounds $`b_f,b_r`$ in a binary protocol tree with speaker and termination determined by the seed and path. Include every header and signal in these bounds. All logarithms are base two and $H$ denotes binary entropy.

The [unlimited seed erasure boundary](i20-timing-random.md#sharp-example-with-independent-erasures) at `f65278674`, valid also for interactive traffic by `14126a207`, is parameterized by $`0\le d\le t`$ as

```math
v=\rho t+(1-\rho)d,\qquad
f=v,\qquad r=H(v)-\rho H(t)-(1-\rho)H(d).
\qquad (1)
```

At $`b_f\le nf+o(n)`$, $`b_r\le nr+o(n)`$ we prove

```math
\liminf_{n\to\infty} b_0/n\ge\rho H(t),
\qquad b_0=n\rho H(t)+o(n)\ \text{is sufficient}.
\qquad (2)
```

In particular when $`0\lt t\lt1`$ the total-optimal point is the unique solution in (1) of $`d=v/(2-v)`$. At $`t=\rho=1/2`$ it gives $`v=(7-\sqrt{17})/8`$ and $`r\simeq0.062987`$. At $`t=1`$ the optimum has $`v=\min(1,2\rho)`$ by the [deterministic covering formula](i20-timing-hint.md#tradeoff) at `515e412c2`. Every identity point in (1) admits zero seed by deterministic covering and raw transmission inside the covering block. The all-blank case costs zero as well.

[Yassaee, Gohari and Aref, v2, Theorem 1, inequalities (3)](https://arxiv.org/pdf/1203.3217v2#page=3) treat a prescribed iid joint source, a fixed number of messages and vanishing error. In their two-turn notation take the first sender to be Bob with input $S$, the other input $X$ an independent uniform bit. Only Bob has a nonconstant output $Z$. Take the first auxiliary to be a flag $D$ of probability $t$ on requests and $d$ otherwise, the second $M$ the payload when flagged and a constant otherwise. Their additional terms in the seed-plus-reverse and total inequalities are

```math
I(D;Z\mid S,X)=I(D,M;Z\mid S,X)=\rho H(t).
```

This gives the same seed requirement for that choice of auxiliaries. To force the price for every protocol here, we show that at tight traffic the actual output flags are nearly determined by the two inputs and the transcript including the seed. The coding step also needs uniform accuracy at every fixed request and input.

## Lower bound by predicting the actual reveals

Assume $`0\lt t\lt1`$. Test independent uniform inputs and uniform requests of weight $l$. Lift the overlap between the actual and ideal $`(X^n,S^n,Z^n)`$ marginal laws by the actual conditional record and normalize to a probability $Q$. The retained mass $\alpha$ is at least $`1-\varepsilon`$. With $`a=\log_2(1/\alpha)=O(1)`$, the divergence of $Q$ from the protocol law and of its tested marginal from the ideal law are both at most $a$. In particular there are no incorrect revealed values under $Q$.

Write $`\Pi=(C,T)`$ for the seed and interactive path. Use an independent uniform coordinate $I$, sampled letters $`X,S,Z`$ and $`U=(I,\Pi,X_{\lt I})`$. The [rectangle and entropy estimates](i20-timing-interact.md#the-transcript-before-and-after-conditioning) give, under $Q$,

```math
\begin{aligned}
nI(X;S,Z\mid U)&\le a,\\[0pt]
n(1-H(X\mid U))&=n-H(X^n\mid\Pi)\le b_f+a,\\[0pt]
nI(S;U)&\le nH(l/n)-H(S^n\mid X^n,\Pi)
\le b_r+a+\log_2(n+1).
\end{aligned}
\qquad (3)
```

Indeed before the tilt, conditional on a path and seed the two parties' input and tape pairs are independent. The tilt permits at most $a$ bits of conditional dependence, and expanding in input order gives the first line. For the next two lines, given one receiver's input, tape and seed, the other input's original uniform entropy drops by at most $a$ under the tilt before the transcript is charged. Contracting forced outgoing turns leaves at most the number of possible incoming bit strings allowed by the path cap. The request entropy also uses $`\log_2\binom nl\ge nH(l/n)-\log_2(n+1)`$ and $`n H(S\mid U)\ge H(S^n\mid X^n,\Pi)`$.

Let $`L_i`$ indicate an actual reveal at site $i$, zero off the request, and let $`L=L_I`$. Under $Q$,

```math
\Pr(L=1\mid S=1)\to t,\qquad
H(L^n\mid X^n,S^n)\ge l H(t)-o(n).
\qquad (4)
```

For the first assertion the reveal count divided by $l$ concentrates at $t$ under the ideal law and $Q$ has bounded density relative to it. For the second, the conditional cross entropy against the ideal flag law is $`l H(t)+o(n)`$ by this mean convergence, and the conditional divergence is at most $a$ by data processing and the chain rule.

**A transcript predictor.** Set $`\eta=n^{-1/3}`$ and $`A=1`$ if one bit value has conditional probability at least $`1-\eta`$ given $U$, otherwise set $`A=0`$. On $`L=1,A=0`$, the posterior given $`U,S,Z`$ is a point mass and its divergence from the posterior given $U$ is at least $`-\log_2(1-\eta)`$. The first line of (3) makes this event have probability $`o(1)`$. Also

```math
\Pr(A=1)(1-H(\eta))\le 1-H(X\mid U),\qquad I(S;A)\le I(S;U).
```

Pass to any subsequential limits $`p,z`$ of the probabilities of $`A=1`$ conditional on membership one and zero respectively. Equations (3)–(4) imply

```math
p\ge t,\qquad \rho p+(1-\rho)z\le v,\qquad
I(S;A)\le r
\qquad (5)
```

where the last quantity now uses the limiting binary law. We claim $`p=t`$, $`z=d`$. First $`z\le d`$. If $`d\lt t`$, independently copy the predictor with probability $`\lambda=(t-d)/(p-z)`$, use constant one with probability $`b=d-\lambda z`$, and constant zero with the remaining probability. This is feasible since $`0\lt\lambda\le1`$, $`b\ge0`$ and $`b+\lambda=t+\lambda(1-p)\le1`$. The resulting bit has conditional probabilities $`t,d`$. Giving the independent lottery result as well can only increase information, so

```math
0\lt r\le\lambda I(S;A)\le\lambda r .
```

Thus $`\lambda=1`$, giving both equalities. If $`d=t`$, the cap $`r=0`$ makes $`p=z`$, and (5) again forces both. This includes the endpoint with sublinear reverse communication.

Consequently the predictor on requested sites has vanishing disagreement with the actual reveal, because the miss probability at a uniform site vanishes and the two mean probabilities agree in the limit. Given $`X^n,S^n,\Pi`$ one can form every coordinate predictor, including its required input prefix. By the entropy bound on the binary error vector and concavity,

```math
H(L^n\mid X^n,S^n,\Pi)\le nH(\Pr(L\ne SA))=o(n).
\qquad (6)
```

### Both traffic budgets are consumed by input information

The second and third lines of (3) are tight to $`o(n)`$ because the predictor has limiting mass $v$ and limiting membership information $r$. The joint input entropy under $Q$ is at least $`n+\log_2\binom nl-a`$ by divergence from the uniform pair law. Subtracting the conditional entropy bounds from (3) gives

```math
\begin{aligned}
I(X^n,S^n;\Pi)
&=H(X^n,S^n)-H(X^n\mid\Pi)-H(S^n\mid X^n,\Pi)\\[0pt]
&\ge n(v+r)-o(n).
\end{aligned}
```

Under $Q$, $`H(\Pi)\le b_0+b_f+b_r`$ by the seed alphabet and the number of leaves per seed. Hence (4) and (6) give

```math
lH(t)-o(n)
\le H(\Pi\mid X^n,S^n)+o(n)
\le b_0+o(n).
```

This accounts for input-independent private noise transmitted during the protocol as well. Private coins that stay local cannot conceal linear uncertainty about the output flags in (6). The entropy calculation uses the normalized overlap law, so fixed error does not multiply the seed alphabet bound by the success probability.

## Two messages with a fixed list for each seed

Take $`0\lt t\lt1`$ and $`0\le d\le t`$. Bob draws the number $k$ of requested reveals privately from $`\mathrm{Bin}(l,t)`$, reserving a dummy answer when $`|k-lt|\gt n^{2/3}`$. This has vanishing probability uniformly. Bob includes $k$ or the dummy signal in a logarithmic reverse header. Finite approximations of the count distribution with vanishing TV suffice. Set $`j=\lfloor(n-l)d\rfloor`$.

For each retained $k$ and each seed fix a list of masks, each with $`k+j`$ ones among $n$ sites. Bob sends the first index with exactly $k$ ones inside the request or a failure symbol. Alice knows the list by the seed and header and returns the input bits on the indicated mask in position order. Bob uses those inside his request and outputs blanks on the other requested sites. On failure use dummy outputs and fixed sends. Pad all words to common budgets.

To prove existence, choose each list entry independently and uniformly among masks of that weight. For a fixed request the hit probability and list length are

```math
P_k=\frac{\binom lk\binom{n-l}j}{\binom n{k+j}},\qquad
N_k=\lceil n^2/P_k\rceil .
```

Failure has probability at most $`e^{-n^2}`$ over the choice of a list. Given success the first hit restricted to the request is uniform over $`M_k=\binom lk`$ patterns by symmetry. Choose a power of two $D$ by rounding $`n^4\max_k M_k`$ up to the next power of two, and make independent lists for all $D$ seed values. For each fixed request, count and requested pattern, its frequency among the $D$ lists is a binomial count divided by $D$ with mean between $`(1-e^{-n^2})/M_k`$ and $`1/M_k`$. The expected count is at least $`n^4/2`$. Multiplicative Chernoff with relative error $`1/n`$ fails with probability at most $`2e^{-n^2/6}`$. There are at most $`(n+1)4^n`$ choices to test, so one deterministic collection works simultaneously for every request for large $n$. The total TV including failures vanishes by summing the pattern errors. Only $`\log_2 D`$ fresh shared bits are used. The fixed lists are parts of the protocol known in advance.

The uniform binomial entropy estimate $`\log_2\binom ab=aH(b/a)+O(\log(a+1))`$ gives, uniformly on retained counts,

```math
k+j=nv+o(n),\qquad
\log_2(N_k+1)=nr+o(n),\qquad
\log_2 D=lH(t)+o(n).
```

The header, integer rounding and padding fit the stated bounds, including when $`r=0`$. The ideal count followed by a uniform pattern gives exactly independent requested flags. This establishes the upper half of (2).

## Checks and scope

The [Lean checks](i20-timing-seed.lean) prove the ordering of the false-positive rates, the independent lottery construction, rigidity under the reverse cap and the final entropy accounting inequality given its premises. All four report propext, Classical.choice and Quot.sound at trust zero. The [Python checks](i20-timing-seed.py) use exact mask counts and three-trial first-hit laws for 23,954 cases through length nine. They check the lottery probabilities exactly and compare 6,825 membership information prices in floating point.

```sh
p="$PWD/metrics/information-dec20/i20-timing-seed"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The entropy, coding and limiting arguments are hand proofs. Independent verification and priority remain open. The external resource here is fixed shared seed length. No expected-length or general off-boundary seed tradeoff is claimed.
