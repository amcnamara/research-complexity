# A signed spread test on a dense set with high min-entropy on blocks

Let $`B\subseteq\{-1,1\}^N`$ have density at least $`2^{-Cm}`$, for a fixed constant $C$, with $`\log N=O(m^{1/3})`$. Assume every prescribed pattern on $h$ coordinates has probability at most $`2^{-0.9999h}`$ for uniform $`Y\in B`$. A demand prescribes a sign on each cell of some set $S$ with $`|S|\le m`$. Different demands may disagree. Write $`r=m^{0.999}`$.

**Claim.** For sufficiently large $m$, any law on demands satisfying

```math
\Pr[P\subseteq S]\le r^{-|P|}\quad\text{for every set of cells }P \qquad (1)
```

has a supported demand attained in $B$. In particular, if rows determine sets of requested cells obeying (1), some row realizes **every** pattern on its own set as the column varies in $B$. Otherwise prescribe a missing pattern per row. The claim applies to arbitrary probability weights. The ground set bound includes the $nm$ cells of the ticket.

This exponent exceeds the density range given by the ordinary spread lemma at this spread. It uses the extra projection bound on the **column** side. Aligning signs first could lose this property. We instead eliminate conflicts using a restriction of the demand law.

## The exposure experiment

Assume all demands are missing. Perform the weak observation in [the stability lemma](stability.md) once. Follow it by $`J=\lceil\log_2 m\rceil+1`$ rounds, each revealing independent cells on the remaining ground set with probability $`p=m^{-0.93}/J`$. A mark specifies the cell and its true value. Use the same $Y$ throughout. At each prefix the set of exposed cells is an independent sample of rate at most $`m^{-0.93}`$. The true posterior after a prefix is supported on the original assignments consistent with all marks.

With uniform initial input on the whole cube instead, the law of the unexposed cells conditional on the transcript is product with sign probabilities $`b_i(\sigma)=(1+\sigma\sqrt s W_i)/2\ge0.49`$ for large $m$. Averaged over true histories the posterior divergence from this product is at most $Cm$ by the chain rule.

Fix the history up to one round. Write $P_0$ for the true law of its next marks $w$. Define a comparison law $`\rho`$ by sampling the same way and independently replacing each reported value with probability $`\zeta=m^{-0.08}`$ by a fresh draw from its base $`b_i`$. For posterior divergence $d$ at the start of this round,

```math
D(P_0\Vert\rho)\le \frac{p\zeta}{1-p}d. \qquad (2)
```

This is [the restriction estimate](entropy.md) applied to the revealed indices. For a selected set $R$ and a subset $L$ of unreplaced reports the divergence on values from that mixture component is $`d_R-d_L`$ in marginal divergences. Average by convexity in the comparison law. The derivative of expected marginal divergence in the sampling rate is nondecreasing by supermodularity, also for unequal product biases. This gives (2).

By Pinsker and averaging, the mean total variation distance is $`O(m^{-0.005})`$. Thus under true histories and true reports we have $`P_0(w)\le 2\rho(w)`$ except with probability $`O(m^{-0.005})`$. Indeed the violating set costs at most twice the distance.

Under the comparison report law, look at the posterior on the **original** $Y$. The report is a degradation of the true marks on the same indices. By [stability](stability.md) and Markov, except with probability $`O(m^{-0.02})`$, the posterior chance that the undegraded transcript had more than $`m^{0.81}`$ remaining means above $0.2$ in absolute value is at most $0.01$. On such a report the number of remaining means above $0.25$ in absolute value under the comparison posterior is at most $`40m^{0.81}`$. Indeed each requires conditional probability at least $0.05$ of crossing $0.2$ before degradation, with at most $0.01$ coming from bad transcripts. Denote those exceptional cells by $E$. Transfer this good report event back to the actual experiment at the cost of the mean total variation distance.

For every signed set $T$ disjoint from the marked indices and $E$ we now have simultaneously

```math
\begin{aligned}
\frac{\rho(w\cup T)}{\rho(w)}
&=\left(\frac{p}{1-p}\right)^{|T|}
\mathbb E_\rho\left[
\prod_{i\in T}
\big((1-\zeta)1_{\{Y_i=T_i\}}+\zeta b_i(T_i)\big)
\ \middle|\ w\right]\\[0pt]
&\ge m^{-0.985|T|} .
\end{aligned} \qquad (3)
```

