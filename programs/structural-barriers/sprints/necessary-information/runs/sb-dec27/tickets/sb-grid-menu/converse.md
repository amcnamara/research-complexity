# Converse for any menu of second lists

Use the [model](prediction.md) and [thresholds](scale.md). If $M$ denotes the selected list including length or stop, $W$ all tapes apart from measurement noise and $T$ the maximum total reads, we prove

```math
\frac{2T}{m}\ge K-O(1) . \qquad (6)
```

In fact the argument uses only $`H(M\mid W)\le mR\ln2`$ under a uniform word. Entropy and information below use nats. If there are extra independent coins, fix them as part of $W$. This can only restrict the available lists on any fixed public tape.

## What the one late report implies

Here is the [site argument](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/converse.md#the-site-test) with the information used below. Take a uniform word $X$. For all possible indices couple the reader coins in $W$ independently of $X$ and the noises. The answer vector $Y$ at the leaf $Z$ consisting of tapes and full transcript then takes at most $`2^q`$ values per tape, for the prescribed report cap $q$. Put $`D=|X\oplus Y|`$. We have $`\mathbb E D\le m/3`$. For each fixed answer vector the uniform expectation of $`2^{-D}`$ against it is $`(3/4)^m`$. Dropping the selection indicator for each vector, then using Jensen, gives

```math
\mathbb E\big[\ln\mathbb E(2^{-D}\mid Z)+(\ln2)\mathbb E(D\mid Z)\big]
\le q\ln2+m\ln(3/4)+(m/3)\ln2\le m\eta\ln2 .
```

Reveal the truths outside one checkerboard color. By concavity of the logarithm the corresponding averaged expression can only decrease. At the leaf the selected list is determined by the first replies and tapes. Each likelihood factor touches at most one unrevealed bit, so those bits are conditionally independent. Outside errors cancel, and each unrevealed site contributes, with $p$ its conditional error probability for the reported answer,

```math
\ln(1-p/2)+p\ln2\ge p(1-p)/8\ge \min(p,1-p)/16.
```

The first difference after subtracting the quadratic is concave with zero endpoints. The minimum equals the Bayes risk even if all other truths are revealed, by the factorization. Write $`G_i(w)`$ for the mean of that Bayes risk at site $i$ given $`W=w`$, averaging all other data. Applying this argument to both colors gives

```math
\mathbb E_W\sum_i G_i(W)\le32m\eta\ln2. \qquad (7)
```

These are hypothetical tests. No extra truths have to be delivered to the reader.

## The price of selecting where to spend

Fix a tape $w$ throughout this step. Let $`k_i`$ and $`J_i=J_i(M)`$ be the first and second counts touching $i$. Where $`k_i\lt K`$ use the score $v$ from (5) for $`k=k_i`$. Let $`E_i`$ be the indicator that the absolute first score of the incident reads is $v$. The score is the sum of correctness signs. Its absolute value is observable to the hypothetical estimator from the first history and the other truths. Indeed, adjusting neighbor replies by the known other endpoints gives noisy copies of one fair bit. Reversing the bit negates the sum. Nonincident reads have known noiseless answers in this test.

For $`k_i\ge K`$ take $`E_i=0`$. Within a color, the indicators are independent at fixed tape. Their definitions use disjoint sets of first noise signs, even if two edges have the same other endpoint. Write $`I_i(w)=I(E_i;M\mid W=w)`$. Independence, entropy subadditivity conditional on $M$ and the entropy bound for the list give

```math
\sum_{i\text{ in one color}} I_i(w)
\le I((E_i)_{i\text{ in that color}};M\mid W=w)
\le H(M\mid W=w). \qquad (8)
```

The events need not be independent **after** selection. Many different event patterns may use exactly the same list.

We claim that for an absolute $C$ and every site and tape,

```math
K\le k_i+\mathbb E[J_i\mid W=w]+C\left(\frac{G_i(w)}{\eta}+\frac{I_i(w)}{R}\right). \qquad (9)
```

Summing (9), using (7) and (8) for both colors and charging each read at most twice proves (6), uniformly in $n$. This step also bounds the expected cost under a uniform word.

## Proof of the site inequality

Drop the subscripts and fix $`k\lt K`$, $`\Delta=K-k`$. We may assume $`\mathbb E J\lt\Delta`$, since otherwise the cost already suffices. On $`E=1`$, the posterior odds at the first history including the other truths are $`3^v`$ in favor of the preferred value. The choice of second list is already known at this history. Write $g$ for expected final Bayes error conditional on the history. Two [last-batch facts](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/batch.md#what-a-short-second-list-cannot-repair) apply.

* If $`J\le v`$, even unanimous contrary votes can at most bring the odds down to one. Keeping the preferred decision is always optimal, including at ties. Thus $`g=1/(1+3^v)\ge3^{-v}/2`$.
* Always $`g\ge c_0\,3^{-v-cJ}/\sqrt{1+J}`$ for some absolute $`c_0\gt0`$. With probability at least a constant times $`3^{-cJ}/\sqrt{1+J}`$ the final batch alone has absolute score at most one under either truth, by its central binomial mass. The combined absolute score is then at most $`v+1`$. Nonincident second replies give no extra evidence.

Choose an event $A$ defined by a threshold on $J$. Put $`q_A=\Pr(A)`$ and $`u_A=\Pr(A\mid E=1)`$. Data processing to the indicator of $A$, followed by keeping just the term for $`E=1`$ in the conditional divergence, gives

```math
I_i(w)\ge p_k\,D_{\mathrm{Ber}}(u_A\Vert q_A).
\qquad (10)
```

Here $`D_{\mathrm{Ber}}`$ is the binary relative entropy in nats. This calculation explicitly allows false positives, including reads used for purposes elsewhere.

**Shortfall at most $`\sqrt L`$.** Take $`A=\{J\gt v\}`$. Here $`v\sim L/2`$ uniformly, so Markov gives $`q_A=O(1/\sqrt L)`$. If $`u_A\lt1/2`$, keeping the decision on the missed events and (5) give

```math
G_i(w)/\eta\ge p_k3^{-v}/(4\eta)\ge (b/4)3^{0.17\Delta}.
```

Otherwise $`D_{\mathrm{Ber}}(u_A\Vert q_A)\ge \tfrac12\ln(1/q_A)-\ln2=\Omega(\ln L)`$. Thus $`I_i(w)/R`$ is at least a positive constant times $`3^{0.08\Delta}`$ by (5). Either exponential times an absolute constant covers $`\Delta`$.

**Larger shortfall.** Take $`A=\{J\gt6\Delta/5\}`$. Then $`q_A\lt5/6`$. If $`u_A\ge11/12`$, the divergence is bounded below by a positive constant, giving $`I_i(w)/R\gtrsim 3^{0.08\Delta}/\ln L`$. Otherwise on a conditional fraction exceeding $`1/12`$ of the score event the second batch has at most $`6\Delta/5`$ reads. The second last-batch bound and (5) imply

```math
G_i(w)/\eta\gtrsim
\frac{3^{(0.17-6c/5)\Delta}}{\sqrt{1+6\Delta/5}} .
```

The exponent coefficient is positive. For $`\Delta\gt\sqrt L`$ both alternatives dominate $`\Delta`$ uniformly. This also covers a site that had no first reads. The two ranges prove (9) without equalizing the budgets or assuming a sparse selected list.
