# The boundary at squared-logarithmic space

Let $`L(t)=\lceil\log_2(t+2)\rceil`$. Keep the [model and time convention](cubic.md#model-and-quantitative-statement). With the common word bound $`cL(t)^2`$, compare per-tape space $`cL(t)^2`$ to $`c s(t)`$. The following statements give a dichotomy for regular space bounds.

* For every fixed total computable nonnegative integer function $s$ with $`s(t)/L(t)^2`$ unbounded, a recursive oracle separates the inspectors in the direction of the ticket. It may depend on $s$. For nested resource tests take $`s(t)\ge L(t)^2`$ everywhere.
* Suppose $`s(t)=O(L(t)^2)`$ and its binary value can be computed from unary $t$ in simultaneous polynomial time and $`O(L(t)^2)`$ space. At **every** oracle a polynomial-per-description inspector for the first problem supplies one for the second. This also holds for a promise-free source with arbitrary nondeterministic writing.

The first assertion needs no efficient construction of $s$. No converse is asserted for a bounded ratio with an arbitrarily expensive function $s$.

## Unbounded ratios, including rare spikes

In the [diagonal](cubic.md#one-recursive-completion) change only the hard ordinary bound, its summary and the chosen stage scale. Use

```math
h=\min\{L(N)^2,\lfloor\sqrt{s(N)}\rfloor\}.
```

For each fixed stage number $j$, arbitrarily large $N$ have $`h\ge jL(N)`$. This follows by taking $`s(N)\ge j^2 L(N)^2`$ and $`L(N)\ge j`$. The simultaneous conditions hold infinitely often since a finite prefix has bounded ratio. Thus one can still exceed the previous cap and meet the timing test. The list of $h$ labels uses at most $`c_*h^2\le c_*s(N)`$ cells per tape. The common question bound holds at $N$. A later horizon still admits exactly that run, regardless of any subsequent fall in $s$.

In the hard tag's padding replace the ordinary space parameter by

```math
c\max\{L(n),\max_{0\le t\le n}s(t)\}.
```

This gives sufficient room for all ordinary configurations and both times. At each actual $t$ the semantics still require $`cs(t)`$. If zero cells are allowed on a tape that must visit its origin, that time cannot qualify. The machine-to-program argument continues to cost width at most $`2^{h^2}`$ for every accessible answer. Computing this padding may be expensive, but only the square tag is needed for the upper inspector. Its padding is unchanged. The completion and all stage searches are recursive.

In fact one may also use any common computable word limit $`c q(t)`$ with $`q(t)\ge0`$ integer by replacing $h$ above by its minimum with $q(N)$. The sufficient condition is that

```math
\min\left\{\frac{q(N)}{L(N)},\frac{\sqrt{s(N)}}{L(N)}\right\}
```

is unbounded. Large values of the two ratios at unrelated times do not suffice for this stage selection. For $`q=L^2`$ even $`s(t)=L(t)^2\lceil\log_2(L(t)+1)\rceil`$ permits a separation.

## Bounded ratios with effective tests

Assume the second set of hypotheses, and keep $`q=L^2`$. Fix once and for all a routine for $s$ with witnesses to the polynomial and space bounds, and a constant bounding $`s(t)/L(t)^2`$. No algorithm is required to extract the witnesses from an arbitrary routine.

For each $`(M,c)`$ build **one** blank source independently of the requested horizon. It guesses an integer $t$ in canonical binary, computes the two limits and simulates exactly $t$ transitions of $M$, requiring first acceptance at that time.

* Track the proposed unary input to the routine for $s$ by its binary head position. The constant input symbol and endmarkers are determined by that position and $t$. Construction of a unary tape would exceed the available space.
* Hardwire the transition table of $M$. Track each simulated head's position and the pending length, testing the true bounds from $t$ before and after moves, including the initial configuration and the last transition. Check the length before submission and on acceptance. Issue the same words, charging all writes and replies. The wrapper needs only a length counter for the unreadable tape. If $M$ accepts with a pending word, leave it pending through the wait.
* Include a preliminary counted loop of at least $t$ steps. Before the wait, successful runs take polynomial time in $t+2$, use at most $`C_{M,c}L(t)^2`$ cells per tape for a computable constant and have issued only words of length at most $`cL(t)^2`$. The same bound covers any unfinished word. For work tapes of the simulation one may use direct copies with a separate binary position counter per tape. Nondeterministic guesses that never finish or fail a test cannot accept.

For completeness, synchronize with the horizon using the [binary wait](https://github.com/amcnamara/research-complexity/blob/240b597d0004d813c5aa9a34b9cf795c10149170/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-packing/realization.md#paying-for-an-actual-wait). Take $`H(t)=(t+2)^d`$. Set up $`v=\lfloor H(t)/4\rfloor`$ in $w$ bits, least significant bit first. Each decrement takes $`2z+2`$ steps when there are $z$ trailing zeros, with $w+1$ steps to detect zero and accept. Telescoping the change $z-1$ in the number of one bits gives exactly $`4v-2\mathrm{popcount}(v)+w+1`$ wait steps, within $w+3$ of $H(t)$. Using a separate tape leaves the query tape unchanged.

Choose $a$ bounding the pre-wait polynomial degree, including the counted loop, binary setup and the deviation of the wait. Take $d=a+3$. This is noncircular since multiplying $d$ factors by ordinary bit scans on $`O_d(L(t))`$ bits has a fixed polynomial degree independent of $d$. For computable $C$ every accepting continuation ends at time $\tau$ satisfying

```math
\tau\ge t,\qquad |\tau-H(t)|\le C(t+2)^a .
```

A computable single coefficient $c'$ covers all ordinary and pending or submitted cells under the square limits at $\tau$, since $`L(\tau)\ge L(t)`$. This change of coefficient cannot create false positives because the original tests at $t$ are explicit.

Call the square inspector at the fixed new description and unary horizon
```math
Q(n)=\left\lfloor (H(n)+H(n+1))/2\right\rfloor .
```

For large enough $n$, $`H(n+1)-H(n)\ge(n+2)^{a+2}\gt 2C(n+3)^a+2`$. A threshold is computable by bounding $`(n+3)^a`$ by $`2^a(n+2)^a`$. Successful guesses with $`t\le n`$ finish by $Q(n)$. For $`t\gt n`$ the same inequality at $t-1$ gives $`\tau\gt Q(t-1)\ge Q(n)`$. Use finite exhaustive simulation of the original question on the bounded initial prefix. The translation and call cost polynomial time on each description. This reduction never needs to compute the inspector's degree.

## Ordinary and relativized consequences

At the common **logarithmic** cap $`cL(t)`$ with polynomial-time computable ordinary bounds on unary $t$, all possible words through horizon $n$ form a polynomial-size list per fixed description. Tabulate their answers, including the empty word. Existence of a qualifying run given this explicit table is in ordinary $`\mathrm{NP}`$ by direct verification of the charged computation at its actual terminal time. Use the smaller of $n$ and $`cL(n)`$ as the maximum table length for words, so that table format and the simulated path are uniformly checkable in polynomial time in the explicit input size. Ordinary $`\mathrm P=\mathrm{NP}`$ would therefore supply the inspector at every oracle. The [earlier table argument](https://github.com/amcnamara/research-complexity/blob/5e677cf7ab7de36df80febc5e870dfad6536a9a7/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-short/controls.md#logarithmic-queries-can-be-tabulated) applies directly with the additional ordinary check.

At the ticket's cap the [construction](cubic.md#graph-data-and-the-one-source-per-inspector) works over any recursive tagged background $Z$, including a polynomial-space complete set with $`\mathrm P^Z=\mathrm{NP}^Z`$. The latter equality follows by polynomial-space simulation and completeness. At the **combined** oracle $A$, $`\mathrm P^A=\mathrm{NP}^A`$ would itself supply a cubic inspector, since that entire input language is in $`\mathrm{NP}^A`$ with a uniform polynomial clock by direct simulation. Thus the combined oracle separates those relativized classes. The result supplies no unrelativized class separation or logical independence claim.
