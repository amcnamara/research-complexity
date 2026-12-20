# Independent resolution check by deleting a column

CHECK · family 442 · `j20-check-resolution` · 20 December 2026 · start `7b66f0204`

**Confirmed** [MIX (1)](j20-mix-resolution.md) at `d53b9ee31`. Fix $`0\lt\epsilon\lt1`$ and take any simultaneous growth $`m,r\to\infty`$. The $m$ known pairs of disjoint groups of $r$ signs have sum vectors $`A,B`$. Write $`S=r\sqrt m`$, $`F=\{|A^\top B|\le w\}`$, with $`w\ge1`$. For the fair law conditioned on $F$, at $`w=o(S)`$, the log component count is asymptotic to $`m\log\min(\sqrt r,S/w)`$. For the worst quadratic background restricted to $F$ at $`w=O(S)`$ it is asymptotic to $`m\log r`$. Each competitor is a mixture on the full visible cube, with one hidden label, arbitrary quadratic scores and component limits. Only label count is priced. Error is whole-word TV. The challenge is geometric enforcement of a prescribed one-bit event, with no inference from samples.

My prior exposure included [the stable-rank band argument](j20-check-band.md) at `72023807a` and count smoothing. The former sees scale $`2m`$. The [exact grouped construction](j20-mix-grouped.md) at `d1fc0e632` pins integer levels. Before reading the proof I flagged biased disagreement masks, leverage on singular fragments, boundary atoms, slowly changing scales and ties. Below I replace subset maximization by a deletion argument and the information-to-product step by direct conditional domination.

## Determinant by exchangeability

Use the setting of the parent's (3), with fixed slab probability lower bound $`p\gt0`$. Two independent integer vectors have density bounds $`D_X,D_Y`$ relative to product references. On $d$ selected coordinates closed under the partner exchange $J$, reference atoms are at most $`\theta`$ and each vector has selected norm at most $`R_0\sqrt d`$, $`R_0\ge1`$. Draw $`4d`$ independent columns $`Y_j`$ against one common $X$. The simultaneous slab probability is at least $`p^{4d}`$ by conditional independence and Jensen. Put $`y_j=(JY_j)_{\rm sel}`$ and

```math
H=dI+\sum_{j=1}^{4d}y_jy_j^\top,\qquad a_j=y_j^\top H^{-1}y_j .
```

The sum of the $`a_j`$ is $`d-d\,\mathrm{tr}(H^{-1})\le d`$. At least half are at most $`1/2`$. Therefore for the permutation-invariant event $`E=\{\sqrt{\det H}\lt t\}`$,

```math
\Pr(E)\le 2\Pr(E,\ a_{4d}\le1/2).
```

Remove the last column $y$ to form $`H_-`$ independent of $y$. Then $`v=y^\top H_-^{-1}y`$ satisfies $`a_{4d}(1+v)=v`$ by multiplying out the inverse action on $y$. Hence on the right $`v\le1`$ and $`\sqrt{\det H_-}\lt t`$. Conditional on $`H_-`$, each selected lattice point has probability at most $`D_Y\theta^d`$. Disjoint unit cubes about points in this ellipsoid fit in its dilation by $`3/2`$, since $`H_-\succeq dI`$. The volume bound for the unit Euclidean ball gives

```math
\Pr(E)\le2D_Y(C\theta/\sqrt d)^d t .
```

