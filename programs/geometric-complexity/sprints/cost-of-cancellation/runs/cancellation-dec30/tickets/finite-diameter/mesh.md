# A gap forces a power of the resolution

**Author theorem for the slack obligation.** Fix one size. Let $W$ be a nonempty compact semialgebraic family of prices with a common winner $`p_0`$ in a polytope $C$. Write $U=\mathrm{span}(W)$, choose orthonormal coordinates there and project all points to $U$. Center $C$ at $`p_0`$, writing $X$ for its finite list of translated generators, including zero. Then $`h(w)=\max_{x\in X}w\cdot x`$ vanishes on $W$. For a nonempty menu $F\subseteq W$ and one nonempty polytopal addition $Q$ the table is

```math
 -w\cdot x+h_Q(w)-w\cdot z,\qquad
 w\in F,\quad x\in X,\quad z\in Q.                                \qquad (1)
```

A width $r$ witness has one nonnegative row vector per price and one nonnegative column vector per pair $(x,z)$, with those dot products. There is no bound on the negative lift. Every translation of $Q$ has the same table up to relabeling. Measure radius by the least $R$ such that a translate of $Q$ lies in $`[-R,R]^{\dim U}`$. This is half its maximum coordinate width, equivalent to projected Euclidean diameter at fixed size.

An $\eta$-net is a **finite** subset of $W$ within distance $\eta$ of every point of $W$. Take the maximum norm. Assume every finite menu admits width at most the fixed integer $r$. Let $`B_r(\eta)`$ be the infimum of radius over all such nets and their width $r$ witnesses. Both the menu and all the factors may change. Then exactly one alternative holds.

* One witness of width $r$ works on all of $W$. In particular $`B_r`$ stays bounded.
* There is a rational $\alpha\gt0$ such that

```math
 B_r(\eta)=\Theta(\eta^{-\alpha})\qquad(\eta\downarrow0).             \qquad (2)
```

In the second case the lower bound holds on **every** net, after **arbitrary redesign**. The matching upper bound allows the net to be chosen. For example a subpower radius $`\eta^{-o(1)}`$ along even one sequence of increasingly fine nets suffices to pass to the entire continuum at exactly the same width. Nestedness is unnecessary. This strengthens the boundedness test [equation (33)](../dense-mixtures/limits.md) at `3fcecaa6ec80eed42559789a73c0970c77e2505b`. Neither the exponent nor the constants are asserted uniform in size.

## A fixed number of variables despite unbounded menu length

Use $`N=2^r`$. For any finite witness it suffices to retain $N$ points of the projected addition, repeating points as needed. Here is the [face argument of (33)](../dense-mixtures/limits.md). In variables $s$ and $u\ge0$ use the equations

```math
 w\cdot s+f(w)\cdot u=h_Q(w)\qquad(w\in F)
```

for the supplied rows $f(w)$. The lifts of $x+z$ use the column vectors. Each price attains the stated maximum at a lift of an optimizing $z$ with $x=0$. There are at most $`2^r`$ optimal faces by the sets of tight nonnegativities at relative interiors. One such $z$ per face maximizes simultaneously for all prices with that face. Retain their hull and interpolate the column vectors with fixed convex weights per point. This uses the common winner and all the translated columns. The fiber need not be bounded.

For $R\ge0$ choose $N$ points $`z_j`$ in the radius box and nonnegative column vectors $`g_{xj}\in[0,1]^r`$. Require the maximum entry over $(x,j)$ in each coordinate to be one, permitting a zero coordinate instead. Define the covered subset $S$ of $W$ by the existence at $w$ of $f\ge0$ with

```math
 f\cdot g_{xj}=-w\cdot x+\max_a w\cdot z_a-w\cdot z_j
                  \quad\text{for all }x,j .                         \qquad (3)
```

We may bound each coordinate of $f$ by $`M_R=\max_{w\in W}\|w\|_1(\max_{x\in X}\|x\|_\infty+2R)`$, taking zero in unused coordinates. This follows by nonnegativity at a column with normalized entry one. Conversely every such list works on $S$ by taking a hull and interpolating, with exactly the displayed rank budget. Every witness reduced as above can be normalized this way. At bounded radius all variables are bounded and the conditions are closed, so $S$ is compact.

