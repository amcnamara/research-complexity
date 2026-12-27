# All second-list choices charged

Use the [score notation](scale.md) and the [conditional parity estimate](parity.md). For any allowed protocol of maximum cost $T$, we show uniformly in $n$,

```math
T\ge nB(K-O(1)). \qquad (11)
```

The proof counts first reads in each crossing and averages over all tapes. It permits very different allocations across and within ladders.

## What can be targeted

For a given tape $W$ each crossing has a fixed first count $k$ and a second count $J$ determined by the menu entry $M$. The event $E$ at that crossing is absolute first score $v$ from (6) if $`k\lt K`$, and the empty event otherwise. Write $I$ for the mutual information in nats at this tape between its indicator and $M$. Given the tape the indicators are independent. Indeed their magnitudes are absolute sums of disjoint first noise signs, even though the true horizontal parities are constrained. Consequently

```math
\mathbb E_W\sum_{\text{crossings}} I
\le H(M\mid W)\le mR\ln2. \qquad (12)
```

The first inequality is entropy subadditivity after conditioning on $M$. We never condition these indicators to be independent after selection.

Take a uniform crossing among all $`nB`$ and include random tapes. Fix an integer $`k\lt K`$ and write $f$ for the probability of first count $k$. Skip zero fractions. For averages within this class condition on that count. Here $`\Delta=K-k`$ and the event probability $p$ in (6) are constant. We will charge the missing $`f\Delta`$ in one of three ways.

1. If the class mean of $J$ is at least $`\Delta`$, charge the second reads.
2. Otherwise let $G$ be the event that $J$ exceeds $`L/10`$ for $`\Delta\le\sqrt L`$, or exceeds $`1.05\Delta`$ for $`\Delta\gt\sqrt L`$. Suppose $`\Pr(G\mid E)\ge 0.98`$ within the class. Then the class mean of $`I/R`$ is at least a constant times $`\Delta`$.
3. Otherwise at least $`0.02`$ of the $E$ mass remains with $`G^c`$. We prove that necessarily $`f\le C3^{-0.001\Delta}`$.

For case 2, at each tape and crossing data processing gives $`I\ge p\, D_{\rm Ber}(\Pr(G\mid E)\Vert\Pr(G))`$ by retaining one term of conditional divergence. Joint convexity gives the same bound for class averages because $p$ is fixed. By Markov the class probability of $G$ is at most $`10/\sqrt L`$ in the first range and $`1/1.05`$ in the second. Thus the divergence is at least of order $`\ln L`$ or at least a positive constant respectively. Apply (6). In the second range $`3^{0.06\Delta}/\ln L`$ dominates $`\Delta`$.

## Finding a record with room to vote

In case 3 it suffices to consider large $`\Delta`$ and $`f\ge 3^{-0.001\Delta}`$. In particular $`fBp`$ and $`fB`$ grow exponentially in $L$, since $`K\le8.21L`$ eventually. Choose a uniform ladder. Let $N$ count its positions of first count $k$ satisfying $`E\cap G^c`$. Then

```math
\mathbb E N\ge 0.02 f Bp,\qquad
\mathbb E N^2\le (Bp)^2+Bp .
```

For the second bound drop $`G^c`$ and use independence before selection given the tape and ladder. Discard ladders and tapes with fewer than $`0.005 fB`$ positions of count $k$. They contribute at most $`0.005 fBp`$ in expectation. The remaining event with $`N\ge 0.005 fBp`$ has probability at least a constant times $`f^2`$ by Cauchy–Schwarz.

At these densities two further properties hold simultaneously with that event on probability $`\gtrsim f^2`$ for all sufficiently large $`\Delta`$.

* At least one position of count $k$ has absolute score $w$ from (6). On any eligible tape and ladder the unconditional probability of no such position is at most $`\exp(-0.005 fBq)\le\exp(-c_1 f3^{0.10\Delta})`$, negligible compared with $`f^2`$ for large $`\Delta`$.
* No interval of $`s=\lfloor10^{-4} fB\rfloor`$ consecutive crossings contains $`0.001 fBp`$ or more positions of count $k$ satisfying $E$. At each tape and ladder this follows outside probability $`B\exp(-c_2 fBp)`$ by a binomial upper tail and union bound, again negligible.

