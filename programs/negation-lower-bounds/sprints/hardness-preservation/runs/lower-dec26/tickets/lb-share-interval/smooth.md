# Fixed-count values suffice under a quadratic rate law

This is a conditional decision for the entire single-pin question, using a shape hypothesis on the **values** of the actual graph probabilities. It requires no hypothesis on their adjacent differences. We first prove a discrete curvature bound unconditionally for HALF-CLIQUE. Throughout let
```math
F(y)=-\ln p_{s_0-y},\qquad T=j\ln m,\qquad L=t\ln w,\qquad x=\sqrt{s_0L}
```
with the [original tree parameters](layers.md). In particular $`\ln w\ll T\ll L`$ with both ratios diverging in the indicated direction.

**Conditional decision.** Suppose that for some fixed $`0\lt\kappa\lt\infty`$, along a sequence of lengths,
```math
F(y)=(\kappa+o(1))\frac{y^2}{2s_0}
\qquad\text{whenever}\quad cT\le y^2/s_0\le C L,\quad y\ge0. \qquad (40)
```
Here $y$ is integral and the estimate is uniform for each pair of positive fixed $c,C$. Then at those lengths, eventually,

* if $`\kappa\gt1`$, one deterministic increasing rule matches **every** tested total and both values of every graph pin including padding, through $`100w`$, with [positive size](cost.md) $`O(n^2)`$,
* if $`\kappa\lt1`$, even unlimited size cannot give such a rule on the two counts.

For the negative part even (40) at $`y=\lfloor x\rfloor`$ alone suffices by [the single-count obstruction (37)](rates.md). Its admissible upper endpoint exceeds one for every subsequential value of $`\gamma`$. Equality of the coefficient is left open. Neither (40) nor a choice of side for the actual graph is assumed in the unconditional band construction or the obstruction.

## 1. Smoothing by changing the number of edges

