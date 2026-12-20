# Tolerant private uniformity with an adaptive choice of channels

COINS · `j20-coins-adaptive-design` · 20 December 2026 · start `b9ff2916a`

## Result

**The sample price survives the path restriction.** There are $k$ cells. Distinguish TV from uniform at most $`0.01`$ versus at least $`0.10`$, with success at least $`2/3`$ on every promised law. Each user gets one fresh iid sample. Before that sample, the referee chooses a binary channel using any independent public tape and the entire history. Each reply has local privacy parameter one conditional on that tape and history, with fresh private coins. Computation is free. Allow arbitrarily many possible channels, requiring at most $m$ distinct ones on each realized path. For $`m\ge1`$ the optimal sample size as $k$ grows is uniformly

```math
 \Theta\left(\frac{k^2}{\log^3(1+\min(k,m))}\right). \qquad (1)
```

The upper bound is the noninteractive subset and Cauchy construction in [the fixed-menu theorem](j20-coins-private-design.md#matching-design) `371ccef09`, independently checked at [the fixed-menu review](j20-check-private-design.md) `634725cef`. The lower bound below requires only that on every path the span of all rows $`(W(1\mid j))_{j=1}^k`$ used on it, together with the constant row, has dimension at most $`r=\min(k,m+1)`$. In particular subpolynomially many distinct channels along each path cannot attain the unrestricted sample optimum at [VALUE](j20-value-private-hull.md) `0b251216d`, checked at [CHECK](j20-check-private-hull.md) `3856efce9`.

The projection in the fixed-menu proof depends on the answers here. Two changes handle this dependence. We bound moments of the noise score in the directions chosen along the path by looking just **before** each new direction is used. We then compare one-coordinate perturbations up to the first exceptional selection, shifting the noise along the **previous** span. This permits a sum over coordinates under one common reference experiment.

## Common reference law

Fix the public tape. The interaction is a finite binary tree of depth $N$. Delete impossible branches. Local privacy implies that an output possible at a node is possible there on every input. Thus all remaining paths are reachable, and the cap applies. The argument is uniform in the tape.

As in [the fixed-menu input construction](j20-coins-private-design.md#common-inputs-for-every-design), take $`\eta=10^{-3}`$, an integer $`2\le L=O(\log k)`$ and $`B=A L^2`$ for a sufficiently large fixed $A$. Take mean-one laws $`\mu_0,\mu_1`$ on $`\{0\}\cup[1,B]`$ matching through moment $L$ and giving the positive part of this support probabilities at least $`1-\eta`$ and at most $`\eta`$, respectively. See [VALUE (9)](j20-value-private-hull.md#two-nearly-opposite-distances-with-matching-moments).

For $`0\le t\le1`$ let the raw vector $U$ have iid entries from $`\mu_t=(1-t)\mu_0+t\mu_1`$, using the endpoint laws at zero and one. Independently add a noise vector $H$ with product density $f$ on the open cube $`(\eta,2\eta)^k`$, each factor proportional to

```math
 ((h_j-\eta)(2\eta-h_j))^M,\qquad M=100r.
```

Normalize $`U+H`$ to get the input law. At the endpoints the promises hold except with probability $`o(1)`$. Indeed the discrepancy of overlap with uniform from the fraction of positive raw entries is at most $`4\eta+|k^{-1}\sum_i U_i-1|`$. Use $`\mathbb E U_i^2\le B`$ and concentration of the positive fraction as in the fixed-menu proof.

Write $`p_y(U,h)`$ for the probability of leaf $y$ given the two vectors. Let $`p_y^i(z,h)`$ replace $`U_i`$ by $z$, keeping all noise entries. Precise continuation to signed and complex arguments is given below. The endpoint transcript laws are separated in TV by at least $`1/3-o(1)`$ after including the tape if the test succeeds. On the other hand, differentiate the finite product of mixing laws with respect to $t$. Conditional on the tape, twice the endpoint TV is bounded by the integral over $t$ of the expectation over $U$ of

```math
 \sum_{i,y}\left|\int (\mu_1-\mu_0)(du)  \int f(h)\,p_y^i(u,h)\,dh\right|. \qquad (2)
```

The extra reference entry $`U_i`$ is unused inside the absolute value but will determine the translation for coordinate $i$. All bounds below hold for **each fixed** $`U\in[0,B]^k`$. We use $`\mathbb E`$ for drawing $H$ and then following the reference tree at this fixed $U$.

## Adaptive control of the projected score

Include the constant unit direction before the first question. Each time the next row increases the span, append its normalized orthogonal residual to the basis. Call such an addition, including the constant direction, an innovation. It is determined by the prefix before the new answer arrives. There are at most $r$ innovations along any path. For projection $P$ onto any current span set

```math
 s=\nabla\log f,\qquad D=-\nabla^2\log f,\qquad  R(P,h)^2=\|Ps\|^2+\mathrm{tr}(PD),\qquad  t_i(P)=\|Pe_i\|.
```

Both $R$ and $`t_i`$ are nondecreasing along a path at fixed $h$. We prove for the terminal projection $`P_*`$ that

```math
 \mathbb E R(P_*,H)^4\le C r^4. \qquad (3)
```

All constants can depend on the fixed noise interval. Write $`a=h_j-\eta`$ and $`b=2\eta-h_j`$. Then $`s_j=M(1/a-1/b)`$ and $`D_{jj}=M(1/a^2+1/b^2)`$. The smaller reciprocal is at most $`2/\eta`$, so with $`W=16M/\eta^2`$ we have $`D_{jj}\le W+2s_j^2/M`$.

At any innovation condition on its prefix. Let $P$ be the **old** projection, initially zero. Use $`E`$ for this conditional expectation. Its density is proportional to $f$ times the prefix likelihood. The latter has zero directional derivative in every direction orthogonal to $P$'s range. Indeed all preceding numerators and the denominator use that span. At the initial empty prefix the likelihood is constant. For a unit vector $v$ orthogonal to the old span, integration by parts therefore gives

```math
 E[(v^\top s)^4]=3E[(v^\top s)^2\,v^\top Dv]  \quad\Longrightarrow\quad E[(v^\top s)^4]\le9 E[(v^\top Dv)^2].
```

Integrate the directional derivative of $`(v^\top s)^3`$ times the conditional density, using the product rule. All boundary terms vanish because the density has power $M$ at the faces and the likelihood and its first derivatives are bounded for fixed tree and $k$. The implication follows by Cauchy–Schwarz.

Write $`K=\max_j E s_j^4`$ and $`F_P=E\|Ps\|^4`$. For **any** unit vector $w$ fixed by the prefix, Jensen gives $`E[(w^\top Dw)^2]\le2W^2+8K/M^2`$. Split $`e_j`$ along the old span and its complement. The projected term has fourth moment at most $`F_P`$, and the other is bounded by the integration estimate after normalizing any nonzero residual. Hence

```math
 K\le 8F_P+144 W^2+576K/M^2,\qquad  E[(w^\top Dw)^2]\le 3W^2+128 F_P/M^2 . \qquad (4)
```

This absorption controls a coordinate chosen using the history even though a maximum of the scores themselves need not have a dimension-free moment.

Set $`F=\mathbb E\|P_*s\|^4`$ and $`G=\mathbb E[\mathrm{tr}(P_* D)^2]`$. Apply Cauchy–Schwarz to each sum over at most $r$ orthonormal innovations. At each node use (4), and for the score use also the factor nine. When summed with the prefix probabilities, the $`F_P`$ terms total at most $`rF`$ by nested spans. This gives

```math
 G\le 3r^2W^2+128r^2 F/M^2,\qquad  F\le 27r^2W^2+1152r^2 F/M^2.
```

Thus $`2F+2G\le80r^2W^2`$ and (3) follows. The fourth moments are finite before absorption because the beta exponent exceeds four.


## Translation and the first exceptional innovation

For real $`u\in[-2B,2B]`$ denote the experiment drawing the same noise and replacing $`U_i`$ by $u$ by $`\Pr_{i,u}`$. These are valid tree laws even for negative $u$. For a fixed next answer write $q$ for its probability at input $i$, $S$ for the total raw mass excluding $`U_i`$ but including all of $h$, and $a$ for the corresponding unnormalized answer numerator. On the pruned tree $`q\gt0`$, $`a\ge Sq/e`$ by privacy, and $`S\ge k\eta`$. Thus $`(a+uq)/(S+u)`$ is positive for large $k$ and the two answers sum to one, counting a deleted answer as zero. Negative arguments are used only in a comparison of likelihoods.

For any fixed prefix let $P$ contain exactly the directions already incorporated, including the constant unless this is the initial step. For $`\delta=u-U_i`$ the translation

```math
 h'=h+\delta Pe_i \qquad (5)
```

changes the perturbed prefix likelihood at $h$ into the reference prefix likelihood at $`h'`$ whenever $`h'`$ is in the cube. The numerators and denominator agree along the entire prefix. The same identity holds for a leaf with $`P=P_*`$. At the initial step both prefix probabilities equal one.

Here are quantitative facts used in both directions of (5). Set $`\theta=10^{-3}`$. When $`B t_i(P) R(P,h)\le\theta`$, any shift $`\Delta=\delta Pe_i`$ with $`|\delta|\le3B`$ satisfies

```math
 |\Delta^\top s|\le 3\theta,\qquad  \sqrt{\Delta^\top D\Delta}\le 3\theta.
```

The second inequality uses $`v^\top Dv\le\mathrm{tr}(PD)`$ for any unit vector in the span. Each displacement is less than one half of either distance to the coordinate boundary. Along this segment $D$ lies between $`D(h)/4`$ and $`4D(h)`$, and integration twice gives a log density change of magnitude at most $`3\theta+18\theta^2`$. In particular the density ratio lies in $`[1/2,2]`$. For every projection $Q$, even one containing a newly chosen direction,

```math
 R(Q,h)/4\le R(Q,h+\Delta)\le 4R(Q,h). \qquad (6)
```

Indeed the change of the projected score has norm at most $`12\theta\sqrt{\mathrm{tr}(QD(h))}`$ by integrating the Hessian and using Cauchy–Schwarz in its quadratic form. Compare the square roots of the trace terms using the factor two in either direction and apply the triangle inequality. No bound on the unprojected Euclidean norm of the score is needed.

Fix $`0\lt\lambda\lt1`$ and let $`\alpha=\theta/4`$. For each $i$ follow the innovations and stop at the first one whose **new** projection $Q$ satisfies either

* type I, $`t_i(Q)\ge\lambda`$, or
* type II, $`t_i(Q)\lt\lambda`$ and $`Bt_i(Q)R(Q,h)\gt\alpha`$.

The stopping event also uses the auxiliary noise and is only a device for the proof. Write $`E_i^I,E_i^{II}`$ for the two disjoint events of a first stop of each type. Uniformly in the replacements $`u_i\in[-2B,2B]`$,

```math
 \sum_i\Pr_{i,u_i}(E_i^I)\le 2r^2/\lambda^2,\qquad  \sum_i\Pr_{i,u_i}(E_i^{II})\le C B^4\lambda^2 r^6. \qquad (7)
```

To see this, at each possible stopping node integrate its prefix likelihood against the density restricted to the first-stop set. Apply (5) at the **old** projection. The preceding threshold did not trigger, so this translation stays inside the cube and costs at most a factor two in density. It has determinant one for the fixed node. The new direction itself is already specified by the prefix. After translation, retain just the type I leverage test, or for type II retain $`t_i(Q)\lt\lambda`$ and $`Bt_i(Q)R(Q,h')\gt\alpha/4`$ by (6). Drop the other restrictions on the image.

The resulting upper bounds now use one reference law simultaneously for all $i$. For type I at a reference node at most $`r/\lambda^2`$ indices qualify since $`\sum_i t_i(Q)^2=\mathrm{rank}(Q)\le r`$. For type II the count is bounded by

```math
 (4B/\alpha)^4 R(Q,h')^4  \sum_{i:t_i(Q)\lt\lambda} t_i(Q)^4  \le (4B/\alpha)^4 R(Q,h')^4\lambda^2 r .
```

Sum over at most $r$ nodes per reference path, use monotonicity and (3). This proves (7) even though the translated images can overlap. In particular paths ending with $`t_i(P_*)\ge\lambda`$ have aggregate perturbed probability bounded by the sum of the two bounds. A path ending below $`\lambda`$ and violating the second threshold can only have stopped by type II.

## Low leverage leaves

In (2) first take all pairs $`(i,y)`$ with $`t_i(P_*)\lt\lambda`$. For each leaf fix $`P=P_*`$ and put $`v=Pe_i`$. For every $`u\in[0,B]`$ apply (5) on the common image

```math
 \mathcal G_{i,y}=\{h'\text{ in the cube}:B\|v\|R(P,h')\le\theta\}.
```

Every point of this set has an inverse in the cube for every $u$ by the shift bound. Moreover each initial $h$ with $`B\|v\|R(P,h)\le\alpha`$ maps into this set by (6). Thus the contribution omitted, summed over these pairs and both mixing laws, is at most $`C B^4\lambda^2 r^6`$ by type II in (7). The remaining integral at fixed $u$ is exactly

```math
 \int_{\mathcal G_{i,y}} p_y(U,h') f(h'-(u-U_i)v)\,dh'.
```

Expand the density to second order in $`u-U_i`$ at zero. These three terms cancel by matching. For any direction $v$ the third directional derivative of the log density is bounded in absolute value by $`2(v^\top Dv)^{3/2}`$ from the reciprocal distances. By differentiating the exponential, on the segment of the inverse shift the absolute third derivative of the density in direction $v$ is at most

```math
 C f(h')\|v\|^3 R(P,h')^3
```

using (6) and the density ratio. The Taylor remainder therefore contributes in total at most

```math
 C B^3\mathbb E\left[R(P_*,H)^3  \sum_{i:t_i(P_*)\lt\lambda}t_i(P_*)^3\right]  \le C B^3\lambda r^4 . \qquad (8)
```

The last inequality uses trace and (3). Choosing the safe region in image coordinates was essential because it leaves the polynomial cancellation independent of $u$.


## High leverage leaves

For $`t_i(P_*)\ge\lambda`$ we use the whole leaf probability, without a noise-dependent cutoff on that leaf. Continue it in the replacement variable as the product along its path of the rational functions $`(a+zq)/(S+z)`$ above. There is no pole in the disk of radius $`2B`$. For $`|z|=2B`$ put $`u=\Re z`$. Each factor satisfies

```math
 \left|\frac{a+zq}{S+z}\right|  \le \frac{a+uq}{S+u}  \sqrt{1+\frac{(\Im z)^2q^2}{(a+uq)^2}}  \le \frac{a+uq}{S+u}\exp(C B^2/k^2)
```

by the same privacy bound. Consequently

```math
 |p_y^i(z,h)|\le\exp(CNB^2/k^2)\,p_y^i(u,h).
```

This leafwise version of [CHECK's analytic argument](j20-check-private-hull.md#changing-one-unnormalized-probability) retains a real experiment against which to count selected paths. By Cauchy's coefficient formula each degree $j$ coefficient is bounded by $`(2B)^{-j}`$ times the circle average of the absolute likelihood. The matching laws cancel through $L$, and each remaining moment difference is at most $`B^j`$. Summing the tail and then the high pairs, integrating $h$ and applying (7) at each angle gives the bound

```math
 2^{-L}\exp(C N B^2/k^2)  \left(2r^2/\lambda^2+C B^4\lambda^2r^6\right). \qquad (9)
```

Only the high **leaf** classification needs to be independent of the mixing variable and noise. The stopping events used to bound its probability may depend on the noise.

## Conclusion and status

Take $`\lambda=\varepsilon/(B^3r^4)`$ for a sufficiently small fixed $`\varepsilon\gt0`$. Then the omitted type II cost and (8) sum to at most $`C(\varepsilon^2+\varepsilon)`$, say below $`1/8`$. In (9) assume $`N\le c k^2/L^3`$ with sufficiently small fixed $c$. The leading factor is at most $`\exp(-c' L)`$ for absolute $`c'\gt0`$, while the parenthesis is $`O_\varepsilon(B^6r^{10})`$. Taking $`L=\lceil D_0\log(1+r)\rceil`$ for a sufficiently large fixed $`D_0`$ makes (9) below $`1/8`$ uniformly. Thus (2) is below $`1/4`$. This contradicts the required TV after averaging the common tape. As $`r=\min(k,m+1)`$, this proves (1).

* [Acharya et al., COLT 2020, Theorem 6](https://proceedings.mlr.press/v125/acharya20a/acharya20a.pdf#page=9) give a randomized one-bit separation estimate. [Acharya et al., Algorithm 3 and Theorem III.10](https://arxiv.org/pdf/2101.07981v1#page=18) handle the exact null with a constant number of random subsets at constant success. Positive fixed tolerance changes the sample price. Neither benchmark bounds what is learned when each next direction depends on all previous answers in this tolerant problem.
* I recorded the prediction after exposure to the fixed-menu proof, the unrestricted proofs above and the supervisor's suggestion of integration by parts at path projections. The common-prior interpolation, control of adaptive score moments and first exceptional innovation comparison address the new selection issue. The span of the union over all paths can have full dimension even when every path uses only three queries. Archive and primary searches under adaptive linear measurements, private testing, moment matching and rank restrictions found no direct theorem. Priority and independent review remain open. Reopen on a prior combined bound, a flaw in the pre-answer conditioning, the common image or the signed comparison.
* [Python](j20-coins-adaptive-design.py) uses six coordinates and depth three with full span across branches. It checks the tangent integration identity exactly on six lines before observing the new answer. Weighting those same lines by the answer probability breaks the identity on five of them. It checks 432 translations using old spans, 144 complex factors and six signed tree laws. These controls use small parameters for local identities, with no numerical inference about the asymptotic rate.
* [Lean](j20-coins-adaptive-design.lean) checks the two absorptions in (3)–(4), a finite sum covering the two node charges in (7) and a scalar identity for comparing complex and real factors. At trust zero the four lemmas use only `propext`, `Classical.choice` and `Quot.sound`. The likelihood, integration, stopping, smoothing and asymptotic arguments remain hand proofs.

```sh
python3.13 -B metrics/information-dec20b/j20-coins-adaptive-design.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-coins-adaptive-design.lean)
node graph/github_math.cjs metrics/information-dec20b/j20-coins-adaptive-design.md
node --test graph/test_markdown_math.cjs
```
