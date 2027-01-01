# Dense semidefinite tests and the cost of a translated point

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · restricted obstruction.** To measure the dependence on the word and negative vertex, allow arbitrary functions and arbitrary real positive semidefinite matrices. Two consequences survive the loss of the monomial inventory of [the interval test](intervals.md).

* Even with an arbitrary semidefinite lift in **decoded readings**, a single interval test admitting the small mask traces of the [new upper bound](../tp-escape-plane/plane.md) incurs superpolynomial order on some interval in any polynomial cover under the conditions below. Soundness is required only at integer grid points.
* In **every** translation of the winners of [the anchored face](face.md) through its supplied lift, some lift slack has superpolynomial positive semidefinite rank as a matrix indexed by the winner and the word. This already happens before requiring the translations of the rest of the inner polytope. Such dependence is free in the actual simultaneous payment.

The quantitative bound in each case is $`\exp(\Omega((\log r)^{3/2}))`$. These are different restrictions from charging the list of all ordinary monomials. They do not prove a lower bound on unrestricted cone generators.

## An input from positive semidefinite rank

Write $`\mathrm{rank}_{\rm psd}`$ for minimum real matrix order in a factorization $`\mathrm{Tr}(A_i B_j)`$ with both factors positive semidefinite. Use $`n_0`$ data labels and $`m=\lfloor(\log_2 n_0)/4\rfloor`$. On all $m$-sets $I$ and all subsets $W$ use

```math
      T_\xi(I,W)=g(|I\cap W|)+\xi,\qquad
      g(j)=1-j+\binom j2,\qquad 0\le\xi\le 10^{-5}.
```

Then

```math
            \mathrm{rank}_{\rm psd}(T_\xi)
             \ge \exp(\Omega((\log n_0)^{3/2})).                       \qquad (1)
```

