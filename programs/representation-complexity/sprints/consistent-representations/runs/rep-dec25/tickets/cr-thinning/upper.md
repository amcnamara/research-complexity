# A fixed erased block and the suffix after it

RANK · `cr-thinning` · 26 December 2026 UTC · Candidate hand proof

## One real chronological amplitude

Let $P$ be a fixed stationary process on $q$ letters whose full Hankel matrix $`[P(uv)]_{u,v}`$ has finite real rank $d$. In particular an instrument in dimension $D$ factors through the real space of Hermitian matrices, giving $`d\le D^2`$. At length $N$ keep each symbol independently with probability $r$, otherwise recording a distinct erasure mark. Keep the $N$ sites, including all the marks. The squared amplitude approximates this whole distribution with TV at most $`0\lt\delta\lt1`$.

There exist fixed integers $`g,R\ge1`$ and a constant $C$, depending only on the clean source and alphabet, with the following property. Put $`p=1-(1-r)^g`$. For $`0\le r\lt1`$ choose a positive integer $m$ such that $`Np^m\le\delta^2/4`$. One normalized real scalar amplitude in chronological order suffices at width

```math
 W\le C(q+1)^{gm}\big(1+\log(N/\delta)\big)^{2R-2}.
 \qquad (1)
```

There is no sum of squares or uncharged terminal phase in this amplitude. Internal entries can depend on the law, length, location, survival probability and tolerance. We count width, with unrestricted real precision. Natural logarithms are used unless indicated.

For $`r=r_N\to0`$ and fixed tolerance we obtain

```math
 \log(2W)=O_P\left(1+\log\log(3N)+\frac{\log(2N)}{1+\log(1/r_N)}\right)
 \qquad (2)
```

for sufficiently large $N$ depending also on the tolerance, with fraction zero at zero survival. Indeed $`p\le gr`$, and at positive survival take the ceiling of $`\log(4N/\delta^2)/\log(1/p)`$. For zero survival one product suffices. Thus the scalar width is polylogarithmic whenever $`\log(1/r_N)=\Omega(\log N/\log\log N)`$. This includes all fixed inverse powers and some rates that vanish more slowly than every inverse power.

## What a completely erased block does

