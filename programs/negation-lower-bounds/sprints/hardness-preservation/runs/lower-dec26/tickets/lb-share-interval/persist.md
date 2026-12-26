# An interval of forced graph dependence without any tree pins

Use [the K3 conventions](layers.md). Let $`s_0`$ be the first missing-edge count at which the expected independence number of the missing graph is at most $`\lceil w/2\rceil`$, and put
```math
x=\sqrt{s_0 L},\qquad L=t\ln w,\qquad
q=(s_0-x)/Q,\qquad p=(s_0-\epsilon x)/Q
```
for fixed $`0\lt\epsilon\lt1`$. We have $`s_0=\Theta(w)`$, $`t=jb`$ the minimum branch loss, $`L=\mathrm{polylog}(w)`$, $`L/\ln w\to\infty`$.

**Exclusion with growing intervals.** Suppose an increasing deterministic output matches the unpinned totals and both values of each graph pin through total zero weight $100w$, ignoring the same suffix. There is a tree subcube of dimension at least
```math
(1-o(1))\,\frac rQ \sqrt{s_0 L} \qquad (20)
```
on which the **same two graph patterns** give different answers everywhere. One of them has no missing edges. The other has $`s_0+O(x)`$ missing edges. All inputs used for the subcube have active total at most $100w$. Even arbitrary use of graph labels is allowed in (20).