With $`t=D_Y^{-1}(c_p\sqrt d/\theta)^d`$ and $`Cc_p\le p^4/4`$, this is at most $`p^{4d}/2`$. No nonsingularity of the original columns was imposed. For comparison, the parent’s exchange step in [Madan et al., COLT 2019, proof of Lemma 9, Claim 1](https://proceedings.mlr.press/v99/madan19a/madan19a.pdf#page=7) also works with the fixed regularizer. The exchange determinant ratio is $`(1-a_i)(1+a_j)+(y_i^\top H^{-1}y_j)^2`$. At the selected minimum $`a_i\le1/3`$, optimality thus bounds every exterior leverage by $`1/2`$. Deletion uses the entire sample in the row estimate instead.

For fixed columns with determinant above threshold, pay $`D_X`$ before fixing unselected coordinates under the product reference. These produce arbitrary offsets $`b_j`$. Every passing selected row $x$ has $`|x^\top y_j+b_j|\le w`$. Perturb by uniform unit-cube noise $e$. Then $`\mathbb E\sum_j(e^\top y_j)^2\le d^2R_0^2/3`$. Thus at least half of every passing cube satisfies

```math
d\|x+e\|^2+\sum_j((x+e)^\top y_j+b_j)^2\le C(d^2R_0^2+dw^2).
```

The minimum of the quadratic is nonnegative and its matrix is $H$. Integrating the smoothed reference of density at most $`\theta^d`$ bounds the simultaneous probability by $`2D_X\theta^d(C(\sqrt dR_0+w))^d/t`$. Comparing with $`p^{4d}/2`$ gives

```math
1\le D_XD_Y\big[C_p\theta^2(R_0+w/\sqrt d)\big]^d .
```

Fixing the exterior before paying the row density would be unsafe for an arbitrary competitor. The product reference is used at this step.

## From retention to independence

Let $`P=U(\cdot\mid F)`$ for a fair independent reference on signs, possibly with integer weights, and $`b=-\log U(F)`$. Take $M$ proposal labels and overlap at least $`\alpha=1-\epsilon`$. Split common mass by proposal posterior. Terms retaining fraction less than $`\alpha/2`$ together lose at most $`\alpha/2`$, so some remaining weighted term has mass at least $`\alpha/(2M)`$. Its normalized law $R$ satisfies both

```math
R\le(2/\alpha)q_j,\qquad R\le(2M/\alpha)e^b U
```

for the original component $`q_j`$. Draw twice under $R$. In the agreement mask, the agreeing and differing parts contribute vector sums $X,Y$, making the two observed vectors $`X+Y,X-Y`$. Polarization gives $`|X^\top JY|\le w`$. Under the doubled original component the two parts are independent conditional on the mask, by cancellation of crossing quadratic terms, also in closure on positive histories.

Choose a mask where the retained probability is at least one quarter of **each** of the original component and fair mask probabilities. The excluded masks have retained probability at most one half by summation. This permits additionally requiring the good fragment property below, whose retained failure tends to zero. At the chosen mask the retained joint law $`\mu`$ satisfies

```math
\mu\le(16/\alpha^2)P_X P_Y,\qquad \mu\le\Delta U_X U_Y,\qquad \Delta=4(2M/\alpha)^2e^{2b},
```

where $`P_X,P_Y`$ are the original conditional proposal sides and $`U_X,U_Y`$ the conditional fair fragment references. No independence of $`\mu`$ is required.

Write $`f,g`$ for the two proposal side densities relative to the fair sides. On $`fg\gt4\Delta`$, $`\mu`$ costs at most one quarter the product proposal, so the independent proposal gives at least $`3\alpha^2/64`$ mass to the slab with $`fg\le4\Delta`$. Drop densities below a sufficiently small fixed constant $c$ at a loss of at most $`2c`$. On what remains each density is at most $`4\Delta/c`$. Bin both log densities with step $`\eta m\log h`$ for fixed small $`\eta\gt0`$, using $`h=\min(\sqrt r,S/w)`$ or $`h=r`$ respectively. We can assume $`\log M=O(m\log h)`$ by the constructions and $`b=o(m\log h)`$ below. A bounded number of bin pairs suffices, so some pair has a fixed positive product mass meeting all tests. Condition on each bin separately. Normalization costs a constant, and the witness product bound at one passing point gives

```math
\log(D_XD_Y)\le2\log M+2\eta m\log h+o(m\log h).
```

This avoids squaring the joint density charge a second time.

## Two choices of reference

**Fair signs.** For even $m$ use collision of symmetric independent half sums, with probability at least $`c/(r\sqrt m)`$ at zero by the variance and Cauchy on an interval of that scale. An odd extra pair can hit zero or one with probability at least $`c/r`$ by central binomial probabilities. Thus $`b=O(\log r+\log m)`$ suffices at $`w\le\sqrt{mr}`$. For larger widths the comparison below gives $`b=\log h+O(1)`$. Both are little-oh of $`m\log h`$.

Except with fair probability $`\exp(-\Omega_\eta(mr))`$, at least $`(1-\eta)m`$ pairs have all four fragments of size at least $`r/4`$ by binomial tails and independence. The squared density bound for the retained pair costs only $`\exp(O(m\log h))`$, so these masks are available. Take these whole pairs, $`d\ge2(1-\eta)m`$ and $`\theta=C/\sqrt r`$. The reference sign exponential moment bounds the tail at squared norm $`C_1dr\log h`$ by $`2^{d/2}h^{-C_1d/4}`$. Large fixed $`C_1`$ beats each marginal density bound. Restrict independently to the two norm events, losing vanishing mass and preserving positive acceptance. In the slab estimate use $`R_0=\sqrt{C_1r\log h}`$. Since $`h\le\sqrt r`$ and $`w/(r\sqrt d)=O(1/h)`$, the lower charge is at least $`d(\log h-\tfrac12\log\log h-O(1))`$ in log density. Comparing and then sending $`\eta`$ to zero gives the claimed coefficient, however slowly $h$ diverges.

**Tied signs.** Use even $`L\asymp\sqrt{\log r}`$ replicas of each binary weight through $`2^{k-1}`$, taking maximal $k$ under the size constraint with one spare sign for odd $r$. Pin the remaining balanced signs. Equality and pins are quadratic. Passing to representatives leaves independent fair signs before the band. Conditioning a competitor on all ties and pins increases its masses on that support, with at most the original number of labels. Positive conditional components stay quadratic on representatives by substitution, including limits by continuity.

Half-sum collision now costs at most a factor $`Cr^2\sqrt m`$. For an odd extra pair, each group can cancel its two halves of replicas with probability at least $`1/(2r+1)`$ by symmetry and collision. The optional signs give absolute product at most one. Thus $`b=O(\log r+\log m)`$. In a fragment each missing binary weight costs probability $`2^{-L}`$, independently across weights. A union bound over subsets, fragments and pairs gives failure $`\exp(-\Omega_\eta(mkL))`$ for keeping $`(1-\eta)m`$ whole pairs with at least $`(1-\eta/3)k`$ weights per fragment. This beats the retained density since $`k\sim\log_2 r`$. One representative per weight gives distinct signed sums even after fixing all other signs. Hence $`\theta\le r^{-1+\eta}`$. Take $`R_0=r`$, so $`w/\sqrt d=O(r)`$. The log charge is at least $`d((1-2\eta)\log r-O(1))`$, yielding coefficient one. Fixed positive slack permits finite strength approximations as well.

## Construction and order of limits

Pin left sums and an exact score by penalties on squared affine constraints. The number of cells is at most $`(r+1)^m(2\lfloor w\rfloor+1)`$, with the last log negligible against $`m\log r`$. This works for every restricted background by compactness. Under the fair target at narrow width keep only left vectors with squared norm at most $`mr\log r`$. The omitted reference mass is at most $`2^{m/2}r^{-m/4}`$, negligible even after conditioning by the central mass bound. Unit cubes give at most $`(C\sqrt{r\log r})^m`$ retained vectors.

In the other range $`\sqrt{mr}\le w\le C_0 S`$ put $`q=S/w`$ and $`R_B=\|B\|/\sqrt{mr}`$. Conditional on nonzero $B$, the standardized score is a sum of independent centered signs with coefficients $`B_i/(\sqrt r\|B\|)`$ repeated $r$ times. [Vershynin v1, Theorem 0.1](https://arxiv.org/pdf/2602.06234v1#page=1) bounds the CDF error by $`C\max_i |B_i|/(\sqrt r\|B\|)`$. The ratio after removing $`1/\sqrt r`$ is bounded and vanishes in probability by fourth moments, giving mean error $`o(1/q)`$. This also controls closed endpoints by taking left limits. The atom at zero vector costs at most $`(C/\sqrt r)^m`$. Unit-cube counting gives $`\Pr(R_B\le u)\le(Cu)^m`$ above $`1/\sqrt r`$, and for smaller positive values the reciprocal is bounded by $`\sqrt{mr}`$. Integrating gives bounded mean reciprocal away from zero. Hence band mass is comparable to $`1/q`$, using typical $`R_B`$ for the lower estimate.

In (2) integrating the first Gaussian chooses $`z=A+\sigma G_m`$ with $`\sigma=\delta w/\sqrt{mr}`$. Integrating the other Gaussian in its center gives the band probability after independent noise of conditional standard deviation $`\delta w\sqrt{1+R_B^2}`$. Compare the shifted and original intervals using the preceding CDF bound. The expected absolute indicator error after integration is $`O(\delta/q)+o(1/q)`$ by the bounded reciprocal estimate. Choose small fixed $`\delta`$ for the prescribed TV. Restrict $z$ to radius $`L_0\sqrt{mr\log Q_0}`$, $`Q_0=\max(2,q)`$. For sufficiently large fixed $`L_0`$ this loses $`o(1/q)`$ by the subgaussian moment of the noisy left sums. Uniform volume sampling times the domain volume now gives nonnegative weights bounded by $`D=(C Q_0\sqrt{\log Q_0}/\delta)^m C/\delta`$. With $M$ samples their integrated expected absolute deviation is $`O(\sqrt{D/(Mq)})`$ by the second moment and Cauchy. Taking $`M=\lceil C_{\epsilon,C_0}DQ_0\rceil`$ and normalizing by the resulting mass gives TV at most $`\epsilon`$ for some draw. Each term is an exponential quadratic in visible signs. Component probabilities are proportional to their actual normalizers. When $`q\to\infty`$, both $`\log Q_0`$ outside the dimension factor and $`m\log\log Q_0`$ are negligible against $`m\log q`$. Splitting subsequences across the crossover covers arbitrary relative growth.

[Exact controls](j20-check-resolution.py) check 345 determinant thresholds on weighted column multisets, including raw singular matrices and scale $`2^{257}`$. On six integer bands they compute the relative boundary mass $u$. At fixed size the limit of vanishing noise still incurs TV $`u(1-u)/(2-u)`$ because boundary atoms receive half weight. At $`m=r=w=4`$ this exceeds 0.17. The proof needs the asymptotic CDF control. [Lean](j20-check-resolution.lean) checks the omission count, external leverage and bad density cell at trust zero with standard axioms. Parent replays passed. Matrix, probability and construction arguments remain hand proofs. No high-temperature extension, biased pair LP or priority claim.
