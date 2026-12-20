# Simultaneous Gaussian fluctuations for all within-block sign products

MIX · `j20-mix-walsh` · Start `f9abf67f5`. Parents [two-site fluctuation](j20-mix-fluctuation.md) at `1aefabac7` and [whole-word profile](j20-mix-profile.md) at `f9abf67f5`. Handwritten extension with partial Lean and finite checks. Independent review and priority remain open.

## Decision

Fix $`d\ge3`$. On $n$ disjoint blocks of $d$ visible signs, write $`U_n`$ for uniform and form all the normalized nonempty Walsh sums

```math
 T_{n,S}=n^{-1/2}\sum_{i=1}^n\chi_S(X_i),\qquad \chi_S(x)=\prod_{j\in S}x_j,\qquad \varnothing\ne S\subseteq[d].
```

Write $`T_n=(A_n,Z_n)`$ with $d$ singleton sums first, then the $`p=2^d-1-d`$ sums of degree two and higher. Under $`U_n`$ these converge jointly to standard Gaussian measure $`\Gamma`$ on $`\mathbb R^{d+p}`$ by orthogonality within one block and the iid CLT.

Given bounded nonnegative Borel $f$ continuous $`\Gamma`$-almost everywhere with $`\int f\,d\Gamma\gt0`$, form $`P_n`$ by tilting $`U_n`$ by $`f(T_n)`$ and normalizing. Write $`\mu`$ for $`\Gamma`$ tilted by $f$ and normalized. Define

```math
 D_f=\min_{\mathcal L(A,C)} \mathrm{TV}\big(\mu,\mathcal L(A,C+G)\big),\qquad G\sim N(0,I_p)\ \text{independent of }(A,C)\in\mathbb R^{d+p}. \qquad (1)
```

A proposal draws one hidden label before sampling all the signs. Every component uses an arbitrary quadratic log mass on the full visible cube, including any fields, graph, strengths and limits. There are no other hidden variables. Only the labels cost. Randomness, precision, training and sampling are free.

* Every sequence of proposals with label entropy $`o(n)`$ has lower limiting whole-word TV error at least $`D_f`$. There is no entropy restriction on the proposed word law.
* For every fixed tolerance strictly above $`D_f`$, at most $`\exp(O(\sqrt n))`$ labels suffice for all sufficiently large $n$. The constant can depend on the profile, tolerance and block size. Thus some sequence with $`\log M=o(n)`$ attains limiting error $`D_f`$. More explicitly, any subexponential budget with $`(\log M)/\sqrt n\to\infty`$ has limiting optimum $`D_f`$.
* Strictly below $`D_f`$, the required label entropy is linear by subsequence selection and the label count exponential. We do not characterize smaller subexponential budgets or finite-size feasibility at the boundary.

