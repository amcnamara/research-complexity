# Minimum-size images with repeated input wires

We prove a sampling estimate for the [stages of the graph argument](https://github.com/amcnamara/research-complexity/blob/4475defccf1b6128917550d171ef41bea599ae3b/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-dags/stages.md). It will let us require that **many weighted sums remain low on the same positive** while still deleting many positions protected by one reserve mask. A bound in expectation on each sum separately would not suffice.

Write $`s=\lceil k/2\rceil`$, $`k=\Theta(\sqrt m)`$ and $`c=\Theta(k/\log m)`$ as for the fixed seed on $`\mathbb F_m`$. We use $s$ distinct evaluation arguments. On $`1,\ldots,k`$ the map $`t\mapsto (2t-k-1)^2`$ has exactly $s$ values in the field for large $m$. Take a uniform polynomial of degree below $`\lceil c/2\rceil`$ on those values. The composite has degree below $c$. Denote the ordered $s$ evaluations on the distinct arguments by $`Y_1,\ldots,Y_s`$ and their image by $Y$. They are $`\lceil c/2\rceil`$-wise independent uniform by interpolation. On the event of distinct evaluations, $Y$ is a qualifying support of **minimum size**. Output affine maps preserve both this law and the family of all qualifying supports.

## One weighted word

Fix constants $`C\ge1`$ and $`0\lt\lambda\lt1`$. Give each position $x$ nonnegative weights $`w_{lx}`$ in any finite list of rows $l$, satisfying

```math
\sum_x w_{lx}\le(1-\lambda)m,\qquad
\sum_{l,x}w_{lx}\le Cm. \qquad (1)
```

There exist constants $`\epsilon,\theta\gt0`$ depending only on these bounds and the seed scale such that for any $j$ with $`w_j=\sum_l w_{lj}\le\epsilon s`$, conditional on $`Y_1=j`$, with probability at least $`\theta`$ the evaluations are distinct and

```math
\sum_{x\in Y}w_{lx}\le (1-\lambda/2)s\qquad\text{for all }l. \qquad (2)
```

The same holds forcing any other evaluation. The number of excluded positions is at most $`Cm/(\epsilon s)=o(m)`$.

**Proof.** Exclude the set $H$ of positions with $`w_x\gt\epsilon s`$. Let $G$ be the event of avoiding $H$ with all evaluations distinct. With fully independent draws after the first, its probability is bounded below by a positive constant for fixed $`\epsilon`$, since $`|H|=O(m/s)`$ and $`s^2/m=O(1)`$. Indeed the probability is the product of $`1-(|H|+a)/m`$ for $`a=1,\ldots,s-1`$.

We record why the same calculation is accurate up to $`o(1)`$ under the actual independence, uniformly even after specifying **up to two more** evaluations. A collision or excluded value already specified gives zero in both models. Otherwise there are $`N=s-O(1)`$ draws left and a forbidden set of size $`h_0=|H|+O(1)=O(m/s)`$ including the fixed points. Count single-draw hits on this set and equal pairs among the remaining draws. For any fixed $d$, the expected binomial coefficient of order $d$ of this count is the same in the two models for large $m$, since it uses at most $`2d`$ additional draws. It is bounded by

```math
\frac{1}{d!}\left(\frac{Nh_0}{m}+\frac{\binom N2}{m}\right)^d+o(1).
```

The displayed term bounds selections of $d$ events on disjoint draws. For overlapping events join draw indices by the selected equalities and mark indices subject to a hit. A connected component on $v$ draws contributes at most $`O_d(N^v m^{1-v})`$ including its index choices, times $`h_0/m`$ when marked. Single marked vertices and unmarked pairs contribute bounded factors. A marked pair or any component on at least three vertices contributes $`o(1)`$. These exhaust overlaps since events are distinct and there are finitely many patterns for fixed $d$. Consecutive Bonferroni truncations therefore bound the difference of the two zero-event probabilities by a quantity with limsup at most $`B^d/d!`$ for a fixed $B$. Taking $d$ arbitrarily large proves the assertion.

Given $G$ and the fixed first value, the fully independent model samples the other values without replacement from the allowed points except $j$. Let $`X_l=\sum_a w_{l,Y_a}`$ and $`\mu_l`$ its mean in that conditional model. For small $`\epsilon\le\lambda/8`$ and large $m$,

```math
\mu_l\le(1-3\lambda/4)s,\qquad
\sum_l\mu_l\le(2C+1)s,\qquad
\sum_l\mathrm{Var}(X_l)\le\epsilon s\sum_l\mu_l .
```

Indeed the denominator for the remaining draws is $`m-o(m)`$, the fixed point adds at most $`\epsilon s`$ in total, and sampling without replacement gives nonpositive covariance for repeated draws of a given row's weight. Each sampled weight is at most $`\epsilon s`$.

Under the actual law conditional on the same event and fixed value, all one- and two-draw assignment probabilities with positive mass in that model agree up to a uniform factor $`1+o(1)`$, by the preceding conditional estimate and the constant lower bound. Impossible assignments agree exactly. Hence the expectation of $`\sum_l(X_l-\mu_l)^2`$ is at most $`\epsilon(2C+1)s^2+o(s^2)`$. To see the error bound, expand the squares. Each sum of nonnegative terms for the second moments or mean products is $`O(s^2)`$ before transfer. For small enough fixed $`\epsilon`$ the probability of even one deviation above $`\lambda s/4`$ is less than $`1/2`$. Multiplying by the lower bound for $G$ proves (2).

## Combining with deletions paid for by a reserve

Use nested product masks on this word, independent of the evaluations. Take a small fixed final density $p$ and an initial density $`r_0=p/2`$. At any $`r\in[r_0,p]`$ choose $S$ minimizing $`|S\setminus R_r|`$ among qualifying supports inside $`R_r\cup Y`$, breaking ties deterministically. Put $`Z=S\setminus R_r`$. When the evaluations collide put $`S=Z=\varnothing`$ instead. For any fixed $`\nu\gt0`$ we may take $p$ so small that with probability $`1-o(1)`$ every qualifying support meets $`R_p`$ in at most $`\nu s`$ positions, since $`m^c2^kp^{\nu s}\le 2^{-k}`$ eventually. On this event with distinct evaluations,

```math
|Y\setminus Z|\le\nu s,\qquad |S\setminus Y|\le\nu s . \qquad (3)
```

Choose a uniform invertible affine map $`\phi`$ **after** these choices and write primes for transformed sets. A candidate $j$ as above has a reserve requirement depending on the bits of $`R'_{r_0}`$ in a deterministic set $`H_j`$ of $`O((\log m)^3)`$ positions excluding $j$, and on independent outside masks $O$. The dependence may be arbitrary. Suppose that with a fresh product reserve and these outside masks its probability is at least a constant $`\beta\gt0`$.

For $`\nu`$ sufficiently small depending only on $`C,\lambda,\theta`$, and then $p$ sufficiently small as above, we have

```math
\Pr\left[j\in Z',\ \text{requirement met},\ \forall l:\sum_{x\in S'} w_{lx}\le(1-\lambda/4)s\right]\ge \frac{\beta\theta s}{8m} . \qquad (4)
```

The lower bound holds eventually for every fixed $`\beta`$, including one chosen **after** $p$. This order is needed in the application.

**Proof.** Condition on $O$ and let $b$ be the resulting success probability on a fresh reserve. Restrict to $`b\ge\beta/2`$, which retains at least $`\beta/2`$ in the mean of $b$. For a fixed $a$ use the $`m-1`$ maps $`\phi_h(y)=j+h(y-a)`$ for nonzero $h$. Let $`I_{a,h}`$ be the indicator of reserve success under this map. With probability $`1-o(1)`$ over the original word reserve we have, for every $a$ and every $`y\ne a`$,

```math
\begin{aligned}
\frac{1}{m-1}\sum_h I_{a,h}&\le 2b,\\[0pt]
\frac{1}{m-1}\sum_h I_{a,h}\,v_{\phi_h(y)}&\le 3bC/s,\qquad v_x=\min(1,w_x/s).
\end{aligned} \qquad (5)
```

For fixed $a$, preimages of $`H_j`$ for each multiplier intersect those of at most $`|H_j|^2`$ others, by ratios of nonzero differences from $j$. Color the intersection graph greedily with at most $`1+|H_j|^2`$ colors. Indicators within a color are jointly independent. Each has mean $b$. For the second sum the weights in $`[0,1]`$ total at most $`Cm/s`$ by the permutation of positions other than $j$. For the first sum use unit weights. To spell out concentration, for independent weighted indicators of mean sum $`\mu`$ the probability of a sum above $`2\mu+t`$ is at most $`\exp(-t)`$ by the exponential moment at one, since $`\exp(x)-1\le(\exp(1)-1)x`$ for $`0\le x\le1`$. For the first sum use instead the bound above $`1.8\mu+t`$, valid by the same argument. Distribute the slack in (5) evenly among the colors. It is at least a constant times $`bm/s`$ in total for each bound. Since $`b\ge\beta/2`$ and $`m/s=\Theta(\sqrt m)`$ this allows the union bound over colors and all pairs. This proves (5) with failure $`o(1)`$ uniformly in the specified outside masks.

First count members $a$ of $Y$ with distinct evaluations, reserve success, and (2) on the transformed $Y$, averaging over the multipliers sending $a$ to $j$. The expected sum of these fractions is at least $`b\theta s`$. Indeed for each evaluation condition on its value $a$, and for each multiplier use affine invariance with this evaluation mapped to $j$. The reserve is independent of the evaluations before choosing $S$. We have counted each point only once on distinct samples.

Subtract $`o(s)`$ for failure of (3) or (5). Dropping $`Y\setminus Z`$ costs at most $`2b\nu s`$ by (5). For each remaining $a$, the mean over multipliers of the indicator of reserve success times the total capped weight of the extra points $`S\setminus Y`$ is at most $`3bC\nu`$ by (5). This bound holds for **any** choice of those extra points satisfying (3). If some row gains more than $`\lambda s/4`$ from them, the total capped weight exceeds $`\lambda/4`$. Thus the additional loss in the sum is at most $`12bC\nu s/\lambda`$. Choose $`\nu`$ with $`2\nu+12C\nu/\lambda\lt\theta/2`$. The resulting expected sum is at least $`b\theta s/4`$ eventually.

Finally the chance of sending a given $a$ to $j$ is $`1/m`$ and these events for distinct $a$ are disjoint. Divide the expected sum by $m$ and integrate over $O$ to get (4). The calculation for each candidate concerns a single common uniform map and mask. It does not choose a different physical circuit or a different experiment for each position.