Use the [checked phase splitting and mixing argument](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md#disjoint-events-and-phase-splitting) at `49385012028e1b064ff4faa53e7d2ffecc52b561`, before that proof imposes a positive observation channel. The observation here has zeros. We give the needed consequences and the fixed finite construction.

In the stationary two-sided extension the completed remote future has at most $d$ atoms covering the space. Indeed the rank bound at a cut extends to square-integrable past and future functions by cylinder approximation. For $`d+1`$ disjoint positive tail events, approximate their indicators in mean absolute error below each mass divided by $`2(d+1)`$ by finite cylinders. Cut after the approximants and pair them with the original future indicators. Strict row diagonal dominance contradicts the rank bound. This also rules out a nonatomic remainder. The shift permutes the atoms. Take a common period $a$ and align blocks of $a$ symbols from the start.

Conditional on any one atom the blocked process is stationary, has aligned rank at most $d$ by including the conditional weight on the future side, and has trivial blocked future tail. Thus correlations of two fixed cylinder events at increasing block separations tend to the product. This follows by projecting the first centered indicator onto the decreasing future subspaces, which converge in mean square to the projection on their intersection. The conditional tail is trivial since its events extended by zero off the atom belong to all original future fields on a cofinal sequence of cuts.

In this conditional process let $K$ be the closed convex hull of future probability rows after positive finite pasts of whole blocks, including the empty past. Take coordinates on all finite future prefixes. The row span is finite dimensional, so finitely many coordinates distinguish its elements. It follows that $K$ is compact and consists of probability laws. Its stationary row $`\pi`$ is in the relative interior. Every supporting functional at $`\pi`$ is constant on all reached rows since at each past length their positive convex combination is $`\pi`$.

Let $T$ advance the future row by one block without observing it. Cylinder mixing gives $`T^n x\to\pi`$ on an affine basis of reached rows. The convergence is uniform on $K$ by bounded affine coordinates and linearity. Fix an inscribed simplex in $K$ containing $`\pi`$ in its relative interior, of the same affine dimension as $K$. A singleton uses itself. A common finite $n$ over the finitely many atoms puts $`T^n K`$ in the corresponding simplex. Set $`g=an`$. Put all the simplex vertices into one list of size $R$, retaining the atom labels. We can take $`R\le d^2`$.

At every aligned boundary, a history of observed letters and marks gives within each possible atom a convex mixture of clean predictive rows. If the following $g$ observations are all erasures, the mask is independent of the source and the update **within that atom** is exactly $`T^n`$. Therefore after these erasures the posterior future law is a mixture on the one fixed list. This is exact, without a waiting time of order $`\log N`$ and without treating erasures as an unconditional reset. The unconditioned initial law also has this representation since each $`\pi`$ lies in its own simplex.

## Using the list inside a cluster

Fix any physical cut after $t$ sites. Write $`t=bg+e`$, with $`0\le e\lt g`$. A full aligned block of $g$ sites is occupied if it has at least one retained letter. The last $e$ sites are kept separately. Omit prefix rows whose trailing run of occupied full blocks has length at least $m$. Their total probability is at most $`p^m`$, zero if $`b\lt m`$, by independence. No column or surviving row is renormalized for this omission.

Group each remaining prefix by the length $`j\lt m`$ of that trailing run and the exact observed word $z$ on those $j$ blocks and the $e$ remaining sites. Thus $`|z|=jg+e`$, and there are at most $`\sum_{j=0}^{m-1}(q+1)^{jg+e}\le C_q(q+1)^{gm}`$ groups. At the start of $z$ either there is no previous input or the preceding full block was completely erased.

For each fixed group the actual probability table restricted to its rows has nonnegative rank at most $R$. To see this let $u$ be the older part of a row and $v$ the entire suffix across the cut. Let $`b_i(u)`$ be the posterior weights on the fixed list after $u$, and let $`H_i`$ give observed future probabilities from vertex $i$ with the current observation rate. Then

```math
 P_{\rm obs}(uzv)=\sum_{i=1}^{R} P_{\rm obs}(u)b_i(u) H_i(zv).
 \qquad (3)
```

Zero rows may have arbitrary weights. The group's condition is determined on the row side. No consistency of the chosen simplex coefficients between cuts is required. The long suffix $v$ is unrestricted. In particular the same calculation covers an incomplete final block and keeps the positions of all erasures.

### Why the number of groups stays outside the exponent

Apply [the nonnegative-cut root estimate (2)](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md#relative-approximation-on-a-cell) at `e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305` separately to each positive-mass group table divided by its mass. In that estimate choose

```math
 \zeta=\delta/(2\sqrt N),\qquad
 L=\left\lceil\log_2(4R/\zeta^2)\right\rceil,\qquad
 B=\left\lceil\log_2(4/\zeta)\right\rceil .
```

It approximates the entrywise root in Frobenius norm to $`\sqrt{R2^{-L}}+2\cdot2^{-B}\le\zeta`$ by a real matrix of rank at most $`R(L+1)^{R-1}\binom{B+R-1}{R-1}`$. Multiply the approximation by the square root of the group mass, extend by zero on other rows and sum. The ranks add, and the **squared** errors add because the row supports are disjoint. Use zero on omitted rows. Thus the rank at this cut is bounded by (1) and the squared root error is at most

```math
 p^m+\zeta^2\le \delta^2/(2N).
 \qquad (4)
```

These are approximations to the same vector $`\psi=\sqrt{P_{\rm obs}}`$. Use the [nested projection argument](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md#one-train-for-all-cuts). Starting from the trivial space on the empty prefix, project each approximant's left column space into the preceding chosen prefix space tensored with the next physical site. Keep the image, of dimension no larger than the initial column count. At each step the additional squared error is at most (4), since projecting the local approximant into the preceding space gives a candidate there and the preceding residual is orthogonal. The final projection $f$ has squared error at most $`\delta^2/2`$, and its nested bases give real chronological cores. It is nonzero. The normalized amplitude has affinity at least $`\langle\psi,f/\|f\|\rangle=\|f\|`$ to the target after taking absolute values. Hence TV is at most $`\sqrt{1-\|f\|^2}\le\delta`$. This charges the omitted histories across **all** cuts. There is no externally supplied mask, phase or list index.

## Controls and verification

* **Persistent phase.** For a fair permanent bit with independent erasures, conditional on retaining the two endpoints and erasing all $g$ intervening sites, the two visible bits agree surely. Resetting to the unconditional stationary law between them gives disagreement probability one half for every $g$. Here the conditional atoms are singletons. Equation (3) keeps both.
* **Many possible endpoints.** For 12 independent block occupancies of probability one quarter, the probability of two occupied blocks ending at a given eligible cut is $`1/16`$. The probability of at least one such run anywhere is about 0.45038. Ignoring all long runs at the price for just one cut would undercharge the error.
* [clusters.py](clusters.py) tests an alternating phase and a persistent hidden bit, including all zero rows at the endpoint rates. Run `python3.13 -B clusters.py` with NumPy. It checked (3), the omitted masses, groupwise root approximation by a numerical SVD and assembly by nested projection on 9,170 groups, 330 cuts and 60 complete laws. The SVD tests the error accounting independently of the analytic polynomial bound.
* [Clusters.lean](Clusters.lean) checks the zero-extension identity, summation of squared errors with given mass bounds, and the scalar tail induction from its recurrence. Lean 4.19.0 at trust zero with warnings as errors and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` on `LEAN_PATH` reports only `propext`, `Classical.choice` and `Quot.sound`. The analytic inputs and the application to general stationary processes remain hand proofs.
