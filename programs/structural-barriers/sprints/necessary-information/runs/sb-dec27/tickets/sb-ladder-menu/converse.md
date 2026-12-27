# How a late report forces reliable crossings

For the [assigned model](prediction.md) and [scale (2)](scale.md), let $T$ denote the maximum total number of reads over paths. We prove, uniformly in $n$,

```math
T/m\ge K/2-O(1). \qquad (5)
```

A crossing is the pair of horizontal edges from column $i$ to column $`i+1`$ on one ladder, for $`1\le i\lt B`$. A separate test of one site would not explain the cost of losing track of the common orientation of both rows.

## What can be read from the errors

Take a uniform input $X$. Put all coins apart from measurement noise into $W$, including a coupling of any reader tapes across the possible queries. Let $Y$ be the full vector of potential reader answers. Given $W$ this vector follows from the one report $C$ of at most $q$ bits, where $q$ is the budget in the assignment. All information quantities below use nats. With $`E=X\oplus Y`$ we have

```math
H(E)\ge H(E\mid W,C)=H(X\mid W,C)\ge(m-q)\ln2,\qquad
\mathbb E|E|\le m/3 .
```

Hence the divergence of $E$ from independent Bernoulli errors of parameter $`1/3`$ is at most $`m\eta\ln2`$, since the cross entropy is at most $`mH_2(1/3)\ln2`$. As in the [spaced-read bound](https://github.com/amcnamara/research-complexity/blob/602ea274c30fb539e845619ac0726abfa4938ed4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-spaced-reads/converse.md#how-much-freedom-the-report-leaves), project onto the top row of a uniform ladder. Entropy subadditivity across ladders and convexity in mixing them bound divergence from the product law there by $`2B\eta\ln2=O(1)`$.

For any suffix of $s$ columns at the right end, the reference probability of at least half errors on the top row of that suffix is at most $`e^{-s/18}`$ by Hoeffding. Projection onto this event of actual probability $p$ costs divergence at least $`ps/18-\ln2`$. Thus the probability averaged across ladders is $`O(1/s)`$. This step uses only the report. All later extra information is given to hypothetical estimators.

## A parity test with independent posterior signs

Reveal the upper left bits and every true rung parity. The remaining unknowns can be represented by the top horizontal parities, independent fair signs under this conditioning. Indeed these data determine the word bijectively. Each bottom horizontal reply can be adjusted using its two neighboring rungs to give another noisy copy of the same top parity. Now every horizontal read concerns one crossing and every other read has known noiseless answer.

Condition on that revealed information, the tapes and the complete first transcript. Call this history $Z$. The crossing signs remain independent with their separate posterior laws. At a fixed $Z$ the chosen second list $M$ is fixed. The second observations for different crossings are independent under this posterior mixture and are independent of the second observations with known truths. These facts follow by multiplying likelihoods at a fixed transcript, even though the selection of $M$ can use the whole first record.

Let $`g_{\ell i}`$ be the conditional expected final Bayes error for crossing $i$ on ladder $`\ell`$, given $Z$ and using both lists. The remaining uncertainty in a prefix is measured by

```math
P_{\ell i}=\sum_{j=1}^i g_{\ell j},\qquad s_i=B-i .
```

Additionally reveal the horizontal truths strictly after $i$ on this ladder. They are independent of the prefix given $Z$ and cannot help infer its parity. The top bit at column $`i+1`$ is exactly that parity up to the known left bit. At a final leaf, absolute posterior biases multiply for parity. Given $Z$, these absolute biases are functions of independent second batches and have means $`1-2g_{\ell j}`$. Thus the optimal conditional error for this bit averaged over the remaining replies and extra truths is

```math
\frac{1-\prod_{j\le i}(1-2g_{\ell j})}{2}
\ge \frac{1-e^{-2}}{2}\min(1,P_{\ell i}).
```

On the other hand every top-row answer in the suffix can vote for this bit by adjusting with the extra revealed parities. Its majority can fail only with at least half errors in that suffix. Consequently, writing $`\overline{\mathbb E}`$ for expectation including the uniform ladder,

```math
\overline{\mathbb E}\min(1,P_{\ell i})\le C_0/s_i . \qquad (6)
```

The minimum matters. Rare histories can leave many simultaneous crossing errors on a single ladder.

## Keeping the whole length in the bound

Use $`w_i=(s_i/B)^2`$. Discard the risk contribution at a crossing only on $`D_{\ell i}=\{P_{\ell i}\gt1\}`$. Write $`b_{\ell i}=g_{\ell i}{\bf1}_{D_{\ell i}^c}`$. Pathwise $`\sum_{j\le i}b_{\ell j}\le\min(1,P_{\ell i})`$, because the retained terms form an initial segment ending before overflow. With $`w_B=0`$, summation by parts and (6) give

```math
\begin{aligned}
\overline{\mathbb E}\sum_{i=1}^{B-1} w_i b_{\ell i}
&\le \sum_{i=1}^{B-1}(w_i-w_{i+1})C_0/s_i
\le 2C_0/B,\\[0pt]
\overline{\mathbb E}\sum_{i=1}^{B-1}{\bf1}_{D_{\ell i}}
&\le C_0\sum_{s=1}^{B-1}1/s=O(\ln B).
\end{aligned}
\qquad (7)
```

Thus the retained weighted risk per crossing is of order at most $`B^{-2}`$ on average. We still have to charge overflow. The weight loss will cost only $`\sum_{i\lt B}\ln(1/w_i)\le2B`$, by integrating $`-\ln x`$ on the unit interval.

## Paying for the selection of a second list

Fix $`W`$ and suppress the ladder and crossing subscripts for one test. Let $k$ be the first count on this crossing, $`J=J(M)`$ the second count, $`w=w_i`$, $`G=\mathbb E[b_{\ell i}\mid W]`$ and $`\delta=\Pr(D_{\ell i}\mid W)`$. In this step probabilities and expectations are at the fixed tape. Let $V$ be the absolute first score, the magnitude of the difference of the two adjusted vote counts. It is also the absolute sum of the first noise signs at the crossing. When $`k\lt K`$ put $`E_*={\bf1}_{\{V=v\}}`$ with $v$ from (4). Otherwise set $`E_*=0`$. Denote its information with the selected list at this tape by $I$.

The indicators at all crossings are independent at the fixed tape, since the first reads are fixed and use disjoint noise signs. Hence by entropy subadditivity conditional on the list,

```math
\sum_{\ell,i} I_{\ell i}
\le I((E_{*,\ell i})_{\ell,i};M)
\le H(M)\le mR\ln2. \qquad (8)
```

This does not impose independence after the choice. Arbitrary many-to-one covers are allowed. We claim the following extension of the [square site inequality](https://github.com/amcnamara/research-complexity/blob/0257b263b3d20640402f86dcdaf5fa6d5c2a42c7/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-menu/converse.md#the-price-of-selecting-where-to-spend), with an absolute $C_1$,

```math
K\le k+\mathbb E J+
C_1\left(1+\ln(1/w)+\frac{wG}{\eta^2}+\frac{I}{R}
                     +\frac{\delta\ln L}{R}\right). \qquad (9)
```

### Proof of (9)

We need only $`k\lt K`$ with $`\mathbb E J\lt\Delta=K-k`$. If $`\delta\ge p_k/24`$, (4) shows the last term alone dominates a constant times $`3^{0.05\Delta}`$. Otherwise fewer than $`1/24`$ of the score event can be lost to overflow, irrespective of dependence.

Given $Z$ on the score event, the odds on the preferred truth are $`3^v`$. If $`J\le v`$, even unanimous contrary votes cannot reverse the choice strictly. Keeping it is Bayes optimal, so $`g_{\ell i}=1/(1+3^v)`$. For every $J$ we also have

```math
g_{\ell i}\ge c_1\,3^{-v-cJ}/\sqrt{1+J}.
```

Indeed, with conditional probability at least a constant times $`3^{-cJ}/\sqrt{1+J}`$ the new score alone has absolute value at most one under either truth by (1). The terminal absolute score there is at most $`v+1`$.

For an event $A$ defined by a threshold on $J$, write $`q_A=\Pr(A)`$ and $`u_A=\Pr(A\mid E_*=1)`$. Data processing followed by retaining only the positive indicator term in the conditional divergence gives $`I\ge p_k D_{\mathrm{Ber}}(u_A\Vert q_A)`$, where the divergence is binary in nats.

* For $`\Delta\le\sqrt L`$ take $`A=\{J\gt v\}`$. Since $`v\sim3L/2`$ uniformly here, $`q_A=O(1/\sqrt L)`$ by Markov. If $`u_A\ge1/2`$, the divergence is at least $`\tfrac12\ln(1/q_A)-\ln2=\Omega(\ln L)`$. Thus $`I/R\gtrsim3^{0.05\Delta}`$ by (4). Otherwise at least $`1/2-1/24`$ of the score event remains outside $A$ and overflow. The unchanged decision gives $`G/\eta^2\gtrsim3^{0.22\Delta}`$.
* For $`\Delta\gt\sqrt L`$ take $`A=\{J\gt6\Delta/5\}`$, so $`q_A\lt5/6`$. If $`u_A\ge11/12`$, the divergence is bounded below by a positive constant and $`I/R\gtrsim3^{0.05\Delta}/\ln L`$. Otherwise at least $`1/24`$ of the score event remains outside $A$ and overflow. The universal bound for $`g_{\ell i}`$ yields $`G/\eta^2\gtrsim 3^{(0.22-6c/5)\Delta}/\sqrt{1+6\Delta/5}`$.

Thus one of $`I/R`$, $`\delta\ln L/R`$ or $`G/\eta^2`$ is at least an absolute positive constant times $`3^{0.04\Delta}`$ for all sufficiently large $L$. In the large range the exponential absorbs the polynomial or log divisor. For the last alternative take logs and use $`\ln(G/\eta^2)=\ln(1/w)+\ln(wG/\eta^2)\le\ln(1/w)+wG/\eta^2`$. The other alternatives directly pay for $`\Delta`$. This proves (9).

### Summing

Sum over all $`n(B-1)`$ crossings and average over tapes. The weighted term in (9) totals $`O(n/(B\eta^2))=O(nB)`$ by (7). The overflow term is $`O(n\ln B\ln L/R)=o(nB)`$. The list term is $`O(m)`$ by (8), and the two deterministic terms also total $`O(m)`$. Every horizontal read counts exactly once. Rungs and corner reads are charged in the total. Therefore

```math
T\ge n(B-1)K-O(m),
```

which gives (5) since $`K/B=o(1)`$. The argument would also permit the same budget on average conditional entropy of the list in bits and would lower bound expected reads on a uniform input.