Let $b(\eta)$ be the infimum of radii for which some such $S$ comes within distance $\eta$ of every point of $W$. This condition has **fixed** real quantifiers independent of any menu size. In particular the maximum in (3) has a fixed finite list, and the cover condition quantifies over $w\in W$ and a nearby price in $S$. By [Tarski–Seidenberg, Coste, Theorems 2.3 and 2.6](https://perso.univ-rennes1.fr/michel.coste/polyens/SAG.pdf#page=26), including the infimum via its lower-bound and approximation conditions, $b$ is semialgebraic for $\eta\gt0$. It is finite there. We have

```math
 b(\eta)\le B_r(\eta)\le b(\eta/2).
```

For the second inequality take a finite $\eta/2$-net in the covered compact subset. The argument works arbitrarily close to the infimum.

If $b$ is bounded along a sequence going to zero, take common limits of the bounded point and column lists. For any $w\in W$ take a sequence of covered prices converging to it and a convergent subsequence of their bounded rows. Equation (3) passes to the limit. The row subsequence may depend on $w$ because the columns have already been fixed. Interpolation proves the continuum claim.

## Why slow divergence cannot occur

Otherwise $b(\eta)$ tends to infinity by monotonicity. The positive function $v(\eta)=1/b(\eta)$ near zero has a semialgebraic graph of empty interior. It therefore satisfies a nonzero polynomial equation there. Indeed if every nontrivial polynomial in a finite sign description were nonzero at a graph point, the signs would persist on an open neighborhood. Take the product of those polynomials.

At a positive root, among the distinct nonzero monomials $`a_{ij}\eta^i v^j`$ a term of largest magnitude must have another term of magnitude at least that maximum divided by the number of other terms. There are finitely many choices of this pair. The comparison sets are semialgebraic subsets of the real line, hence finite unions of intervals and points. Some one pair works throughout a sufficiently small open interval at zero. The two $v$ exponents must differ, since otherwise the ratio would go to zero or infinity. Comparing the two terms gives $`v=\Theta(\eta^\alpha)`$ for a rational exponent, positive since $v\to0$. The sandwich for $`B_r`$ proves (2).

## Apply this at the finite fractional budget

Use [the allocation score and paired columns](../dense-mixtures/variation.md) and [the finite construction (28)](../dense-mixtures/contraction.md) at `a0c320a9119cef4bd00340f5f7f9a1380935db55`. One split has $t$ selectors and $p,q$ left and right labels, with $n=t+p+q$. Every edge weight lies in $[1-\delta,1+\delta]$, $0\lt\delta\le1/128$. Every selector independently divides every edge payment arbitrarily between its ends. Prices observe the common weights and the selector totals. The penalty $P$ is fixed above the maximum total. The closed price family is a polytope, being a linear image of the box and payment constraints. One selector with empty payload is a common winner.

Write $`r_*(n)`$ for an integer budget sufficient for (28) with the harmless quadratic allowance explained below. Its order is

```math
 O\big(n^{(3+\log_2 7)/2}\log^2(2n)\big).                           \qquad (4)
```

**Upper bound uniform in separation.** Conditional on the gate construction of (28), every menu of $m\ge1$ real prices admits a witness at (4) with radius at most $`(2m)^{C_n}`$ for some finite $`C_n`$ at fixed size and price bounds. This does not assume rational prices, a bit-length bound on the menu, or separation between distinct prices.

Indeed every row in (28) has at most $`L=t(p2^q+q2^p)`$ possible raw values in (30), including all subsets for each selector and label, at every round. On the circle of circumference $\gamma=1/(1024n)$ try $K=mL+1$ equally spaced shifts. A raw value can exclude at most one shift by proximity less than $\gamma/(3K)$. Some shift works for all rows. Take margin $\gamma/(8K)$. Only one shift enters the construction. There are no copies of a gate for each attempted shift.

First use the enlarged rational box with $`\delta_*=1/128`$ and penalty $`P_*=2pq`$. At fixed size the grid constants now have $`O_n(\log(2m))`$ bits. Use the rational threshold switches, sorting and signed arithmetic of (28). Only the number of bits of the shift and margin varies with $m$. No coefficient must encode a raw price. With finitely many rational operations at fixed size the gate and validity coefficients, including the backward weights of the [exact gate lemma](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`, also have $`O_n(\log(2m))`$ bits.

For clarity on scale, intersect the homogeneous price cone with a unit coordinate box on all variables. Its vertices generate the cone by positive scaling and convex combinations. Their bit lengths and those of the vertices of the gate lift are bounded by the same order by Cramer's rule at fixed dimension. At these generators the excess above the gate support and the word loss are rational with this bound. Any positive excess is therefore at least $`(2m)^{-O_n(1)}`$. The [finite-ratio scale proof](../paired-slack/cone.md#proof-from-prices-to-factors) at the same pin permits an integer multiplier at most $`(2m)^{O_n(1)}`$. The scaled gate polytope has the claimed size in coordinates. This concerns the projected addition itself, including every losing translation.

To return to the given box and arbitrary $P$, restrict the comparisons with **one selector** to the given weights. The linear map of prices multiplying the penalty coordinates by $`P_*/P`$ leaves their word losses unchanged. Pull the summand back by the transpose, choosing one preimage per translated point. The other selector counts may use the old columns for the common winning word to supply just the added deficit. For these counts $k\ne1$ the missing ordinary loss is

```math
 \left(P-\sum_{aj}X_{aj}\right)+P((k-1)^2-1)
 +\sum_{aj}X_{aj}(1-S_a R_j)+\sum_{i,v} b_{iv} y_i x_v .              \qquad (5)
```

Here the selector bits are $y$, the payload bits $x=(S,R)$ and $`b_{iv}`$ are the nonnegative totals. These are $2+pq+t(p+q)$ more nonnegative products masked to those columns. This proves the allowance in (4). Here $`X_{aj}`$ denotes an edge weight, distinct from the generator list in (1).

**Rate consequence.** At budget $`r_*(n)`$ consider, for example, grids obtained by rounding the box parameters and the per-selector splitting fractions to multiples of $`2^{-b}`$ in $[0,1]$ after affine parameterization. They have at most $`2^{O_n(b+1)}`$ points and mesh $`O_n(2^{-b})`$ since the parameter map is Lipschitz on its cube. The optimal radius stays bounded if the full width is at most the budget. Otherwise on these grids it is $`2^{\Theta_n(b)}`$ by (2) and the separation-independent upper bound. The exponential lower applies to arbitrary price nets at least this fine, also when the row encoding and addition see the entire menu.

Thus even one sequence with radius $`2^{o(b)}`$ at fixed size on those grids would give the full upper at that size. If available at (4) for all balanced sizes, this would rule out a continuous lower bound of order $`n^3/\log^c n`$ for any fixed $c$. A larger continuous width, in particular a near-cubic lower along any subsequence, requires the exponential alternative at each such size exceeding the budget. Polynomial bit length alone is compatible with that alternative. This argument selects neither side of the dichotomy for the complete box.
