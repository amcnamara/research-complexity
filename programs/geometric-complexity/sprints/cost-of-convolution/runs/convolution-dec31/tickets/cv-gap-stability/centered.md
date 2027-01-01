# A larger tolerance suffices for the row count

**Sharper price conclusion.** Keep [the same pair and the exact anchors (1)–(2)](walls.md#model) and use [the notation of the face count](faces.md). For $`n\ge8`$ put

```math
 \delta_*=2^{29} n^3\varepsilon,\qquad
 t=\lfloor n/2\rfloor,\quad m=n-t,\quad d=tm,\quad L=t(m+1).
```

Then the positive row count $b$ satisfies

```math
 \begin{aligned}
 \varepsilon\le 2^{-31} n^{-5}
 &\ \Longrightarrow\ 2^b\ge(m!)^t,\\[0pt]
 (m!)^t &\le 2^b\big[6e(1+4\sqrt{2\delta_*})\big]^d .
 \end{aligned} \qquad (17)
```

In particular, for fixed $`K\gt0`$, $`0\lt\gamma\le2`$,

```math
 \varepsilon\le K n^{-1-\gamma}
 \quad\Longrightarrow\quad b\ge (\gamma/2)d\log_2 n-O_K(d). \qquad (18)
```

At $`\varepsilon=O(n^{-3})`$ the full leading term $`\tfrac14 n^2\log_2 n`$ survives. This improves on substituting the global, sharp-order support estimate into (13). The global estimate includes errors that cancel from the averaging test.

## The common price in the slice

In [the mixed price box (14)](faces.md#a-bounded-slice-of-prices) let $v$ consist only of the selector part, with scores $`P-P(|I|-1)^2`$. At every price $`u=u(X)`$ in the box,

* every top label has exactly one selector. Otherwise its score is at most $`m^2\lt P`$, and any single selector with empty payload attains $P$.
* every bottom label has all selectors. For a fixed payload, adding a selector to a nonempty selector set strictly decreases the selector part and cannot increase the mixed part. All selectors give strictly less than none at that payload since $`t\ge3`$ and the mixed coefficients are nonpositive.

Thus $u,v$ are in a common closed cone with at least $`t-1\ge\sqrt n`$ distinguishing bits. The pair of labels may vary with $X$. We have $`\lVert u\rVert,\lVert v\rVert\le2n^3`$. The entries of $r=u-v$ have magnitude at most $2n$, so $`\lVert r\rVert\le2n^2`$ and $`\lVert r\rVert_1\le2n^3`$.

Use [the two sums (8) and estimate (10)](stability.md#two-estimates-for-the-sums) for $r$ in this cone, calling them $`T^+,T^-`$. Then $`u+T^-=v+T^+`$, an equality of legal additions. Each sum has norm at most $`12n^3`$. With $`H=2^{24}`$, (1) gives

```math
 \begin{aligned}
 |F(u)-F(v)|&\le |F(T^+)|+|F(T^-)|+28n^3\varepsilon\\[0pt]
 &\le \big(4(6H+190)+28\big)n^3\varepsilon
 \le \delta_* .
 \end{aligned} \qquad (19)
```

Thus the uniform absolute error on the box in [the averaging argument (15)](faces.md#where-a-small-average-loss-must-occur) can be replaced by $`\delta_*`$ after subtracting one common constant $`F(v)`$. This constant cancels in the convex combination since its weights sum to one. Neither its magnitude nor any individual support value at $v$ is needed. The same vertex, record and collision proof applies, giving (17) because $`2\delta_* L\le1/2`$ at the stated smaller tolerance. Equation (18) follows by taking logarithms.

## Which anchors matter?

The following extension separates the scale of the question from the location of the support values. Retain (1), and allow arbitrary measured values in (2). Write

```math
 \alpha=g_f(-s_0,-t_0),\qquad\beta=g_f(s_0,t_0),\qquad
 z_a=f(e_a)-\alpha,\qquad
 E(u)=f(u)-\alpha h_C(u)-\beta h_C(-u)-z\cdot u .
```

Here $`s_0,t_0`$ in the gaps denote the [two calibration prices](walls.md#model), independently of the selector count. Both target supports are linear on every ordered cone. The two-bit table shows that $`h_C+E`$ satisfies (1) and (2) exactly as required, including all positive axes. The proofs of (7) and (19) used only continuity, homogeneity and these conditions, so

```math
 |E(u)|\le 2^{30}n\varepsilon\lVert u\rVert,\qquad
 |E(u(X))-E(v)|\le\delta_* . \qquad (20)
```

For example, if axis errors are at most $`\kappa`$, the located unit-sphere error relative to $`h_C`$ is at most

```math
 2^{30}n\varepsilon+\sqrt D\big(\kappa+2|\alpha-1|+|\beta|\big)
```

by the norm bounds on the labels. This statement alone does not force any fixed choice of locations when the axes are unanchored.

**Prices with a nonzero calibration.** Suppose first $`\alpha\gt0`$. In the average of (15) minus its value at $`X^\pi`$, both the linear term and the constant $`E(v)`$ cancel. The positive support is affine and the negative support is convex. With $`\Delta H=\langle H(u(X))\rangle-H(u(X^\pi))`$ we obtain

```math
 \alpha\Delta h_C+\beta\Delta h_{-C}
 =-\Delta h_Q-\Delta E\le2\delta_* .\qquad (21)
```

If $`\beta\ge0`$ then (17) holds with $`\varepsilon/\alpha`$ in place of $`\varepsilon`$ and no coordinate anchors. Even if $`\beta\lt0`$ one can use the following smaller slice. Fix two of the selector rows of $X$ identically at $-m$ and let the other $`t'=t-2`$ rows vary on the same box. The fixed rows give $`P+k^2-mk\le P`$ with a single such selector and payload size $k$, so they do not disturb the prescribed prefix ties of the varying rows. At the bottom, with all selectors present, each extra payload increases the square term by at most $2m-1$ and decreases the mixed part by at least $2m$. Hence the all-ones label is a common bottom. The reflected support is affine on this box, giving $`\Delta h_{-C}=0`$ regardless of the size of $`\beta`$.

Use only the $`L'=t'(m+1)`$ prefixes of the varying rows in their mean. The same proof gives (17) with $`t',d'=t'm`$ in the counts and $`\varepsilon/\alpha`$ in the tolerance. In particular losing two rows of the price matrix costs only $`2\log_2(m!)`$ in the base-two logarithm of the factorial count. These fixed rows are test prices, with no modification of either lift.

Finally let $`\lambda=\max(|\alpha|,|\beta|)\gt0`$. Reflect both images if necessary to exchange the calibrations, and exchange the roles of the two images if necessary to reverse their signs. This preserves (1), the family of domains and the total row count. With $`\varepsilon/\lambda=O(n^{-1-\gamma})`$ at fixed $`\gamma\gt0`$, the **combined** count is therefore $`\Omega(D\log D)`$ even without axis anchors. With zero scale, (1) and positive coordinate anchors alone allow two translated copies of the same full-dimensional coordinate simplex, using $`2(D+1)`$ rows. A translation by the all-ones vector gives all the positive anchors and leaves both gaps zero. The negative axis values of this last control are not anchored.

## Verification

[Centered.lean](Centered.lean) proves the strict selector and payload comparisons for the common bottom, the two-addition error cancellation in (19) and the weighted averaging inequality following (21) from the stated cell and sign hypotheses. All four declarations print only `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned invocation](walls.md#verification-boundary) with `Centered.lean`. The slice geometry, numerical estimates, relabeling of signs, application of (10) and counting are hand arguments. The thresholds are sufficient, with no claim of optimality or independent verification.