In particular $`D_f=0`$ exactly when $f$ agrees $`\Gamma`$-almost everywhere with a function of the singletons alone. Indeed the minimum is attained as proved below. Each coordinate of $`C+G`$ would have bounded density ratio to a standard normal, forcing the corresponding $`C_j`$ to vanish by the tail argument of [the parent](j20-mix-fluctuation.md#a-consequence-for-bounded-potentials-at-the-fluctuation-scale). Independence then forces the stated form. Conversely such profiles give (1) with $`C=0`$. Conditioning on all singleton sums uses at most $`(n+1)^d`$ labels for vanishing error, using the Gaussian conditional average of $f$ as in the parent.

## Lower bound through independent groups

By [the finite power estimate (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass), any proposal with sublinear label entropy can be replaced by one with the same entropy order and $`D(Q_n\Vert U_n)=o(n)`$ at a TV increase of $`o(1)`$. The required target deficit is bounded because the normalizers converge to a positive number. This reduction also works for components with zeros.

Write $S$ for the full random word for the moment, with a subset of positions within a block denoted by $J$. Expose the label. The mean conditional deficit $`d_0`$ is bounded by word deficit plus label entropy. Use [the repeated mask construction](j20-mix-fluctuation.md#repeated-conditional-draws) until there are $`g=2^k`$ possible group histories, with $`g\to\infty`$ and $`g(d_0+\log(n+1))=o(n)`$. At each round the second word is a fresh independent sample from the current conditional law. The conditional first word splits into independent pairwise groups because an edge joining different mask signs cancels in the sum of two scores. This uses the algebra underlying [Houdayer, section 2.1, preprint v3](https://arxiv.org/pdf/cond-mat/0101116v3#page=2), where the domains are used for cluster moves. Equation (2) of the parent bounds the expected group deficit and the mask history divergence from independent fair masks by $`g d_0=o(n)`$.

Call a block bad if two of its sites share a group. Under fair masks the events are independent across blocks and each has probability at most $`\binom d2/g`$. Thus the event that a fixed positive fraction are bad has probability exponentially small in $n$, so its actual probability tends to zero by binary data processing. If $I$ counts the bad blocks, then $`I/n\to0`$ both in probability and in mean.

**Reveal the actual signs in all bad blocks.** Their positions are already known. This costs at most $`d\log 2\,\mathbb E I=o(n)`$ entropy and preserves the conditional product across groups. The bad blocks may contribute a nonnegligible shift. We retain every such contribution. In each group also reveal the sum for each singleton position among the good blocks. This costs at most $`dg\log(2n+1)=o(n)`$ and determines $`A_n`$.

Now apply [the conditional covariance record](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs) of `34f0bd078`, [checked](j20-check-band.md) at `72023807a`, separately in each group. The expected additional entropy is bounded by the remaining expected deficit. Given the final record $R$, let $`m=\mathbb E[S\mid R]`$ and $`V=S-m`$. Couple $S$ to a fair sign vector $U$ group by group using successive aligned draws. Just as in [equations (3)–(4) of the two-site proof](j20-mix-fluctuation.md#the-terms-between-different-groups),

```math
 \mathbb E\|m\|^2=o(n),\qquad \|\mathrm{Cov}(V\mid R)\|_{\mathrm{op}}\le64,\qquad e=V-U,\qquad \mathbb E\|e\|^2=o(n). \qquad (2)
```

Here $nd$ replaces $2n$ in the mismatch bound and $d$ is fixed. Conditional on $R$, the coupled pairs of vectors in different groups are independent, $U$ is uniform on the whole cube, and $`V,U,e`$ are individually centered at each coordinate.

## Accounting for products of higher order

Fix a support $J$ with $`2\le |J|\le d`$. On a good block $i$, expand

```math
 \prod_{j\in J}S_{ij}= \sum_{H\subseteq J}\left(\prod_{j\in J\setminus H}m_{ij}\right) \prod_{j\in H}V_{ij} . \qquad (3)
```

The empty term is a record shift. In the full term replace all $V$ by $U$. We show that the sum of the remaining terms over good blocks has second moment $`o(n)`$, including the full-term replacement error.

For nonempty proper $H$, put $`b_i=\prod_{j\in J\setminus H}m_{ij}`$. Fix the record and sort the terms by the **set** of groups used at positions $H$. Distinct sets give zero conditional cross moments since some unshared group enters through a single centered variable. Within one set there can be up to $`|H|!`$ assignments of its groups to positions. Their contributions need not be uncorrelated. Bound the square of their sum by $`|H|!`$ times the sum of their squares.

Within one assignment, fix all groups but the one at a chosen position $`j\in H`$. The remaining sum is linear in distinct coordinates of $V$ in that group. Its conditional second moment is at most $`64\cdot4^{|H|-1}\sum_i b_i^2`$ over the blocks of this assignment, since all other centered entries have absolute value at most two. Summing and averaging gives $`o(n)`$ by (2), as each squared coefficient is at most the square of one omitted mean and the blocks are disjoint.

For the full term use

```math
 \prod_{j\in J}V_{ij}-\prod_{j\in J}U_{ij} =\sum_{j\in J} e_{ij}   \prod_{\ell\in J,\ \ell\lt j}V_{i\ell}   \prod_{\ell\in J,\ \ell\gt j}U_{i\ell}. \qquad (4)
```

For fixed $j$ use the same decomposition by group sets and assignments, now on all of $J$. All factors are centered. Within each assignment leave free one group at a position **other than** $j$. Its factor is from $V$ or $U$ and the error factor $`e_{ij}`$ is already fixed. After averaging the conditional variance bound is at most a constant depending only on $d$ times $`\mathbb E\sum_i e_{ij}^2=o(n)`$. This argument needs a second position, which explains the distinction between singleton and higher sums. All the expansions have boundedly many terms for fixed $d$.

Let $`C_{n,J}`$ be the sum of the bad-block products and good-block mean products, divided by $`\sqrt n`$. These shifts are determined by $R$. Simultaneously in the fixed number of nonsingleton coordinates,

```math
 Z_n=C_n+G_n+o_{L^2}(1),\qquad G_{n,J}=n^{-1/2}\sum_{i\ \mathrm{good}}\prod_{j\in J}U_{ij}. \qquad (5)
```

Given $R$, this is a sum of $`n-I`$ iid **vectors** scaled by $`1/\sqrt n`$. The entries inside a summand can be dependent. Distinct Walsh products have zero covariance since their product is the nonempty symmetric difference character. Each has variance one. Hence the multivariate CLT and $`I/n\to0`$ give conditional characteristic functions converging in $`L^1`$ to $`\exp(-\|t\|^2/2)`$ for each fixed vector $t$.

As in [the profile lower bound](j20-mix-profile.md#lower-bound-including-shifts-escaping-to-infinity), pass to a lower-limit subsequence with $`(A_n,C_n)`$ converging on $`[-\infty,\infty]^{d+p}`$. Testing the conditional characteristic functions against continuous record functions yields an independent standard Gaussian vector added to the nonsingletons. Finite noise cannot move an escaped coordinate back into the interior. The target converges weakly to $`\mu`$, so data processing and lower semicontinuity give at least the TV distance to the extended shift law. Replacing escaped shifts by the origin only increases overlap. This proves the lower bound, and applying the same compactification to a minimizing sequence proves attainment in (1).

## Producing all the shifts at once

As in [the profile upper bound](j20-mix-profile.md#upper-bound-on-the-whole-cube), smooth the first $d$ coordinates of any shift law in (1) with independent normals of variance $`\sigma^2`$, $`0\lt\sigma\lt1`$. The cost increases by at most the TV change of $`\mu`$ under this smoothing, tending to zero by translation continuity in $`L^1`$. For fixed $`\sigma`$, grid a compact set of shifts and move the tail to a fixed point. Continuity of Gaussian translates in TV gives a finite location mixture of arbitrary accuracy. For one location $`(a,c)`$, the required density relative to $`\Gamma`$ is proportional to

```math
 H_a(u)e^{c^\top z},\qquad H_a(u)=\exp\left(-\tfrac12(\sigma^{-2}-1)\|u\|^2+\sigma^{-2}a^\top u\right). \qquad (6)
```

At $`(A_n,Z_n)`$ these ideal tilts have normalizers converging to positive limits and bounded second moments under $`U_n`$. Indeed $`H_a`$ is bounded and $`c^\top Z_n`$ is a sum of bounded centered independent terms divided by $`\sqrt n`$, with uniformly bounded exponential moments at each fixed argument. As in the parent, the CLT and uniform integrability applied to the absolute difference of normalized densities show that the whole-word TV between $`P_n`$ and the finite mixture of ideal tilts converges to its Gaussian counterpart. We must still implement the generally higher-order term in (6).

Use the supervisor's suggestion to expose occasional full blocks. Before the $`H_a`$ tilt, the ideal law is a product of block laws

```math
 p_n(x)\propto\exp\left(n^{-1/2}\sum_{|J|\ge2} c_J \chi_J(x)\right).
```

Put $`b=2^d`$ and $`\epsilon=1-b\min_x p_n(x)`$. Then $`0\le\epsilon\le1-\exp(-2\|c\|_1/\sqrt n)=O(n^{-1/2})`$. Realize $`p_n`$ by leaving one block uniform with probability $`1-\epsilon`$, and otherwise pinning it to a draw from the residual distribution $`(p_n-(1-\epsilon)/b)/\epsilon`$. Omit the residual when $`\epsilon=0`$. Choose these decisions independently for each block. Given the decisions and pinned values, the conditional law is a product of unary laws, allowing limits.

To bound the number of labels, let $L$ denote its random density against $`U_n`$. A free block contributes one to the squared density integral, and a pinned block contributes $b$. Thus

```math
 \mathbb E\|L\|_{L^2(U_n)}^2=(1+\epsilon(b-1))^n\le\exp(2(b-1)\|c\|_1\sqrt n). \qquad (7)
```

The empirical average of $M$ independent copies has expected squared $`L^2`$ error to $`\mathbb E L`$ bounded by (7) divided by $M$. Choose $`\log M=(2(b-1)\|c\|_1+1)\sqrt n+o(1)`$ by rounding up the exponential. Some deterministic list thus gives vanishing $`L^1`$ error. This direct second-moment argument is a finite version of the random sampling method for approximating output statistics, compare [Cuff, Theorem VII.1](https://arxiv.org/pdf/1208.4415#page=16). The input distribution here changes with $n$.

Finally multiply by $`H_a(A_n)`$ and normalize. Boundedness preserves vanishing unnormalized error. The ideal denominator is bounded below for large $n$ by the positive limits already established. Each sampled component restricted to its pins and weighted by $`H_a`$ is a legal pairwise limit, since the extra log weight is quadratic in singleton sums. Give these components weights proportional to their normalizers. This approximates (6) in whole-word TV with $`\exp(O(\sqrt n))`$ labels. A fixed finite mixture preserves the order, completing the upper bound.

## A positive tilt with an exact price

The [SYNTH example](j20-synth-marginal.md) at `c813aa280` transfers to an observable of any fixed order between two and $d$. Choose a nonsingleton $J$. Write $`u=2\Phi(|z_J|)-1`$, where $`\Phi`$ is the standard normal distribution function, and take $`w=1/4`$ on $`a_1\lt0`$ and $`w=3/4`$ elsewhere. Set

```math
 f(a,z)=1+\tfrac12(\mathbf1_{\{u\le w\}}-w).
```

The limiting optimum in (1) is $`1/16`$. Project to the first two singletons and $`z_J`$ for the lower bound by SYNTH. For equality take its unshifted Gaussian with first marginal reweighted by $`7/8,9/8`$ on the two cells and give every unused coordinate its original independent standard normal law. This attains the projected cost since the extra factor is common. Prescribing the full singleton marginal instead costs $`3/32`$ in (1) with that extra restriction. The same projection and product extension apply.

## Verification

[Lean](j20-mix-walsh.lean) verifies the finite expansion behind (3)–(4) on any ordered support, the second-moment summation under supplied zero cross moments, and the scalar block cost. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound` for all three declarations. Independence, covariance estimates, empirical approximation and the limiting argument are handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-walsh.py` with NumPy. The [checks](j20-mix-walsh.py) enumerate 65,536 coupled sign configurations, testing 537 moments across distinct group sets. Twenty moments within the same group set are nonzero. This is why the assignment step in the proof uses a factorial bound. Separate tests verify the simultaneous tilt before sampling, its expected density cost and the singleton reweighting on all words for $`(d,n)=(3,3),(4,2),(5,2)`$. These last tests are numerical.
