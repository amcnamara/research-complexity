# A quarter ceiling with opposite signs on consecutive sizes

**Candidate theorem.** Use the integer sizes, row budgets and laws of [the integer-size result](sizes.md). We remove the required separation between positive and negative coefficients. Instead require separation between successive **sign changes**. In particular the result covers any signed difference of two placements, however close, at each of the row budgets simultaneously.

For each budget $k$, sort its nonzero real mixing coefficients $`c_{k,m}`$ by $m$. At each consecutive pair of opposite signs place a point halfway between the two coordinates $`y_m=\sqrt k\ln m`$. Let $`J_k`$ be the set of these points. For some absolute $A$ sufficiently large, suppose

```math
|b-b'|\ge A \quad(b,b'\in J_k,\ b\ne b').
\qquad (21)
```

The condition is empty for zero or one sign change per budget. It allows dense integer support with many changes. For the resulting functional $Y$ after placement and source deletion,

```math
\max_{W\text{ refining a triangle}}|Y(W)|
\ge 2^{-L^2/4-O(L\log L)}\sum_{k,m}|c_{k,m}|,
\qquad L=\log_2 n.
\qquad (22)
```

This includes [the dyadic grid](grid.md) with arbitrary signs and [the separated opposite signs](sizes.md) by increasing their spacing constant as necessary. The [symmetrization argument](sizes.md#arbitrary-relabelings-and-the-boundary-of-the-test) applies to arbitrary labeled placements and ordered tails when the coefficients in (21) and (22) are their aggregates for one law per pair. We do not impose any sign condition across distinct row budgets.

## A test function for each sign pattern

Work at a single nonempty budget $k$. Write $`I=I_k`$, $`J=J_k`$ and use the notation and estimates (14)–(16) of [the slope lemma](slope.md) at `c15d20c74684c83b32442ba331826171b956406a`. Extend the signs on occupied coordinates to a function $\sigma$ on the real line, constant except for the changes at $J$, choosing values at jumps arbitrarily from the two signs. If all coefficients vanish, skip this budget. Let $`I^+`$ be $I$ padded on both ends by $A$. We construct a linear combination $f$ of the test responses $`F_s`$, $`s\in I^+`$, with absolute coefficient sum $`O(L^2)`$ and, at all occupied coordinates,

```math
\sigma(y) f(y)\ge c_0\min(1,\mathop{\mathrm{dist}}\nolimits(y,J))
\qquad (23)
```

for an absolute $`c_0\gt0`$. Use infinite distance to the empty set.

First smooth the signs by taking

```math
f_0(y)=\frac1{C_K}\int_{I^+}\sigma(s)F_s(y)\,ds,\qquad
C_K=\int_{\mathbb R}K(t)\,dt,\quad K(t)=e^{-\gamma t^2}.
```

There are only finitely many different columns since the integer leaf count is the only change. Use the same labels at each fixed count. The integral is thus a finite linear combination with absolute coefficient sum at most $`|I^+|/C_K=O(L^2)`$. All interpolations have the same nodes in $y$, so derivatives on each piece are obtained by integrating the slopes.

For any prescribed sufficiently small absolute $\eta\gt0$, taking $A$ large and then $n$ large gives the following uniform estimates.

1. At each $y\in I$, the value and either available slope of $`f_0`$ agree to within $\eta$ with the value and derivative of convolution by $`K/C_K`$ on the whole line using just the nearest jump, with its given direction. Use a constant sign if there is no jump.
2. The matrix $`P_{b,b'}=F_{b'}(b)`$ on $J$ satisfies $`\|P-\mathrm{Id}\|_\infty\le1/2`$ in maximum absolute row sum. Also $`\sum_{b\in J}(|F_b(y)|+|F'_b(y)|)`$ is bounded by an absolute constant independent of $\eta$.

To see the first estimate, the sign pattern around $y$ agrees with the single-jump pattern to distance $A/3$, even at a tie for the nearest jump. This interval lies inside $`I^+`$. On it (15) gives uniform convergence for fixed $A$. Outside it the integrals of (16) are bounded by a constant times a Gaussian tail past $A/3$ plus $`O(L^2)(e^{-ck}+L^{-4})`$. The Gaussian and its derivative have integrable tails as well. For the second estimate use (15) on the diagonal and sum (16) at the separated points. Off the diagonal at a jump, the Gaussian contribution is bounded by $`2C\sum_{j\ge1}e^{-c(jA)^2}`$. The terms from beyond $\sqrt k$ and the additive errors sum to $o(1)$ since $`|J|=O(L^2)`$. For arbitrary $y$, grouping by unit intervals instead gives the stated absolute bound.

The single increasing jump at $b$ gives convolution $`2\int_0^{y-b} K(t)\,dt/C_K`$. A decreasing jump reverses its sign. In particular $`|f_0(b)|\le\eta`$. Solve

```math
P q=(f_0(b))_{b\in J},\qquad
f(y)=f_0(y)-\sum_{b\in J}q_b F_b(y).
```

We have $`\max |q_b|\le2\eta`$ by the geometric series. Omit the correction for empty $J$. This costs $`O(L^2)`$ in absolute coefficients and changes the value and slopes by $O(\eta)$. It enforces $f(b)=0$ exactly. Within distance one of a jump the convolution derivative has the directed sign and magnitude at least $`2K(1)/C_K`$. At distance one or more the signed value is bounded below by a positive constant. Choose $\eta$ small compared with these bounds. Integrate the directed slopes starting at the exact zero on each near interval, using continuity of $f$ across interpolation nodes. This proves (23), including at arbitrarily short distances. Uniform approximation in value alone would not suffice.

## Paying for a close sign change only once

Put $`v_m=a_{k,m}c_{k,m}`$ within this budget. Define

```math
\begin{aligned}
D_k&=\sup_{s\in I^+}\left|\sum_m v_m F_s(y_m)\right|,\\[0pt]
W_k&=\sum_m |v_m|\min(1,\mathop{\mathrm{dist}}\nolimits(y_m,J)),\\[0pt]
S_b&=\sum_{m:\,|y_m-b|\le1} v_m,\qquad
V_k=W_k+\sum_{b\in J}|S_b|.
\end{aligned}
```

The intervals of radius one around jumps are disjoint. For every continuous piecewise linear function $G$ on $I$ of absolute value and absolute slopes at most $B$,

```math
\left|\sum_m v_m G(y_m)-\sum_{b\in J} S_b G(b)\right|\le B W_k.
\qquad (24)
```

Use the slope bound near each jump and the value bound off those intervals. In particular the full sum has absolute value at most $`B V_k`$.

Equation (23) gives $`W_k\le C L^2 D_k`$. To control $`S_b`$, evaluate (24) at $`G=F_{b'}`$ for all $b'\in J$, with constant $B$ by (16). The resulting linear system uses $`P^{\mathsf T}`$. The same off-diagonal sum estimate applies to **columns** of $P$, since (16) bounds both directions by the same function of distance. Thus $`\max_b |S_b|\le 2(D_k+C W_k)`$, so $`V_k\le C L^4 D_k`$. For absent budgets use zeros throughout.

Let $Z$ be the largest pre-deletion response in absolute value on all these tests for the **full** mixture. Equation (14) with (24), including its full-sum consequence, gives

```math
D_u\le Z+C L^2\sum_{k\lt u}\binom uk V_k,\qquad
V_u\le C' L^6\left(Z+\sum_{k\lt u}\binom uk V_k\right).
```

Indeed larger budgets vanish on the tests at $u$. Dividing by $u!$ and summing inductively as in [the grid result](grid.md#inverting-the-responses-without-a-sign-assumption) gives $`\sum_k V_k\le2^{O(L\log L)}Z`$. This step never inverts the small distances to the jumps.

Finally each occupied point is at least $1/(2n)$ from every jump, since $\sqrt k\ln((m+1)/m)\ge1/n$ for consecutive sizes up to $n$, and a jump is midway between consecutive occupied points. Hence $`\sum_m|v_m|\le2n W_k`$. We pay this factor **once** after the recurrence. Using $`a_{k,m}\ge2^{-L^2/4-O(L)}`$ and $`m_{\min}`$ the least allowed size, the source deletion estimate now gives

```math
\sum_{k,m}|c_{k,m}|
\le 2^{L^2/4+O(L\log L)}
\left(\max_W |Y(W)| +2^{-m_{\min}/2}\sum_{k,m}|c_{k,m}|\right).
```

Absorb the last error as $`m_{\min}`$ exceeds every fixed power of $L$. This proves (22). The tests and their linear combinations are only tools for finding a large entry among the original allowed refinements. The degree and the signs or magnitudes of real proof coefficients remain unrestricted.

## What could escape

With exact cutoff and one law per pair in this range, an improvement in leading constant by such mixtures would require, for every fixed large $A$, two sign changes closer than $A$ in the scaled coordinate at some common budget. The first pattern outside this result uses three consecutive sizes with alternating signs. A centered second difference can eliminate both a value and its first derivative. Testing curvature could resolve this next pattern. Its full peak remains unknown. The theorem would be falsified by unit absolute sum of coefficients satisfying (21) with arbitrarily large spacings and peak below $`2^{-(1/4+\epsilon)L^2}`$ along a sequence for fixed $\epsilon\gt0$. Changes to the Fourier cutoff, conditional transformations and combinations of distinct completions at one pair are outside the argument.
