# Matching clipped comparison at a prescribed degree

Keep the [native setting](boundary.md#the-two-conclusions) at `b9e18891b269eca32806d28eab3e5ed45ab2d6f5`. In particular $`h\ge3`$ and $`C\gt0`$ are fixed, $`1\le q\le C\ell`$ with $`\ell=\log_2 N`$. Let $`1\le D\le\ell^c`$ for fixed $c$. Suppose that every interval of $D$ consecutive weights has one positive HC answer of size at most $`N^B`$. Alternatively for $`D=1`$ assume ordinary HC size at most $`N^B`$. Fix any real

```math
A\gt\max(1,B).
```

For all sufficiently large orders there is one finite law independent of the input, with **worst-case** sum of binary size and total auxiliary descriptions at most $`N^A`$, achieving on every middle-third input

```math
2\Pr(\text{correct})-1\ \ge\ \Omega_{h,C}\left(D G/N\right).
\qquad (12)
```

Here $`M=(A\ell)^{h-1}`$, $`b=\lfloor\log_2 M\rfloor`$, $`a=\min(q,b)`$ and $`G=2^a-1+M\sqrt{q-a}`$. In particular the same degree parameter enters this estimate and [the upper bound (9)](boundary.md). The starting order may depend on all fixed parameters including the slack $`A-B`$.

## A grid small enough for all frozen copies

Use only

```math
Q=\min(q,\lfloor\ell/2\rfloor),\qquad
g=\lfloor A\ell/(16h)\rfloor,\qquad b'=\lfloor\log_2(g^{h-1})\rfloor,\qquad
s=\min(Q-1,b'),\quad u=Q-s,\quad R=2^s .
```

Assume $`g\ge1`$ as holds eventually. The $s$ initial NOTs choose an index. The $`u\ge1`$ fresh NOTs make the comparison. We have

```math
0\le b-b'\le 1+(h-1)\log_2(32h),\qquad
R\sqrt u\asymp_{h,C}G . \qquad (13)
```

Indeed $`g\ge A\ell/(32h)`$ eventually. Replacing $q$ by $Q$ changes $G$ by at most a fixed factor since $`b=o(\ell)`$ and when the cap is reduced both residuals are of order $`\ell`$. If $`Q\le b`$, then $`1\le Q-s\le 1+b-b'`$ and $R$ is within a depth-dependent factor of $`2^Q`$. If $`Q\gt b`$, then $`s=b'`$, $`R=\Theta_h(M)`$ and $`u=(Q-b)+(b-b')`$. This includes $`Q=b+1`$. For $`Q=1`$ take no initial search. A constant loss in grid size moves the crossover by only a bounded number of answers for fixed $h$.

## Test and local slope

Take $`k=\lfloor R^{1/(h-1)}\rfloor`$. Use a single slot if $`k=1`$. Otherwise use the [alternating positive formula (16)](../sim-limit-adaptive/depth.md#an-adjustable-positive-test) at `dc9018452b80c90e65647525126fa18dd97fe2f2` with bottom fan-in $k$ and an OR at the root. For independent slots of bias $z$, let the rare probability at an AND mean its probability of one and at an OR its probability of zero. At the first level $`u_1(z)`$ is $`z^k`$ for AND or $`(1-z)^k`$ for OR. Put

```math
f_i=\left\lfloor\frac{k}{u_{i-1}(1/2)}\right\rfloor,\quad
u_i(z)=(1-u_{i-1}(z))^{f_i}\quad (2\le i\le h-1),
\qquad f_h=\lfloor1/u_{h-1}(1/2)\rfloor .
```

Write $`P(z)=1-(1-u_{h-1}(z))^{f_h}`$, or $`P(z)=z`$ in the single-slot case. For each fixed $`c_1`$, on $`[1/8,7/8]`$ within $`c_1/R`$ of $`1/2`$,

```math
P(z),\ 1-P(z)=\Omega_{h,c_1}(1),\qquad
P'(z)=\Theta_{h,c_1}(R). \qquad (14)
```

For clarity, as $k$ grows, $`u_1(1/2)=2^{-k}`$ and all the later nonroot rare probabilities at $`1/2`$ are $`\exp(-k+o(1))`$, by $`f_i u_{i-1}(1/2)=k+o(1)`$ and $`f_i u_{i-1}(1/2)^2=o(1)`$. The absolute logarithmic derivative at the bottom is of order $k$. If the logarithmic derivative at level $i$ has magnitude $`\Theta_h(k^i)`$ on the window, the change in log probability there is $`O_h(k^i/R)`$, with constants also depending on $`c_1`$. For $`i\lt h-1`$ this tends to zero, so the next multiplier $`f_{i+1}u_i/(1-u_i)`$ has order $k$. At $`i=h-1`$ the log change is bounded, hence $`f_h u_{h-1}=\Theta(1)`$. Differentiating the last OR gives (14) since $`k^{h-1}\le R\lt(k+1)^{h-1}`$. For bounded $k$ there are only finitely many grids at fixed $h$ and the derivative is strictly positive throughout the compact interval.

The number of slots $`L_*`$ obeys

```math
\log_2 L_*\le 3h k+O_h(1),\qquad L_*\le O_h(N^{3A/16}).
\qquad (15)
```

Indeed the bottom fan-in is $k$, the interior fan-ins are bounded by $`k\exp(k+o(1))`$ as $k$ grows, and the top by $`\exp(k+o(1))`$. Increase the depth-dependent constant for bounded values. Now $`k\le g`$. Each formula costs $`O_h(L_*)`$ binary gates and the same order of auxiliary description size.

## One law on every input

Put $`K=\max(1,R-1)`$. Use [nested slots and the complemented prefix selector (17)](../sim-limit-adaptive/depth.md#one-ordered-family-in-a-single-draw) with indices $`1\le j\le K`$. Independently for each slot sample an input position uniformly with replacement and an integer uniformly in $`[1,2(K+1)]`$. Use one up to $`K+1-j`$, then the sampled bit up to $`2(K+1)-j`$, then zero. Share these choices across all indices within each family. The tests $`G_j`$ decrease weakly in $j$ on every word. For any **fixed** word of weight $W$ the slots at one index are independent in the draw law. Its test is true with probability

```math
p_j(W)=P\left(\tfrac12(1+W/N-j/(K+1))\right).
```

For $`s\ge1`$, recover the number $T$ of true tests of the initial family with $s$ NOTs by the cited binary search. With $i$ answers denoting $z$ in binary and $`H=2^i-1`$, the complemented answers give $`H-z`$. Use the OR over $`b_0=0,\ldots,H`$ of the conjunction of $`[H-z\ge H-b_0]`$ with $`G_{(2b_0+1)2^{s-i-1}}`$. The least qualifying $`b_0`$ determines the OR, which is the next midpoint test. If $`s=0`$, omit this family and put $`T=0`$.

For each of the $u$ remaining NOTs use a fresh independent family at index $`j=\min(T+1,K)`$. For $`s\ge1`$ take the OR over $`i=0,\ldots,K`$ of $`[K-T\ge K-i]`$ AND $`G^{\rm fresh}_{\min(i+1,K)}`$. At $`s=0`$ take the sole test. All these comparisons are positive in available complement wires. Freezing **any** earlier prefix leaves a single test function by nesting, including prefixes never reached. Thus depth at most $h$ suffices in all frozen descriptions.

For each central word choose for analysis the nearest index $j$ to $`W/N`$ on the grid $`j/(K+1)`$. The event $`T=j-1`$ has probability $`\Omega_h(1)`$ by integrating (14) over the grid spacing in the argument, $`1/(2(K+1))`$, between $j$ and $`j-1`$ when $`j\ge2`$. At $`j=1`$ use $`1-p_1(W)`$ or certainty with no search. The arguments all stay in the stated window for a fixed $`c_1`$, including shifts $`W\pm D`$, since $`RD=o(N)`$. The two increments of $`p_j`$ from $`W-D`$ to $W$ and from $W$ to $`W+D`$ are consequently both $`\Theta_h(DR/N)`$.

## The comparison and its price

Condition on the input and the bucket $T$. The $u$ fresh answers at its selected index have count $`X\sim\mathrm{Bin}(u,p_j(W))`$. Use [the fresh comparison (4)–(5)](../sim-limit-advantage/groups.md#compare-at-the-selected-index) at `28671e5f1665534ec0cc6654c357d9a27845a4c8` with the [two clips](../sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d`.

Independently prepare $u$ uniform quantiles and store for each index the first weights reaching them under $`p_j`$, with $`N+1`$ for missing marks. The finite set of rational probabilities permits a uniform positive grid through one with a common denominator. Only integer weights are stored. The synthetic count of marks reached at $W$ is an independent copy of $X$ in the conditioning. Accept a synthetic win with fair ties, giving conditional mean $`1/2`$. After fixing $X$ and the tie mode, this is a weight cut at $`L_0`$, the mark of rank $X$ in inclusive mode or $`X+1`$ in strict mode. Ranks zero and $`u+1`$ have weights zero and $`N+1`$.

By an independent fair coin take a clipped HC answer on $`[L_0-D,L_0-1]`$ or $`[L_0,L_0+D-1]`$. Trim at the ends by threshold masks on a containing interval, or use a constant for an empty interval. The signed gain is $`\Pr(W\lt L_0\le W+D)`$ on yes words and $`\Pr(W-D\lt L_0\le W)`$ on no words. It is nonnegative in every bucket. In both comparisons the real count stays at $W$. At the useful bucket denote the appropriate one-slot synthetic increment by $`\delta`$. The other $`u-1`$ real and synthetic counts agree at $W$ with probability at least $`1/(6\sqrt u)`$ by [the collision estimate](../sim-limit-advantage/groups.md#exact-price-of-ties-and-coincident-switches). Exclude additional synthetic changes at cost at most $`(u-1)\delta`$. Each single change on this equality event gains half a vote regardless of the real bit at that slot. The disjoint events therefore give at least

```math
\frac{u\delta}2\left(\frac1{6\sqrt u}-(u-1)\delta\right)
=\Omega_h(DR\sqrt u/N).
```

Here $`u^{3/2}\delta=o(1)`$ uniformly. The useful bucket has constant probability, so (13) proves (12). All random decisions and tables precede the input.

**Accounting.** Even charging one formula per frozen node costs $`O_h(2^Q L_*)=O_h(N^{1/2+3A/16})`$ by (15). Binary implementation of every sampled family costs at most $`O_h((u+1)K L_*)`$. All prefix comparisons have total input weight at most $K$ each, so repeated wires and prefix counting take polynomial cost in $`K+Q`$. Select bucket and count by the two available polarities of each paid test, using at least $x$ answers and at least $`u-x`$ complements for count $x$. The table needs at most $`(K+1)(u+1)`$ branches with one clipped answer each. For the provisional response fix both polarities of the selected transcript in these selectors. All $`s+u=Q`$ actual negations are paid.

For weight thresholds use a binary [Batcher network](https://doi.org/10.1145/1468075.1468121) of $`O(N\log^2(N+2))`$ positive gates, padding with zeros. For $`D=1`$ under the ordinary premise, on known weight $l$ the sorted output complements are constants. By [the reverse comparison in the singleton construction](../../reports/singleton-read.md#gate-construction) at `391e003041076de22bac42a6783f68590b2a9cbd`, for saved comparator inputs $`x,y`$ recover $`\neg x`$ by $`\neg(x\lor y)\lor(y\land\neg(x\land y))`$ and exchange the inputs for $`\neg y`$. Walk backwards to recover all complemented inputs on that layer at linear cost in the network size. Compute both polarities of each ordinary gate by positive logic and swapping wires at a NOT. Mask the answer by the lower threshold and OR the strict upper threshold, so behavior of the recovered complements off that layer is immaterial.

Consequently the binary size has exponent at most $`\max(1,B,3A/16)+o(1)`$ in $N$, since $`K+Q`$ is polylogarithmic for fixed parameters. Also $`1/2+3A/16\lt A`$. The cost sum fits $`N^A`$ eventually. This proves the claim with a strict gap above the supply exponent. No equality of budgets at $`A=B`$ is asserted.

## Checks

[grid.py](grid.py) checks 49,152 variable caps at depths three through ten using $`\lfloor\ell\rfloor`$ for the integer comparison rate. It separately checks 8,292 signed gains in both directions for the actual formulas at depths three through eight, using the outward integer rounding primitives of [the depth-three replay](../sim-limit-depth/depth.py). Each fan-in floor is certified by equal endpoint floors. The schedules include 72 zero caps, 305 one-fresh-test cases and 386 multiple-fresh-test cases. Zero caps are counted separately without a comparison. The script uses a conservative finite constant against $`D R\sqrt u/N`$. These calculations do not establish uniform asymptotics, which are hand proofs.
