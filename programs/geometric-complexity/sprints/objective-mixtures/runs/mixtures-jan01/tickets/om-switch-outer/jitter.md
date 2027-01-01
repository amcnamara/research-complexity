# The degree obstruction with arbitrary choices of exposing prices

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author strengthening of [the single-reading test](signed.md#2-a-single-reading-rule). Same fixed comparison body, known-zero family and V4 premise. We can remove the prescribed representative prices, allow a range of normal scales and tolerate small perturbations of the input to the polynomial. The signed sum itself must still have the indicated functional dependence. This is an obstruction to that proof method only.

## 1. One family of marked facets

Use the notation $`k=3r,\ d=\binom k2`$. As in [the facet calculation](signed.md#3-facets-with-only-one-outward-word), fix $`p=\lfloor r/2\rfloor`$ labels $S$. Take $`\ell=\lfloor r/3\rfloor`$ and a disjoint set $L$ of $`3\ell`$ labels. Use every $`X=S\cup W`$ with $`W\subset L`$ of size $`\ell`$. For each such $X$ use a facet with $X$ the only outward word. We may and do take it incident at a vertex whose cone also contains the tight one- and two-hit average used in that calculation, by taking a sequence approaching the average and a constant subsequence of vertices.

Choose **any** actual price $`w_z`$ in the closed normal cone of each required vertex $z$. For any nonempty fraction $`\theta`$ of the specified facets, suppose the sum in [the signed criterion](signed.md#1-an-equivalent-test) satisfies

```math
 \delta_u+R(u,z)=P_u(t_{uz}),\qquad
 |t_{uz}-F_X(w_z)|\le r^{-2},\qquad P_u(-\sigma_u)\le0,\quad
                              0\lt\sigma_u\le1 .                       \qquad (1)
```

Here $`\delta_u\gt0`$ and $R$ has nonnegative rank $b$. The argument permits even a different representative within the same cone for each entry. The one-sided requirement at $`-\sigma_u`$ includes vanishing on the outward normal scaled to $`F_X(u)=-1`$. It also includes the normalization **to mass one**. Indeed the [diameter estimate](menu.md#a-marked-ray-close-to-each-tight-average) bounds the distance of the normalized marked ray from the tight average by $`26/C`$ in maximum norm, by [the change of normalization](clipped.md#3-arbitrary-representative-prices). All pair coordinates on that ray are nonnegative by sign refinement at the positive tight average. Thus the absolute value of its negative reading after this normalization is at most $`26(12+4k+d)/C\lt1`$ for large $r$.

**Claim.** If the polynomials have degree at most $D$, with $`1\le D\le\lfloor r/10\rfloor`$, then

```math
             4D^2\binom{b+4096D-1}{4096D}
                         \ \ge\ \theta\exp(\Omega(r)).                 \qquad (2)
```

In particular at polynomial width and $`\theta=\exp(-o(r))`$ the degree must be $`\Omega(r/\log r)`$.

## 2. A grid with perturbed samples

Put $`J=2D^2`$. For each integer $`0\le m\le J`$ let $`T_m`$ be a nonempty finite set in $`[m-\Delta,m+\Delta]`$, with $`0\le\Delta\le1/2`$. Suppose $P$ has degree at most $D$, is nonnegative on all samples, and $`P(-\tau)\lt0`$ for some $`0\lt\tau\le3`$. Write

```math
     \rho=1/(512D),\qquad q=1-\rho,\qquad t=1-\rho/2.
```

If $`256\Delta\le\rho/8`$, two adjacent sets of values are separated in the following strong sense. The minimum in the higher set is positive and the maximum in the lower set is at most $t$ times that minimum. Either orientation is allowed.

**Interpolation control.** Let $`b_m=q^m P(m)`$ and $`B=\max_m|b_m|\gt0`$. From every integer $m$ we can move by $`i^2`$, $`0\le i\le D`$, in one fixed direction without leaving the grid. Use the forward direction up to $D^2$, and the backward direction afterwards. Interpolate $`P-P(m)`$ on these nodes. At $`m+h`$, $`|h|\le\Delta`$, the absolute coefficient of the node at distance $`i^2`$ for $i\gt0$ is at most

```math
                    \frac{64|h|}{i^2}q^{i^2}.
```

Indeed factor the numerator directly, extracting $`|h|`$ from the base node and leaving at most $`\prod_{1\le j\le D,\ j\ne i}(1+|h|/j^2)\le32`$ after taking out the squares. The remaining factorial ratio is at most $`q^{i^2}`$ by [the original calculation](signed.md#5-a-relative-gap-from-the-values-on-a-grid). At each such node the absolute difference from $P(m)$ times $`q^m`$ is at most $`2Bq^{-i^2}`$. Hence

```math
          |q^m P(x)-b_m|\le \xi B\quad(x\in T_m),\qquad
                            \xi=256\Delta,                           \qquad (3)
```

using $`\sum_{i=1}^D1/i^2\le2`$.

**Neighbor control.** If no adjacent pair is separated, in both directions the minimum on the next set times $t$ is at most the maximum on the current one. This also holds if that minimum is zero. By (3),

```math
           qt b_m-2\xi B\ \le\ b_{m+1}\ \le\ (q/t)b_m+2\xi B .                                 \qquad (4)
```

Every $`b_m\ge-\xi B`$ by nonnegativity of the samples. Since $`1-q/t\gt\rho/2\gt2\xi`$, (4) implies that the absolute maximum $B$ can be attained only at zero, with $`P(0)=B`$. The first inequality gives $`b_{m+1}\ge b_m-2\rho B`$. Therefore both $`b_m`$ and $`q^m P(0)`$ lie in $`[(1-2m\rho)B,B]`$ by iteration and Bernoulli's inequality.

Interpolate at $`-\tau`$ from zero and the square nodes. The absolute coefficients at nonzero nodes are at most $`192q^{i^2}/i^2`$. The last interval bound gives

```math
              |P(-\tau)-P(0)|\le384D\rho B=\tfrac34 B,
```

a contradiction. This proves separation even though the values at the integer centers of the sets were never required to be nonnegative.

## 3. The actual prices and rank

Use the [two orientations](signed.md#4-two-families-of-actual-exposures) with $I,W$ both of size $`\ell`$ in $L$. No extra generic term is necessary. For $`0\le l\lt J`$ take the background law $`v_l`$ with loss $l$ on all the tested words, feasible since $`J\le g_0(p)`$ eventually. The other mask $`v_{I,e}`$ meets $L$ exactly in $I$ and $S$ in its first $`e\in\{0,2\}`$ labels. At the actual price $`(v_l+v_{I,e})/2`$ the loss is

```math
                       (l+g_0(|I\cap W|+e))/2 .
```

Fix one required vertex there by closure. Its chosen price differs by at most $`26/C`$ per entry from this actual price. For clarity, take the two prices normalized to maximum norm one. Their distance is at most $2/C$. Both masses are at least one and differ by at most $24/C$, which gives the claimed bound on scaling back.

For the facet indexed by $W$ put $`P(x)=P_u(x/2)-\delta_u`$, with $`\tau=2\sigma_u`$. For each $m$ collect the numbers $`2t_{uz}`$ for the displayed prices with nominal loss $m/2$ and zero or one hit. Both possibilities exist for every $W$ and the two orientations reverse the neighboring levels. All these samples give nonnegative values of $P$. They are within

```math
          \Delta=2/r^2+52(12+4k+d)/C=O(r^{-2})
```

of the corresponding centers. This is small enough uniformly for the allowed $D$ at sufficiently large $r$.

For each tested column $W$, choose its separated pair and orientation so disjoint entries are in the higher set. Normalize by the minimum in the higher set and take power $`4096D`$. At disjoint entries the result is at least one, with no upper bound needed. Single hits are at most $`t^{4096D}\le1/5`$ by the reciprocal Bernoulli bound. Use zero on untested columns. The [same multinomial argument](signed.md#6-one-rank-bound-for-all-the-polynomials) uses at most the left side of (2) nonnegative products. Each of the $2J$ copies fixes the background and orientation once for its rows. Repeated price vertices are allowed.

Now [the clipped layer estimate](clipped.md#1-a-bound-for-the-direct-layers) gives (2) since the difference of means there is at least $`3\theta/10`$. This uses the external bounded-product input cited in that estimate. No assumption controls higher hits. The reason to clip is that normalizing by a minimum cannot make all disjoint entries exactly one.

The obstruction permits all the price choices and scales in (1), but still requires a polynomial of **one** reading. Even the normalized marked facet may use a completely different signed sum in the exact criterion. Neither (2) nor [the affine test](clipped.md#2-a-three-layer-test-for-the-signed-sum) gives a lower bound for that unrestricted choice.

## Checks

[Exact arithmetic](jitter.py) checks the two directions of shifted interpolation, 18,940 centers, 42 polynomial and sample fixtures and the exposure tolerance at 4,096 large sizes. [Lean](Jitter.lean) checks the upper neighbor comparison, exclusion of a later positive maximum, lower step bound, its iteration, the bound on a weighted difference and the final summed sign. Six trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound`. The interpolation formula, sample choices and assembly with the clipped estimate are hand proofs. No independent verdict or priority claim.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/jitter.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Jitter.lean")
```