Here is the quantitative application so the dependence on the growing $m$ is explicit. Use [Lee, Raghavendra and Steurer, Theorem 3.1](https://arxiv.org/pdf/1411.6317v1#page=17), abbreviated LRS. The constant in their qualitative Theorem 1.8 may depend on the small function. The robust [layer test (3)](intervals.md#a-robust-degree-test) gives a uniform distance greater than $`\eta=10^{-4}`$ from $`f(x)=g(|x|)`$ to the cone of sums of squares with base degree at most $`a=\lfloor\sqrt m/32\rfloor`$. Indeed even the first two low layers of a uniform approximation would satisfy that test, as would its value at zero and the remaining upper bounds. Closedness was proved [by the Gram trace](intervals.md#sparse-mask-lists).

Separate in the uniform norm, obtaining a signed functional $`\phi`$ of total variation one, nonnegative on that cone and satisfying $`\phi(f)\le-\eta`$. Add $`\eta/(4m^2)`$ times uniform expectation and divide by the resulting value at one, between $`\eta/(4m^2)`$ and two. In uniform density notation this gives $D$ with

```math
 \mathbb E D=1,\quad
 \mathbb E D q^2\ge0\ (\deg q\le a),\quad
 \mathbb E D(f+\xi)\le-\eta/4,\quad
 \|D\|_\infty\le 1+4m^2\,2^m/\eta.
```

The sign estimate uses $`f\le m^2`$ and the displayed range of $`\xi`$. This is a degree $`d_0=2a`$ pseudo-density in the LRS convention. Write $`N_0=T_\xi/m^2`$. Its maximum is at most one and its uniform mean is bounded below by a positive constant since $`\mathbb E f=1-m/2+m(m-1)/8`$. The LRS functional averaging $`D(x_I)N_0(I,x)`$ is at most $`-\eta/(4m^2)`$. With $`\epsilon=\eta/(8m^2)`$ and $`B_0=\|D\|_\infty`$, their theorem therefore gives, for an absolute $`C\gt0`$,

```math
 \frac{\mathrm{rank}_{\rm psd}(N_0)^2}{\mathbb E N_0}
 \gt \left(\frac{C\epsilon n_0}{d_0m^2 B_0\log n_0}\right)^{d_0/2}
                        \left(\frac{\epsilon}{B_0}\right)^3 .
```

The base in parentheses is at least $`n_0^{1/2}`$ eventually and the final factor loses at most a polynomial. This proves (1). For fixed sufficiently large $m$ one also gets $`\Omega_m((n_0/\log n_0)^{a/2})`$. Only the quantitative LRS statement is external to this deduction. The pseudo-density construction uses the classical square degree argument identified in the layer test.

## Integer soundness with arbitrary semidefinite lifts

Use a projection of a real affine slice of the positive semidefinite cone, with scalar inequalities allowed as diagonal blocks. Charge total matrix order $b$. Free variables and equations are allowed. For any prescribed finite row list inside and any list of affine functions nonnegative throughout this projection, the table of evaluations has positive semidefinite rank at most $`b+1`$. Indeed choose a feasible matrix of maximum rank. Its range contains every other feasible range by averaging, so restrict to that range by equations. The nonempty slice now has a relatively strict positive definite point. For each affine function its infimum is finite, so semidefinite duality with strict feasibility gives one positive semidefinite multiplier and a nonnegative constant for the infimum. Pair with one preimage per row, using one extra diagonal entry for constants. In the zero-rank case the affine space alone gives constants. This is the slack argument of [Gouveia, Parrilo and Thomas, Theorem 2.4](https://arxiv.org/pdf/1111.3164v2#page=4) with a possible extra constant for nontight functions.

Use the fixed grid and the [rounding in an affine section](places.md#a-rounding-argument-inside-an-affine-section) at `50bd0d435`. Suppose such a projection on decoded pairs contains the integral $`H v_I`$, where $H$ is the least power of two at least $`r^{10}`$, $`v_I`$ integral in $`[0,2r]^d`$, and every displayed column is $`F_V(v_I)=g(|I\cap W|)`$. Suppose each such $`F_V`$ is nonnegative at all admitted **nonnegative integer** arrays within the grid. Intersect the rescaled projection with the affine hull and box as before. Then $`F_V\ge-\xi`$ throughout that section for $`\xi=10^{-5}`$ and large $r$. The same rounding works since $`\theta(1+r^2)\lt\xi/2`$ and now soundness is exact. No closure of the projection is needed. The rank comparison gives

```math
                          b+2d+1\ge\mathrm{rank}_{\rm psd}(T_\xi).      \qquad (2)
```

On a partition into different pieces stack those factors as diagonal blocks. On a dense subfamily use [permutation completion (4)](places.md#rank-on-a-subfamily), with positive semidefinite rank in place of nonnegative rank by the same block argument. In particular, the polynomial-cost bit requirement $`\Omega(N)`$ in [the place test](places.md) still holds for semidefinite lifts. Use fixed $m$ large enough to beat the polynomial, retaining a fixed positive fraction of the subsets. Require exact soundness on integral decoded outputs with the chosen coordinates binary.

## Application to interval proofs

Use the setup of [ESCAPE's integer test](../tp-escape-plane/limits.md#one-required-input-forces-a-large-optional-set) at `66f3a57a3`. An interval has mandatory labels $U$, optional labels $E$ and cap $s$. Use an arbitrary convex projection with a semidefinite lift **in the array before field encoding**. Its feasibility must imply all interval signs on nonnegative integer grid arrays. Require admission of those integer grid arrays for which the [nonnegative subset weights](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) of cap $s$ exist. It suffices to admit just the examples in the next paragraph. On the one required uniform-layer array of the cited integer test require the summed demand bound (1) there for every interval used. These assumptions include using a fixed allowance between zero and the stated upper tolerance for the convex capped moment systems of the upper construction. They do not apply to arbitrary Boolean decisions as convex sets.

For a polynomial cover choose a successful interval as in (2)–(3) of that integer test. In particular $`|U|\le r^{1/3}/16`$, $`|E|\ge 7(2r+\lfloor r^{2/3}\rfloor)/8`$, $`s\ge\lfloor r^{2/3}\rfloor/2`$. Put $`b_0=k-|U|-|E|`$. If $`|U|\le1`$ then $`r-b_0\le s`$. Fix an $r$-set $D$ inside $E$ and $`n_0=r`$. For each $m$-set $`I\subseteq D`$ use a mask consisting of $I$ and a common $`r-m`$ fillers outside $`D\cup U`$. Take as many fillers outside $E$ as possible.

* When $`|U|\le1`$ the mask meets $E$ in $`\max(m,r-b_0)\le s`$. Its optional trace as one subset of weight one meets the three budgets.
* When $`|U|\ge2`$ add a second mask using two mandatory labels, every common filler, and $`m-2`$ further positions outside $`D\cup U`$ and those fillers. There is room since $`2r-|U|\ge r`$. This mask has mandatory loss zero. Its singleton demands on included optionals are minus one, so it cancels the demands of the first mask on all its extra fillers. Just the subset $I$ with weight one meets the three budgets.

Use the resulting sum of one or two pair arrays as $`v_I`$. Scale arrays and weights by $H$, including the common grid normalization if used. The word $`U\cup W`$ for $`W\subseteq D`$ sees $`g(|I\cap W|)`$ on $`v_I`$. The added mask, when present, always has **two** hits and contributes zero. Thus (2) applies. By the counting argument of the cited proof, either this test is needed or the interval count is already $`\exp(\Omega(r^{1/3}\log r))`$. Hence the maximum of interval count and largest matrix order is at least $`\exp(\Omega((\log r)^{3/2}))`$. This conclusion permits arbitrary lifted coordinates with no monomial or degree restriction.

## What the original lifted translations must do

Return to the actual $G$ in [the two-anchor reduction](face.md). Use the $p$-inequality lift inherited from $H$. Let $z$ run through its retained winners, and $`x_W`$ be the anchored word with selected data $W$. Fix a common $`\gamma\gt0`$ such that

```math
                            \gamma z-a_{x_W}\in\gamma G
```

for every pair. This is required by the [exact inner body argument](face.md#from-a-simultaneous-change-to-every-direction). For every pair take **any** lift preimage, simultaneously for all prices. Write $`S_i(z,W)`$ for its slack in lift inequality $i$. Then

```math
                \sum_{i=1}^p\mathrm{rank}_{\rm psd}(S_i)
                       \ge\exp(\Omega((\log r)^{3/2})).              \qquad (3)
```

In particular the same bound up to a polynomial holds on one slot. To check it take $`n_0=r`$ data labels. For each $m$-set $I$ use the true direction of a mask containing just $I$ and fillers. Choose **one** retained winner $`z_I`$ of $G$ there, which exists by the supporting statement of [the face proof](face.md#the-face-and-its-genuine-directions). Ties cause no problem. On the actual lift of $`\gamma G`$ take any supporting nonnegative multipliers $`u_i(I)`$. The equality of the support reading with that of $`\gamma z_I`$ gives exactly

```math
                  g(|I\cap W|)=\sum_i u_i(I)S_i(z_I,W).
```

A positive semidefinite factorization of each $`S_i`$ restricts by this row selection and scales by its nonnegative multiplier. Taking direct sums proves (3) from (1) at zero shift. In particular, representing these nonnegative responses by squares from one span of word functions per slot, with coefficients allowed to depend arbitrarily on the winner, needs at least the same total dimension. The column matrix at a word could otherwise be the outer product of its vector of function values. One can instead apply this argument directly to any physical joint factorization on the anchored words. Restrict to one maximizing negative vertex per pure mask price. The sum of positive semidefinite ranks of the resulting word-by-vertex factor tables has the same lower bound.

This argument identifies the missing charge. The unshifted prescribed body already allows all those translations of **individual winners** at common large dilation, by sign consistency on their normal cones. The translated slacks may carry arbitrary dependence on both indices while only $p$ physical slots are used. In particular (3) cannot by itself distinguish the existence of a small inner polytope containing the winners. The earlier [two-list payment](wires.md) also leaves its choice of preimages at each word and negative vertex free, exactly as in the benchmark. A proof using (3) would still need to bound this additional rank by a function of the paid terms or replace it with a paid operation.
