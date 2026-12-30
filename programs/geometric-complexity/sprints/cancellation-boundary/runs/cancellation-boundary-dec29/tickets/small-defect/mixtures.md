# Subtracting a signed correction at finite precision

The [defect test](defect.md) extends past exact collapse of the added face. Even a **difference** of two support functions approximated by a shallow signed circuit suffices to transfer a small-defect premise from one term to the other. The remaining support need only be small above one point on the chosen rows. It need not be computable by the circuit.

## One price slice

Let $`C_N+Q=R`$ with a lift of $R$ using $b$ inequalities. Retain $m$ bits by the principal selector $\pi$. Suppose an integer price $u$ on the original coordinates has this completion property. For every terminal binary word $x$ there is a binary completion giving the same maximum on $u$ and projecting to $`p(x)`$. Write $`d=m(m+1)/2`$. Take any integer $P\gt d$, and test the terminal rows $`w_A`$ from [the statement](defect.md#rows-and-statement) with a fixed $1\le h\le m$ at the original prices

```math
v_A=u+\pi^\top(Pw_A).
```

For any $q\in Q$ the same completed target columns plus $q$ are in $R$. Their positive slacks on these rows are exactly

```math
P(h-|A\cap\mathrm{supp}(x)|)^2 + h_Q(v_A)-v_A\cdot q.
```

Indeed every terminal word has a maximizing completion, and a worse completion of the same word cannot improve its terminal score. Two separate tie conditions characterize the target winners, one on $u$ and one on $`w_A`$. This requires no stability of the exposed face of $Q$. Dividing by $P$ gives (1) in [defect.md](defect.md) for the translated normalized defects.

Now let $T$ be any other nonempty polytope on the original price dictionary. Suppose an affine function $\ell$ obeys

```math
|h_Q(u+\pi^\top z)-h_T(u+\pi^\top z)-\ell(z)|\le e
```

on the integer box $`\|z\|_\infty\le2mP`$, with $e\ge0$. In fact only the row probes and their integer averages of length $P$ with repetitions are used. No relation of containment, exact Minkowski subtraction or lift size is required for $T$.

**Transfer.** For every $y\in T$ and any family of rows on which $`h_T(v_A)-v_A\cdot y\le PD`$, there is one $q\in Q$ on which all the corresponding normalized defects are at most

```math
D'=\frac{PD+2e}{P-d} .\qquad (7)
```

Thus every VC, list, sparse-exception and probability bound for the positive lift holds on $T$ with $D'$ substituted into (1)–(3). In particular the point $y$ may be selected after seeing the whole slice. The conclusion is for **translated price probes**. It uses no derivative of an approximate support.

## Why integer averages are sufficient

Consider a nonempty subfamily $\mathcal A$. For $X=Q$ or $T$, put $`g_X(A,x)=h_X(v_A)-v_A\cdot x`$. Its maximum common-point loss, minimized over the point, is

```math
\min_{x\in X}\max_{A\in\mathcal A} g_X(A,x)
=\max_{\theta}\left(\sum_A\theta_Ah_X(v_A)-h_X\left(\sum_A\theta_A v_A\right)\right)
=\max_{\theta} J_X(\theta),
```

where $\theta$ ranges over probability vectors on the family. This is finite minimax applied to the vertices of $X$. Equivalently, separate the convex compact set of attainable loss vectors from the open box of vectors strictly below the optimal worst loss in every entry. The separating normal is nonnegative by unboundedness downwards and normalizes to $\theta$. For every $\theta$ the inner minimum of weighted losses is the displayed Jensen gap, so it is nonnegative.

For $Q$ choose a maximizing mixture. Hold its mean price fixed and maximize the remaining linear expectation over such mixtures. An extreme solution uses at most $d+1$ rows, since the probes lie in an affine space of dimension at most $d$. A longer support would have an affine dependence along which small steps in both signs preserve feasibility.

Assign each of these rows $`\lceil(P-d)\theta_A\rceil`$ copies. The total is strictly less than $P-d+d+1$, hence at most $P$. Assign spare copies to any one of these rows, giving a mixture $\eta$ with denominator $P$. Nonnegativity of each point's individual losses gives

```math
(P-d)J_Q(\theta)\le PJ_Q(\eta).
```

The mean of the probes under $\eta$ is $u$ plus the pulled **sum** of $P$ unscaled rows, an integer in the specified slice. The affine correction cancels between the weighted support and the support at the mean. The two evaluation errors cost at most $2e$ in total. Therefore

```math
J_Q(\eta)\le J_T(\eta)+2e\le PD+2e .
```

Divide through by the scale to obtain (7). Only $Q$ needs the maximization over mixtures. Errors outside the tested set and its averaged probes never enter. There is also a direct certificate without $T$. If one point cannot achieve normalized tolerance $\tau$, **some** multiset of $P$ probes from the family has Jensen gap exceeding $`(P-d)\tau`$. There are at most $d+1$ distinct prices in that multiset. For uniform fixed-cardinality rows the mean itself is integral after choosing $P$ divisible by $m(m-1)$ for $m\ge2$, since the single and pair inclusion probabilities have those denominators as divisors.

**Rounding check.** For $d\ge1$ and prices $`P e_i`$ on $d+1$ axes take $`X=\mathrm{conv}\{-e_i\}`$. Their affine dimension is $d$. The Jensen gap is $`P\min_i\theta_i`$. Its maximum is $P/(d+1)$ and its maximum on multisets of length $P$ is $`\lfloor P/(d+1)\rfloor`$. For $P\le d$ the integer test sees zero. At $P=2d+1$ the ratio attains the rounding factor in the proof. This is a sharpness example for the mixture step on general probe families. No correlation slice is assumed in this example.

## Producing a single slice for all rows

Here is the costed specialization of the [supervisor's finite integer restriction](../../reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. Suppose a finite acyclic circuit $f$ estimates $`h_Q-h_T`$ to absolute error at most $e$ on the integer box specified below. Use arbitrary real affine gates, constants, finite maxima and signed reuse. Charge a maximum with $s$ input slots $`\binom{s}{2}`$ physical comparisons. Let $B\ge1$ bound their sum and $l$ bound the number of maxima on any path including paths from constants. Put

```math
K=4B+1,\quad t=\lceil\log_2(4NB+1)\rceil,\quad m=N-lt,\quad
J=1+16(N+1)^2(NK)^2.
```

Assume $m\ge1$. Use $P\gt d$ as before and take original radius $`W=2mP J^l`$. There is a choice of $u,\pi$ satisfying the completion property and the affine approximation hypothesis above, **simultaneously** for all the good families we may later test.

For clarity, at each layer with $s$ bits retain the first $j=s-t$ as $x$ and write the rest as a register $y$. Use the integer price $`u_a`$ obtained by expanding

```math
-\left(a\cdot x-\sum_{i=0}^{t-1}2^i y_i\right)^2,\qquad a\in\{0,\ldots,K-1\}^j,
```

reducing bit squares to singles. The maximum is zero and every $x$ has exactly one extension attaining it. Its coefficients have magnitude at most $`2(NK)^2`$. For next radius $U$ substitute $`M u_a+\pi_j^\top z`$, where $`M=8U(N+1)^2`$ and $`\pi_j`$ keeps the singles and pairs of $x$. This fits inside radius $JU$.

For each pair of inputs to a first maximum (one with no maximum ancestor), write its affine difference using slope $v$ and bias $c$. If $`V=\|\pi_j v\|_\infty`$ vanishes, the restricted difference is constant. Otherwise $`F(a)=v\cdot u_a+c/M`$ has leading coefficient of magnitude at least $V/2$ along some axis or sum of two axes. Use an axis if any retained single coefficient reaches $V/2$. Otherwise use the axes of a retained pair of magnitude $V$ since its cross term has magnitude $2V$ and the two squares cost less than $V$ together. On each parallel grid line at most two points can satisfy $`|F(a)|\le V/8`$. Three such values at distinct integers give two secant slopes each of magnitude at most $V/4$, whose difference divided by the outer distance is at most $V/4$. This would bound the leading coefficient. Counting first grid points gives at most $`2K^{j-1}`$ lines. Hence $`4B K^{j-1}\lt K^j`$ bounds the union of bad sets. Off it the visible comparison has strict constant sign throughout the next box since $`|(\pi_j v)\cdot z|\le M V/8`$. All other ties at a first maximum have identical restricted inputs.

Choose one such $a$, replace each first maximum by a winning affine input and leave all deeper ties in place. Longest paths lose at least one maximum and comparisons never increase. Iterate with radii from $W$ down by factors of $J$ to $2mP$, padding with empty comparison lists as needed. The composite is $`u+\pi^\top z`$, and $f$ becomes affine on the terminal box. Every constituent penalty is nonpositive and simultaneous zero completions exist by extending in reverse order. This proves the required property of $u$. The proof selects one grid point per layer existentially. There are $`O(lN^2)`$ nonzero entries across the written penalties, with $`O(\log(2mP)+l\log(2NB))`$ bits per composite price entry, plus coordinate indices. A dense probe can be wired by additions of these offsets and multiplication of the retained prices by $P$, or by doublings and additions at logarithmic cost in $P$. No bound on the bit cost of computing or finding the original real circuit follows.

For example, take $`L=\log_2(b+2)`$, $`1\le h\le m/(1024L)`$, $D=hm/(1024L)$, $P\ge2d$ and $e=1$. Then $`D'\le2D+4/P\le3D\le hm/(256L)`$. For each point of $T$ an exponentially small fraction of middle rows can pass the normalized defect test at $D$, even with a subexponential list of points in the sense of (3). This needs the *positive* lift of $R$ only. For example one may have $Q=T+Z$ and a circuit for $`h_Z`$, with no small lift known for $`C_N+T`$.

## Exact faces and finite probes

If the circuit gives the exact difference on all reals, there is a corresponding **face** version. Use the [projected derivative argument](../face-transfer/projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b`. Differentiate first at zero, then successively at the register normals, retaining all winning slots at each maximum, taking the corresponding linear combination through every affine gate and projecting after each derivative. A support becomes the support of its projected exposed face. Apply this to both $Q$ and $T$ using the very same directions. The same grid avoids visible first-layer ties with bias zero. After $l$ steps the difference is linear, so the terminal residual polytopes are translates by equality of supports. All point-defect bounds transfer with no tolerance loss, retaining all target ties. The positive lift loses no inequalities along this chain. For finite tests there is no lower bound here on the winning gap of an arbitrary supplied polytope, so (7) concerns the translated scores only.


## A thin support that defeats the depth test

To compare the premises on one and the same box, take $m=N=n\ge2$, $l=0$, $u=0$, $Q=T$, $f=0$, $h=1$. On two singles use the folded polygon with vertices

```math
\theta(i/M,-i^2/M^2),\qquad i=0,\ldots,M,\qquad
M=2^n,\qquad \theta=n^{-3}.
```

All other output entries vanish. This costs $2n+2$ inequalities, linear local wiring and a signed scale of $`O(\log n)`$ bits after the normalized fold. Sparse output indices and local indices take $`O(n\log(2n))`$ bits altogether, including the dictionary dimension. Take $`P=3n^3M^2`$. For **every** row the normalized defect at zero is at most $\theta$. If just the first single is selected the last vertex uniquely wins, while selecting just the second forces the first vertex. Both patterns occur among the middle rows. There is no common maximizer even on this family. Selecting both gives the midpoint index and selecting neither retains the whole polygon.

Nevertheless the integer prices $`3n^3(2Mj,M^2)`$, $j=0,\ldots,M$, with all remaining entries zero, lie in the same box of radius $2nP$. They give supports $`3j^2`$ with unique index $j$ since the score is $`3(j^2-(i-j)^2)`$. By the [line partition bound](../deep-summand/depth.md#accounting-for-one-network) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` the support needs maximum depth $`\Omega(n/\log n)`$ at polynomial comparison budget even to unit error on the box. Indeed every open interval between successive even samples needs a separate knot. Any further convex addition preserves this curvature margin. For example one can add the [single outlier segment](controls.md#realizing-the-shift-by-one-small-addition) to retain the small-defect bound at zero except on one middle row while making the mean loss there arbitrarily large by paying for its coefficient.

Thus a small residual on many rows may be useful when neither a common maximizer nor a shallow circuit for the residual is available. By (1) the thin example as the whole summand forces a large positive lift. This is a comparison of premises on the specified probes. The [preinstalled addition](protection.md) shows why one cannot simply infer the premise from a polynomial lift of a negative term, even after exposing many tied faces and allowing shallow support removals.

## Verification

Run `python3 -B mixtures.py`. Exact arithmetic checks 9006 rounded mixtures, five sharp simplex cases, 1344 signed perturbations on means and 515 thin polygon samples, including the endpoint and midpoint tests. [Mixtures.lean](Mixtures.lean) checks the integer budget, pointwise loss domination after summation and the final error combination. Use the [Lean command](controls.md#checks-and-provenance) with `Mixtures.lean`. The three axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. Minimax, dimension reduction, the use of the supervisor's restriction and transfer to the positive slack bound remain human proofs. This is author evidence.
