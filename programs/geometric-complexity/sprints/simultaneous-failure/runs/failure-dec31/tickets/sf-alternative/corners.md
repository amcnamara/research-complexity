# Reading a weighted order all the way to its boundary

**WALL · structural lower test for [faces](../../../../../../OBLIGATIONS.md) · author proof.** The [unrestricted cubic question](../../../../SPRINT.md) stays open. I get two obstructions for the very same hypothetical cheap pair.

* On almost every array of independent uniform edge masks, even after seeing the entire array, **no one negative point nearly wins a positive fraction of the individual edge prices**. The exception probability is exponentially small in the cube of the bank size. This uses only one orientation per edge. The orientations in the array may contain cycles.
* On genuine orders, consider any list of nonnegative functions on the words, shared across the edges of the order. Allow the whole list to change with an index $G$ chosen after the order. With subcubic width and vanishing mean error, $G$ must reveal a diverging number of bits per selector and control. This permits arbitrary coarsening of the negative fan and arbitrary new readings. I cannot bound that information from above at the paid cost.

The instrument is a loss test on actual numbers. Its proof allows disjoint or overlapping subdivisions, dependent mask bits, and selective failures after all bits have been seen. It uses no rank of a translation table.

## 1. Which prices and which columns?

Write $`D=n(n+1)/2`$, $`p=t=m=\lfloor n/3\rfloor`$, $`P=ptm`$ and take $p\ge2$. Let $C$ be the convex hull of the singles and distinct pair products of binary words. Use any nonempty real polytope $Q$ in this space and $R=C+Q$. Fix real lifts of $Q,R$ of costs $a,b$ for all prices. Equations, affine outputs, unbounded fibers and sharing within each lift are allowed. Count physical inequalities once. The cheap-sequence hypothesis is $`a+b=o(P)`$.

Use selectors $s$, controls $x$, payload $y$. Write $`c(j,x,y)`$ for the displayed word with selector $`s=e_j`$ and spare bits zero. For $`d=(h,k)\in[t]\times[m]`$ and $`\sigma\in\{0,1\}^p`$ take the price $`w_{d,\sigma}`$ scoring, up to a constant,

```math
 x_hy_k-\sum_j s_j(\sigma_j x_h+(1-\sigma_j)y_k)-2\Big(\sum_j s_j-1\Big)^2 .
```

The square is quadratic on bits. Off the selector slice this score is negative. At one selector the maximum is zero and the loss is

```math
 L_{d,\sigma}(j,x,y)={\bf1}\{(x_h,y_k)=(\sigma_j,1-\sigma_j)\}.
 \qquad (1)
```

All these prices belong to a single closed target wall. Its edge joins the empty bank words at selectors one and two. Penalizing every bank bit, spare bit and other selector and imposing exactly one selector by the same square exposes just that edge. A weighted sum of the prices with nonnegative weights $`X_d`$ has the corresponding sum of losses since a common word wins. At a selector, pay the later endpoint of each edge in an order of the two banks. With payload in natural order, inserting control $h$ after $`r_{jh}\in\{0,\ldots,m\}`$ payload bits gives $`\sigma_{hk,j}={\bf1}\{r_{jh}\ge k\}`$. Fix the order of controls inserted in one gap. An adjacent exchange across payload $k$ changes only this bit. The two price maps coincide at $`X_{hk}=0`$. The rays in (1) are the corners obtained by keeping only one weight.

Put $`S(w,q)=h_Q(w)-w\cdot q`$. Choose one preimage of each $`c(j,x,y)+q`$ in the positive lift for all vertices $q$ of $Q$, consistently at coincident outputs. For any further finite list of points add the columns once. One nonnegative vector of optimal inequality multipliers $`u(w)`$ per price reads the fixed slacks $`g_i(j,x,y;q)`$ as

```math
 \sum_{i=1}^b u_i(w)g_i(j,x,y;q)=L_{d,\sigma}(j,x,y)+S(w,q).
 \qquad (2)
```