Both bounds precede the list choice. Subtracting the exceptional probabilities needs no independence with $N$. Reserve one $w$ position for $`C_0`$, even if it qualified for $N$. In order from the left take the first and last $`\lfloor0.001 fBp\rfloor`$ of the remaining qualifying positions as $A$ and $D$. Their inner endpoints differ by at least $s$, since otherwise the intervening qualifying positions violate the interval bound. Use all other crossings for $`C_0`$. The sites after the last $A$ crossing through the first $D$ crossing give the voting interval. At the first record, the lesser probability for the parity of $`C_0`$ under $`P_*`$ is at least $`1/(1+3^w)\gtrsim3^{-z}`$ by (10).

## What remains after the second list

Fix any such history $Z$. Work in the product experiment from (9). Each of $A,D$ contains $`b=\lfloor0.001 fBp\rfloor`$ signs with first magnitude $v$. We show that with probability tending uniformly to one, the sum of the terminal lesser probabilities on **each** side is at least a constant times

```math
fB p_h 3^{-h}3^{0.01\Delta}. \qquad (13)
```

For $`\Delta\le\sqrt L`$, we have $`v\sim xL`$ and $`J\le L/10`$ on every selected sign. The preferred first decision remains optimal even with unanimous opposition. The expected terminal lesser probability thus equals $`1/(1+3^v)`$. Each term is bounded by $`3^{-v+L/10}`$. As they are independent, the variance of their sum divided by the squared mean is $`O(3^{L/10}/b)=o(1)`$. Use Chebyshev and (6).

For $`\Delta\gt\sqrt L`$, all these counts satisfy $`J\le1.05\Delta`$. By (7), the absolute second score lies within one of $`J/10`$ with probability at least

```math
c_3 L^{-1/2} 3^{-0.09\cdot1.05\Delta}.
```

The event has the same law under either truth. Its count over $b$ independent trials has mean tending exponentially to infinity. Indeed the lower bound up to logarithmic and polynomial factors is $`3^{L/2+(0.06-0.001-0.0945)\Delta}`$ and $`\Delta\le8.21L`$. With probability tending to one at least half that mean occur. Each success gives lesser probability at least $`c_4 3^{-v-0.1\cdot1.05\Delta}`$ by the triangle inequality for scores. Apply the second bound of (6). The exponent gain $`0.22-0.19\cdot1.05=0.0205`$ absorbs the square root loss and leaves (13).

Expression (13) tends uniformly to zero since $`x\gt1`$ and $`\Delta\le8.21L`$. Thus (10) yields the same lower bound for each parity risk on this high probability event. Equations (9) and (4) now give

```math
\mathcal R(Z)\gtrsim 3^{-z} fB p_h3^{-h}3^{0.01\Delta}
\asymp f\eta\,3^{0.01\Delta}.
```

On the one hand these histories have probability at least a constant times $`f^2`$. On the other hand the majority using the **single** vector of reported answers has failure on their intersection bounded by (8), of order at most $`1/(fB)`$. Therefore $`f^4 3^{0.01\Delta}=O(1)`$. This proves case 3, including the previously excluded small fractions and bounded deficits by enlarging the constant.

## Summation

In case 3 the sum of $`f\Delta`$ over counts is bounded by convergence of an exponential series, as deficits have unit spacing. Case 2 costs $`O(1)`$ on average by (12) and $`m=2nB`$. Case 1 is paid directly by the second counts. Dropping surplus first reads when $`k\ge K`$ gives $`K\le\mathbb E(k+J)+O(1)`$ for a uniform crossing. Every horizontal read has one such charge. Anchor and rung reads are included in $T$. This proves (11), in fact for expected reads at uniform input and an entropy bound in place of the support bound in (12).
