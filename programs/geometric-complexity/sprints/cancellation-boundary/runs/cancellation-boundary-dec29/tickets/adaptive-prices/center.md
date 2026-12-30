# A lower bound on the adaptive observations at one price

**Candidate for the third obligation.** On the growing menu squares the span of the observations along just the center transcript must have dimension $D-o(D)$ for polynomially many polynomial-order graphs, where $D$ is the number of variable prices. This holds after adding **any** common compact convex support. Exact real answers can steer every later question, even discontinuously. There is also a uniform absolute error test, inverse polynomial in dimension, graph budgets and projected width.

The cost here is **joint** across the alternatives. Independent trees can concatenate their reads. A shared tree pays once. A bound on the joint span need not hold for the largest individual span. The same obstruction occurs on both sides of a cheap presentation of a two-interaction difference.

## Observations and graphs

Fix the size, fixed objective and price insertion. Before maximizing, a deterministic procedure can read linear forms in the price vector. Each direction and the stopping decision may be arbitrary functions of all previous answers. Affine constants are harmless. Each execution is finite. At a leaf take a maximum over at most $L$ finite loopless multigraphs, each with at most $V$ vertices, where $`L,V\ge1`$. In each graph take all matchings covering a specified set of mandatory vertices. Allow arbitrary graph design, auxiliary sharing, parallel edges, optional vertices and ties. A feasible matching has score

```math
c\cdot p+\psi+\sum_{v\ \mathrm{covered}} d_v\cdot p+\sum_{e\ \mathrm{chosen}}\phi_e .
```

Even the graph data, mandatory sets, dense signed vectors $`c,d_v`$ and all finite scalars may depend on the transcript. They must be fixed for inputs with that transcript. No regularity, computability or bound on advice is used. Every other direct edge direction must be read, modulo what is already absorbed at vertices. Observing the result of a price-dependent matching to steer later queries is outside the rule.

The proof takes the run at one center and keeps **all** its answers unchanged. It also applies to separate observation procedures per alternative by taking their joint transcript, including any shared prefix once. On an affine space of inputs preserving those answers the matching scores are affine. There is still substantial free access to prices through their slopes.

## Two restrictions of the existing slices

Use $g$ blocks of $k$ rows with $M$ variations per row, $D=gkM$. Let $X$ be the variation space specified below, and $`n_0=\dim X`$. In these coordinates use the Euclidean norm. Write $`x_i`$ for a whole block and put

```math
\lambda=\frac{1}{64kD^2},\qquad \|x\|\le 16D^2.
```

In both restrictions, after division by $`k\lambda`$ and subtraction of an affine function the target has the form

```math
T(x)=\sum_{i=1}^g (f_i(x_i)-1)_++q(x),\qquad\space
\mathrm{Lip}(T)\le H,\quad H\ge1. \qquad (1)
```

Here $q$ is convex and the Lipschitz bound is in Euclidean norm. All the $`f_i`$ are convex, positively homogeneous and $`1/\sqrt{k}`$-Lipschitz. The center is $x=0$.

