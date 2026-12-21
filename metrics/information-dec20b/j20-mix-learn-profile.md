# Learning a flat bilinear profile and identifying its matrix

MIX · `j20-mix-learn-profile` · 21 December 2026 UTC · start `95ca002dd`. [Finite checks](j20-mix-learn-profile.py) and [partial Lean](j20-mix-learn-profile.lean). Hand proof. Priority and independent review open.

## Decision

**At TV $`1/20`$ a reusable fit costs $`\Theta(nr)`$ independent words.** Selecting a single component after fitting uses $`O(r)`$ address bits. Even a learner given the right singular frame and the singular values can require order $nr$ words. The distinction is between finding a common description and using it on a fresh draw.

Let $U$ be uniform on two registers of $n$ signs each, $`x,y`$. For a real $n$ by $n$ matrix $A$ put

```math
 T_A=x^\top A y,\qquad f(a)=\exp(-a^2/2),\qquad p_A=\mathbb E_U f(T_A), \qquad dP_A/dU=f(T_A)/p_A .
```

Assume $A$ has unit Frobenius norm, rank $`r\to\infty`$ with $`r=o(n)`$ and ratio of largest to smallest nonzero singular value at most two. The learner knows $`n,r`$, observes $m$ iid whole words from one unknown $`P_A`$, then returns any law $Q$. It must satisfy $`\mathrm{TV}(Q,P_A)\le\epsilon`$ with probability at least $`2/3`$ over the observations and training randomness for **each** $A$. TV compares whole words conditional on the resulting fit, integrating only fresh output randomness. Computation is free. A single stored observation redrawn as output can have the correct unconditional marginal without meeting this requirement.

Here are the estimates used below. Write $`\delta(A,B)=\min(\|A-B\|_{\rm F},\|A+B\|_{\rm F})`$.

* For all sufficiently large dimensions uniformly on this class,

```math
 \delta(A,B)/12\ \le\ \mathrm{TV}(P_A,P_B)\ \le\ 2\delta(A,B). \qquad (1)
```

* The sample bound holds more generally as $`\Theta(nr/\epsilon^2)`$ for $`0\lt\epsilon\le1/20`$. The constants are independent of $`\epsilon`$. A rational matrix from the class can be returned. At fixed $`1/20`$ one can use a common dictionary with $`O(nr)`$ bits per fit, and this order is necessary in worst-case description length. Storing an expanded rational matrix for subsequent efficient use can cost more bits.
* Composing with [`8d3e698e6`](j20-mix-profile-deployment.md) after fitting at smaller fixed TV gives the stated fixed-error law with a polynomial-time encoder and fresh decoder given the fitted rational matrix. Training is information-theoretic. The result does not identify the coordinates of a particular mixture or individual singular vectors in a repeated eigenspace.

## Why whole-word TV identifies the score matrix

The argument for (1) applies to **any** pair of Frobenius-unit matrices whose operator norms both tend to zero. Here those norms are at most $`2/\sqrt r`$. At rank one, different coordinate products all have constant square, so no such general conclusion holds at bounded rank.

Change the sign of $B$ to make $`t=\langle A,B\rangle_{\rm F}`$ nonnegative. Then $`\delta=\sqrt{2-2t}`$. By isotropy $`\mathbb E T_A^2=1`$ and $`p_A\ge1/2`$. Since $f$ is one-Lipschitz, the unnormalized densities have mean absolute difference at most $`\delta`$, giving the upper bound by normalization. We will also use

```math
 D_{\rm KL}(P_A\Vert P_B)\le 12\delta^2 . \qquad (2)
```

Indeed the normalized densities differ in $`L^2(U)`$ by at most $`4\delta`$ because $`\|f(T_B)\|_2/p_B\le1/\sqrt{p_B}`$ and $`p_A,p_B\ge\exp(-1/2)`$ by Jensen, giving $`\exp(1/2)(1+\exp(1/4))\lt4`$. The symmetrized divergence integrates this difference against $`(T_B^2-T_A^2)/2`$, as constant terms cancel. For any matrix $D$, $`\mathbb E T_D^4\le9\|D\|_{\rm F}^4`$ by the linear sign fourth moment twice, using Cauchy for mixed column squares. Thus $`\|(T_B^2-T_A^2)/2\|_2\le3\delta`$ by factoring and using $`\|A+B\|_{\rm F}\le2`$. This proves (2).