Thus controls with all chains of graph-dependent rows of length $`o(\sqrt{wL})`$ fail. This includes growing lengths above $`\sqrt{w\ln w}`$. The [earlier excess argument (22)](https://github.com/amcnamara/research-complexity/blob/5274b5d7030248068b085c71e40c5c0499f7b3a3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings/excess.md) gave a simultaneous overcount at widths $`o(\sqrt w)`$. Equation (20) concerns graph dependence. The precise adjacent crossing may vary. A separate argument below treats a fixed pivot.

## 1. Bias identities on the tested prefix

Let $F$ denote rejection by the control, $`R(q)`$ its probability, $`G_T(q)`$ the sum of its tree pivotal probabilities, and $`G_Z(q)`$ the analogous graph sum. Denote by $`z(q)`$ the K3 branch loss probability, by $`C(q)`$ the graph rejection probability and by $`g(q)=-\ln C(q)`$ its cost. By cancellation of padding, (2) holds on the active cube through the given weight. Throughout the bias range up to $`32/w`$ the active mean is at most $48w$. Exponentially small binomial tails $`\exp(-\Omega(w))`$ therefore cover all unknown ranks, even after multiplication by a polynomial. The function $R$ agrees with K3 to that accuracy, as does $`G_Z`$ by pin differencing. The same holds for $`R'`$ by termwise differentiation on biases $`\Theta(1/w)`$ (or by the adjacent layer formula). Consequently $`G_T=R'-G_Z`$ has that accuracy too. In particular
```math
\begin{aligned}
R&=z^2+2z(1-z)C+\exp(-\Omega(w))\,O(1),\\[0pt]
G_T&=2z'\big(z(1-C)+(1-z)C\big)+\exp(-\Omega(w))\,O(1).
\end{aligned} \qquad (21)
```
This use of the whole tree sum replaces every appeal to separate tree pins.

Use the [fixed-count deviation estimates (14)–(17)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md) and [branch estimates (21)–(23)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/exclusion.md). They give $`z=e^{-L+o(L)}`$, $`qz'(q)\le(1+o(1))tz(q)`$, $`g(q)\le(1/2+o(1))L`$, $`g(p)\ge c_\epsilon L`$. For these two graph bounds alone, the first follows by paying to reach $`s_0`$ in the binomial law and using the positive rejection fraction there. For the second split at $`s_0-\epsilon x/2`$ and use a binomial upper tail, the isolate drift and the bounded differences estimate of [section 1](lift.md#1-graph-estimates-used-for-the-lift). Thus
```math
R(q)\ge e^{-2L},\qquad
q\ln(1/q)G_T(q)/R(q)\le L+o(L),\qquad
R(p)\le e^{-(1+c'_\epsilon)L}. \qquad (22)
```
The last constant may be taken smaller than $`c_\epsilon`$ and one. Only the first strict inequality $`g(q)/L\lt1`$ with a fixed margin is essential to the tree estimate.

## 2. Carrying an entire graph response to a larger tree word

For each **labeled** graph $Z$ of missing edges let $`A_Z`$ be its rejection probability over tree sets at bias $q$. Apply the weak biased edge-isoperimetric inequality [Ellis, Keller and Lifshitz, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4) separately at every graph. The elementary split proof is also in the linked branch calculation. Integrating and dividing by $`R(q)`$ gives
```math
\mathbb E_q[\ln(1/A_Z)\mid F]\le L+o(L). \qquad (23)
```
Values with $`A_Z=0`$ have no conditional mass. Given $F$, except with probability tending to zero, the graph weight is $`s_0+O(x)`$ by binomial tails with a sufficiently large fixed multiple of $x$ and the first bound of (22). Nonnegativity in (23) supplies **one** graph in this range with $`A_Z\ge e^{-L-o(L)}`$.

Couple tree words $`Y\subseteq Y'`$ at biases $q,p$ by independent uniform labels. The probability $`F(Y,Z)=1`$ is at least $`e^{-L-o(L)}`$, whereas
```math
\Pr[F(Y',\varnothing)=1]\le R(p)\le e^{-(1+c'_\epsilon)L}.
```
The number of added positions has binomial mean $`(1-\epsilon)rx/Q`$. A fixed relative deviation has probability $`e^{-\Omega(x)}=o(e^{-2L})`$. Also $`|Y'|\le40w`$ except with exponentially small probability, since $`rp\le16w`$. Thus we can meet all the conditions together. Every tree word between the endpoints rejects with $Z$ and accepts with the empty missing set. This is an entire subcube. Let both the relative tolerance and $`\epsilon`$ tend to zero by taking them arbitrarily small fixed constants in turn. The graph size bound is uniform in these constants, giving (20).

For the two halves the same comparison can be made with **all** graphs whose counts are at most $`\lfloor Ap\rfloor,\lfloor Bp\rfloor`$. The upper corner of this rectangle is dominated with probability bounded below under graph bias $p$, by independence and binomial central estimates. Thus its tree probability is at most a constant times $`R(p)`$. Replace the empty set by that corner in the coupling. All supersets in counts of the chosen rejecting graph still reject throughout. One may consequently take a single rectangular range of graph counts on each side of the persistent distinction, restricted to feasible totals as necessary.

## 3. A named pivot also persists

At a possibly different bias $`q_*=\Theta(1/w)`$, a specified graph edge is pivotal with probability at least $`cD/\sqrt w`$, where $`D=2z(q_*)(1-z(q_*))`$. The [previous argument for a named pivot](https://github.com/amcnamara/research-complexity/blob/5274b5d7030248068b085c71e40c5c0499f7b3a3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-crossings/survival.md) used only the aggregate tree pivotal sum in its whole-tree case. Equation (21) supplies that sum here. More precisely $`G_T(q_*)=O(t w D)`$ using the branch derivative bound for every bias of order $`1/w`$. The raw upper-tail comparison at a slightly larger bias uses only the graph pin there. Thus (18) in that argument gives, with $`r`$ available tree positions, failure probability at most
```math
o(1)+O(1)\exp\left(O\left(d\sqrt{\ln w/w}+d^2/w\right)\right)\frac{dt}{\sqrt w}
```
for staying pivotal when adding $d$ uniformly random tree zeros conditional on the initial pivot. Taking $`d=\lfloor c\sqrt w/t\rfloor`$ with sufficiently small constant $c$ gives probability of survival at least one half. This forces the same named adjacent graph step on a growing tree subcube. There is no assertion that the same adjacent step persists over (20).