Indeed switch the specified cells from unmarked to marked in the conditional likelihood given the original $Y$. For the inequality use Jensen on the logarithm. Each prescribed sign has posterior mismatch probability at most $0.625$. The exponent per cell is at most $`0.93+0.625\cdot0.08+o(1)=0.98+o(1)`$. Independence of the posterior bits is unnecessary.

## Count the large remainders

At the start of a round the current family consists of signed sets on unexposed cells missing from the true posterior, with sizes at most $h$. Initially use the supported demands and $h=m$. Given $w$, ignore for this round every set meeting any marked cell. For each remaining set $S$ choose a smallest $`T\subseteq S`$ such that $`w\cup T`$ contains a current member with its signs. Such a $T$ exists since $S$ qualifies. It is nonempty since $w$ comes from the true posterior. It is also a missing pattern for the next posterior. Keep all distinct remainders of size at most $`\lfloor h/2\rfloor`$ as the next family and use this new rank. Record all larger distinct remainders. Empty families require no work.

This step adapts [Bell, v2, Proposition 4](https://arxiv.org/pdf/2210.03691v2#page=3), which credits Park and Pham. For any fixed $`Q=w\cup T`$ choose a single current demand contained in $Q$ by a fixed tie rule. The chosen demand contains $T$, since otherwise $T$ could be shortened. For $`j=|T|\gt h/2`$ there are at most $`\binom hj\le4^j`$ possible pairs $`(w,T)`$ for this $Q$. We need only the subset $T$ of the chosen demand to recover the pair.

On good reports, count only recorded sets missing $E$. By (3) and the comparison of report probabilities, the expected sum of their weights $`m^{-0.99|T|}`$, with the good-report indicator, is at most

```math
2\sum_{j\ge1}(4m^{-0.005})^j .
```

For each $j$, sum $`\rho(Q)`$ over enlarged reports and use the count just proved. The comparison and counting work conditionally on any prior history. By the union bound and Markov, with probability tending to one all rounds are good and the total weight across rounds is below $1/4$. There are then at most $`40Jm^{0.81}`$ cells in the union of exceptional sets.

## Retain spread while avoiding the marked indices

Let $R$ be the union of all marked indices, sampled at a common rate $`q\le m^{-0.93}`$. This set was chosen independently of the original demand law. Give each supported demand its original mass times

```math
1_{\{S\cap R=\varnothing\}}(1-q)^{-|S|}.
```

Let $`Z_P`$ be this total for demands containing $P$, with signs ignored. Its expectation is the original mass $`a_P`$. For a fixed positive integer $b$, exposing independent demands successively gives

```math
\mathbb E Z_P^b\le
a_P\left(r^{-j}(1-q)^{-j}\right)^{b-1}
\left(1+\frac{q}{r(1-q)}\right)^{b^2m},
\qquad j=|P|. \qquad (4)
```

Indeed on averaging over $R$ each further demand contributes the overlap factor $`(1-q)^{-|S\cap U|}`$ for the previous union $U$ of size at most $bm$. Take out $`(1-q)^{-j}`$ for $P$ and expand the other factors on $`U\setminus P`$. A term on $l$ additional cells costs at most $`r^{-j-l}`$ by (1). This proves (4).

For empty $P$ the second moment is $`1+o(1)`$, so total mass exceeds $1/2$ with high probability. For nonempty $P$ use $b=1000$ and sum Markov bounds at threshold $`m^{-0.995j}`$. Since $`\sum_{|P|=j}a_P\le\binom mj\le m^j`$, the total failure probability is bounded by

```math
(1+o(1))\sum_{j\ge1}
\left(m^{1+0.995b-0.999(b-1)}(1-q)^{-(b-1)}\right)^j=o(1).
```

Thus choose a transcript good for both the count and this survival estimate. No independence between these good events is required.

Normalize the surviving law. Each nonempty set of $j$ cells is contained with probability at most $`2m^{-0.995j}`$. Follow each surviving demand through successive remainders. Every remainder is a subset of the original demand, so no such chain is ignored. Halving a positive rank $J$ times would leave rank zero. Consequently each chain reaches a recorded large remainder. The chance of meeting any exceptional cell is at most $`80Jm^{0.81-0.995}=o(1)`$. The chance of containing any other recorded remainder is at most twice the total weight, below one half. This contradiction proves the claim.

The result is for a **fixed** set of columns with (1) of the stability lemma. The use of a random transcript proves existence only. There is no randomness or error in the range assertion. This argument does not assert that arbitrary conditioning on extra cells preserves the projection bound.
