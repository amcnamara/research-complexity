# Missing higher-order terms with edges between proper subsets

MIX · i20-mix-scopes · Hand proof using [the nested suffix argument](i20-mix-triangle.md) at `0ddfe3c92`. Both the input and extension await independent review. The separate [bounded-codegree proof for pairs](i20-mix-graph.md) has been [checked](i20-check-graph.md).

## Claim

Take independent blocks of three visible signs with the same strictly positive law $p$ and nonzero alternating log contrast. Allow all pairwise factors inside each block. Across adjacent blocks allow any factors on a proper subset of one block together with a proper subset of the other. In particular all nine ways to couple two signs on each side may be used simultaneously. No factor meets three blocks.

For each fixed $b$, suppose **each edge** belongs to at most $b$ triangles in the block graph. The graph, parameters and interaction strengths may vary with the component and size. There is $`c(p,b)\gt0`$ such that every such normalized product $Q$ satisfies

```math
 \sum_x\sqrt{p^{\otimes n}(x)Q(x)}\le e^{-c(p,b)n}
```

for all sufficiently large $n$. This covers the requested bounded codegree case and imposes no common-neighbor bound on nonadjacent pairs. At fixed global TV error $`\epsilon\lt1`$, a single hidden label selecting the law before sampling costs at least $`(1-\epsilon)^2 e^{2c(p,b)n}`$ possible values by Cauchy–Schwarz as in the parent. Sampling randomness is free. No further latent variables are available. Point masses give an exponential upper bound. Positive factors suffice in the proof by approximation of zero factors and continuity for limits.

The argument works verbatim for fixed binary block size $`d\ge2`$ with internal factors on any proper subsets and the same rule at both ends of every edge. We give the dimension dependence explicitly, with $`d=3`$ as the test case.

## Reduction to block features

Write $`\chi_S(x)=\prod_{j\in S}x_j`$ and $`\pi=\chi_{[d]}`$. Let $`Y(x)`$ list the $`m=2^d-2`$ nonconstant proper characters. In the triple case these are the three signs and their three pair products. By expansion in the Walsh basis the log score on visible words has the form

```math
 \log Q(x)=c_0+h^\mathsf T Y+Y^\mathsf T A Y,
```

where $Y$ concatenates these vectors, and $A$ is strictly upper block triangular in any chosen order, supported on edges. Features at one site are functions of the same visible word. No independence of these features is assumed. The order within a pair of blocks is determined by the block ordering.

Suppose the affinity is $`e^{-o(n)}`$ along a sequence with growing $n$. As in (2) of the parent take $`\nu`$ proportional to the geometric mean of the two laws, with divergence $`o(n)`$ from each. Use the parent's [ordering and scale](i20-mix-triangle.md#ordering-and-scale) on $`J=A+A^\mathsf T`$ with $m$ rows per block. Specifically, remove a maximum remaining block row of norm $`r\gt1`$ at scale $`d_i=1/r`$. Add its outgoing squared scaled masses to counters and remove at the same scale all blocks reaching four without updating for those removals. Finish at scale one. Again the ordinary steps $O$ have outgoing scaled mass one, incoming mass from these steps is at most five per block, forced steps $F$ satisfy $`4|F|\le|O|`$, and the remainder $U$ has unit scale.

