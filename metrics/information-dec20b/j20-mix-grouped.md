# Enforcing one sum of products of group sums

MIX · `j20-mix-grouped` · start `bdf00afc4` · [geometry question](../../PROGRAM.md#general-representation-theorem) at `d839dcee2`. Handwritten proof with partial Lean and finite checks. Independent review and priority open.

## Exact specification and result

Partition $`N=2mr`$ visible signs into disjoint groups of size $r$ in $m$ pairs. Write $`A_i,B_i`$ for the two group sums in pair $i$ and set

```math
 T(A,B)=\sum_{i=1}^m A_iB_i,\qquad t=mr\bmod 2\in\{0,1\},\qquad F=\{T=t\}.
```

The partition and exact level are given before representation. In canonical order only the integers $`m,r`$ are needed, using $`O(\log N)`$ bits. Arbitrary relabeling takes at most an additional $`O(N\log N)`$ bits. The statistic has at most $`2mr^2+1`$ values. The cost below applies even though the specified level conveys no random information under the target.

Use the [representation comparison](j20-representation.md) with whole-word TV tolerance $`0\lt\epsilon\lt1`$ fixed first. Let $`K_\epsilon(P)`$ count the fewest labels in a mixture of arbitrary visible pairwise Gibbs laws fitting $P$. There is one hidden label. Each component may use any fields and edges, arbitrary real strengths and limits. Randomness, precision, normalization and sampling time are free. Let $U$ be fair product measure and $`P_0=U(\cdot\mid F)`$. The worst count $`g_t(\epsilon)`$ ranges over normalized restrictions of arbitrary quadratic backgrounds to $F$, taking closure after restriction. These targets all need just one component when membership is imposed for free. The summary is prescribed. There is no inference from sampled data or optimization over unspecified summaries here.

For $`m\ge2`$ and $`mr\to\infty`$,

```math
 \log K_\epsilon(P_0)=\Theta_\epsilon(m\log(r+1)),\qquad \log g_t(\epsilon)=\Theta_\epsilon(m\log(r+1)). \qquad (1)
```

The count grows polynomially for fixed $`m\ge2`$, exponentially in $N$ for bounded $r$, and faster than polynomial but subexponentially when both diverge. In that last regime the two costs separate at leading order,

```math
 \frac{\log K_\epsilon(P_0)}{m\log r}\longrightarrow\frac12,\qquad \frac{\log g_t(\epsilon)}{m\log r}\longrightarrow 1. \qquad (2)
```

The first limit also holds for any restricted quadratic background with $`D(P\Vert U)=o(m\log r)`$, even on a different single exact level. Its lower bound applies to arbitrary laws there with this deficit. All logarithms are natural unless marked. Large fields concentrating at a single feasible word preclude a universal lower bound on every background.

One product is different. For $`m=1`$ the central worst count is at most two for odd $r$ and $`O_\epsilon((\log(2r))^{3/2})`$ for even $r$. The latter is an upper bound at positive error.

## Constructions and central mass

Fix the vector of left sums at $a$. Subtract a large multiple of

```math
 \sum_i(A_i-a_i)^2+(a^\top B-t)^2
```

from the background score and pass to the limit on every nonempty cell. This is quadratic. Mixing by the desired cell masses uses at most $`(r+1)^m`$ labels at zero error, uniformly on any exact level. Compactness gives the same conclusion for the stipulated closure. Finite strengths suffice at positive error by approximation with slack.

For the first upper bound in (2), throw out left vectors with $`\sum A_i^2\gt mr\log r`$. Under $U$ this event has mass at most $`2^{m/2}r^{-m/4}`$, by $`\mathbb E\exp(A_i^2/(4r))\le\sqrt2`$ from integrating the sign subgaussian bound against a standard normal. The binary entropy inequality gives event probability $`o(1)`$ under the stated deficit. Renormalizing costs this much TV. There are at most

```math
 e^m\left(\sum_{j\in\mathbb Z}\exp(-j^2/(r\log r))\right)^m \le (C\sqrt{r\log r})^m
```

retained vectors. This also works for restricted limits by conditioning on positive cells.

The level is feasible. When $m$ is even, $T$ is distributed as the difference of two independent copies of a half sum of variance $`mr^2/2`$. Chebyshev and Cauchy on an interval of $`O(r\sqrt m)`$ integers give mass $`\Omega(1/(r\sqrt m))`$ at zero. For odd $m$, use this on $`m-1`$ pairs and make the last product zero for even $r$ or one for odd $r$, at cost at most a factor $Cr$ by central binomial probabilities. The empty sum is zero. Hence

```math
 U(F)\ge c/(r^2\sqrt m),\qquad D(P_0\Vert U)=o(m\log(r+1))\quad(m\to\infty).
```

This also admits backgrounds of score oscillation $`o(m\log(r+1))`$ on $F$. With bounded $r$ and growing $m$, (1) now follows from [real cut rank, (1)](j20-mix-minor.md) at `05abac230`. One sign per left group against one per right gives the identity minor. That result alone gives no factor $`\log r`$.

For **fixed** $`m\ge2`$ we use $`U(F)\ge c_m/r`$. Even $m$ is covered above. For odd $m$ and even $r$, with constant probability the left sums have norm $`O_m(\sqrt r)`$. Given them, split the right sums into differences of two independent half sums. The same variance and collision argument gives the claim. For odd $`m,r`$, choose $`A_1,A_2`$ odd and coprime in $`[L,2L)`$ with $`L=\lfloor\sqrt r\rfloor`$. There are $`\Omega(L^2)`$ choices, since common odd divisors eliminate at most

```math
 \sum_{d=3}^{2L}(L/(2d)+1)^2\le (L^2/4)\sum_{d\ge3}d^{-2}+O(L\log L)
```

pairs from $`(L/2+O(1))^2`$. Choose the other pairs from index three freely among odd sums in the same interval. The remaining equation with $`B_1=1+2u,B_2=1+2v`$ becomes $`A_1u+A_2v=b`$ for an integer $`b=O_m(L^2)`$ by parity. Solve modulo $`A_2`$ with $`0\le u\lt A_2`$, giving $`v=O_m(L)`$. Thus $`\Omega_m(L^{2m-2})`$ distinct sum vectors of size $`O_m(L)`$ contribute $`\Omega_m(L^{-2m})`$ each by Stirling, for large $r$.

## Two samples and a joint density bound

This argument works on independent fair signs, also when their contributions to a group sum have integer weights. Let $U$ temporarily denote this fair reference. Suppose $P$ lives on one level and a competitor $`Q=\sum_j\pi_j q_j`$ has overlap at least $`\alpha=1-\epsilon`$. Allow a target event $H$ of mass at least $`1-\alpha/2`$ with $`P\le e^b U`$ there. For growing $`m,r`$ and the small deficit hypothesis take $`b=o(m\log r)`$ by Markov on the positive log density, whose expectation is at most $`D(P\Vert U)+1/e`$. For fixed $m$ use $`b=\log r+O_m(1)`$ for $`P_0`$, allowing additional trimming below.

Put $`v_j=q_j1_H\min(P,Q)/Q`$, zero on null denominators. Their weighted masses sum to at least $`\alpha/2`$. Discard terms of mass below $`\alpha/4`$ before weighting. Some remaining weighted mass is at least $`\alpha/(4M)`$. Its normalized law $R$ satisfies

```math
 R\le(4/\alpha)q_j,\qquad R\le(4M/\alpha)e^b U. \qquad (3)
```

Draw two independent words from $R$ and reveal their coordinatewise agreement mask $Z$. In the first word let $`X,Y`$ be the vectors of group sums contributed by agreeing and disagreeing signs respectively, in left-then-right order. The two words have sum vectors $`X+Y,X-Y`$. Let $J$ swap corresponding partners. Polarization gives the necessary event

```math
 E:\quad X^\top JY=0,\qquad T(X)+T(Y)=t . \qquad (4)
```

Here $`T(x)=x^\top Jx/2`$. Any trimming condition on $`X+Y`$ will be included in $E$ as well.

Under $`q_j^{\otimes2}`$, given a positive mask, the two parts of the first word are independent. Every cross term cancels in the summed scores. This survives limits by continuity on positive conditioning events, as in the [checked two-copy argument](j20-check-level.md) at `d193427f9`. Thus (3), the KL chain rule and data processing give average conditional mutual information of $`X,Y`$ at most $`2\log(4/\alpha)`$. Under $`U^{\otimes2}`$ the mask is fair and the conditional reference is a product $`u\times v`$ of independent group sums with the assigned fragment sizes.

Write $`D_0=(4M/\alpha)^2e^{2b}`$. Suppose a mask property fails under the fair mask with probability $`o(1/D_0)`$. Under the retained law it fails with probability $`o(1)`$. Masks of retained-to-fair mass ratio below $`1/4`$ have retained probability at most $`1/4`$. By Markov select a mask having the property and ratio at least $`1/4`$, with conditional information bounded by a constant depending only on $`\alpha`$. Its joint law $`\mu`$ and the product $`\nu`$ of its marginals satisfy

```math
 \mu(E)=1,\qquad \mu\le\Delta(u\times v),\qquad D(\mu\Vert\nu)=O_\alpha(1),\qquad \Delta=4D_0 .
```

We need to pay $`\Delta`$ only once. Let $`f,g`$ be the two marginal densities against $`u,v`$. On $`fg\gt4\Delta`$ the joint mass is at most one fourth of product mass, so $`\mu(E\cap\{fg\le4\Delta\})\ge3/4`$. By the binary entropy inequality its $`\nu`$ mass is at least a constant $`c_\alpha\gt0`$. Discard $f$ or $g$ below $`c_\alpha/8`$, losing at most $`c_\alpha/4`$ under $`\nu`$. For any fixed $`\eta\gt0`$, bin each remaining log density in intervals of width $`\eta m\log r`$ starting at $`\log(c_\alpha/8)`$. In all applications $`\log\Delta=O(m\log r)`$ and $`f,g\le\Delta`$, so there are boundedly many bins. Some rectangular pair meets the event of interest in product mass bounded away from zero. Normalize the two marginals separately in these bins. We now have **independent** $`X,Y`$ satisfying

```math
 \Pr(E)\ge p_*\gt0,\qquad X\sim\mu_X\le D_X u,\qquad Y\sim\mu_Y\le D_Y v,\qquad \log(D_XD_Y)\le 2\log M+2b+2\eta m\log r+O_{\alpha,\eta}(1). \qquad (5)
```

Indeed each normalizing probability is bounded below, and each density in the rectangle is within the exponential of one bin width of its value at a common witness. Constants can also depend on a fixed bound on $`\log\Delta/(m\log r)`$.

## Independent linear tests

Take $d$ coordinates closed under $J$ for which both fragment reference laws have maximum atom at most $`\theta\le1/2`$ in each coordinate. For $`1\le l\le d`$, we have

```math
 p_*^l\le D_X\theta^l+2D_Y\theta^{d-l+1}. \qquad (6)
```

Sample $l$ independent copies of $Y$ against one $X$. Jensen gives the left lower bound for simultaneous success. Given rank $i$ after $i$ projected draws, the next projection falls in their span with probability at most $`D_Y\theta^{d-i}`$ by pivoting under the product reference. Sum over first failures. Otherwise the $l$ equations for $X$ have independent coefficients on the selected coordinates. Under $u$ fix every nonpivot coordinate, including the exterior. The unique required pivot values cost at most $`\theta^l`$, then pay $`D_X`$. No independence within a tilted vector was assumed.

For growing $`m,r`$ suppose that for every small fixed $`\delta\gt0`$ the adequate mask property gives $`d\ge2m(1-\delta)`$ and $`\theta\le r^{-\beta+\delta}`$, with failure $`\exp(-\omega(m\log r))`$. When $`b=o(m\log r)`$,

```math
 \liminf \frac{\log M}{m\log r}\ge\beta. \qquad (7)
```

Otherwise along a subsequence $`\log M\le(\beta-\rho)m\log r`$ for some $`\rho\gt0`$. Choose $`\eta,\delta`$ sufficiently small relative to $`\rho,\beta`$. Then (5) puts $`(\log D_X+\log D_Y)/((\beta-\delta)\log r)`$ below $d$ by at least a fixed multiple of $m$. Choose $l$ midway between $`\log D_X/((\beta-\delta)\log r)`$ and $`d-\log D_Y/((\beta-\delta)\log r)`$, rounding to an integer. The right side of (6) is $`\exp(-\Omega(m\log r))`$ while the left is at least $`\exp(-O(m))`$.

For ordinary sums each group splits into two fragments of size at least $`r/4`$ except with probability $`\exp(-\Omega(r))`$. By independence and a union bound the chance of losing more than $`\delta m`$ whole pairs is $`\exp(-\Omega_\delta(mr))`$. On retained pairs take $`\theta=C/\sqrt r`$ by Stirling. This proves (7) with $`\beta=1/2`$.

## Quadratic backgrounds attaining the full cost

Let $L$ be an even integer of order $`\sqrt{\log r}`$ and take the largest integer $k$ with $`L(2^k-1)+(r\bmod2)\le r`$. In each group tie together disjoint sets of $`2^j`$ signs for $`0\le j\lt k`$, with $L$ sets of each size. Leave one additional free sign if $r$ is odd. Pin the even remainder to equal numbers of the two signs. Thus each group contributes a sum of independent signs with $L$ copies of each binary weight, plus the optional sign, before imposing $F$. Pinning and equality are quadratic penalties. Uniform measure on the tied words in $F$ belongs to the restricted closure. A finite positive background can approach this law arbitrarily closely, so the same asymptotic lower bound follows for the supremum over finite scores by fixed TV slack.

Condition any competing mixture on the tying and pinning event. Since the target lives there, overlap cannot decrease. Substituting one variable per tied set preserves quadratic degree. For component limits with positive event mass pass to the conditional limit. Hence we may work directly with the independent signs before level conditioning.

Here the group law is symmetric and bounded by $r$ in absolute value. For even $m$ the half-sum collision costs at most a factor $`Cr^2\sqrt m`$ by the same argument as before. For an extra pair, a group reaches zero before its optional sign with probability at least $`1/(2r+1)`$ by splitting the $L$ copies into halves and taking a collision. Thus $`b=O(\log r+\log m)=o(m\log r)`$.

For either fragment, each binary weight is absent with probability $`2^{-L}`$ independently across weights. Except with probability $`\exp(-\Omega_\delta(kL))`$, each fragment contains at least $`(1-\delta/3)k`$ distinct weights, by a union bound over missing subsets. Fix all signs except one representative per present weight. The remaining signed binary sums are distinct, so the reference atom is at most $`2^{-(1-\delta/3)k}\le r^{-1+\delta}`$ for large $r$. The chance of losing more than $`\delta m`$ pairs is $`\exp(-\Omega_\delta(mkL))`$, sufficient for (7) since $`k\sim\log_2 r`$. Taking $`\beta=1`$ proves the second limit in (2).

## A bounded number of pairs

Fix $`m\ge2`$ and suppose $`\log M=o(\log r)`$ for the uniform central target along a sequence $`r\to\infty`$. All groups have both fragment sizes at least $`r/4`$ except with exponentially small probability. Use $`d=2m`$ and $`\theta=C/\sqrt r`$. Pass to a subsequence with

```math
 u_*=\lim 2\log_r D_X,\qquad v_*=\lim 2\log_r D_Y,\qquad u_*+v_*\le4+4\eta m. \qquad (8)
```

If an integer $l$ lies strictly between $`u_*`$ and $`d+1-v_*`$ then (6) contradicts (5). For $`m\ge3`$ such an integer exists by choosing $`\eta`$ small. This proves the polynomial lower bound there.

### The two-pair exception to the pivot estimate

For $`m=2`$ we have $`t=0`$. Identify $`x=(a_1,a_2,b_1,b_2)`$ with the matrix

```math
 \begin{pmatrix}a_1&a_2\\-b_2&b_1\end{pmatrix}, \qquad \det x=T(x).
```

We will trim matrices with a short row or column direction. A rational line has height $h$ equal to the sup norm of a primitive integer generator. A plane with all rows in this line has reference probability at most

```math
 C r^{-2}\left(1+\sqrt r/h\right)^2 . \qquad (9)
```

This holds for the original four sums and for either fragment on good masks, and also for columns. Indeed each coordinate of size $s$ has atom at most $`C r^{-1/2}\exp(-c s^2/r)`$ by the central binomial bound and multiplying successive binomial ratios out from the center. Each row is an integer multiple of the generator, so summing two Gaussian series proves (9).

In fact $`U(F)\ge c\log r/r`$ for large $r$. For dyadic $H$ from a sufficiently large constant through $`\sqrt r/8`$, take positive coprime odd generators with coordinates in $`[H,2H)`$, at least $`cH^2`$ choices as above. Choose each row to be a positive odd multiple up to $`\sqrt r/(2H)`$ of that generator, doubling the multiple if $r$ is even. There are $`\Omega(r/H^2)`$ pairs of multiples. All coordinates are in the required parity and of order at most $`\sqrt r`$ up to a constant. Distinct nonzero row directions and multiples give distinct points, each of mass at least $`c/r^2`$. Sum over these disjoint ranges.

There are $`O(h)`$ directions of height $h$. For $`0\lt\gamma\lt1/4`$, (9) summed over heights at most $`r^\gamma`$ and both orientations costs at most $`C(\gamma+1/\log r)`$ under $`P_0`$. Fix $`\gamma`$ small enough relative to $`\alpha`$ and trim this union, including zero, in (3). Require $`X+Y`$ to avoid the union in (4). Choose $`\eta`$ with $`8\eta\lt\min(1,4\gamma)`$.

The interval in (8) must contain no integer. Let $`k=\lfloor v_*\rfloor`$. Since $`u_*+v_*\lt5`$, $`0\le k\le4`$. Testing $`l=4-k`$ when positive gives

```math
 4-k\le u_*\le4-k+8\eta,\qquad k\le v_*\le k+8\eta .
```

By interchanging $`X,Y`$ and replacing $k$ by $`4-k`$ if necessary, assume $`k\le2`$. Take $k$ independent draws of $X$ with a common $Y$. For $`k\ge1`$ they satisfy (4) simultaneously with probability at least $`p_*^k`$. With probability $`1-o(1)`$ they span a space $V$ of dimension $k$, since hitting a subspace of dimension $`k-1`$ costs at most $`D_X\theta^{5-k}=o(1)`$. Fix independent draws. The vector $Y$ must lie in $`W=V^{\perp_J}`$ of dimension $`4-k`$ and on the quadratic level $`T(Y)=-T(X_1)`$. For $`k=0`$, just fix one draw $`X_1`$ and require only this last equality with $`W=\mathbb R^4`$.

If $T$ is nonzero on $W$, the probability is at most $`2D_Y\theta^{k+1}=o(1)`$. Solve for $k$ pivot coordinates and apply the degree-two polynomial zero bound to the remaining independent reference coordinates. For any nonzero polynomial this bound is total degree times largest atom, by induction on variables using its leading coefficient in the final variable and the univariate root bound. The pivot constraints then cost $`\theta^k`$. This covers $`k\lt2`$, since a totally isotropic space satisfies $`W\subseteq W^{\perp_J}`$ and hence has dimension at most two.

If $`k=2`$ and $T$ vanishes on $W$, then $`W=V`$. The plane consists entirely of singular matrices. Two independent rank-one generators $`ab^\top,cd^\top`$ have singular sum only if $`\det(a,c)\det(b,d)=0`$. Thus all rows or all columns lie on one line, rational since $V$ is generated by nonzero integer matrices. Now $`X_1+Y`$ lies in that plane, so its direction must have height above $`r^\gamma`$ by the trim. Equation (9) bounds the probability of $Y$ in any such plane by

```math
 C D_Y r^{-1-2\gamma}\le r^{4\eta-2\gamma+o(1)}=o(1).
```

This contradicts the positive probability in all cases. The polynomial lower bound follows. Any sequence violating (1) has a subsequence with each parameter either fixed or diverging, so the preceding cases give the uniform order stated there.

## One product and the overlap of two cells

For odd $r$ the level $`AB=1`$ consists of two disjoint affine cells. For even $r$, take $`A=0`$ at full weight, and on $`B=0`$ multiply the background by an approximation to $`1_{\{A\ne0\}}`$. Simply giving both cells full weight counts the intersection twice, which can matter under a quadratic background.

Here is a positive mixture construction. Put $`d=1/\sqrt{16\log(2r)}`$. On $`-\log2\le z\le\log(2r)`$ integrate the kernels

```math
 \exp(-(xe^{-z}-1)^2/d^2),\qquad x=A,\ -A .
```

For $`1\le x\le r`$, the change $`u=xe^{-z}`$ includes $`[1/2,2]`$, contributing a common integral $`c_d=\int_{1/2}^2 e^{-(u-1)^2/d^2}\,du/u\ge c d`$. Outside this region the contribution is at most $`\log(4r)e^{-1/(4d^2)}=o(d)`$. The latter bound also covers the entire kernel for $`x\le0`$. Midpoint sums of mesh at most $`\xi d`$ err by at most $`2\xi d`$ for each kernel by unimodality and total variation at most two. Sum both and divide by $`c_d`$. Choosing $`\xi`$ sufficiently small in terms of $`\epsilon`$ gives arbitrarily small fixed uniform error for large $r$. Smaller sizes use the exact pinning bound.

Each summand is a quadratic tilt on an affine cell, so it uses one component after normalization. Total unnormalized error is at most the uniform error times the original mass of the union. Normalizing costs at most this relative error in TV by the triangle inequality. This proves the claimed worst-case upper bound including closure. The exact positive-error order for this boundary case remains open.

## Reuse and checks

The [real minor proof](j20-mix-minor.md) samples columns against one row. Here the level is homogeneous, so the mixed equation needs no anchor. In exchange we need both the fragment atom and a joint density budget. The [band theorem](j20-mix-band.md) concerns uncertainty widths and gives a stable-rank scale, which here is $m$. Searches for group sums, rank-one primitive directions and visible Ising mixtures led to [Martin and Wong, Theorem 1, preprint v1](https://arxiv.org/pdf/0808.1922v1#page=2). At eigenvalue zero it gives the order $`K^2\log K`$ for singular integer matrices in the full box of radius $K$. We used a direct parity-sensitive argument for binomial weights, unequal fragments and excluded directions. No priority claim.

[Lean](j20-mix-grouped.lean) checks the density split inequality, simultaneous mask identities and the determinant factorization using the pinned toolchain at trust zero. The remaining probability, limiting and counting arguments are handwritten. [Python](j20-mix-grouped.py) checks 112 central masses, 63,418 pairs of sum vectors, 417 weighted fragment laws and the common-direction criterion on all pairs of 544 nonzero singular integer matrices in a small box. It also probes the positive smoothing sum at four even sizes in floating point. These checks do not certify the asymptotics. Reopen for a change of measurement resolution that alters the logarithmic factor or a class of background restrictions giving a different leading coefficient.
