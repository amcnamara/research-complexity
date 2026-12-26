# Full pins force the same nonconstant cutoff on a large tree subcube

**Candidate exclusion, all sufficiently large K3 lengths.** Allow an arbitrary nested graph-cutoff table, with all $`Q+2`$ choices including constants. The table is a function of the entire tree word. There is no circuit assumption. Assume it matches all [named K3 pins](integers.md#the-exact-equations). Then the following statements hold.

* There is a tree subcube of dimension $`\Omega(\sqrt{w\ln w})`$ on which **every** graph section is nonconstant. Inside it one can find a subcube of dimension $`\Omega(\sqrt w/m)`$ on which **the same** nonconstant graph threshold occurs everywhere.
* More locally, fix $`0\lt\epsilon\lt1/2`$. Choose **any** $s$ tree positions with $`w^{1+\epsilon}\le s\le r`$. Some subcube varying only positions among these has dimension $`\Omega_\epsilon(\sqrt{(s/w)\ln w})`$ and only nonconstant graph sections. If the chosen positions lie in leaf seeds and $`s\le w^{2-\epsilon}`$, the **entire** subcube can have a single common cutoff.

All the thresholds in these subcubes are in a common band of width $`O(\sqrt w)`$ around a target-dependent number of missing edges of order $w$. In particular, polynomial positive realizations of every graph crossing count [supported on an antichain](crossings.md#one-positive-realization-of-the-entire-crossing-sequence) cannot be repaired by changing just the constant answers. The exclusion covers any design with only short intervals of active selectors, even with unrestricted redesign of all circuits computing those selectors.

Use the [fixed K3 tree](https://github.com/amcnamara/research-complexity/blob/aa2631550f77590a8dc46c66d5c4146574b889cf/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host/family.md#the-fixed-output), with $`r=2m(2^j-1)`$, $`Q=\binom w2`$, $`k=\lceil w/2\rceil`$. Here leaf seeds are the $`T_0`$ blocks at maximum depth, of which there are $`2^j`$ counting both branches. In particular they supply $`\Theta(w^2)`$ bits. The large subcube in the first claim will use this full set. All constants in asymptotic estimates are independent of the table. A subcube means that every subset of a specified set of free positions is allowed, with all other tree coordinates fixed.

## 1. A sharper bias for the graph ballot

Use zeros as the present bits throughout this proof, and rejection as output. Let $q$ be the common independent probability of a zero in the original input. Write $C(q)$ for the probability of HC rejection. We first show there is a bias
```math
1/(8w)\le q\le16/w,\qquad C'(q)\ge c w^{3/2} \qquad (14)
```
for some absolute $`c\gt0`$.

Let $W$ be clique number in the original graph. At the left endpoint $`\mathbb E W\ge w-Qq`$ by deleting an endpoint of each missing edge. At the right endpoint the probability of a clique of size $`\lceil .4w\rceil`$ is exponentially small by the union bound $`2^w\exp(-q\binom{\lceil .4w\rceil}2)`$. So the mean crosses $k$ with linear room on either side. Also $`\mathrm{Var}(W)\le w`$. Reveal, for each vertex in turn, all its edges to later vertices. Changing one such independent group changes $W$ by at most one, by deleting that vertex. The martingale of conditional means therefore has orthogonal increments bounded by one.

The derivative of $`\mathbb E W`$ is the sum of the conditional differences for single missing edges, by differentiating the multilinear expectation on the diagonal. All differences are nonpositive. If both endpoints see all other vertices, toggling that edge changes $W$ by exactly one. This has probability $`(1-q)^{2(w-2)}`$ bounded away from zero throughout this interval. Thus the mean falls at speed at least a constant times $Q$. The biases where the mean equals $`k+3\sqrt w`$ and $`k-3\sqrt w`$ are separated by $`O(w^{-3/2})`$. Chebyshev's inequality bounds $C$ there by at most $`1/9`$ and at least $`8/9`$ respectively. The mean value theorem gives (14).

## 2. How much tree movement the pins allow

Let $a$ be the rejection probability of one tree branch, $`D=2a(1-a)`$ the disagreement probability and $`R=a^2+DC`$ the K3 rejection probability. Write $`G_S`$ for the sum of the pivotal probabilities of the positions in $S$ for the control. The pins give exactly the K3 probabilities at **every** bias. In particular at (14), with $Z$ the graph positions and $T$ the tree positions,
```math
G_Z=DC',\qquad G_T=2a'\big(a(1-C)+(1-a)C\big). \qquad (15)
```
All the following tree upper bounds hold uniformly also at biases between $`1/(16w)`$ and $`32/w`$.

Let $b$ be the zero probability of a seed. The disjoint intervals used in [the rarity estimate](crossings.md#rarity-at-every-index) give $`b\le (32l/w)^{\lfloor m/l\rfloor}`$ for $`l=\Theta(\sqrt m)`$. Thus $jb=o(1)$. Also $`0\le qb'/b\le m`$ by differentiating the positive word expansion. For the recursive tree the loss probabilities start at $b$ and evolve by
```math
x\longmapsto f(x,b)=2xb+x^2(1-2b).
```
The first step is at most $`3b^2`$ and subsequent values do not increase. The relative derivative multipliers $`xf_x/f`$ and $`bf_b/f`$ are nonnegative and at most $`1+x/b`$ and one respectively, by substitution. Thus the product of child multipliers along the whole recursion is bounded by $`2(1+3b)^j=O(1)`$, including the first step. The fresh seed contributes additively at each step. This proves $`qa'/a=O(jm)`$. If only the leaf bits vary, the same calculation has no fresh-seed contributions, giving $`O(m)`$ for that relative derivative. Leaf positions are equivalent by paired subtree swaps, branch exchange and seed translations. Therefore
```math
G_T=O(jmwD),\qquad
G_S=O(msD/w)\quad\text{for any }s\text{ leaf positions}. \qquad (16)
```
For $`|t-q|=O(1/\sqrt{ws})`$, $`s\ge w^{1+\epsilon}`$, integration of the relative derivative bound gives $`a(t)/a(q)=1+o(1)`$. Consequently $`R(t)=O(D(q))`$. This uses $m,j$ polylogarithmic and does not require a lower bound on the probability of an individual tree word.

## 3. Localizing the cutoff and the tree weight

For a tree zero set $Y$ let $`b_Y`$ be the least missing-edge count for rejection, with $`0,Q+1`$ representing the two constants. These numbers are nonincreasing under inclusion of $Y$. Write
```math
H_i(t)=\Pr[\mathrm{Bin}(Q,t)\ge i],\qquad
\beta_i(t)=\Pr[\mathrm{Bin}(Q-1,t)=i-1],
```
where the latter probability is zero outside its possible range. Then $`H'_i=Q\beta_i`$. By (14) and (15),
```math
\mathbb E_q\beta_{b_Y}(q)=G_Z/Q\ge c_1 D/\sqrt w,\qquad
\mathbb E_q H_{b_Y}(q)=R(q). \qquad (17)
```
The first identity holds by conditioning on the threshold at the sampled tree word. It is here that symmetry in **all edge positions** matters.

We record the elementary binomial estimates used below. For $`N=\Theta(w^2)`$, $`q=\Theta(1/w)`$, every individual point mass is $`O(1/\sqrt w)`$ and those within any fixed multiple of $`\sqrt w`$ of the mean are $`\Theta(1/\sqrt w)`$. More generally if $`\sigma=\sqrt{s/w}`$, $`s\ge w^{1+\epsilon}`$, the mass function of $`\mathrm{Bin}(s-1,q)`$ is at least $`c_A/\sigma`$ for $`|h-sq|\le A\sigma`$, with $A$ fixed. On $`|h-sq|\le \gamma\sigma\sqrt{\ln w}`$ it is at least $`w^{-\epsilon/4}/\sigma`$ for sufficiently small fixed $`\gamma=\gamma(\epsilon)\gt0`$. Indeed Stirling's estimate gives a modal mass of order $`1/\sigma`$ and the adjacent mass ratio $`(s-1-h)q/((h+1)(1-q))`$ has log of magnitude $`O((|h-sq|+1)/\sigma^2)`$ in these ranges. Sum from the mode. The graph bounds follow in the same way.

**Threshold location.** Let $`\mu=Qq`$. For a sufficiently large constant $A$, the tree probability of $`|b_Y-\mu|\le A\sqrt w`$ is at least a constant times $D$. To see this put $`\delta=w^{-3/2}`$. For $`i\gt\mu+A\sqrt w`$ and $`t\in[q+\delta/2,q+\delta]`$ we have
```math
\beta_i(t)\ge\exp(c_2 A-c_3)\beta_i(q).
```
Indeed the log derivative is $`(i-1-(Q-1)t)/(t(1-t))`$ for $`1\le i\le Q`$. For $`i\lt\mu-A\sqrt w`$ the same estimate holds on the corresponding interval below $q$ by reversing the direction. Integrating $`H_i'`$ gives in both cases
```math
\beta_i(q)\le O(\exp(-c_2 A))\, H_i(q+\delta)/\sqrt w .
```
By tree monotonicity $`\mathbb E_q H_{b_Y}(q+\delta)\le R(q+\delta)=O(D)`$. Both tails together are thus smaller than half of (17) for fixed large $A$. The upper bound on a single binomial mass proves the assertion.

**Tree location.** Fix any proposed set $S$ of $s$ allowed positions as above. There is a constant $B$ such that the event
```math
|b_Y-\mu|\le A\sqrt w,\qquad
\big||Y\cap S|-sq\big|\le B\sigma \qquad (18)
```
still has probability $`\Omega(D)`$. To prove it, change just the bias in $S$ to $`q\pm q/\sigma`$. On either side the first event alone has probability $`O(D)`$ under the new law. Indeed it forces conditional rejection probability bounded below under graph bias $q$, by the binomial estimates. Raising all biases to the larger of $q$ and the new bias bounds its contribution above by $`O(D)`$ using (16) and monotonicity. On each corresponding weight tail the likelihood ratio of the new law to the old one is at least $`\exp(c_4 B-c_5)`$. Its log is affine in the weight with slope of magnitude $`\Theta(1/\sigma)`$ and has bounded magnitude at the mean by the quadratic Taylor bound on $`\ln(1+x)`$. Thus the unwanted original probabilities are arbitrarily small multiples of $D$ for large fixed $B$. This relative estimate matters since $D$ itself can be very small.

## 4. Ordered intervals

Draw the positions outside $S$ independently at bias $q$. Inside $S$ choose a uniform random ordering and let $`Y_h`$ add the first $h$ positions to the fixed outside set. Put $`f_h=H_{b_{Y_h}}(q)`$. This sequence is nondecreasing. Mixing its ranks by an independent $`\mathrm{Bin}(s,q)`$ draws the original tree law. Consequently at least $`c_6 D`$ probability of chains visit (18). Moreover
```math
G_S=s\,\mathbb E\sum_{h=0}^{s-1}
\Pr[\mathrm{Bin}(s-1,q)=h]\,(f_{h+1}-f_h). \qquad (19)
```
This is the derivative in the $S$ bias alone. Condition on rank and differentiate its binomial probabilities, or expose a uniform pivotal position with the other positions independently drawn.

Take an inner interval of ranks centered at $sq$ with radius $`2B\sigma`$, and an outer one with radius $`\gamma\sigma\sqrt{\ln w}`$. Round endpoints inwards. Write $`\Delta_1,\Delta_2`$ for the endpoint increases of $f$ there. By nonnegativity and (19),
```math
\mathbb E\Delta_1\le O(\sigma G_S/s),\qquad
\mathbb E\Delta_2\le O(w^{\epsilon/4}\sigma G_S/s).
```
By Markov's inequality some chain visiting (18) satisfies both bounds with the right sides multiplied by $`O(1/D)`$. In fact a probability $`\Omega(D)`$ of chains does so. For general $S$, $`G_S\le G_T`$ implies $`\Delta_2=O(w^{\epsilon/4}jm/\sigma)=o(1)`$. At the visit both acceptance and rejection have probability bounded below by positive constants. Hence **all** rules on the outer interval are nonconstant and their cutoffs stay within $`O(\sqrt w)`$ of $`\mu`$ by the binomial tails. The two endpoint tree sets bound a whole subcube of that dimension in ranks. Monotonicity places every intermediate subset's cutoff between the same limits.

For leaf positions the sharper (16) gives $`\Delta_1=O(m\sigma/w)`$ and $`\Delta_2=O(w^{\epsilon/4}m\sigma/w)`$. Each unit change in a central threshold changes $f$ by at least a constant times $`1/\sqrt w`$, again by the point masses. For $`s\le w^{2-\epsilon}`$ this gives total cutoff change on the outer interval $`O(mw^{-\epsilon/4})=o(1)`$, hence zero. For the full set of leaves take any fixed $`\epsilon\lt1/2`$. The inner interval has length $`\Theta(\sqrt w)`$ and the total cutoff drop is $`O(m)`$. An integer nonincreasing sequence then has a constant block spanning $`\Omega(\sqrt w/m)`$ steps. Comparable endpoints of equal value give the whole constant subcube. This proves the claims.

The conclusion forces **long intervals of agreement** as well as the [large jumps elsewhere](nesting.md). A central count threshold on a tree subcube is easy to compute. Its presence alone does not force a large positive circuit.

[Intervals.lean](Intervals.lean) proves the weighted interval inequality, the constant-block extraction, extension from comparable endpoints, and the child multiplier inequality over rationals. The probability estimates, clique-number argument, identification of the pin data and asymptotic deductions are hand proofs.