### Separated scores

The exact TV is the uniform expectation of half the absolute difference of normalized densities. Along any subsequence with $`t\to t_0`$, the scores tend to standard normals of correlation $`t_0`$. Use the [bilinear limit `6fefb762c`](j20-mix-spectral-tail.md#low-rank-suffices) on every fixed linear combination whose limiting variance is positive, and the second moment otherwise. By boundedness and continuity we obtain uniformly

```math
 \mathrm{TV}(P_A,P_B)= \frac2\pi\arcsin\sqrt{\frac{1-t^2}{9-t^2}}+o(1) . \qquad (3)
```

To see this, write $`X,Y`$ for the Gaussian pair with correlation $`t_0\lt1`$. After tilting by $`f(X)`$ the variance of $X$ is $`1/2`$, that of $Y$ is $`1-t_0^2/2`$, and their covariance is $`t_0/2`$, by conditioning $Y$ on $X$. The optimal event comparing the two normalized tilts is $`|X|\lt |Y|`$. Under the first tilt $`X+Y,Y-X`$ have correlation $`\sqrt{(1-t_0^2)/(9-t_0^2)}`$. The event is agreement of their signs, of probability one minus the angle between the corresponding unit directions divided by $`\pi`$, by planar rotation symmetry. Under the other tilt the probability is complementary. This proves (3), including the identical score limit by continuity. Uniformity follows by choosing a convergent further subsequence of correlations for any proposed failure.

For $`\delta`$ bounded below the main term divided by $`\delta`$ is at least $`2/(3\pi\sqrt2)\gt1/12`$. For $`t\le1/2`$ the main term is above $`0.18`$. The additive error in (3) by itself does not establish the inverse at smaller distances.

### Nearly coincident scores

Consider $`\delta\downarrow0`$ with $`\delta\gt0`$ and put $`D=(B-A)/\delta`$. It has Frobenius norm one and $`\langle A,D\rangle_{\rm F}=-\delta/2`$. The tangent $D$ can have large operator norm. Along any subsequence choose a further one on which $`T_D`$ converges in law to $W$. The fourth moment bound gives tightness, $`\mathbb E W^2=1`$ and $`\mathbb E W^4\le9`$. Then

```math
 (T_A,T_D)\ \Rightarrow\ (G,W),\qquad G\sim N(0,1)\text{ independent of }W .
```

This uses [the conditional cosine argument of `c36b81b66`](j20-mix-profile-residual-sampler.md#limit-and-tails) with approximate orthogonality. Given $x$, put $`u=A^\top x`$, $`v=D^\top x`$. Then $`\|u\|^2\to1`$ and $`\|u\|_\infty\to0`$ in probability by sign moments. Also $`\|v\|`$ is tight. The conditional cross term $`u^\top v`$ tends in probability to zero because its mean is $`-\delta/2`$ and its variance is at most $`2\|AD^\top\|_{\rm F}^2\le2\|A\|_{\rm op}^2`$. The supervisor independently pointed out this replacement of exact orthogonality.

For fixed frequencies $`s,h`$, take the product of cosines of $`su_i+hv_i`$. Where $`|hv_i|`$ exceeds a fixed small threshold there are only a tight number of coordinates, and deleting $`su_i`$ there costs a vanishing amount. Elsewhere use log cosine to second order. The absolute remainder is bounded by a constant times the squared maximum argument times the sum of squared arguments, and the cross term on this complement tends to zero. Apply the same expansion to the small $`hv_i`$ alone. Letting the threshold decrease, the bounded product differs from $`\exp(-s^2/2)\prod_i\cos(hv_i)`$ by a term tending to zero in mean. The argument never divides by a possibly vanishing cosine.

Taylor expansion with bounded second derivative now gives

```math
 \frac{f(T_B)-f(T_A)}{\delta}=f'(T_A)T_D+o_{L^1}(1).
```

The displayed leading term is uniformly integrable. Its expectation tends to zero by independence and oddness, so $`(p_B-p_A)/\delta\to0`$. Taking absolute values and using $`p_B\to1/\sqrt2`$ gives

```math
 \frac{\mathrm{TV}(P_A,P_B)}{\delta} \longrightarrow\frac{\mathbb E|f'(G)|\,\mathbb E|W|}{2/\sqrt2} =\frac{\mathbb E|W|}{2\sqrt\pi}\ge\frac1{6\sqrt\pi}\gt\frac1{12}. \qquad (4)
```

Use $`1\le\mathbb E|W|\,\mathbb E|W|^3`$ and $`\mathbb E|W|^3\le3`$ by Cauchy. This rules out any remaining sequence violating (1), even when the distance is arbitrarily small. In particular equality of laws in the promised family eventually forces equality of matrices up to global sign. An arbitrary fitted law within $`\epsilon`$ of the truth specifies the matrix to within $`24\epsilon`$ modulo sign by taking any class member within $`\epsilon`$ of the fit.

## Training upper bound and deployment

For a comparison of two normalized densities write $`A=L R^\top`$, $`B=L'R'^\top`$, with $n$ by $r$ factors. The test that the first density is larger is

```math
 (x^\top L'R'^\top y)^2 - (x^\top L R^\top y)^2 + a \gt 0, \qquad a=2\log(p_B/p_A).
```

Allow $a$ freely. The membership predicate has degree at most eight including the word variables and uses $`4nr+1`$ real concept parameters. By [Goldberg and Jerrum, Theorem 2.2](https://www.cs.ox.ac.uk/people/paul.goldberg/papers/GJ-ML95.pdf#page=7), the VC dimension is $`O(nr)`$ since the number of polynomial predicates and their degree are constant. The normalization thus costs one parameter, with no need for a polynomial expression for $`p_A`$. [Devroye, Mehrabian and Reddad, Theorem 2.1](https://luc.devroye.org/Devroye-Mehrabian-Reddad-Normal%2BIsingModels-ElJlStatistics-2020.pdf#page=6) gives minimax expected TV $`O(\sqrt{nr/m})`$ from iid whole words. Take an estimator within $`\epsilon/32`$ of this infimum, increasing the sample constant so expected error is at most $`\epsilon/16`$. By Markov it has error at most $`\epsilon/4`$ with probability at least $`3/4`$.

Project that estimate to a nearest law in a finite rational TV net of radius $`\epsilon/8`$ within the family. The new error on success is at most $`2\epsilon/4+\epsilon/8`$. Thus approximating this selection to within $`\epsilon/8`$ extra TV is harmless. Since computation is free and the data space finite, even an arbitrary randomized rule with finite output can be approximated uniformly over data inputs by dyadic conditional probabilities, losing at most $`1/24`$ in success probability.

Here are details on descriptions. Write $`A=F\Sigma V^\top`$ with orthonormal frames and diagonal singulars of Euclidean norm one. The class has a Frobenius net of radius $`\eta`$ and cardinality at most $`(C/\eta)^{2nr+r}`$ for $`0\lt\eta\lt1`$. To see this take separate nets on the two frames of Frobenius radius $`\eta\sqrt r/8`$ and vectors of singular values of radius $`\eta/4`$ within their permitted set. Packing disjoint half-radius balls in the respective ambient balls enlarged by half the radius gives the count, since the frame radii about zero are $`\sqrt r`$. Each frame error is multiplied by at most $`2/\sqrt r`$. Rational approximation of the net within the remaining $`\eta/4`$ is possible with polynomial bit lengths.

Indeed every real orthogonal completion is a product of at most $n$ reflections by fixing one basis vector at a time. For a reflection with unit normal $u$ use a nearby nonzero dyadic vector $v$ in $`I-2vv^\top/(v^\top v)`$. Operator error is at most $`8\|u-v\|`$ by normalization. A mesh of order $`\eta/n^{3/2}`$ with small enough constant suffices by telescoping. The products have polynomial length using the product of the common denominators. For the singular values first mix the positive vector slightly toward the flat unit vector with weight $`\eta/100`$, then normalize. The coordinate inequalities $`2s_i\ge s_j`$ now have slack at least $`\eta/(100\sqrt r)`$ and the perturbation costs at most $`4\eta/100`$. Rational unit vectors are dense by stereographic projection. In the chart $`z=s_{1:r-1}/(1+s_r)`$ of norm at most one, the inverse is $`(2z,1-\|z\|^2)/(1+\|z\|^2)`$, Lipschitz with absolute constant there and on the ball of radius two. Rounding at mesh a sufficiently small multiple of $`\eta/r`$ preserves positivity and the slack. This uses polynomial bit length for the matrix entries in $n$ and $`\log(1/\eta)`$. Take $`\eta=\epsilon/16`$ and apply (1).

At fixed tolerance the index in this finite dictionary costs $`O(nr)`$ bits. One may equivalently use the finite minimum distance rule directly for this assertion. Minimize the maximum discrepancy from empirical frequencies over all pairwise comparison sets of the dictionary. If all these frequencies are within $a$ of their true probabilities and some candidate is within $b$ TV, the chosen law has TV at most $`2a+3b`$ by comparing it to that candidate on their own comparison set. The union bound with Hoeffding gives the desired order at fixed tolerance. This argument can also be made with dyadic probability tables approximating the finite laws before forming the comparisons, at arbitrarily small extra TV. The VC argument avoids a logarithm in the variable tolerance result.

For the requested fit train at $`\epsilon=1/40`$ and pass the expanded rational matrix to [`8d3e698e6`](j20-mix-profile-deployment.md) at tolerance $`1/40`$. The resulting law given a successful fit has TV at most $`1/20`$, uses $`O(r)`$ bits per address, and has polynomial bit work per draw with the expanded matrix available. The polynomial lengths above suffice. The fitted distribution may be used repeatedly. On $k$ fresh independent calls the corresponding joint TV upper bound is $`k/20`$ by coupling, capped at one. This does not give an unchanged joint guarantee for arbitrarily many calls. Conversely, if a deployed encoder and decoder meet the fit requirement, their integrated output law is itself an admissible $Q$ for the next lower bound.

## A packing with one unknown frame

Fix any positive rational unit vector of singular values $`(s_i)_{i=1}^r`$ within the factor-two constraint, for instance by the preceding approximation. Fix the right frame $V$. Use the first $r$ coordinates for a fixed left frame $`F_0`$ and the last $`N=n-r`$ for variable orthonormal frames $W$ with $r$ columns. Put $`\Sigma=\mathrm{diag}(s_i)`$. We can find $`M\ge\exp(cnr)`$ such frames with

```math
 |\langle W_i\Sigma,W_j\Sigma\rangle_{\rm F}|\le1/2 \quad (i\ne j). \qquad (5)
```

For a fixed frame $F$ draw the columns of $W$ successively, uniformly from the unit sphere in the remaining subspace. For a uniform sphere in dimension $d$ and a direction of length at most one, the coordinate has exponential moment at argument $u$ at most $`\exp(u^2/(2d))`$. Indeed its odd moments vanish and the even moments of order $2j$ are at most $`(2j-1)!!/[d(d+2)\cdots(d+2j-2)]`$, by factoring a standard Gaussian vector into independent radius and direction. Projecting the corresponding column of $F$ onto the remaining space only reduces its length. Iterating the conditional bound with weights $`s_i^2`$ gives

```math
 \mathbb E\exp(u\langle F\Sigma,W\Sigma\rangle_{\rm F}) \le\exp\left(\frac{u^2\sum_i s_i^4}{2(N-r+1)}\right) \le\exp\left(\frac{2u^2}{r(N-r+1)}\right).
```

Thus the chance of absolute correlation above $`1/3`$ is at most $`2\exp(-r(N-r+1)/72)`$. Independent draws and a union bound on pairs give the desired size with slack, as $`r=o(n)`$. Approximate the frames by rational ones as above to retain (5). One may take $V$ rational as well.

For $`0\lt h\le1`$ put

```math
 A_i=(\sqrt{1-h^2}\,F_0+hW_i)\Sigma V^\top .
```

These all have exactly the supplied singular values and right frame. The signed inner product of two different matrices lies between $`1-3h^2/2`$ and $`1-h^2/2`$. Therefore $`h\le\delta(A_i,A_j)\le\sqrt3 h`$. At $`h=1`$ the absolute inner products are at most $`1/2`$, so by (3) the whole-word TV separation is eventually above $`0.17`$. This more than doubles the required $`1/20`$.

### Arbitrary fitted laws

Give the learner the common singular values and right frame, and average over the $M$ choices equally. For a fixed data transcript the fitting kernel assigns total probability at most one to the disjoint success regions in the space of **all** output laws. This is where separation by strictly more than twice the radius matters. The sample likelihood relative to $`U^m`$ is bounded above pointwise by $`\exp(m/2)`$ for every parameter by Jensen. Integrate the disjointness bound against $`U^m`$ to obtain

```math
 \Pr(\text{successful fit}) \le \exp(m/2)/M . \qquad (6)
```

This proves the requested lower bound, including exponential decay of average success for sufficiently small multiples of $nr$. At least $M$ distinct descriptions must also be available for uniform positive success if the description determines the output law. This proves the storage assertion even without any limit on training data.

For $`0\lt\epsilon\le1/32`$ take $h$ between $`28\epsilon`$ and $`32\epsilon`$, choosing a rational point on the positive unit circle so both coefficients are rational. By (1) the TV separation is above $`2\epsilon`$. Compare the experiment to the one with the same uniform index and all training samples from $`P_{A_1}`$. Relative entropy is at most $`36mh^2`$ by (2), independence and the same fitting kernel. Reference success is at most $`1/M`$ by disjointness. Data processing to success yields

```math
 \Pr(\text{successful fit})\log M-\log 2\le 36mh^2 .
```

This supplies the stated lower order for small $`\epsilon`$. In the remaining fixed interval use (6). This argument needs no consistency of estimated parameters across addresses.

## Relation to earlier work and checks

The Yatracos bound used in [`fafcbf478`](j20-value-spin-learning.md#upper-bound-from-the-yatracos-class) applies here with the same observations and loss. That model uses a hidden Gaussian three-spin coefficient tensor and a linear comparison after lifting. Here the square of a low-rank bilinear statistic gives a nonlinear parameterization, so counting ambient monomials would lose the rank advantage. The polynomial predicate theorem and minimax upper bound are prior work. The paired angular limit, the tangent calculation and the one-frame lower test supply the link to matrix identifiability. [Earlier grouped learning](j20-mix-learn.md) observes separate pairs under an unknown Ising background and requires control under subsequent restrictions. Here the whole word is observed and no such uniform restriction guarantee is asserted. Literature priority remains open.

[Python](j20-mix-learn-profile.py) sums exact binomial counts with floating tilt evaluations for 63 pairs of diagonal matrices and 35 perturbations confined to one column. For the latter use a right column on two signs and rotate its left direction toward two fresh signs. The limiting tangent is zero with probability $`3/4`$ and has mean absolute value $`1/2`$, predicting $`1/(4\sqrt\pi)`$ in (4). The final finite check gives about $`0.14114`$ against $`0.14105`$. There are also 2,048 exact comparisons of spherical moment coefficients. [Lean](j20-mix-learn-profile.lean) verifies the finite transcript bound `hit_budget`, the covariance arithmetic `sum_diff` and `ratio`, the moment implication `abs_floor` and `local_gap` at trust zero using standard axioms. The distributional limits, entropy and sampling arguments are hand proofs.