This is ordinary support duality as in [MATRIX §1](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and its [review](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`. The same coefficients work across all translated columns, including the losing translations. None of the changes of distribution below permits rechoosing a column in (2).

## 2. Measuring the unknown orientations

Allow **any** joint law of the masks $`\Sigma=(\sigma_d)_d`$ and a finite index $G$. For each value of $G$ use one fixed list of $B$ nonnegative functions $`g_i(j,x,y)`$. At each edge the full array, index and further randomness may specify acceptance and a nonnegative combination $`M_d=\sum_i f_{di}g_i`$. Write $`A_d`$ for the acceptance indicator. On rejection use zero. Require $`0\le M_d\le2`$ everywhere. Conditional on the index, no edge or mask can change the list. Test the mean absolute error on independent fair words at each label

```math
 \delta P=\sum_d\mathbb E\Big[A_d\sum_j\mathbb E_{x,y}|M_d(j,x,y)-L_{d,\sigma_d}(j,x,y)|\Big].
```

For each edge separately, conditional on $G$, reveal the bits in label order. Given the previous bits of **this** edge let $\theta$ be the probability of a one. Realize the next bit with a fresh fair toss with probability $`2\min(\theta,1-\theta)`$, otherwise using its majority value. Write $`F_d`$ for the number of fair tosses. These flags are analysis variables. Equivalently sample the actual array, then sample each edge's flags from their conditional law given its mask and $G$. This preserves every correlation needed for acceptance. Set $`F=\sum_d\mathbb E F_d`$.

**Bounds.** With base-two information and entropy,

```math
\begin{aligned}
 \sum_d\mathbb E[A_d F_d]&\le B/2 &&\text{for exact accepted rows},\\[0pt]
 \sum_d\mathbb E[A_d F_d]&\le4096 B+12\delta P &&\text{in general}.
\end{aligned} \qquad (3)
```

If the accepted errors are constant shifts $`S_d\ge0`$ on each row, the last term can be reduced to $`8p\sum_d\mathbb E[A_d S_d]`$.

**Exact proof.** Condition on one index. For one product discard rows where its coefficient is zero and columns where its function vanishes. If it contributes, let $u,v$ be the numbers of distinct touched control and payload positions. On every supported label all $u+v$ word bits are fixed wherever its column is positive, by (1) and nonnegativity. Each edge the product serves therefore fixes the required mask bit at every supported label, even if some labels almost never use a fair toss.

At one such edge bet on these required values at fair tosses of supported labels only. Double the current unit stake on a match and lose the stake on a miss. Conditional mean is preserved, including with adaptive fair flags. If $l$ such tosses occur and the row contributes, final wealth is $`2^l`$. Since $`l\le2^l/2`$ for integer $`l\ge0`$, the expected number of these tosses on contributing rows is at most $`1/2`$. Count mass on fair labels and uniform words. Each product contributes at most $`uv\,2^{-u-v}/2\le1/8`$, whereas accepted losses have mass $`\sum_d\mathbb E[A_d F_d]/4`$. This proves the first line after averaging over the index. The fixed-mask rectangle argument comes from [PAYMENT §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. The adaptive bet allows a different conditional mask law at every edge.

## 3. Ties and the cost of approximate readings

On a fair label score the chosen opposing cell with weight one and the other opposing cell with weight $-3$. On the remaining labels score opposing cells with zero. **On every label** score equal endpoint bits with $-3$. Average over uniform words and sum over labels and edges, then take expectations. True accepted losses score $`\sum_d\mathbb E[A_d F_d]/4`$. Changing to the readings loses at most $`3\delta P`$. For a constant shift the penalty is exactly twice the shift per fair label and $`3/2`$ times the shift elsewhere. It suffices to bound the expected score of one product by $1024$.

Condition on the index. Normalize its column $g$ to maximum one, omitting zero columns. Its coefficients are at most two by the pointwise bound. Group labels by $`m_j=\mathbb E_{x,y}g(j,x,y)`$, omitting mass zero. Take one group $J$ with $`M/2\lt m_j\le M=2^{-r}`$, integer $`r\ge0`$. For one edge let $`a_j,b_j`$ be the two opposing cell masses of $g$ at label $j$, and $`l_j`$ its equal-bit mass. Write $`z_j=a_j+b_j`$ and $`c_j=a_j-b_j`$.

On a fair label, before the tie penalty, this column scores $`Y_j=2\xi_j c_j-z_j`$ for a fresh fair sign $`\xi_j`$. Use $`Y_j=0`$ otherwise. For $`|c|\le z\le M`$,

```math
 \exp\big((2c-z)/(8M)\big)\le 1+c/(4M).
```

Indeed $`(2c-z)(4M+c)\le8Mc`$ since $`2c^2\le2Mz`$ and $`zc\ge-Mz`$. Apply $`1-1/u\le\ln u`$ at $`u=1+c/(4M)`$. Averaging both signs bounds the conditional exponential moment by one. Iterating through all labels, using zero increments outside $J$, gives

```math
 \mathbb E\Big[\Big(\sum_{j\in J}Y_j\Big)_+\Big]\le8M .
```

Here $`s_+\le 8M\exp(s/(8M))`$. This allows arbitrary future choices of coefficient and acceptance. Even before applying the coefficient, a positive group score requires $`\sum_{j\in J}(z_j-3l_j)\gt0`$. Let $H$ be the fixed set of edges satisfying this last test for this column and group. Write $`N=|H|`$, let $W(x,y)$ be the average of $g$ over $J$, and $`m_*=\mathbb E W\gt M/2`$. For every edge in $H$,

```math
 \mathbb E W(2x_h-1)(2y_k-1) \lt -m_*/2 .
```

Indeed the signed mass is the average of $`l_j-z_j`$, and the sum of the tie masses is less than a quarter of the total. Let $Z$ be the sum of these sign products over $H$. Then $`\mathbb E Z^4\le9N^2`$. To see it, condition on the payload signs and write the coefficient of each control sign as a sum $`U_h`$ of $`n_h`$ distinct payload signs. For any scalar coefficients the fourth moment of a sum of independent fair signs is at most three times the square of the sum of coefficient squares, by expanding even terms. Thus the conditional bound is $`3(\sum_h U_h^2)^2`$. Also $`\mathbb E U_h^4\le3n_h^2`$. Cauchy–Schwarz on every pair of rows gives the stated bound even for overlapping neighborhoods.

Hölder and $`0\le W\le1`$ now give

```math
 N m_*/2 \le |\mathbb E W Z| \le m_*^{3/4}(9N^2)^{1/4},
 \qquad N\le12/\sqrt{m_*}.
```

Each group can contribute positive score only on its own $H$. Charging the positive parts separately costs at most

```math
 \sum_{r\ge0}2\cdot8\cdot 2^{-r}\cdot12\sqrt{2^{r+1}}
   =\frac{192\sqrt2}{1-1/\sqrt2}\lt1024 .
```

This proves (3). The equal-bit tests keep a row from taking credit on arbitrarily many edges, even on labels whose orientation was predictable. The drift estimate keeps it from taking credit on arbitrarily many unpredictable labels at one edge.

## 4. Every negative point fails on independently masked rays

Draw all $P$ mask bits independently and fairly. Let $`0\le\epsilon\lt1/8`$. For any event of probability $`\beta\gt0`$ on which some negative **vertex** achieves loss at most $\epsilon$ on at least a fraction $\rho$ of edges,

```math
 (1-8\epsilon)\rho\le 4096 b/P+
   \sqrt{2\ln(2)\,(a+\log_2(1/\beta))/P}. \qquad (4)
```

Choose that vertex after seeing the array, breaking ties arbitrarily. Condition on the event. Its name $G$ costs at most $a$ bits because each vertex has a distinct exposed preimage face specified by a subset of the $a$ tight physical inequalities. This remains true for unbounded lifts. Thus

```math
 P+\log_2\beta-a \le H(\Sigma\mid G)
 \le \sum_d H(\sigma_d\mid G)
 \le P\,h(F/(2P)), \qquad (5)
```

where $h$ is the binary entropy in bits. The last step uses the chain rule at each edge, symmetry of $h$ and concavity over the conditional minority probabilities. For $`0\le x\le1/2`$ one has $`1-h(x)\ge(1-2x)^2/(2\ln 2)`$ by the second derivative and equality with zero slope at $`1/2`$. So the square root in (4) bounds $`1-F/P`$. Use (2) with this vertex as the list index, accepting exactly the hits. The sum of fair tosses on rejections is at most $p$ times the expected number of rejections. Apply the shift bound in (3) with $B=b$. Rearrangement, using $`1-8\epsilon\gt0`$, gives (4). At zero tolerance one may replace $`4096 b`$ by $`b/2`$.

For an **arbitrary point** $q$ apply (4) with tolerance any $`\epsilon'\in(\epsilon,1/8)`$ and fraction $`\rho(1-\epsilon/\epsilon')`$. Indeed take any vertex mixture giving $q$. On each hit, Markov's inequality gives at least this relative retention probability for a vertex at tolerance $`\epsilon'`$. Some one vertex attains the mean or better. At zero tolerance the original hits all hold on every vertex in the mixture.

Thus at $`a+b=o(P)`$, for each fixed positive $\rho$ and fixed $`\epsilon\lt1/8`$ the probability even one point works is $`2^{-\Omega_{\rho,\epsilon}(P)}`$ or zero. All positive multipliers and all translated columns were available throughout. The assertion applies to every allowed replacement at these costs. It concerns **single** orientations. The independent array need not come from any tuple of orders, so the implication cannot be applied to the ordered case by changing just the name of the distribution.

### Comparison with reversal at one order

Here is the supervisor's complementary test with a tolerance extension. Keep the same wall, and write $`E_d=w_{d,\sigma}+w_{d,1-\sigma}`$, independent of the mask. Let each edge have a uniform mask, allowing arbitrary dependencies between edges. Allow an adaptive $q$ and retain edges where both losses are at most $\epsilon$. Write $`\mu`$ for the expected retained fraction. At zero tolerance the supervisor's hand argument gives $`\mu^2\le b/(2P)`$. More generally,

```math
 (1-16\epsilon)\mu^2 \le 4096 b/P \qquad (0\le\epsilon\lt1/16). \qquad (6)
```

Take an independent second draw and its chosen point $`q'`$. For an edge retained twice, the support excess $`h_Q(w_{d,\sigma})+h_Q(w_{d,1-\sigma})-h_Q(E_d)`$ is at most $`2\epsilon`$ by retention in the first draw. The loss of $`q'`$ at $`E_d`$ is at most $`2\epsilon`$ by the second. Their sum is the sum of losses of $`q'`$ at the first two rays. On the overlap each individual loss is at most $`4\epsilon`$.

Condition on the second draw. Toss one independent fair coin per edge to select one of the two first rays. Marginal uniformity of each selected mask follows from the original uniform mask and the independent flip. All its flags are fair. Use (2) and (3) with one list for $`q'`$ and accept only the overlap. Conditional on both draws the mean shift over the coin is at most $`2\epsilon`$ on each overlapping edge. The expected overlap fraction is the mean of squared retention probabilities, at least $`\mu^2`$. This gives (6) and at zero tolerance the sharper exact line of (3). The choices of point can be fixed separately for each array.

For insertion ranks uniform and independent over $`0,\ldots,m`$, the masks at fixed $`d=(h,k)`$ have independent bits with common probability $`\theta_k=(m+1-k)/(m+1)`$. For any $`0\lt\gamma\lt1/2`$ keep the edges where $`\gamma\le\theta_k\le1-\gamma`$. Given a realized mask on a kept edge, each flag has conditional probability at least $`\gamma/(1-\gamma)`$ of being fair. Use the first chosen ray on the overlap in the exact case, sampling flags after the draws. If $`\mu_\gamma`$ is the expected retained fraction on these edges with denominator $`tm`$, this gives $`\mu_\gamma^2\gamma/(1-\gamma)\le b/(2P)`$. The discarded fraction is at most $`2\gamma(m+1)/m`$. Letting $\gamma$ decrease after taking the limit gives $`\mu=o(1)`$ for the true order distribution. This excludes relying on a common point through reversal. It leaves single orientations on orders untreated.

## 5. How many actual orders can use one list?

Draw the insertion array $r$ uniformly from $`\{0,\ldots,m\}^{p\times t}`$. Let the list index $G$ be arbitrary and possibly randomized. Read every edge in (1) with that list. Count a missing row as the zero reading and include its mean error $`1/4`$ in $\delta$. The following bound holds for every integer $`1\le l\le m+1`$, writing $`h_*(x)=h(\min\{x,1/2\})`$ for $`x\ge0`$.

```math
 \log_2(m+1)-\frac{I(r;G)}{pt}
 \le \log_2 l+\frac{m}{l} h_*\big(2048B/P+6\delta\big).
 \qquad (7)
```

For exact readings the argument of $`h_*`$ can be reduced to $`B/(4P)`$.

Indeed for any residue modulo $l$ reveal the edge masks for all controls at thresholds $k$ in that residue. Consecutive thresholds are spaced by $l$. They locate each insertion rank within at most $l$ possibilities, including the end intervals and an empty threshold set. Thus $`H(r\mid G)`$ is at most $`pt\log_2 l`$ plus the sum of these conditional mask entropies. Average over residues, use the last step in (5), then (3) with every row counted. This proves (7).

For example suppose $`I(r;G)\le Kpt`$ for a constant $`K\ge0`$. Take $`A=2^{K+2}`$ and $`l=\lfloor(m+1)/A\rfloor`$ at $`m+1\ge2A`$. Since $`m/l\le 2A`$, the entropy on the right must be at least $`1/A`$. Define $`\eta_K\in(0,1/2]`$ by $`h(\eta_K)=1/A`$. Then

```math
 2048B/P+6\delta\ge\eta_K . \qquad (8)
```

This also bounds the fraction of orders usable by any fixed family of at most $`2^{Kpt}`$ lists. If a fraction $\alpha$ can use them at mean error at most $\delta$ on the retained orders, condition on this subset. The left side of (7) loses at most $`\log_2(1/\alpha)/(pt)`$ beyond $K$. In particular if $`B=o(P)`$ and $`\delta=o(1)`$, eventually $`\alpha\lt2^{-pt}`$ by (8) with $K+1$. The same conclusion holds at any fixed $`\delta\lt\eta_{K+1}/12`$. A bounded tuple of lists can be used by concatenating them with the **sum** of their widths and indexing the entire tuple.

**What a normal cone gives.** At a vertex $q$ of $Q$ the prices in the closed wall also maximizing at $q$ have a common dictionary in (2). This remains true at the boundary by closedness. More generally let an inner cone of prices in this wall be the linear image of a homogeneous system with $B$ inequalities. Each anchor-to-word gap is nonnegative on the cone. Farkas on the preimage system expresses each pulled-back gap by one fixed nonnegative combination of the inequality slacks modulo equations. The coefficients of those combinations give $B$ functions of the words. Preimages of individual prices supply the row factors. This covers homogeneous tests on a subspace as well. One can even merge regions whenever arbitrary new functions furnish (7)'s readings, independent of the choices in (2). Thus a statement controlling the information needed to choose such functions would suffice even if the raw number of patches is factorial.

**Where the missing implication enters.** A cover of individual prices can change its cone when the weights change within one order. Agreement at the common boundary where an exchanged edge has weight zero does not give nonnegative extrapolation all the way to the other corners with a single list. Even the scalar function $`|X_d-X_f|`$ on nonnegative weights agrees across every exchange and is linear on two closed regions. Its values at the two unit weights are one while it vanishes at their sum. At the sum a subgradient need not give either endpoint value and none gives both. This tests the linearity inference only. It provides no adverse pair at the desired cost. The general grouping allowance in (7) survives changes of optimal point, so defeating one optimizer per order does not settle that test either.

To see the budget needed, if $`B\le C_0(a+b)`$, $`I(r;G)\le Kpt`$ and $`\delta\le\eta_K/12`$ on the same pairs, then (8) gives $`a+b\ge\eta_K P/(4096C_0)`$. With [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) the bodies are $`Q+R,2R`$ at cost at most $`a+2b`$ and the last denominator doubles for the original total. Equations (1)–(8) apply anew at the actual costs of arbitrary replacements. In (4), a padded negative point has loss at least that of its $Q$ component. Conversely adding the same empty anchor plus $q$ to $q$ gives exactly twice its former loss on every ray. No such comparison uses a chosen presentation of the lifts. The weighted order bound gives no reason the favorable $B,G,\delta$ can be obtained together.

## 6. Comparison and checks

* The [order maps](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/order-span/span.md) at `1155eaf454d6cbd5de753a06478133fbe0402371` use the independent insertion ranks for affine dimension. The [continuous wall test](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/continuous-walls/patches.md) at `bc99db280d4a69eb6018e4aac17789de8b560d8e` already allows new group dictionaries in (27). I use zero weights, simultaneous endpoint readings, selector-by-selector conditional randomness and an absolute error test. The earlier [incidence check](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-incidence/review.md) at `284975aebb9755f68ebe889f6e1a7004b269d9bd` controls a cover of the entire closed wall by cones described by tests. The present information is for lists used across **all corners of one order**. The two premises differ.
* The [prefix rank report §4](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678` allows one mask to drive every payload locally. The [prior tree §5](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` handles preselected histories. Here even order-dependent choices of the list are allowed and charged only through the information revealed. The estimates hold on the same columns as any full branching tree. Neither adverse array supplies common nonnegative endpoint readings with low information. I have no implication from (7) to the proposed cap on translation ranks, and use no such cap.
* [Fiorini, Kaibel, Pashkovich and Theis, v2 §2.4](https://arxiv.org/pdf/1111.0444v2#page=8) explain the support rectangle bound. [O'Donnell, Lecture 16, Theorem 1.1](https://www.cs.cmu.edu/~odonnell/boolean-analysis/lecture16.pdf#page=1) gives a general comparison for moments on the cube. Section 3 proves the bipartite estimate directly. I searched the program and paper index for wall variations, shattering and rectangle coverings and checked the citation neighborhoods of arXiv 1111.0444 and 2105.10386 and their published identifiers 10.1016/j.disc.2012.09.015 and 10.1017/CBO9781139814782. Sources were the partial S2AG CS v2 snapshot of 10 November 2026, citing years from 2020, abstracts from 2018, Crossref to arXiv from July 2026 with selected updates and arXiv metadata through 29 December 2026. Outgoing coverage was incomplete. No priority claim or independent verdict.
* [Corners.lean](Corners.lean) checks the exponential bound, fair step, tie penalty, fourth moment recursion, product and row bounds and the resulting fourth moment estimate under the displayed row hypotheses. Its eight axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [corners.py](corners.py) checks 1,024 ray evaluations, 6,885 adaptive bets, 512 fourth moments, 1,784 drift comparisons and 112,839 threshold codes. Only 81 of 256 masks in its last test come from the fixed payload order. The law coupling, geometric applications, entropy and asymptotic claims remain hand proofs.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-alternative
python3 -B "$d/corners.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Corners.lean")
node graph/github_math.cjs "$d/corners.md"
```
