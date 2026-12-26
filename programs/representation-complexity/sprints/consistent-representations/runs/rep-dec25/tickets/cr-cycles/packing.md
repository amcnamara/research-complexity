# Certifying the price on dense graphs

DEPEND · `cr-cycles`. Hand proof. Same setting as [equation (1)](blocks.md#claim), allowing any finite reference graph. We give two source quantities that bracket the relevant scale without computing the true bond marginal. When they agree in order, the same expected odd count criterion holds. This also works for complete graphs with many growing interactions.

## A lower certificate from regions

Let $`\pi^+`$ open edges **independently** with probabilities $`p_e=1-e^{-2J_e}`$. The true Edwards–Sokal law $`\phi`$ is stochastically sandwiched between $`\pi`$ from [equation (3)](blocks.md#bond-law-and-block-accounting) and $`\pi^+`$. Conditional on the other edges the opening probability under $`\phi`$ is $`t_e=\tanh J_e`$ for separated endpoints and $`p_e`$ for connected ones. The bounds also hold conditional on any previously exposed edges by averaging. Use the same independent uniform draws in a fixed order to realize the inclusions. The independent laws are used for **bounds**.

Choose any family of nonempty vertex regions $H$ and weights $`\alpha_H\ge0`$ with $`\sum_{H\ni v}\alpha_H\le1`$ at each vertex. Under $`\pi^+`$ let $`X_H`$ indicate that some subset of $H$ with an odd number of marks has every boundary edge closed. Equivalently there is an odd component wholly inside $H$. Only edges incident to $H$ are used. A supplied lower bound $`a_H\le\Pr_{\pi^+}(X_H=1)`$, $`a_H\ge0`$, suffices. For example, any one such odd subset $C$ gives $`a_H=\exp(-2\sum_{e\in\delta C}J_e)`$. One may also use the union of many cuts in the same region.

Put $`L=\sum_H\alpha_H a_H`$. In the coupling, each successful region contains at least one odd **true** component, since the isolated set cannot cease to be isolated by deleting edges. Assign that region's weight to one such component. Each component receives weight at most one by the load condition at any one of its vertices. Consequently

```math
 F\ge Z=\sum_H\alpha_H X_H,\qquad R\ge L,\qquad
 \Pr_\phi(F\le L/2)\le \exp\left(-\frac{1-2/e}{4}L\right). \qquad (15)
```

For the last step the total weight using any one edge is at most two by the two endpoint constraints. Apply [Finner's generalized Hölder inequality, Theorem 5.3.11 in Zhao's notes](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec17-18.pdf#page=21) in its probability-space form. More directly, integrate one independent edge coordinate at a time. For functions depending on that coordinate use Hölder with exponents $`2/\alpha_H`$ for positive weights, inserting a constant one for unused reciprocal exponent. This replaces each such factor $`f_H^{\alpha_H/2}`$ by $`(\mathbb E_e f_H)^{\alpha_H/2}`$ where the average is over that coordinate. Repeat over all edges with $`f_H=e^{-X_H}`$ to get

```math
 \mathbb E e^{-Z/2}\le\prod_H(\mathbb E e^{-X_H})^{\alpha_H/2}
 \le \exp(-(1-e^{-1})L/2).
```

Apply Markov at $`e^{-L/4}`$. Overlap of the boundary edge sets need not be ignored or assumed away.

## An upper certificate and consequence

Supply any one parity join as in [the two sufficient estimates](blocks.md#two-sufficient-estimates), charging one per singleton and twice an upper bound on the actual disconnection probability per pair. Denote the price by $U$. For a pair joined by a path $P$, $`\min(1,\sum_{e\in P}(1-t_e))`$ is such a probability bound by the lower coupling. The join gives one fixed integer statistic of mean square at most $U$. Hence

```math
 L\le R\le W_\phi(M)\le U.
```

At fixed $`0\lt\epsilon\lt\rho/2`$, for $`d=\rho-2\epsilon,\ \gamma=(1-2/e)/4`$ and constants depending only on these parameters,

```math
 \begin{aligned}
 c\sqrt{1+L}&\le K_\epsilon\le C\sqrt{1+U},\\[0pt]
 d\log_2\sqrt{1+L}-C&\le\inf H_2(\text{label})\le (d+e^{-\gamma L})\log_2\sqrt{1+U}+C.
 \end{aligned} \qquad (16)
```

Indeed (15) gives the threshold discrepancy bound $`O((1+L)^{-1/2})`$ directly, replacing the Chebyshev step of the block proof. The clipping and entropy polygon arguments then give both lower bounds.

For the entropy upper bound use $`0\le\mu=\Pr_\phi(F=0)\le e^{-\gamma L}`$. In the [selected-level construction](../cr-reuse/forest.md#from-the-statistic-to-one-list) the reference mass of the plus event is $`e_+=(1+\mu)/2`$ and the weight of its conditional law in the tilt is $`\lambda_*=2\rho e_+/(1+\rho\mu)`$. If $`e_+=1`$, use the reference alone. Otherwise take $`\epsilon'=\epsilon-\min(\epsilon/2,1/\sqrt{1+U})`$. The required weight is

```math
 \lambda=(\lambda_*-\epsilon'/(1-e_+))_+
 \le d+\mu+2/\sqrt{1+U}.
```

Indeed $`\lambda_*\le\rho+\mu`$ and $`1-e_+\le1/2`$. The selected levels need conditional mass at least $`\lambda/(\lambda+\epsilon')`$, bounded away from one. Since the conditional second moment is at most $`2U`$, a window of $`O_\epsilon(\sqrt{1+U})`$ integers suffices. One reference component and weight $`\lambda`$ on the indicated levels give (16), paying for finite penalties from the slack. The exponential term in the entropy estimate accounts for possible reference bias when the upper certificate is loose.

In particular, **if $`1+U\le B(1+L)`$ for a fixed $B$**, the exponential correction costs bounded entropy and [equation (1)](blocks.md#claim) holds with constants depending on $`B,\rho,\epsilon`$. A proposed certificate uses no target mixture optimization. Single fixed cuts and paths can be priced by direct arithmetic. The best weighted packing for a fixed finite family of regions and supplied probabilities can use at most the number of vertices in positive weights by choosing a basic feasible solution. Finding good regions or pricing their best internal events may be difficult.

## Dense complete graphs

Take even $n$, mark all vertices and put coupling $`(\log n)/4`$ (natural log) on a perfect matching. Give **all** remaining pairs coupling $`1/n`$. For the singleton regions with unit weights and the matching join,

```math
 L=n\exp(-2((\log n)/4+(n-2)/n))\sim e^{-2}\sqrt n,\qquad
 U=n(1-\tanh((\log n)/4))\sim 2\sqrt n.
```

Thus $`R=\Theta(\sqrt n)`$, $`K_\epsilon=\Theta(n^{1/4})`$ and the entropy is $`(d/4)\log_2 n+O(1)`$. The simple skeleton now has growing cycle rank even after removing the matching. Total interaction strength off the matching diverges linearly.

## Long paths with unrestricted additional edges

Mark the two ends of each of a collection of vertex-disjoint paths of positive length. There are no other marks. Suppose the sum of all nonpath couplings incident to each entire path, including chords, is at most a fixed $b$. Interactions between remaining vertices are unrestricted. Price the pair of endpoints using their path. For $`s_P=\sum_{e\in P}(1-t_e)`$ the join price is at most $`2\sum_P\min(1,s_P)`$.

Use the path vertex sets as regions with unit weights. In the upper independent bond law require every incident nonpath edge closed and **at least one** path edge closed. A prefix then gives an isolated odd set. The two requirements are independent within this test. Since $`e^{-2J_e}=(1-t_e)/(1+t_e)\ge(1-t_e)/2`$, the success probability is at least

```math
 e^{-2b}(1-e^{-s_P/2})\ge e^{-2b}(1-e^{-1/2})\min(1,s_P).
```

Thus $`R=\Theta_b(\sum_P\min(1,s_P))`$ and (1) holds again, even on complete graphs. The regions allow many possible isolated cuts to pay for a **single** prechosen path pair. For instance, with path length $h$, $`1-t_e=1/h^2`$ along each path and no additional edges, a single best prefix has success probability of order $`h^{-2}`$ while the union has order $`h^{-1}`$.

## A failure of the regional certificate

In the [equal-path ring](matched.md) change the number of hubs to $`N=2\lceil(7/4)^m/2\rceil`$. The actual failure parameter $`w\sim2(3/5)^m`$ gives $`R\sim(21/20)^m`$ by (14). But in $`\pi^+`$ each path edge opens with probability $`2/3`$, so each link fails with probability $`(5/9)^m`$. The expected odd count in that independent graph is at most $`N(5/9)^m=o(1)`$, since no failure gives zero odd clusters and otherwise each marked cluster uses at least one failed link as boundary in the clockwise count. Every such $L$ is at most this expectation by the same load argument on $`\pi^+`$ itself. Thus even optimizing the regions cannot recover the true order here. The [parallel-path theorem](parallel.md) still applies.