**Menus.** Take $`4\mid m`$, $`gk\le m`$, $M=m-1$, and the [published menu scores](https://github.com/amcnamara/research-complexity/blob/b809fff95df6a8096663837e8de0dbd3526853a3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/menus.md#the-larger-test). Set every alternative price to $`2-1/k-\lambda+\lambda x_{ij\ell}`$, with block, row and label indices $`i,j,\ell`$. Restrict each row to sum zero in $x$, giving $`n_0=gk(M-1)`$. All these prices are strictly between zero and two for $`k\ge2`$. In the normalized two-branch comparison the second branch pays $2k$. The first pays one plus the sum of row maxima. Their difference is $`k\lambda(f_i-1)`$ for

```math
f_i(x_i)=\frac1k\sum_{j=1}^k\max_{\ell\le M} x_{ij\ell}.
```

This works for the mixed support up to its fixed offset and for the bipartite support in the cited test. The other terms of either augmented two-port support can be included in $q$.

**Chains.** Use original odd block length $`K\ge5`$ in the [chain slice](https://github.com/amcnamara/research-complexity/blob/bfeaf4c5b885cbd1e8a84aa80198a72831d23787/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/slices.md#two-ways-to-expose-independent-segments). Here $`k=\lfloor(K-1)/4\rfloor`$, $M=1$ and $`X=\mathbb R^D`$. Per row use two prices $`1\pm\lambda x_{ij}`$ and two prices $-2$. Add one price $`k\lambda`$ per block and set any remaining prices to zero. Conditional on bit zero each original position pays $`\max(0,p-1)`$ and on bit one it pays $`\max(-1,p)`$. Thus the two totals are $`\lambda\sum_j|x_{ij}|`$ and $`k\lambda`$. This gives $`n_0=D`$ and

```math
f_i(x_i)=\frac1k\sum_{j=1}^k |x_{ij}|.
```

The two Lipschitz estimates follow by summing row norms. All these prices lie in the previous real boxes. For an additional support term, translate by one of its points and let $`H_0`$ bound the width on every original varying coordinate, summing widths for several added terms. The chain pullback uses two coordinates per variable, the menu pullback one. Thus $`H=2D(1+H_0)`$ suffices by the slope bounds and division by $`k\lambda`$. In particular a large translation does not raise the precision cost. A finite convex addition on an open neighborhood also works with its own finite bound on this compact restriction.

## Quantitative claim

Take integers $`1\le t\le g`$, $`1\le N\le D`$ and $`B\ge1`$. Define

```math
\begin{aligned}\space
E&=L(2V+1)^2, & B^2&\ge2\log(8NgE),\\[0pt]
W&=8tN, & U&=Wk,\qquad A=5HUt,\\[0pt]
\tau&=(2^{20}DE A U V)^{-1},&\space
\eta&=\tau/(1024 U^2 V H).\space
\end{aligned} \qquad (2)
```

Here $`\log`$ denotes natural logarithm. Assume

```math
k\ge(64NtB)^2,\qquad t=1\quad\text{or}\quad g\ge2^{28}N^2t^2, \qquad (3)
```

where the condition on $k$ always applies. Let $h$ be the rank on $X$ of the joint sequence at the center after pulling back each direction. If the whole maximum approximates the target uniformly with error at most $`k\lambda\eta/16`$ in original units, then

```math
L\ge 2^t\qquad\text{or}\qquad h\gt n_0-D/N . \qquad (4)
```

For the menu square $`g=k=\sqrt m`$ with polynomial $L,V$, put $`t=1+\lfloor\log_2 L\rfloor`$, choose $`B=O(\sqrt{\log m})`$ large enough for $`N\le D`$ and take $N$ of order $`m^{1/4}/(\log m)^{3/2}`$ with a sufficiently small constant. Then

```math
h\gt m(m-1)-m-O\!\left(m^{7/4}(\log m)^{3/2}\right).
```

For chain squares $g=K$ growing through odd integers the conclusion is $(1-o(1))D$ on the restriction, hence linear in the original $gK$ prices. With polynomial $V$ and fixed $N$, on either square a fixed fractional deficit above $1/N$ relative to $D$ from $`n_0`$ requires $`\log L=\Omega(k^{1/3})`$ at exact accuracy. Indeed, for $`\log L\le c k^{1/3}`$ use the same $t$ and $`B=O(\sqrt{\log(gV)+\log L})`$, and choose $c$ small enough for (3). The finite-error version uses the actual list budget in (2).

## Projecting independent row choices

Suppose $`h\le n_0-D/N`$. Write $`Y\subset X`$ for the common kernel at the center, of dimension at least $D/N$, and $P$ for its orthogonal projection. Induction along the adaptive procedure shows that every tested point in $Y$ sees the same transcript. Work in the units of (1). In each graph form all sums of at most two signed vertex slopes projected onto $Y$, including zero. Let $`\mathcal B`$ be the union, of size at most $E$.

There are $t$ blocks, relabeled as the first $t$, and vectors $`v_1,\ldots,v_t`$ in $Y$ with

```math
\begin{aligned}\space
f_i((v_i)_i)&=1, & \|v_i\|&\le2\sqrt{Nk},&\space
|\langle b,v_i\rangle|&\le4NB\|b\|\quad(b\in\mathcal B),\\[0pt]
c_{ij}&=\|(v_j)_i\|/\sqrt k\quad(i\ne j),&\space
\max_i \sum_{j\ne i}c_{ij}&\le1/256,&\space
\max_j\sum_{i\ne j}c_{ij}&\le1/256 .\space
\end{aligned} \qquad (5)
```

To see this, in block $i$ choose $`Z_i`$ supported there with one independent random vector per row. For menus use a uniform unit coordinate minus the row mean vector $`\mathbf1/M`$. For chains use a uniform sign. The covariance is $1/M$ times projection onto that block of $X$. Consequently for $`u_i=\|PZ_i\|^2/k`$,

```math
0\le u_i\le1,\qquad \sum_i\mathbb E u_i=\dim(Y)/(kM)\ge g/N.
```

For fixed $`b\in\mathcal B`$ the row terms of $`\langle b,Z_i\rangle`$ have mean zero and are bounded in absolute value by the corresponding row norms of $b$. A centered variable in $[-s,s]$ has exponential moment at parameter $a$ at most $`\cosh(as)\le\exp(a^2s^2/2)`$ by the chord bound and the power series. Multiplication and the exponential tail bound in either sign give probability at most $`2\exp(-B^2/2)`$ of exceeding $`B\|b\|`$ in absolute value. Thus all bounds hold simultaneously except on probability at most $1/(4N)$. Since $`\sum u_i\le g`$, fix a successful choice with $`\sum u_i\ge g/(2N)`$.

Keep the $`p\ge g/(4N)`$ blocks with $`u_i\ge1/(4N)`$. In either model $`a_i^*=f_i((PZ_i)_i)\ge\langle Z_i,PZ_i\rangle/k=u_i`$, by the row sums in the menu case. Use $`v_i=PZ_i/a_i^*`$. These vectors satisfy the first line of (5). In particular $`\|v_i\|^2/k=u_i/(a_i^*)^2\le4N`$. Hence $`\sum_{i\ne j}c_{ij}^2\le4Np`$ over the kept indices.

For $t=1$ take any kept index. Otherwise choose $2t$ of them uniformly without replacement. The expected average of the off-diagonal row plus column sums is at most

```math
2(2t-1)\sqrt{4N/(p-1)}\space
\le 4t\sqrt{32N^2/g}\lt 1/512
```

by Cauchy–Schwarz and (3), which also gives $`p\ge2t`$. Fix a subset attaining that bound. Removing indices with combined sum above $1/256$ leaves at least $t$ indices. Restricting to $t$ only reduces the sums. This proves (5). All randomness here proves existence after the representation is fixed.

## Simultaneous ties with controlled chords

Write $`Ra=\sum_{j=1}^t a_jv_j`$, so $`\|Ra\|\le W\sqrt k\|a\|_\infty\le U\|a\|_\infty`$. For $`y\in Y`$, $`\|y\|\le1/256`$, and $`1/2\le a_j\le3/2`$ put

```math
r_i(y,a)=f_i((y+Ra)_i)-a_i,\qquad i\le t .
```

The part of the input in block $i$ other than $`a_i(v_i)_i`$ has norm at most $`3\sqrt k/256`$ by (5). Thus $`|r_i|\le3/256`$. Changing another coefficient $`a_j`$ costs at most $`c_{ij}`$ times its change. For its own coefficient, write $`w=(v_i)_i`$ and $z$ for that remaining input. The function of $`s=a_i`$ is $`s(f_i(w+z/s)-1)`$. The change from $s$ to $s'$ is bounded by

```math
|s-s'|\frac{\|z\|}{s\sqrt k}\space
+s'|1/s-1/s'|\frac{\|z\|}{\sqrt k}\space
\le (12/256)|s-s'|.
```

The row and column sums in (5) make $r$ a contraction in $a$ with constant $1/16$ in both infinity and one-norm. Iterating $`a\mapsto\mathbf1-r(y,a)`$ stays in the box and converges geometrically to a unique $a(y)$. The point $`x(y)=y+Ra(y)`$ simultaneously satisfies $`f_i(x_i(y))=1`$ for $`i\le t`$. We have

```math
\|a(y)-a(y')\|_\infty\le2\|y-y'\|/\sqrt k,\qquad\space
\|x(y)-x(y')\|\le W\|y-y'\|.\space
\qquad (6)
```

The first estimate uses the $`1/\sqrt k`$ bound for varying $y$, the second uses $`\sum\|v_i\|\le2t\sqrt{Nk}`$ directly. No individual label needs a uniqueness margin.

For two such parameters $`y_+,y_-`$ with midpoint $`y_0`$, denote their average coefficients by $`\bar a`$ and put $`\delta=a(y_0)-\bar a`$. Convexity gives a nonnegative vector of slacks

```math
d_i=1-f_i((y_0+R\bar a)_i),\qquad\space
d=\delta+r(y_0,a(y_0))-r(y_0,\bar a).
```

The one-norm contraction gives $`\|d-\delta\|_1\le\|\delta\|_1/16`$. Hence

```math
\sum_i\delta_i\ge \|d\|_1-\|d-\delta\|_1\space
\ge \tfrac12\|\delta\|_1 . \qquad (7)
```

For a function $J$ let $`\Delta_s J(y)=J(y+s)+J(y-s)-2J(y)`$. Set

```math
J(y)=T(x(y))-2HU\sum_i a_i(y).
```

For $`y_\pm=y_0\pm s`$ write $`u=(x(y_+)-x(y_-))/2`$ and $`x_0=x(y_0)`$. The actual endpoints are $`x_0-R\delta\pm u`$. Moving them by $`R\delta`$ costs at most $`2HU\|\delta\|_1`$ in their summed value. By (7) the coefficient term in $`\Delta_s J`$ contributes at least that much. Thus

```math
0\le\Delta_u T(x_0)\le\Delta_s J(y_0). \qquad (8)
```

The function $J$ is convex by midpoint convexity and continuity. Its Lipschitz constant is at most $`HW+4HUt/\sqrt k\le A`$ by (6). All these points are well inside the ball in (1). Indeed $`\sum_i\|v_i\|\le2t\sqrt{Nk}\le2D^{3/2}`$ since $`t,N,tk\le D`$. The points $`x_0\pm u`$, and the doubled sign probes below, have norm at most $`8D^{3/2}`$ using that bound.

## One center works for every alternating component

Use uniform volume on the ball of radius $1/1024$ in $Y$. For each nonzero $`b\in\mathcal B`$ let $`s_b=\tau b/\|b\|`$. We claim there is a common $`y_0`$ in that ball with

```math
\Delta_{s_b} J(y_0)\le \frac{\tau}{64 U V}\space
\quad\text{for every such } b. \qquad (9)
```

Indeed the integral of the second difference is the difference of integrals of $`J(y)-J(y-s_b)`$ on the translated and original balls. The integrand has magnitude at most $`A\tau`$. The symmetric difference has relative volume at most $`2\cdot1024D\tau`$, since the intersection contains the concentric ball with radius reduced by $`\tau`$. Shifted arguments stay in the larger parameter domain. Sum the nonnegative second differences over at most $E$ vectors and apply (2). Their average sum is at most $`\tau/(512 U V)`$, proving (9).

At that common center use $`u_b=(x(y_0+s_b)-x(y_0-s_b))/2`$. Equations (5)–(6) and (3) show

```math
\langle b,u_b\rangle\space
\ge \tau\|b\|\left(1-\frac{8tNB}{\sqrt k}\right)\space
\ge \tfrac12\tau\|b\|,\qquad\space
\Delta_{u_b}T(x_0)\le\frac{\tau}{64 U V}. \qquad (10)
```

In fact each half-difference of coefficients is at most $`2\tau/\sqrt k`$. The last bound uses (8)–(9). Thus every possible endpoint slope sees a chord where it moves, yet the target has very small second difference. Convexity of the addition is used even when its optimizing faces change along the entire set of simultaneous ties.

## Winning sign patterns must separate

At each $`x_\sigma=x_0+\eta R\sigma`$, $`\sigma\in\{-1,1\}^t`$, choose a winning graph and matching. These and the probes doubled about $`x_0`$ lie on the center transcript. Coefficients stay in the contraction box because $`|a_i(y_0)-1|\le3/256`$ and $`\eta\lt1/16`$.

If signs $`\sigma,\sigma'`$ differ on $`l\ge1`$ blocks, the sum of the two target values minus twice their midpoint value is at least $`13\eta l/16`$. Indeed on a differing block the positive endpoint has $`f_i-1\ge15\eta/16`$ by the infinity contraction, and the midpoint has $`(f_i-1)_+\le\eta/16`$ because its own coefficient did not move from the tie. All other hinges and $q$ are convex.

Suppose the same graph wins at both. Write $p,p'$ for their matching slopes on $Y$ and $`e\le\eta/16`$ for the normalized error. At the midpoint both affine scores are at most the target plus $e$. Subtract those scores from their respective endpoint scores. This gives

```math
\eta\sum_{i:\sigma_i\ne\sigma'_i}\sigma_i\langle p-p',v_i\rangle\space
\ge 13\eta l/16-4e\ge\eta l/2.
```

For at least one such $i$ the absolute pairing is at least $1/2$. The symmetric difference of the matchings decomposes into vertex-disjoint alternating paths and cycles. Swapping any subset preserves feasibility in both, since mandatory vertices cannot be path endpoints. Internal covered vertices give zero change of slope. Each component therefore contributes some $`b\in\mathcal B`$ to $p-p'$, and there are at most $V$ components. Since $`\|v_i\|\le U`$, at least one has $`\|b\|\ge1/(2UV)`$.

At $`x_0`$ each original affine score is at least $`T(x_0)-4H\eta U-3e`$, by twice its endpoint value minus its doubled-probe value. On the two chords $`x_0\pm u_b`$ switch components between the matchings to make every slope contribution pair nonnegatively with $`u_b`$. The sum of their intercepts and their summed center value are unchanged, since the two matchings together keep all edge and vertex multiplicities. The change in their summed scores is at least $`\langle b,u_b\rangle`$. Using the upper error bound on the two chords gives

```math
\frac{\tau}{4UV}\space
\le\langle b,u_b\rangle\space
\le\Delta_{u_b}T(x_0)+8H\eta U+8e\space
\le\frac{\tau}{64UV}+9H\eta U\space
\lt \frac{\tau}{4UV}.
```

This contradiction proves (4). In particular the argument never differentiates the procedure or compares bonuses on two transcripts.

## Finite precision on the center transcript

Assume the pulled-back question rows along the **center only** have rational entries of numerator magnitude and positive denominator at most $`2^b`$. Measure the entries as linear forms in the ambient $D$ variables before restricting to row sums zero. No rationality is required of offsets, vertex prices, transcript functions, or other paths. Define

```math
\Lambda=D!\,2^{bD^2},\qquad\space
J_0=\left\lceil 256H D^2\Lambda/\eta\right\rceil,\qquad\space
J_1=64kD^2 J_0 .
```

It suffices to require error at most $`k\lambda\eta/256`$ on the price grid with denominator $`J_1`$ in the corresponding box. This is one grid, not a choice among all smaller denominators.

Adjoin the row constraints of $X$ and clear each question row by multiplying its denominators, leaving entries at most $`2^{bD}`$ in absolute value. Choose independent equations and a nonsingular square column minor on them. For each free variable set it to the determinant, the other free variables to zero, and solve for the pivot variables by determinants. This gives a basis of $Y$ of integer vectors bounded coordinatewise by $`\Lambda`$, including the identity basis when there are no constraints. Rounding each coefficient of a point in that basis both ways to multiples of $`1/J_0`$ gives a convex hull containing the point, with corners within

```math
\epsilon=D^2\Lambda/J_0\le\eta/(256H).
```

Each corner gives original prices on the stated grid and the exact same transcript, by the price insertions above.

On $Y$ the output $G$ in normalized units is convex as a maximum of affine functions. For points of norm at most $`8D^{3/2}+2`$ interpolation gives $`G(x)\le T(x)+H\epsilon+\eta/256`$. The corners are still in the tested ball. For each point used in the proof take any one nearby corner $z$. Then $`G(x)\ge2G(z)-G(2z-x)`$, and the preceding upper estimate applies at $2z-x$. It follows that $`G(x)\ge T(x)-3\eta/256-5H\epsilon`$. This is more than sufficient for the real argument. Equivalently the affine scores on that transcript can be extended to all of $Y$ for the interpolation, even if the procedure was promised only on the grid.

The denominator has polynomial bit length for polynomial-bit $H,b$ and polynomial budgets. Count the bit length of the actual pulled-back directions. Arbitrary computations steering a single question could generate coefficients of unbounded height. The grid test uses exact answers, with no stability assumption for rounding inside an observation. Restriction to an arbitrary preassigned finite grid without the height condition admits a different comparison, since one real linear functional separates its distinct points away from finitely many proper hyperplanes.

## Attribution and checks

Fixing the questions chosen at the center is classical. Compare [Krieg, Novak and Ullrich, proof of Propositions 9 and 10](https://arxiv.org/pdf/2406.07108#page=14), on linear operators and adaptive information. Here the target is nonlinear and the output on that fiber has free affine vertex access inside a matching maximum. The additional steps are the projected row choices, small cross effects, moving simultaneous ties and the compensated convex function (8). The alternating exchange uses the [previous price proof](https://github.com/amcnamara/research-complexity/blob/e2d86019319622f0f8f2edfc7eb2894c1a0682f3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/fibers.md#a-record-cannot-have-two-preimages). That proof required one fixed measurement space per graph throughout the box. It gave a stronger deficit for that narrower model. No priority or independent review verdict is claimed here.

Run from this directory for the Python checks. For Lean, run from the repository root with the indicated path.

```sh
python3 -B centers.py
```

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true -j 2 "$d/Chords.lean"
```

[Exact arithmetic tests](centers.py) cover 1590 slice values, 18 mixed projection cases, 243 chords including 96 nonzero midpoint defects, 162 sign comparisons and 72 large parameter cases. The small chord examples enforce crossed directions and nonunique winning labels directly. They exercise local inequalities without satisfying the size hypotheses of (4).

[Lean](Chords.lean) verifies the integer list estimate (7), the implication from the displacement estimate to (8), the winning gap and the final collision arithmetic. In `collision` take `unit` to mean the chord step divided by the product of the motion and order budgets, and `loss` to mean the Lipschitz bound times the probe displacement bound. Clear denominators for rational quantities. Printed axioms are `propext` and `Quot.sound` only. The projection argument, contraction, volume estimate, matching switches, rational interpolation and real theorem are hand proofs.
