# A test using one component at a time

Coordinator follow-up to the [conditional bounds](j20-representation.md) for the [general representation target](../../PROGRAM.md#general-representation-theorem). Hand argument awaiting independent review. No claim of priority. The test allows a component to serve many levels. Optimizing the test can still require the full configuration space.

## Finite comparison

Let $P$ be any law on a finite space and $C$ any nonempty compact family of laws, for example the closure of visible pairwise Gibbs laws. Let $O_k$ be the maximum whole-word overlap with a mixture of at most $k$ members of $C$, with arbitrary weights. Overlap is one minus total variation. For $B\ge1$ define

```math
 V(B)=\min_{0\le a(x)\le1}
 \left\{1-\mathbb E_P a+\max_{q\in C}\sum_x a(x)\min(q(x),B P(x))\right\}.
```

The tester selects which words matter. A single responding component earns credit for mass on those words up to a pointwise ceiling. No restriction on support or on the number of parameters defining a member of $C$ is needed. Then

```math
 V(B)-\sqrt{B/k}\ \le\ O_k\ \le\ V(B)+k/B. \qquad (1)
```

For the upper bound, discard the union of $`\{x:q_i(x)>BP(x)\}`$ over the chosen components. Its target mass is at most $k/B$. Outside the union, the overlapping mass is bounded by the target times $1-a$ plus the proposal times $a$. The latter term uses only the clipped masses there. Sum, average over the labels and minimize over the test.

For the lower bound write $`r_q(x)=\min(q(x),BP(x))`$. Replace the responding vectors by their compact convex hull, preserving the maximum for every fixed test. Bilinear minimax and coordinatewise minimization give

```math
 V(B)=\max_{r\in\mathrm{conv}\{r_q:q\in C\}}\sum_x\min(P(x),r(x)).
```

Draw $k$ independent components from a finite convex decomposition of an attaining $r$. Their mean clipped vector $\hat r$ is dominated by their equally weighted **unclipped** mixture. Each coordinate has variance at most $BP(x)r(x)/k$ after averaging. Hence

```math
 \mathbb E\|\hat r-r\|_1\le\sqrt{B/k}\sum_x\sqrt{P(x)r(x)}\le\sqrt{B/k}.
```

Overlap with $P$ loses at most this much in expectation. Some draw works, including when $P$ has zeros.

## What the test characterizes

For any $0\lt\eta\lt1$, $k$ labels with overlap $s$ imply $V(k/\eta)\ge s-\eta$. Conversely $V(B)\ge s$ yields $\lceil B/\eta^2\rceil$ labels with overlap at least $s-\eta$. The tolerance slack matters at a discontinuity.

* For a growing family indexed by $n$, polynomial label count with vanishing TV is possible exactly when $V(n^c)\to1$ for some fixed positive $c$. Use an extra factor $n^2$ in the construction and $n$ in the converse. The analogous subexponential criterion uses some $B_n=\exp(o(n))$.
* Exponential cost at **every fixed positive overlap** is equivalent to $V(B_n)\to0$ for every subexponential sequence $B_n$. Indeed, a subsequence with positive limiting lower bound gives a subexponential construction along it. Conversely if the exponential lower bound fails at some fixed overlap, select a subsequence with $\log k=o(n)$ and use $B_n=nk$ there and $1$ elsewhere.
* Equivalently, for each such sequence there are sets $A_n$ with $P(A_n)\to1$ and $\sup_{q\in C}\sum_{x\in A_n}\min(q(x),B_nP(x))\to0$. Threshold a minimizing test at one half, losing at most a factor two in each term. Indicators give the reverse implication.

## Collective variables and observations

For any statistic $T$, on a level of positive target and proposal masses $p_t,q_t$, the clipped mass equals

```math
 q_t\sum_{x:T(x)=t}\min\{q(x\mid t), (Bp_t/q_t)P(x\mid t)\}.
```

A zero mass on either side contributes zero. The same $q$ must produce all the level weights and conditionals. This is the constraint lost by freely fitting each level. If a finite symmetry group preserves $P$ and $C$ and the levels are its orbits, convexity permits averaging the minimizing test over the group. Only one test variable per orbit is necessary. On a single transitive support, $V(B)$ is just the largest total clipped mass of one component, since a constant test on the support is optimal at value one for $a$. The respondent need not be symmetric. Even in this case the single-component optimization may be difficult.

The [checked count and triple example](j20-check-matched.md) also gives a continuum of indistinguishable approximation thresholds. Call its easy and hard laws $E_n,H_n$. Take $P_\theta=(1-\theta)E_n+\theta H_n$ with fixed $0\le\theta\le1$. All have the same specified count and triple tables. For **every** subexponential sequence of budgets eventually large enough to approximate the easy law to vanishing TV, optimal TV tends to $\theta$. Using the easy law gives the upper bound. Against any proposal $Q$ the overlap is at most $1-\theta+\sum_x\min(H_n(x),Q(x))$, which gives the lower bound uniformly by the checked result. The interpolated laws are positive. Their log densities need not remain quartic. Thus even this full range of limiting costs is compatible with one observation record in the enlarged class.

The open step is to evaluate or bound the single-component responses from a short description of the collective levels and residual interactions. Equation (1) alone gives neither an efficient optimizer nor a learning or sampling algorithm.
