# A shared pool must itself gain weight

This test allows **arbitrary** placements, including overlapping random placements, broad weights, correlations with histories, repeated flags and unrestricted pins. It applies to the original [native laws](product.md). It requires no product comparison and works already for $`\epsilon\le1/N`$.

Fix **any** set $U$ of the $N$ physical edge positions. In a forward component count each flag with at least one occurrence in $U$ once, obtaining a set $D$ of $r$ flags. Partition the remaining flags into $H$ and $L$ as in [the two-mask test](both.md). Even this partition may depend on the component. For its yes and no laws $Y,Z$, let
```math
\begin{aligned}
E_t&=\Pr[\#\{j\in H:Y_j=0\}\gt t]
+\Pr[\#\{j\in L:Z_j=1\}\gt t],\\[0pt]
\beta&=\sum_{j\notin D}\min\{\Pr[Y_j=0],\Pr[Z_j=1]\}.
\end{aligned}
```
We can always choose the partition to obtain $`E_t\le\beta/(t+1)`$. If there are at most $t$ flags outside $D$ then $`E_t=0`$. If there are at most $`2t`$ choose any split with at most $t$ on each side, again giving zero.

## A positive cut charging only the pool

For any integers $`t,d\ge0`$ and $`0\le a\le r`$ there is a positive circuit that

* accepts the yes words with at most $t$ missing $H$ bits and at least $a$ ones in $D$,
* rejects the no words with at most $t$ high $L$ bits and at most $`a+d`$ ones in $D$.

With ordinary size $S$ on $m$ flags its price, including the two count guards below, is bounded by
```math
2^{6t}(m+2)^2(2S+12(m+2)^3)
\sum_{j=0}^{\min(r,d)}\binom rj . \qquad (10)
```
To see this, use the construction of (6) with a third mask $`C\subseteq D`$ of size at most $d$. Override those bits to zero. Impose on the yes side that all positions of $C$ are low and on the no side that they are all high. Monotonicity still gives the required answer on the overridden word. For an unmasked $`u\in D`$ supply its negative rail by

* the child with $u$ adjoined to $C$ if $`|C|\lt d`$,
* the threshold for at least $a$ ones of $`D\setminus(C\cup\{u\})`$ otherwise.

At a low bit on a promised yes word the child inherits its extra condition, or the threshold sees all ones of $D$. At a high bit on a promised no word the child inherits its condition, or $`d+1`$ high bits have been omitted and the threshold fails. This also covers $`a=0`$, when that last situation cannot arise. All other substitutions use (6) retaining $C$. At $`t=0`$ use **no recursion on those two parts**.

For clarity about the zero case, a promised yes may require ones of $L$ and a promised no may require zeros of $H$. On $H$ replace **negative** rails by zero and on $L$ by one, keeping positive rails intact. This is exact on the respective constrained half. On a yes the changes on $L$ can only help, and on a no the changes on $H$ can only hinder. This is the zero-budget version of (6). Counting the extra states and the at most $m$ prefix tables per state gives (10). Compare the [uncolored endpoint of the sparse recursion](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/slack.md#eliminating-the-negative-count-inputs). Here only the count of $D$ enters the recursion at this endpoint.

Put $`e=d+1`$. For each $`1\le z\le r+e`$ take $`a=\max(0,z-e)`$. OR the ordinary threshold $`[|x_D|\ge z]`$ with the test just constructed guarded by $`[|x_D|\ge a]`$. Here $`x_D`$ is the restriction to $D$. Each input passes between $`|x_D|`$ and $`|x_D|+e`$ cuts. On good yes words the larger number is attained. On good no words the smaller is attained since at any potential extra cut $`|x_D|\lt z`$ implies $`|x_D|\le a+d`$. The error is paid once per cut for the original laws. Consequently
```math
\mathbb E |Z_D|-\mathbb E |Y_D|
\ \ge\ e(1-E_t)-(r+e)\epsilon . \qquad (11)
```

## Consequences for repeated positions

Write $`\bar E_t`$ for the average of $`E_t`$ over a uniform stage and its own index law. At price sufficient for (10) in each component, put $`D_K(U)=\mathbb E |(Q_K)_U|-\mathbb E |(P_1)_U|`$. In each component use (11) and charge at most $`\epsilon`$ per extra occurrence **in the pool** by its wire comparison. Common pins cancel. Average, and on the intervening links charge all pool wires. Thus
```math
\begin{aligned}
|U|\ \ge\ D_K(U)&\ge Ke(1-\bar E_t)-((2K-1)|U|+Ke)\epsilon,\\[0pt]
D_K([N])&\ge D_K(U)-(2K-1)(N-|U|)\epsilon .
\end{aligned}\qquad (12)
```
The full native price uses all $N$ physical positions, including controls outside the pool. If the stage-dependent sets of interest lie inside a single $U$, one may use the union as pool. For an individual component one can choose which of its flags with occurrences in the pool to score. Unused occurrences in $U$ then incur only their wire penalties. Formula (12) holds unchanged.

Take $`K=\lfloor N/\log_2 N\rfloor`$. Fix any constants $`B,C`$. There is a fixed exponent $A$ such that at price $`\lfloor N^A\rfloor`$ no list with $`\epsilon\le1/N`$ has both
```math
|U|\le BK,\qquad \mathbb E_{i,\lambda}\beta\le C\log_2 N . \qquad (13)
```
Indeed take $`t=\lceil 2(C+1)\log_2 N\rceil`$, so $`\bar E_t\le1/2`$, and take a fixed integer $`e\gt2B+6`$. The price in (10) is polynomial with this choice. The first line of (12) is impossible for all large $N$. Even a fixed positive fraction of the stages and components with $`\beta\le C\log_2 N`$ suffices after increasing $A$. Use (11) only there and wires on the remaining components. This variant also works if one permits a different pool for each of a bounded number of contiguous intervals of stages, using the sum of the pool sizes and applying (12) on each interval.

For instance assign one representative per flag in each component and count the **expected number of stages** using each position, with no independence hypothesis. For any fixed $b$ the positions used at most $b$ times contribute at most $`bN`$ expected occurrences. If the rest constitute a pool of size $`O(K)`$, then (13) holds. This rules out a frequently used set of $`O(K)`$ positions with an arbitrary bounded-use remainder, even if slots overlap heavily there and fresh data are dispersed over the other positions. It includes every fixed shared pool of $`O(K)`$ with disjoint private data and one new control edge per stage. The bound remains valid with any number of additional positions used predictably in the sense of $`\beta`$.

In contrast a pool occupying a constant fraction of all $N$ positions can afford any **constant** charge per stage. With $`r=N^{\Omega(1)}`$, taking $`d=\Theta(\log N)`$ in (10) leaves a superpolynomial estimate. This proof cannot charge a logarithmic amount on such an unrestricted pool.
