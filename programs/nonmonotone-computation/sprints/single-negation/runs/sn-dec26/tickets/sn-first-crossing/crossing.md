# What a first crossing can prove on EVEN

**Decision.** The two endpoint bounds do not force a superpolynomial first crossing. This remains true with the intermediate numerical bounds below. The actual intermediate optima are unknown. The [one-step reduction](reduction.md) gives a separate unconditional relation between the universal questions.

Use the same $F$ and parameters as in [the seed comparison](profile.md). For each sufficiently large $N$ write

```math
s_i=S_{2r-i}(F),\quad x_i=\log_N s_i,\quad 0\le i\le r,\quad
A=s_0,\quad Z=s_r.
```

All minima optimize **every** wire anew, even between consecutive terms. They are nondecreasing in $i$ by inclusion of the admissible circuits. The [reviewed graph hypotheses](profile.md#endpoints-the-plateau-and-the-missing-upper-input) give $`x_{r-2},x_{r-1},x_r=\Theta(R)`$ with $R=2^r/(r+1)$. Also $`N\le A\le 2N`$. For the lower bound any optimum at the start must use more than $r$ NOTs eventually since $`Z\gt 2N`$. It needs at least $N-1$ binary gates by essentiality and fan-in. The upper bound is the reviewed source. Without the graph hypotheses retain the upper bounds and the arguments conditional on these endpoint estimates.

## A stronger upper bound inside the interval

Write $`q=2r-i=r+t`$ so that $t=r-i$ is the number of deletions still to go. Uniformly for $`3\le t\le r`$,

```math
s_i\le N+2^{t\,2^i D+O(r)},\qquad
x_i\le\max\left\{1,\frac{2^i t}{8(r+1)}\right\}+O(r/L).
\qquad (9)
```

In particular $`s_i=(1+o(1))N`$ for $`0\le i\le3`$. At $i=3$ the coefficient in the maximum is $`(r-3)/(r+1)`$, leaving a margin in log size of order $L/r$ even after the overhead. The first deletion that could cost a superpolynomial must have $`i\to\infty`$ along the witnessing lengths.

**Construction.** Apply [the seed upper bound (5)](profile.md#upper-comparison-including-all-sharing) with the rank $`u=\lfloor |x|/d\rfloor`$ on each seed separately, $`d=2^iD`$. It fits since

```math
(w_q+1)d\ge 2^q d/T=K^2D/T\gt e.
```

The even cuts are thresholds. For the odd cuts use positive clips on weight intervals of width $d$. For completeness, for lower endpoint $a$ and width $b$ the clip is zero below $a$, equal to $g$ on $`[a,a+b)`$, and one above. For $b=0$ this is a threshold. On a positive-width interval evaluate the ordinary polynomial-size seed circuit with both signs propagated positively, swapping the signs at NOTs. As the negative input at position $j$ supply the width $b-1$ clip at the same $a$ after clearing $j$. At a yes word within the interval every zero position has a true child. At a no word every one position has a false child, since clearing it lowers the weight and preserves rejection. Thus the supplied bank dominates the complementary literals on yes words and is dominated by them on no words. Two exterior thresholds force the outside values. The seed circuit is polynomial in $e$ by [the signed reachability and parity construction](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md#signed-evaluation).

Share one node for each remaining width and **set** of erased positions. Repeated erasures decrease the width without changing the set. There are at most $`(d+1)\sum_{j=0}^d\binom ej`$ nodes per cut, each costing polynomially many gates in $e$. In this range $`d\le e`$ eventually since $`K^2D/T\ge (8K/T)d`$ and $`8K/T\gt4/3`$. Weight the binomial sum by $`(d/e)^j`$ to get

```math
\sum_{j=0}^d\binom ej\le(\exp(1)e/d)^d\le 2^{td},
```

using $`e/d\le 2^t K/T`$ and $`T\ge4K`$. All other factors in (5) and the construction are polynomial in $K$. This proves (9). Compare [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10), [the earlier whole-core path (9)](https://github.com/amcnamara/research-complexity/blob/40dc51975f6527fe5f706f35dcc53844c051370c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/path.md#nested-implementations-of-the-same-bit) and [its set cache](https://github.com/amcnamara/research-complexity/blob/40dc51975f6527fe5f706f35dcc53844c051370c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/masks.md). The gain comes from caching inside a seed before sharing across copies. It saves a factor of order $r/t$ in the tree exponent towards the expensive end, before taking the minimum with $Z$.

**Local price.** For every $`t=t(N)\to\infty`$ with $`t\le r`$, some $`i\in[r-t,r-3]`$ satisfies

```math
\frac{x_{i+1}}{x_i}\ \ge
\left(\frac{x_{r-2}}{x_{r-t}}\right)^{1/(t-2)}
\ \ge\ \big(c\,2^t/t\big)^{1/(t-2)}
=2-o(1) \qquad (10)
```

for an absolute $`c\gt0`$ under the graph hypotheses. Indeed $`Rt/2^t`$ is bounded below for $`3\le t\le r`$ by its value at $r$, so (9) gives $`x_{r-t}=O(Rt/2^t)`$. Telescope the ratios. This localizes the [whole-path lower comparison](https://github.com/amcnamara/research-complexity/blob/85ae389a4c21141ef11eb3e6a6553f17e094acd8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/prices.md#three-necessary-prices) to **every growing suffix**. It does not guarantee a polynomial starting size there.

## Fixed powers and moving powers

For fixed $`a\gt1`$, let $`j_N(a)=\min\{i:s_i\gt N^a\}`$. It exists eventually and lies between 1 and $r-2$. The step from $`j_N(a)-1`$ to $`j_N(a)`$ uses the least source budget admitting cost at most $`N^a`$. Every still larger source budget has a weakly cheaper receiver by inclusion. Every smaller budget already violates the cap. Thus an adjacent separation on **this same family** is equivalent to

```math
\exists a\gt1\quad \limsup_{N\to\infty}x_{j_N(a)}=+\infty. \qquad (11)
```

One can increase any candidate source exponent to exceed one. For an eventual separation use a limit of $`+\infty`$ in (11). The cap fixes the exponent before taking lengths and applies to actual minima.

Here are three integer arrays consistent with **the same exact** endpoint values $A,Z$ and the upper bound (9). They are tests of inference from numerical estimates. No claim is made that arbitrary arrays are realizable as Boolean circuit minima. Set

```math
d_i=\frac{2^i(r-i+1)}{16(r+1)},\qquad
X_i=\min\{Z,\max\{A,\lceil N^{d_i}\rceil\}\}.
```

They start at $A$. This first array already equals $Z$ at $i=r-2$ because $`d_{r-2}=3R/64`$ while the direct seed DNF gives

```math
\log_N Z\le\frac{K}{8(6-5/K)(r+1)}+O(r/L).
```

Indeed $`Z\le N+O(T(e+1)2^e)`$. For $`t\ge3`$ one has $`d_i\le 2^it/(8(r+1))`$. In fact $`d_i\log_2 N\le 2^itD`$ eventually, uniformly, since $`(t+1)/(2t)\le 2/3`$ and $`8(r+1)D/\log_2 N\to1`$. The term $A$ itself is bounded by the right side of (9) for every $i$ in range by the actual source upper bound (9) at zero and monotonicity of $`2^i(r-i)`$ there. Also $`1\le d_{i+1}/d_i\le2`$. Hence $`X_i\le X_{i+1}\le X_i^2`$, including the ceilings and both truncations.

1. **Repeated squaring bound.** For $X$ the first crossing of every fixed $a$ lands at most at $`N^{2a}`$. The near-square conclusion (10) is sharp in its limiting constant.
2. **A jump at one fixed source degree.** Put $`m=\lceil\log_2 r\rceil`$. Replace $`X_i`$ by $A$ for all $`i\lt m`$, leaving $X$ unchanged thereafter. The first crossing of any fixed $`a\gt1`$ eventually lands at $`X_m=N^{\Theta(r)}`$ from $A$.
3. **A jump hidden from every fixed cap.** For $`i\lt m`$ use $`\min(X_i,\lceil N^{\sqrt r}\rceil)`$, then use $X$. Every fixed cap still crosses by a step bounded by squaring, since $`d_{m-1}=\Theta(r)`$. But the step into $m$ has exponent ratio $`\Theta(\sqrt r)`$, with unbounded starting exponent. Taking $`a_N=\log_N\lceil N^{\sqrt r}\rceil`$ makes this its first crossing. Increasing the threshold has lost the polynomial source guarantee. Even in the first array a growing threshold below the endpoint can give growing landing exponents.

All three preserve ordering, the terminal plateau in exponent order and the same upper estimates. One may retain the actual sizes outside the interval. Even the separate numerical comparison (5) admits these arrays inside it with **unknown cut prices**. Keep the true $`C_0`$. At each positive $`w_q`$ set the numerical cut price to $`\min\{C_0,Y_i-(N-e)\}`$ for proposed size $`Y_i`$. Positive widths here strictly increase with $q$, so these prices are consistent in order. For large $N$, $`C_0\gg M`$. If the minimum is $`C_0`$, even $Z$ is covered by $`N-M+T C_0+T-1`$ via the positive AND. Otherwise the proposed size is $`N-e+C`$ for price $C$. Since $`C\ge e-1`$, $`N-M+TC+T-1\ge N-e+C`$. For width zero the common value $Z$ meets both comparisons. This tests only the inequalities and ordering. Additional structural lower bounds for actual ranks would be new information.

## When a late crossing would suffice

There is one useful escape from the fixed-power requirement **if the family may change**. For any growing lengths, an unbounded ratio $`x_{i+1}/x_i`$ along a subsequence suffices for a one-NOT separation with a linear source. Indeed (3) of [the reduction](reduction.md#linear-sources-suffice-for-the-universal-question) gives $`W(4s_i)\ge s_{i+1}-s_i`$. Take the auxiliary bit on $`4s_i+1`$ inputs, passing to strictly increasing lengths and filling all other lengths with zero. The logarithm of this new length is asymptotic to $`\log s_i`$. This preserves an unbounded ratio and gives no conclusion about a polynomial source at the old length in example 3.

In particular, suppose $`s_{r-t}\le N^a`$ for fixed $a$ on an unbounded sequence with $`t=o(r)`$. This includes a first crossing whose **predecessor** is this late. Necessarily $`t\ge3`$ eventually. The product of the remaining $t-2$ exponent ratios up to $r-2$ is at least $`\Omega(R/a)`$. Its geometric mean tends to infinity since $`\log_2 R=r-\log_2(r+1)`$. This proves the conditional implication from the [small seed width test](profile.md#endpoints-the-plateau-and-the-missing-upper-input). A ratio bounded by two in example 1 prevents deducing that hypothesis from the endpoint gap.

Conversely if $`W(s)=O(s^\beta)`$ for a fixed $`\beta\gt1`$, then (3) gives $`x_{i+1}\le\beta x_i+O(1/L)`$. Iterating from any affordable $`s_{r-t}`$ to the plateau forces

```math
t\ge\frac{r-\log_2(r+1)-O_a(1)}{\log_2\beta}+2
```

with constants allowed to depend also on the assumed bound and graph premises. In the quadratic case a fixed cap is crossed within $`\log_2(r+1)+O_a(1)`$ deletions. This is a conditional prediction. The quadratic upper bound is unproved.
