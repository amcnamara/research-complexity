# Label cost in one independently adaptive graph

**Candidate for the third obligation.** Take the square exit menus with $m$ active rows and $D=m(m-1)$ varying prices. For polynomially many polynomial-order matching graphs, **one graph needs $`\Omega(D/\log m)`$ independent observations on one path**. This remains true under arbitrary common convex support. The rank bound has no width factor. For finite error the sufficient tolerance depends on projected width. The [previous individual bound](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/separate.md#consequences-and-limits) was linear in rows for polynomial width, with a smaller bound at arbitrary width.

## Precise test

Use [CANCEL's published menu slice](https://github.com/amcnamara/research-complexity/blob/b809fff95df6a8096663837e8de0dbd3526853a3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/menus.md#the-larger-test), with $`g=k=\sqrt m`$ even. Apart from fixed terms the target is a sum of $g$ blocks, each of $k$ rows, with a further convex support allowed. Block $I$ pays

```math
\max\left(\space
1+\sum_{j\in I}\max(0,p_{j1},\ldots,p_{j,m-1}),\space
\quad\sum_{j\in I}\max(2,p_{j1},\ldots,p_{j,m-1})\space
\right),\qquad -2\lt p_{j\ell}\lt4.
```

This is the value on that restriction for the mixed three-port target up to a constant. It also applies to the bipartite summand $S$ and either of the two-port terms augmented by $S$, since the other components add convex functions.

Use $`L\ge1`$ deterministic Borel procedures with exact real answers. Each can ask linear questions chosen from earlier answers, stopping after any finite number on each input. The answers select a finite loopless multigraph of order at most $`V\ge1`$, its mandatory vertices, and all price data. Their dependence on the history is Borel. Take a maximum over matchings covering the mandatory vertices. A matching pays one affine offset, an arbitrary affine price in the original probes per covered vertex and one constant per chosen edge, all fixed by that graph's history. Take the maximum over procedures. Parallel edges, dense signed slopes, graph redesign, auxiliary sharing, ties, and shared questions are allowed. Other direct edge directions count as observations. The procedure cannot see the result of a price-dependent optimization before finishing its reads. Shared information used to select the graph counts on its own path.

Put $M=m-2$, $d=mM$, and let

```math
\mu=32\lceil\sqrt{\log(2d)}\rceil,\qquad\space
a=\mu/8,\quad \lambda=1/(k\mu),\quad p_*=2-5/(4k).
```

Keep one alternative per row fixed at $`p_*`$. Price its other $M$ alternatives at $`p_*+\lambda(X_{j\ell}-\mu/2)`$. Measure rank $h$ as the maximum over **individual** procedures and their paths of the dimension of the span of their questions on these $d$ variables. This lower bounds the required maximum rank on the original box. Numbers of repeated or dependent questions are irrelevant.

Divide outputs by $`\lambda`$. Call the resulting target $T$, with an affine function subtracted from both it and the procedure values so $T$ is $H$-Lipschitz in one-norm. One plus the sum of the coordinate widths of the added supports on these alternative prices suffices. Translation alone is free. Use the full support functions to extend this Lipschitz target beyond the tested neighborhoods. Set

```math
\begin{aligned}\space
R&=64d,& J&=16dgR,& E&=(2V+1)^2,\\[0pt]
A&=(2^{24}Hd^4 R\mu)^{-1},&\space
\epsilon&=A/(2^{12} R d^2 HJ),&\space
T_0&=e^{-40}kM/\mu^2 .\space
\end{aligned} \qquad (1)
```

All logarithms without base are natural. Require uniform absolute error at most $`\lambda\epsilon/16`$ in the original units. Write $`\mathcal P`$ for the right side of [the label estimate (1)](labels.md#experiment) with $n=k$, $`T=T_0`$, $`u=2(T_0+2)`$, $P=E$ and the present $`M,d,\mu`$. In its range $`s\ge1`$, a necessary alternative is

```math
\boxed{\quad\space
h+g\gt gT_0/4\quad\text{or}\quad\space
2 Lg(d+1)(k+1)\sqrt k(1+2Rd)\,\mathcal P\ge1/2\space
\quad} \qquad (2)
```

provided $`t=g-\lceil\log_2(4L)\rceil\ge g/2`$. Indeed the second term tends to zero for polynomial $L,V$. In the label estimate $s$ grows as $`k/(\log m)^3`$, $l$ as $`k/\log m`$ and the bases are eventually below $1/2$. Thus $`h=\Omega(m^2/\log m)`$, with the same conclusion when $`\log(LV)=o(k/(\log m)^3)`$. The precision in (1) is inverse polynomial in $m,H$. Exact representations satisfy every such accuracy requirement.

## A distribution on simultaneous ties

Independently in each block choose exactly $k/2$ active rows uniformly and one of the $M$ coordinates uniformly in each active row. Let $`\theta_i`$ be their indicator vector on block $i$, extended by zero elsewhere, and $`\theta=\sum_i\theta_i`$. Use

```math
X=\mu\theta+Z,\qquad\space
\epsilon\le|\xi_i|\le 2\epsilon,\qquad\space
\xi_i=\langle\theta_i,Z\rangle . \qquad (3)
```

Here $Z$ is standard Gaussian conditioned on all the displayed normal intervals. They have positive probability. They constrain mutually orthogonal directions. When $`\|Z\|_\infty\lt2a`$, the active winners are the named alternatives, and in each remaining row the fixed alternative wins. Every price is in $(0,2)$. In an active row the gain above $`p_*`$ is $`\lambda(\mu/2+Z_{j\ell})`$. Over the $k/2$ active rows the deterministic part cancels $`1+kp_*-2k`$. Thus locally

```math
T(X)=\mathrm{affine}(X)+\sum_i(\xi_i)_++q(X)
```

with convex $q$. The masks vary with the input and never enter the procedure's data.

For each block choose one named pivot axis $`e_i`$. Form the matrix $B$ with columns $`B_j`$ for nonpivot positions, their coordinate axes minus the pivot of the same block times the corresponding mask entry. The columns are tangent to every mask and have one-norm at most two. Write $`\Delta_u T(x)=T(x+u)+T(x-u)-2T(x)`$. Call a point good if

```math
\|Z\|_\infty\le a,\qquad\space
\sum_j\Delta_{A B_j}T(X)\le A/(32 R d^2). \qquad (4)
```

The failure probability is below $1/16$. Conditional on the exact normal values each coordinate has variance at most one and mean of magnitude at most $`2\epsilon`$. Use the Gaussian union bound $`2d\exp(-(a-1)^2/2)`$. For the second condition shift the conditional Gaussian tangentially by $`A B_j`$. Its density changes in integral absolute value by at most $2A$, by integrating the directional derivative of a standard Gaussian density along the shift. The first difference of $T$ has magnitude at most $2HA$. Subtract first-difference integrals to bound the expected second difference by $`4HA^2`$. Sum over at most $d$ axes and use nonnegativity and (1).

## Why one procedure must see many masks

On a fixed procedure history let $U$ be its measurement span. Orthogonalize and pad to $h$ independent answers by unused coordinate residuals as in [adaptive slicing](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/separate.md#adaptive-slicing). We use this padded span for the rest of the proof. There are at most $E$ sums $b$ of at most two signed vertex slopes in the rescaled variables, including zero. A hit on block $i$ means that

```math
|\langle e_i,b+v\rangle|\gt R\|B^\top(b+v)\|_1\space
\quad\text{for some such } b,\ v\in U . \qquad (5)
```

A pure hit uses $b=0$. The test is measurable since the inequality is strict and rational combinations of basis vectors suffice. It uses the entire tangent residual across blocks.

Here is the reflection argument with the needed distribution checks. On any miss the weak reverse inequality with $b=0$ implies that $`z_i=e_i-Bw_i\in U^\perp`$ for some $`\|w_i\|_\infty\le R`$. Indeed on projection onto $U$, the support inequalities place the projected axis in the projection of $`B[-R,R]^{d-g}`$. For any subset of misses the map

```math
X\longmapsto X-2\sum_{i\text{ in subset}}\xi_i z_i
```

preserves the history, flips just those signs, and preserves section volume by involutivity. All the reflections commute. The common center $`c=X-\sum_{\rm misses}\xi_i z_i`$ is within $`J\epsilon`$ in one-norm, using $`\|z_i\|_1\le1+2dR`$. Points in an orbit of a good input, doubled probes about $c$ and tangent neighbors below stay within the local expression.

Call this graph successful if it reaches $`T(X)-\epsilon/16`$. Two good successful points cannot lie in one orbit. To give the details, put $n'=d-g$ and project orthogonally by $`\Pi`$ onto $`(B^\top U)^\perp`$. Use $`p_j=B\Pi f_j/n'`$ for tangent unit axes $`f_j`$. These directions are in $`U^\perp`$ and are combinations of the $`B_j`$ with sum of absolute coefficients at most one. For a miss,

```math
|\langle b,z_i\rangle|\space
\le 2R\|\Pi B^\top b\|_1\space
=2Rn'\sum_j|\langle b,p_j\rangle|.
```

Add to $b$ a vector of $U$ making its tangent residual the orthogonal projection, then apply the miss inequality and the bound on $`w_i`$. Two sign patterns differing on a nonempty set of misses have summed target value minus twice the midpoint value at least the sum of the corresponding $`|\xi_i|`$. Evaluating the two winning affine scores at the midpoint loses at most $`4\epsilon/16`$. Their slope difference therefore pairs in magnitude at least $1/2$ with some differing $`z_i`$. Decompose that difference into endpoint sums $`b_l`$ along alternating components. The displayed estimate gives $`\sum_{j,l}|\langle b_l,p_j\rangle|\ge 1/(4Rn')`$.

At $c$ each winner reaches at least $`T(c)-4HJ\epsilon-3\epsilon/16`$ by extrapolating from its own probe and the upper bound at twice the step. Switch components between the matchings separately for each $`p_j`$, keeping every edge and covered vertex with its combined multiplicity. Mandatory vertices cannot be path endpoints. Align all slope differences with $`p_j`$. The upper bound at $`c\pm A p_j`$ gives

```math
A\sum_l|\langle b_l,p_j\rangle|\space
\le\Delta_{A p_j}T(c)+8HJ\epsilon+\epsilon\space
\le A/(32Rd^2)+13HJ\epsilon .
```

The final bound uses (4), convexity and evenness of the second difference in its step, and the cost of moving the center. Summing contradicts (1). This is the [prior switch calculation](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/separate.md#thin-neighborhoods-and-reflections-on-one-fiber) with the present margins.

For $`q_*`$ hits the $`2^{g-q_*}`$ reflected copies of the good successful set on this fiber are disjoint. The conditional Gaussian density at each image is at least half the original density, since the displacement is at most $`2J\epsilon`$ in one-norm and the log density changes by at most $`2(a+J\epsilon)J\epsilon`$. The normal interval restrictions are unchanged. Compare the weighted volumes on each fixed fiber and integrate by adaptive slicing. No measurable choice of correction vectors across fibers is required. On $`q_*\lt t`$ the probability of good success per graph is at most $`2^{t-g}`$. Since $`L2^{t-g}\le1/4`$, with probability at least $1/2$ some graph hits at least $t$ blocks.

## Localizing the budget to a single block

Fix a graph history that hits at least $t$ blocks. Enlarge its final question span to

```math
W=U+\mathrm{span}\{\theta_j:1\le j\le g\}.
```

For a subspace $C$ let $`F_i(C)`$ be the sum of squared norms on block $i$ of an orthonormal basis of $C$. Equivalently it is the trace on that block of the projector onto $C$, so it is monotone in $C$. The crucial account is

```math
\sum_i F_i(W)=\dim W\le h+g . \qquad (6)
```

If $`h+g\le gT_0/4`$, at least one hit $i$ satisfies $`F_i(W)\le T_0`$. We upper bound the probability of such a hit for one procedure and block. Only that procedure is used in (6).

Condition on all other masks and **only the exact normal values** in their blocks. This is for analysis. Let $C$ be the span of those other normals. The corresponding components of $X$ are now fixed. We can simulate any prefix by projecting questions onto $`C^\perp`$, removing dependencies and orthonormalizing the residuals. The input on $`C^\perp`$ apart from the test block is a known mean plus an independent standard Gaussian there. The test block still has its original coordinates and hidden labels. With its own interval condition temporarily dropped this is precisely the experiment of [the label estimate](labels.md#experiment) conditioned on $k/2$ active rows.

Consider a prefix of $j$ original padded answers, $`0\le j\le h`$. Its simulated span is $`U_j'=(U_j+C)\cap C^\perp`$ for original prefix span $`U_j`$. In particular it has block trace at most $`F_i(W)`$ along the actual path. We use a union over the following reports.

* If block $i$ first has a pure hit upon adjoining question $j+1$, use just the first $j$ answers. The next original direction is already determined. Report the space $`U_{j+1}'`$.
* If there is no pure hit, use $j=h$ and report $`U_h'`$ enlarged separately by each projected endpoint sum $b$.

Reports can be formed for every prefix of the specified length even when it is unknown which report is useful. The simulation does not need $`\theta_i`$. In both cases there was **no pure hit on this block in the observed prefix**. For a useful report (5) gives, after dividing by the signed pivot, a vector differing by at most $1/R$ in one-norm from a sum of the masks with coefficient one on $`\theta_i`$. Projecting off the other masks therefore puts $`\theta_i`$ within Euclidean distance $1/R$ of the reported space.

When the simulated block trace is at most $`T_0`$, each reported space has block trace at most $`T_0+1`$, since one extra vector suffices. Compress its orthogonal projector to the tested block. The eigenspace for eigenvalues at least $1/2$ has dimension at most $`2(T_0+1)`$. The squared distance of $`\theta_i`$ to the reported space equals its quadratic form against identity minus the compression. Thus its distance to that block eigenspace is at most $`\sqrt2/R`$ in Euclidean norm, and at most $`\sqrt{2kM}/R\le1/8`$ in one-norm. This gives the label event $`\mathcal C`$ on that block. The spectral cutoff is Borel, for example by pointwise approximation of the indicator on $[0,1]$ by continuous functions. Merely restricting the question span to the block could have retained all $kM$ dimensions with arbitrarily small trace.

## Removing the last normal conditioning

For fixed labels and a prefix with no pure hit on the tested block, put $`w=\theta_i`$. For every $`v\in U_j`$, (5) reversed for zero endpoint gives

```math
|\langle e_i,v\rangle|\le R\|B^\top v\|_1 .
```

It also holds on $`U_j+C`$ because each other normal has zero at that pivot and zero tangent residual. For any $`\tilde v`$ there we have, with $`B^\top w=0`$,

```math
1\le\|w-\tilde v\|_2 + R\|B^\top(\tilde v-w)\|_1\space
\le (1+2Rd)\|w-\tilde v\|_2 .
```

Conditional on the simulated answers and the labels in the experiment without this last interval, $`\xi_i`$ is normal with standard deviation at least $1/(1+2Rd)$. Indeed its residual is the component of $w$ orthogonal to $`U_j+C`$. The mean can be arbitrary. Its chance of falling into the two intervals is at most $`2\epsilon(1+2Rd)/\sqrt{2\pi}`$. Unconditionally given the labels the standard deviation is $`\sqrt{k/2}`$, so the interval probability is at least $`2\epsilon/(2\sqrt{2\pi k})`$.

Consequently restoring that interval costs a factor at most $`2\sqrt k(1+2Rd)`$ for events determined by the labels and observed prefix with no pure hit. The factor does not depend on $`\epsilon`$. The next unobserved question is a function of the prefix, so the same comparison covers the first report. Conditioning on exactly half the rows active costs at most $k+1$ by the central binomial coefficient. Thus a union over the $`h+1\le d+1`$ prefix lengths, $g$ blocks and $L$ graphs bounds the probability under (3) by

```math
2 Lg(d+1)(k+1)\sqrt k(1+2Rd)\,\mathcal P .
```

Comparison with the lower probability $1/2$ proves (2). This argument uses neither the union of the different graphs' observations nor knowledge of the winning labels in the tested block.