For $`w/3\le s\le9w`$ with $`p_s\ge e^{-o(w)}`$ we have
```math
p_{s-1}p_{s+1}\ge (1-C_0/w)p_s^2 . \qquad (41)
```
Take as movable components all isolated edges and all isolated four-vertex paths. Their counts $M,N$ are each at least $`c_0w`$ outside probability $`e^{-c_0w}`$ for a fixed small $`c_0\gt0`$. Use the argument of [section 1 of the lift](lift.md#1-graph-estimates-used-for-the-lift) for paths. An isolated edge likewise has probability $`\Theta(1/w)`$ on each pair and the count has bounded change under one exchange.

Group graphs by the common set of vertices of those components and the entire remaining graph. If there are $n'$ movable vertices then $`2M+4N=n'`$. Their contribution to the independence number is $`M+2N=n'/2`$ for **every** allowed assembly, and to the edge count it is $`M+3N=n'/2+N`$. Hence a rejecting group stays rejecting as $N$ varies, with $M$ changing by twice the opposite amount. The remaining graph has no movable component, so there is no overcount across groups. At a fixed edge count each contributing group has size
```math
b_N=\frac{n'!}{2^{M+N}M!N!}.
```
Each component has two automorphisms. For a group with both counts at least $`c_0 w`$,
```math
\frac{b_{N-1}b_{N+1}}{b_N^2}
=\frac{N}{N+1}\frac{M(M-1)}{(M+1)(M+2)}\ge 1-O(1/w).
```
Sum $`\sqrt{b_{N-1}b_{N+1}}`$ over the good rejecting groups at $s$. By Cauchy–Schwarz the sum is at most the geometric mean of the two adjacent **total** rejecting counts. The bad groups use at most an exponentially small fraction of the rejecting count at $s$ by the assumed range. Dividing by the layer sizes only improves the resulting inequality, because $`\binom Qs^2\ge\binom Q{s-1}\binom Q{s+1}`$. This proves (41).

The earlier [conditional forest comparison](https://github.com/amcnamara/research-complexity/blob/18d8c05fefafedb20c7ec08f7974f14c60ccd76f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-shift/forest.md) keeps the total number of edges fixed and bounds fluctuations of independence number. Here the two component types let us change that total without changing the independence number.

## 2. The small amplitudes that the tree can support

Put $`\theta=m^{-j/2}=e^{-T/2}`$. In [the graph quantile test](quantiles.md) it suffices to check (17) on the smaller range
```math
e^{-8L}\lt p_s\le\theta . \qquad (42)
```
Here are the changes to the proof. Use an amplitude $`D\in[\theta/4,\theta/2]`$. At any count requiring a quantile, $`0\lt r_s\lt D`$ implies (42) since $`p_\sigma\le e^{-8L}=o(\theta)`$. The argument avoiding small threshold values has the same relative bound $`O(w^{-5})`$ on the excluded part per boundary. It uses only an interval of fixed endpoint ratio and $`r_s/D\ge e^{-O(L)}`$. The comparison of logarithms for (19) still holds since $D$ has only decreased. Thus one obtains the same means and the same order, now with every positive entry of the real array at least $`\theta w^{-10}`$.

The sole use of its previous polynomial floor was in [the shadow test (5)](layers.md#cost-of-the-lexicographic-shadow). With $`f_{h-1}\ge\theta w^{-10}`$, the multiplicity $`m^j`$ in the lower bound for $`d_{h-1}`$ still gives the factor $`m^{j/2}w^{-10}\gg r^4`$ needed there. All other errors in the lift are controlled even against the double-failure term $`u_h`$. Hence (42) suffices for the exact lift. This removes the need for any shape estimate at probabilities as large as a fixed inverse power.

## 3. From values to the required jump

For a count in (42) set $`y=s_0-s`$. The positive lower bound at $`s_0`$ gives $`y\gt0`$. Drift and concentration as in [the lift](lift.md#1-graph-estimates-used-for-the-lift) give $`y=O(x)`$. The binomial component argument of [equation (26)](band.md#2-the-lower-interval), with displacement $`O(y+\sqrt w)`$, gives
```math
F(y)\le C_1(1+y^2/w)+O(\ln w).
```
Since $`F(y)\ge T/2\gg\ln w`$, this implies $`y^2/s_0\ge c_1 T`$. Thus (40) applies also throughout $`[y,2y]`$. In particular these counts have probability at least $`e^{-O(L)}`$ and they all lie in the linear range of (41). Taking negative logs of (41) gives $`F(z+1)-2F(z)+F(z-1)\le C_2/w`$ there.

For fixed small $`\delta\gt0`$ let $`k=\lfloor\delta y\rfloor`$. Sum the second-difference bound to obtain
```math
F(y)-F(y-1)\ge
\frac{F(y+k)-F(y)}k-\frac{C_2(k+1)}{2w}
\ge\big(\kappa-O(\delta)-o_\delta(1)\big)y/s_0. \qquad (43)
```
The last inequality uses (40) at just the two indicated displacements. Its relative errors vanish for each fixed $`\delta`$. But $`\sqrt{2F(y)/s}=(\sqrt\kappa+o(1))y/s_0`$. When $`\kappa\gt1`$, choose $`\delta`$ small enough and then the lengths sufficiently large. The bound $`e^a-1\ge a`$ at $`a=F(y)-F(y-1)`$ gives (17) with a fixed positive margin on (42). This proves the positive part by [the exact integer lift](lift.md).

A tail estimate at a single fixed displacement or a central limit theorem alone would not justify the positive conclusion. The uniformity down to the scale $T$ is used explicitly in (43).

## 4. An unconditional upper bound on the jump

There is a useful consequence without (40). For each fixed $K$ and all counts with $`e^{-KL}\le p_s\le1/2`$ we have
```math
c\sqrt{\ln(1/p_s)/w}
\ \le\ \frac{p_{s+1}-p_s}{p_s}
\ \le\ C\sqrt{\ln(1/p_s)/w}. \qquad (44)
```
The lower bound is [the previous growth estimate (10)](https://github.com/amcnamara/research-complexity/blob/d6b159bd218c4faa399ea174b7264a752c40b775/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-parts/growth.md), whose exponentially small exceptional probability is harmless in this whole range. For the upper bound let $`y=s_0-s`$, now possibly negative, and take $`k=\lceil\sqrt{w F(y)}\rceil=o(w)`$. The bounds on $s$ in [the graph estimates](lift.md#1-graph-estimates-used-for-the-lift) give $`w/3\le s\le8w`$. Moving to larger edge counts only increases the probabilities. Sum the curvature inequality from (41) in the opposite direction to (43). This gives
```math
0\le F(y-k)\le F(y)-k(F(y)-F(y-1))+\frac{C_2 k(k-1)}{2w}.
```
Thus $`F(y)-F(y-1)=O(\sqrt{F(y)/w})=o(1)`$. Exponentiating proves (44). The constants in the two bounds need not suffice for (17), which compares the jump with the drift of a specific quantile.
