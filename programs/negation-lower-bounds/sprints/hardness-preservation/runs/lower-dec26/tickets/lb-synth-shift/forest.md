# What all detached tree components can contribute

**Candidate obstruction to a quantitative transfer.** Consider the actual simple random graph in [the quarter test](shift.md#the-correct-center). At a fixed count $s$, reveal every connected component that contains a cycle. Retain its full vertex set and all its edges, including any trees attached to it. Randomize **the entire forest on the remaining labels**, including the component partition, subject only to the remaining vertex and edge totals. This allows much more variation than the isolated four-vertex trees in [the earlier smoothing argument, inequality (16)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md). The new bound concerns the probability available from this source of variation. It leaves the revealed part random in the original problem.

Let $`d_0=2s_0/w`$, $`a_0=e^{-d_0}`$, $`x=\sqrt{s_0 L}`$, $`m_s=\mathbb E W_s`$, $`k=\lceil w/2\rceil`$ as in the [shift note](shift.md). We will define a score $Y$ determined entirely by $s$ and the revealed part. It adds the independence number there to a linear prediction for the forest. Write $E$ for rejection. For every **fixed** $`0\lt u\le1`$, under the product law with expected missing count $`s_0-u x`$,

```math
\begin{aligned}
\Pr(E,\ Y\ge m_S-u a_0 x/8)
    &\le\exp\left[-(49/192-o(1))u^2L\right],\\[0pt]
\Pr(E,\ Y\ge m_S-o(x))
    &\le\exp\left[-(1/3-o(1))u^2L\right].
\end{aligned}\qquad (1)
```

Here and below the second line permits any nonnegative deterministic tolerance $`o(x)`$. In the first line $`49/192\gt1/4`$. Thus if $`g(u)\le (1/4-\epsilon)u^2L`$, conditioning on rejection forces

```math
Y\lt m_S-u a_0 x/8
```

with probability at least $`1-\exp[-(1/192+\epsilon-o(1))u^2L]`$. This requires a contribution from the cyclic components or the totals they leave to the forest. Bounding $g$ from below still requires a bound on the probability of a low value of $Y$.

A second conclusion, (8) below, gives the exact conditional cost in terms of the law of $Y$ up to $`o(L)`$ in the logarithm. No independence between that score and the number of missing edges is assumed.

## 1. Slope at the actual center

Work uniformly over $`|s-s_0|\le3x`$ and write $`d=2s/w`$. We may assume

```math
12/5\le d\le17,\qquad m_s=k+O(x+1).
```

The upper bound and mean estimate follow from the original bounds and the unit step coupling. Here is an elementary lower bound with slack. In a binomial graph of edge probability $`c/w`$ inspect vertices in order, counting a vertex if it avoids all previously counted vertices. Let $`Y_i'`$ be the running count and $`r=(1-c/w)^{-1}`$. Given the exploration the increment has mean $`r^{-Y_i'}`$, so the expectations $`y_i`$ satisfy $`y_{i+1}\ge y_i+r^{-y_i}`$ by Jensen. Consequently $`r^{y_{i+1}}\ge r^{y_i}+\ln r`$. At the end the counted set is independent, giving expected independence number at least

```math
\frac{\ln(1+w\ln r)}{\ln r}
=w\left(\frac{\ln(1+c)}c+o(1)\right).
```

At $`c=12/5`$ the coefficient exceeds one half. Coupling by a uniform edge order to $`\lfloor cw/2\rfloor`$ edges costs $`O(\sqrt w)`$ in mean by binomial variance. The unit step bound now gives a linear margin below $`s_0`$.

We need a quantitative lower bound on the mean drop per added edge. In a uniform graph with $s$ edges pick a uniform nonedge $ij$. Equivalently pick the pair first, then sample $s$ edges avoiding this pair. The number $D$ of sampled edges from the pair to the rest converges to a Poisson variable of mean $`2d`$ along subsequences with convergent $d$, using the limit value there. For example its factorial moments of fixed order $l$ are

```math
\frac{(s)_l(2w-4)_l}{(Q-1)_l}=(2d)^l+o(1)
```

with falling factorials. Equivalently use the hypergeometric point probabilities and bounded mean. The independence number off the pair is $`k+o_{\Pr}(w)`$. Indeed omission of the pair edge has probability $`1-o(1)`$ in the unrestricted law, removing two vertices changes the statistic by at most two, and concentration about $`m_s`$ follows by the bounded-difference argument of [inequality (15)](https://github.com/amcnamara/research-complexity/blob/ea78850c61ca62736a3b668347292a2175d34f32/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-order/deviations.md).

Choose a maximum independent set off the pair using only that induced graph. Given it and $D$, the incident edges are a uniform sample from $`2w-4`$ possibilities. For bounded $D$ the chance they all miss the chosen set is $`2^{-D}+o_{\Pr}(1)`$ by the hypergeometric ratio. On this event the set extends by **both** vertices, so every optimum contains both. Inserting their edge decreases the optimum by one. Averaging and using tightness of $D$ yields

```math
m_s-m_{s+1}\ge e^{-d}-o(1)=a_0-o(1).
\qquad (2)
```

All errors are uniform by subsequences. In particular for $`v_s=(s_0-s)/x\ge0`$ in this window, $`m_s-k\ge a_0 v_s x-o(x)`$, including the harmless initial one-step error. This bound only needs an edge to spoil **all** optima on the displayed event.

## 2. A conditional forest law and its variance scale

Given the revealed cyclic components, let $N$ denote the number of vertices left, $K$ the number of forest components, and $C$ the independence number of the revealed graph. If that graph has $`e_C`$ edges, $`K=N-s+e_C`$. The remaining graph is uniform over labelled forests with those two totals. Write $A$ for its independence number. Additivity gives $`W_s=C+A`$.

Let $`T_i`$ be a uniform labelled unrooted tree of order $i$ and $`A_i`$ its independence number. Use

```math
\tau_i=\frac{i^{i-2}}{i!}d^{i-1}e^{-di},
\qquad \tau_{i,h}=\tau_i\Pr[A_i=h],
\qquad z=d e^{-d}\le 11/50.
```

The singleton uses tree count one. The last bound follows from $`d\ge12/5`$ and monotonicity. Take independent Poisson counts of tree types $`(i,h)`$ of means $`w\tau_{i,h}`$. Sum their marks $`(i,1,h)`$, obtaining $`(N',K',A')`$. Conditional on $`N'=N,K'=K`$, the law of $`A'`$ is that of $A$. Indeed the Poisson weights for multiplicities $`n_{i,h}`$ contain a common factor proportional to $`w^K d^{N-K} e^{-dN}`$. The rest after multiplying by $`N!`$ counts label partitions weighted by the number of trees of each type, dividing by $`(i!)^{n_{i,h}}n_{i,h}!`$. Compare [Janson, v1, Example 11.7](https://arxiv.org/pdf/1112.0510v1#page=42) for the unmarked allocation. The mark records all the remaining dependence on the tree shapes.

Let $`(\bar N,\bar K,\bar A)`$ be the means of the three Poisson sums, namely $`w\sum_{i,h}\tau_{i,h}(i,1,h)`$. Choose $`(\beta,\gamma)`$ minimizing

```math
V(d)=\min_{\beta,\gamma}
       \sum_{i,h}\tau_{i,h}(h-\beta i-\gamma)^2,
\qquad
Y=C+\bar A+\beta(N-\bar N)+\gamma(K-\bar K).
\qquad (3)
```

This is projection in the **uncentered** weighted inner product, appropriate for independent Poisson counts. There is a unique minimizer. The sums have a uniform exponential moment since $`e z\lt3/5`$. The marks $`(1,1,1),(2,1,1),(3,1,2)`$ have positive weights and determinant of magnitude one. Hence the Gram matrices in dimensions two and three are positive definite, uniformly over $`d\in[12/5,17]`$ by continuity. In particular $V$ is bounded away from zero on this compact interval, and the coefficients stay bounded.

### A uniform numerical inequality

Use $`\beta=\gamma=1/2`$ as a trial pair. The residual vanishes on sizes one and three, and has magnitude one half at two. For $`i\ge4`$ a larger side of the bipartition gives $`i/2\le A_i\le i-1`$, so the residual has magnitude at most $`(i-3)/2`$. Measure the cost in units $`\tau_2=(d/2)e^{-2d}`$. For $`i\ge6`$ dominate the summand by $`f_i=i^i z^{i-2}/(2i!)`$. This sequence has successive ratio $`z(1+1/i)^i\lt3/5`$. Hence

```math
\frac{V(d)}{\tau_2}
\le\frac14+
\frac{4^2 z^2}{2\cdot24}+
\frac{4\cdot5^3 z^3}{2\cdot120}+
\frac52\frac{6^6 z^4}{2\cdot720}
\le\frac{17927401}{37500000}\lt\frac{12}{25}.
\qquad (4)
```

As $`d-d_0=o(1)`$, for all sufficiently large lengths this implies

```math
w V(d)\le \tfrac12 s_0 a_0^2.
\qquad (5)
```

In particular the variance scale relevant to a moderate deviation after the two constraints is smaller than the squared slope times the edge-count variance scale. The strict slack survives the movement in $d$.

## 3. A local probability estimate with both totals fixed

We give the probability argument to specify the error at a moving threshold. For either the first two marks or all three, denote a mark by $y$, write $`\tau_y`$ for its combined weight, set $`\Sigma=\sum_y\tau_y y y^\top`$ and let $U$ be the corresponding vector of Poisson sums. For integer $l$ with $`\delta=l-\mathbb E U`$ and $`\|\delta\|\le\sqrt{w}\,(\ln w)^D`$ for any fixed $D$, we have uniformly

```math
\ln\Pr[U=l]=-\frac{\delta^\top\Sigma^{-1}\delta}{2w}+O(\ln w).
\qquad (6)
```

Tilt by $`\theta=\Sigma^{-1}\delta/w`$, multiplying each intensity by $`e^{\theta\cdot y}`$. The log normalizer is $`w\sum_y\tau_y(e^{\theta\cdot y}-1)`$. Subtracting $`\theta\cdot l`$ gives the quadratic term in (6) with error $`O(w\|\theta\|^3)=o(1)`$ by the uniform exponential moment. The tilted mean is within $`O(w\|\theta\|^2)=o(\sqrt w)`$ of $l$, and total coordinate variances are $`O(w)`$.

To bound the tilted point probability below, hold out the size one and two counts in dimension two, adding size three in dimension three. With probability at least one half all remaining sums are within $`O(\sqrt w)`$ of their tilted means by Chebyshev. The remaining integer discrepancies can be met exactly by the held-out counts because those columns are unimodular. For instance in dimension three a target $`(n,j,h)`$ for these columns takes counts $`(j-n+h,n+j-2h,h-j)`$. They lie within $`O(\sqrt w)`$ of their tilted means of order $w$, hence are nonnegative eventually. By Stirling each such value costs $`O(\ln w)`$ in negative log probability. The upper bound one completes (6).

Change coordinates from the third mark to $`h-\beta i-\gamma`$. By the projection equations its cross terms with the first two marks vanish and its squared norm is $V$. Subtract (6) in two dimensions from (6) in three. For the lower tail use the single point at the smaller of $`k-1-C`$ and the floor of the projected forest center. For the matching upper bound when the threshold is below that center, use the same three-dimensional tilt with target $`(N,K,k-1-C)`$. Its last component is $`(k-1-Y)/(wV)\lt0`$, so the likelihood ratio back to the original law on the two fixed totals and that lower tail is at most its value at the target. Above the center the bound one suffices.

Consequently whenever $`N-\bar N,K-\bar K,Y-k`$ are $`O(\sqrt w\,\mathrm{polylog}(w))`$,

```math
-\ln\Pr[E\mid s,\text{ revealed part}]
=\frac{(Y-k+1)_+^2}{2wV(d)}+O(\ln w).
\qquad (7)
```

The constants here may depend on the fixed polylogarithmic envelope. The integer one records strict rejection. Its effect on the displayed cost is $`o(1)`$ in this window.

## 4. Why the window is enough

For each fixed $`R\gt0`$ we can use an envelope in (7) that fails with probability at most $`e^{-RL}`$ even before conditioning on rejection, uniformly at each fixed count in the window. The following details matter since a failure probability merely tending to zero would be insufficient.

First truncate tree component sizes at $`J=\lceil C_R L\rceil`$, with $`C_R`$ large. In the binomial graph of edge probability $`s/Q=d/(w-1)`$, the expected number of tree components of size $i$ is

```math
\binom wi i^{i-2}(s/Q)^{i-1}
(1-s/Q)^{i(w-i)+\binom i2-(i-1)}.
```

For $`z'=i/w\in(0,1]`$, the binomial entropy bound and $`1-p\le e^{-p}`$ for $`p=s/Q`$ bound its logarithm above by $`O(\ln w)`$ plus $i$ times

```math
\ln d-\frac{1-z'}{z'}\ln(1-z')-d+d z'/2 ,
```

with the continuous endpoint convention. This expression is below a negative constant. It decreases in $d$ on our interval. At $`d=12/5`$ bound the second term by $`1-z'/2-(z')^2/6-(z')^3/12`$ from the log series. The resulting polynomial is increasing on the unit interval and is negative at one, even using $`\ln(12/5)\lt9/10`$. Conditioning on exactly $s$ edges costs at most $`Q+1`$ since $s$ is a mode. Thus by increasing $`C_R`$ the probability of any larger tree is at most $`e^{-(R+2)L}`$.

For $`i\le J`$ the fixed-count expected number is $`w\tau_i(1+O(J^2/w))`$. To check this directly, for a fixed labelled tree require its $`i-1`$ edges, and forbid the $`f=i(w-i)+\binom i2-(i-1)`$ other incident edges. Its probability is

```math
\frac{(s)_{i-1}}{(Q)_{i-1}}
\prod_{h=0}^{s-i}\left(1-\frac{f}{Q-i+1-h}\right).
```

The first ratio is $`(d/w)^{i-1}(1+O(J^2/w))`$. The log product is $`-di+O(J^2/w)`$ by $`f=iw+O(i^2)`$ and $`s=dw/2`$. Multiply by the label count and use $`\binom wi=(w^i/i!)(1+O(J^2/w))`$. Shapes at fixed size are uniform. Since the reference intensities have exponential tails, the means of the three totals truncated at $J$ differ from their barred values by $`O(J^2)+o(1)`$.

Changing one edge alters only components split or joined, or changes the tree status or shape of one component. Thus each truncated total changes by $`O(J)`$ per exchange. The total $`W_s`$ changes by at most one. Expose the $s$ sampled edges without replacement, coupling two next choices by a transposition in the unseen order. The conditional expectation increments have these same bounds. The bounded-difference inequality places all three truncated totals within $`O_R(J\sqrt{wL})`$ of their means, and $`W_s`$ within $`O_R(\sqrt{wL})`$ of $`m_s`$, with total failure at most $`e^{-(R+1)L}`$ by choosing the constants. On the event of no larger tree, $`C=W_s-A`$. Substitution into (3) gives the claimed envelope on the revealed quantities alone. For $s$ outside the specified window one may set $Y$ arbitrarily, for instance to $`m_s`$.

## 5. The remaining input and the obstruction

The score $Y$ really is centered at $`m_s`$ to $`o_{\Pr}(x)`$. On the preceding envelope, the upper-bound argument for (7), with either tilt sign and integer rounding, applies also to thresholds $`Y\pm\delta x`$ for any fixed $`\delta\gt0`$. For the upper side the likelihood ratio is maximized at the lower endpoint of the upper tail. The conditional chance of $`|W_s-Y|\gt\delta x`$ is therefore at most $`\exp(-\Omega_\delta(L)+O(\ln w))=o(1)`$. Since $`W_s-m_s=o_{\Pr}(x)`$ by bounded differences, the centering follows.

Let $`\mathbb E_s`$ denote expectation over the revealed part at fixed count $s$. Uniformly for $`|s-s_0|\le3x`$,

```math
h_s=-\frac1L\ln p_s
=-\frac1L\ln\mathbb E_s
   \exp\left[-\frac{(Y-k+1)_+^2}{2wV(d)}\right]+o(1).
\qquad (8)
```

Indeed on a set of probability tending to one, $`|Y-k|\le5x`$. The expectation on the right is thus at least $`\exp(-C_0 L)`$ for an absolute $`C_0`$, since $V$ is uniformly positive. Use the envelope with $`R\gt C_0+2`$. Its failure contributes at most $`e^{-RL}`$ to either probability calculation. On the envelope the pointwise estimate (7) costs a factor polynomial in $w$, negligible on this log scale. This proves (8) without needing an asymptotic formula for the mean slope.

Together with [the fixed-count criterion](shift.md#fixed-count-criterion), (8) locates the missing premise. For some fixed $`v\in(0,1]`$, the right-hand log cost at $`s=\lceil s_0-vx\rceil`$ must fall strictly below $`B(v)`$ in liminf. It is not enough to know $`Y=m_s+o_{\Pr}(x)`$.

For (1) fix $`b'\ge0`$ equal to $`u/8`$ or tending to zero. On $`Y\ge m_s-b'a_0 x`$, (2) gives

```math
(Y-k+1)_+\ge a_0 x\big((v_s-b')_+-o(1)\big)
```

for $`v_s\ge0`$, and trivially for $`v_s\lt0`$. Thus by (5) and (7), the joint cost at count $s$ of this score condition and rejection, including the binomial count probability, is at least

```math
L\left(\frac{(u-v_s)^2}{2}+(v_s-b')_+^2-o(1)\right)
\ \ge\ L\left(\frac{(u-b')^2}{3}-o(1)\right)
```

for $`0\le b'\le u`$. The minimum occurs at $`v_s=(u+2b')/3`$ in the real relaxation. The discarded envelope probability can be taken below $`e^{-2L}`$ at each count, and the omitted binomial tails and the number of counts are harmless by [the count estimate](shift.md#fixed-count-criterion). This proves (1), using $`(7/8)^2/3=49/192`$.

Thus a lower bound on rejection obtained solely from typical cyclic data and fluctuations of the remaining forest cannot certify the required exponent. This includes allowing the entire detached forest to fluctuate freely at its prescribed totals. An atypical revealed part, including an atypical choice of which vertices and how many edges it leaves, is outside that obstruction. In particular the proof does not discard fluctuations of the giant component as unlikely enough to settle the question.

## Reproduction and proof status

[Forest.lean](Forest.lean) proves the lattice adjustment for the first three marks, a finite projection inequality, the tree mark bound given the bipartition bounds, a geometric summation inequality and the rational variance cap given the majorants. [Shift.lean](Shift.lean) proves the final quadratic comparisons. The five additional declarations in the forest file passed at trust zero with at most `propext`, `Classical.choice` and `Quot.sound`. The Poisson representation, asymptotic estimates, concentration, existence of the projection, and use of (7) remain hand arguments.

[forest.py](forest.py) enumerates all simple graphs through six vertices, comparing 30,537 conditional laws grouped by the revealed graph and the two totals. It compares the marked Poisson coefficients with the enumeration of 3,271 nonempty-vertex labelled forests across those sizes. It checks the forced-pair identity at every adjacent pair of edge counts and (4) by rational arithmetic. These checks are finite and do not estimate the graph tail. Run from this directory with [the pinned setup](shift.md#checks).

```sh
python3 -B forest.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Forest.lean")
```