Apply [the record and integrated covariance proof](i20-mix-triangle.md#the-record-and-the-integrated-covariance) to this feature vector. To specify the transfer fully, form $`B=D_d A`$ repeating each scale $m$ times, so $`\|B\|_F^2\le n`$. Use the net for the high part of $`B Y`$ on the ball of radius $`\sqrt{mn}`$, increasing only the net constant. The divergence and record estimate $`T^2(D(\nu\Vert p^{\otimes n})+H(R))=o(n)`$ is unchanged. Reveal the record and then the **original words** in order. Let $`v_k`$ be the jumps of the conditional feature means. In (3) of the parent the first right side is now $mn$. For the second, each feature-mean change from its reference mean is at most twice the block TV distance, so the Pinsker argument costs only a fixed factor $m$. The third still follows from the net error. The support identity (4) is unchanged. In bounding the low part's diagonal contribution use $4m$ for the squared norm bound on a single block jump. This proves

```math
 \int_0^1\mathbb E_\nu[(Y-\mu_t)^\mathsf T A(Y-\mu_t)]\,dt=o(n),
 \qquad \mu_t=\mathbb E_\nu[Y\mid R,X_{\{i:d_i\lt t\}}]. \qquad (1)
```

Here $X$ denotes the original visible words. The parent's variational bound also concerns those words. Averaged over the record and prefix, conditional entropy plus expected log score on the remaining suffix admits improvement at most $`D(\nu\Vert Q)+H(R)=o(n)`$ for each threshold.

## Local entropy and arbitrary small feature changes

Because $`\sum_x\pi(x)\log p(x)\ne0`$, the derivative of entropy at $p$ along $`\pi`$ is nonzero. Choose a fixed signed $`\delta`$ sufficiently small that $`p+\delta\pi`$ stays positive and has strictly greater entropy. There exist $`\eta,\alpha,\gamma\gt0`$ such that for every law $q$ within TV distance $`\eta`$ of $p$ and every vector $`u\in[-1,1]^m`$ the law

```math
 q'(x)=q(x)+\delta\pi(x)+2^{-d}\alpha\,u^\mathsf T Y(x) \qquad (2)
```

is positive and has entropy at least $`H(q)+\gamma`$. This follows by continuity and the uniform bound $`|u^\mathsf T Y(x)|\le m`$. The sum is one and the new feature mean equals the old one plus $`\alpha u`$ by character orthogonality.

At each prefix use (2) on suffix blocks whose current marginal $q$ meets the TV test. Call these blocks good. On other suffix blocks use the unchanged marginal. Take the trial to be a product across suffix blocks, for each realization of a centered perturbation vector $u$ supported on good blocks. Relative to the conditional law under $`\nu`$, entropy improves by at least $`\gamma`$ per good block by subadditivity. As in the parent, the expected number of blocks that ever fail the TV test before their own reveal is $`o(n)`$. Apply the martingale maximal estimate to all $`2^d`$ cell probabilities with terminal expected squared deviations bounded in sum by the chain rule and Pinsker. Thus integrated entropy gain is at least $`\gamma|U|-o(n)`$. The average score change integrated over thresholds is $`\alpha^2\int_0^1 \mathbb E[u^\mathsf T A u]\,dt-o(n)`$ by centering and (1).

## Charging shared responses on triangles

In a fixed section let $K$ be $J$ restricted to the features of good blocks. Its scalar graph, with neighbors $`N(a)`$ defined by nonzero entries, has at most $`D=mb`$ common neighbors at the ends of each edge. Write $`r_a`$ for the Euclidean row norms. Draw independent uniform signs $z$ indexed by scalar features and put

```math
 f_a=\mathrm{sgn}((Kz)_a),\qquad u=(z+\lambda f)/(1+\lambda),
 \qquad \lambda=1/(2(D+1)),
```

with ties set to zero and $u$ extended by zero elsewhere. These are auxiliary signs for choosing trial laws, independent of the visible data. The resulting $u$ is centered. The mixed term obeys $`\mathbb E f^\mathsf T Kz\ge\sum_a r_a/\sqrt3`$ by the fourth moment bound in [the parent's gain estimate](i20-mix-triangle.md#entropy-and-score-gain). We claim

```math
 |\mathbb E f^\mathsf T Kf|\le D\sum_a r_a. \qquad (3)
```

Indeed the Walsh coefficients $`c_{a,S}`$ of $`f_a`$ vanish unless $`\varnothing\ne S\subseteq N(a)`$ by oddness and locality. For each such $S$ keep only the edges whose two endpoints have this coefficient nonzero, writing $`W_{S,ab}`$ for the restricted symmetric weights. For a fixed $a$ and $S$ with $`c_{a,S}\ne0`$ choose any $`j\in S`$. Every contributing neighbor of $a$ is adjacent to $j$ too. Since $a$ is adjacent to $j$, there are at most $D$ such neighbors. Hence $`\sum_b|W_{S,ab}|\le D r_a`$, also true for a vanishing coefficient. Orthogonality and the arithmetic mean of two squares give

```math
 \left|\sum_{S,a,b} W_{S,ab}c_{a,S}c_{b,S}\right|
 \le\sum_{S,a} c_{a,S}^2 \sum_b |W_{S,ab}|
 \le D\sum_a r_a,
```

since $`\sum_S c_{a,S}^2=\mathbb E f_a^2\le1`$. This proves (3). Consequently

```math
 \mathbb E[u^\mathsf T A u]
 \ge \frac{2\lambda/\sqrt3-\lambda^2D}{2(1+\lambda)^2}\sum_a r_a
 = c_D\sum_a r_a,\qquad c_D\gt0. \qquad (4)
```

Here $A$ is oriented and $K$ symmetric, accounting for the factor two. The pure $z$ term vanishes because the diagonal is zero.

For each ordinary block $i$ passing the marginal test throughout, and every $`t\le d_i`$, the sum of its scalar row norms in (4) dominates its Frobenius norm toward later blocks passing throughout. After integration this gives at least the square root of its outgoing scaled mass to those blocks, hence at least that mass since its total is one. Deleting the blocks that ever failed costs $`o(n)`$ in expectation by the row and column bounds. Thus the integrated gain in entropy plus score is at least

```math
 \gamma|U|+\alpha^2 c_D |O|-o(n),
```

contradicting the variational bound since $`|U|+(5/4)|O|\ge n`$. This completes the proof.

## Scope and verification

The [common-color result](i20-mix-order.md) permits long factors missing one color globally. A four-site factor on the first two signs of one triple and the last two of another can use all three colors. Allowing all such factors on an edge defeats any fixed choice of one color per sign within each triple. The argument here instead exploits the two-block form of the log score and local triangle counts. [Montúfar and Rauh, arXiv 1508.03606v2, Theorem 8](https://arxiv.org/pdf/1508.03606v2) give an approximation upper bound using binary hidden units when sets of interactions admit the required ordered cover by star tuples or specified edge pairs. Conditioning on $h$ hidden bits in a restricted Boltzmann machine gives at most $`2^h`$ product laws. The theorem supplies neither a converse for a fixed target nor a relaxation to arbitrary interacting visible components at fixed error. No priority or class change. An extension to unbounded edge triangle counts would require controlling the loss in (3) or a different source of score gain.

[ScopeMix.shared](i20-mix-scopes.lean) proves the lower side of (3) after supplying the restricted symmetric matrices, their row bounds and the Parseval budgets. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with prebuilt imports and `lean --trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound`. Walsh support, counting the common neighbors, the probabilistic transfer and asymptotics remain handwritten.

Run `python3.13 -B metrics/information-dec20/i20-mix-scopes.py` with NumPy 2.3.4. The [finite test](i20-mix-scopes.py) uses incidence and polarity graphs of projective planes of prime orders two, three and five. It checks 12 signed matrices including all-negative choices, with absolute weights from $`10^{10}`$ through $`5\cdot10^{10}`$. Order two uses all six features. The larger cases couple all pairs of pair features, using four-site terms. The test enumerates local signs, conditions on shared signs to compute the pure response term exactly with rational arithmetic and compares the gain with integer bounds on norms. The pure response term vanishes in every incidence case and is negative in all three all-negative polarity cases. The perturbed gain stays positive. A separate floating-point test checks entropy and changes of moments for 2,560 trials around one positive table. These tests do not establish the limiting argument.
