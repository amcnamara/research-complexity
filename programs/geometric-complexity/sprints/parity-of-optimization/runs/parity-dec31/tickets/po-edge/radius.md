# Auditing the radius with integer coefficients

This is the geometric part of the [one-gate failure test](result.md). It specializes [the published concentration argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/concentration.md#how-to-test-rank-with-signed-gates) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The rank test and three probes are from that proof. Here homogeneity removes the separation cap, and doubling **before** the tests controls the physical wires after the signed expressions are expanded.

## What the proof needs

Fix any supplied homogeneous lattice graph with $s$ binary addition or maximum gates, $d$ prices and zero. Number its $`m\ge1`$ comparisons in topological order starting at zero. Let $`s_i`$ be the left minus right input at comparison $i$. A formal choice of one input per comparison makes every wire linear. Include infeasible choices. The arrangement consists of the zero hyperplanes of all nonzero formal gaps.

We need a fixed integer vector $v$, an odd positive integer $K$ and a continuous nonnegative homogeneous function $`\rho`$ of $u$ with three properties.

1. On the segment $`u+tv`$, $`|t|\le2\rho(u)/K`$, there is at most one cut. On each open piece all comparisons are strict or locally identical ties, with fixed linear continuations. The claim about pieces is vacuous for a point segment.
2. At any nonzero scalar wall point off the intersections of distinct arrangement hyperplanes, $`\rho(u)\gt0`$ and the cut is central. At each of the four noncentral sample locations used in either version of the [proof](result.md#two-continuations), the comparisons remain strict or identical on an ambient neighborhood.
3. The radius expression uses only signed addition and maximum from doubled inputs and zero, with polynomially many binary gates including all integer multipliers. The doubling gates themselves have linear inputs.

The case of no comparisons has no scalar wall. Distinct arrangement hyperplanes intersect in codimension at least two. No general position of graph parameters is assumed.

## Scale and separation

Every formal wire has nonnegative integral coefficients at most $`2^s`$ by induction. Let $`B=2^{s+2}`$, $`T=B^3`$, and use coordinates $`0\le j\lt d`$. Take

```math
\begin{aligned}
 v_j&=T^j, & w_j&=T^{dj}, & \alpha_i&=T^{d^2i},\\[0pt]
 H&=1+dB\max_j v_j, & J&=1+dB\max_j\{v_j,w_j\}, & K&=12H+1,\\[0pt]
 M&=2m(\max_i\alpha_i)J^2 .
\end{aligned}
```

Every nonzero formal gap row has nonzero evaluation on $v$. An integer polynomial with coefficients strictly smaller than $T$ in absolute value cannot vanish at $T$ unless zero, by reducing its lowest nonzero term modulo $T$ after removing powers of $T$. The directional Lipschitz bound for each $`s_i`$ along $v$ is $H$ by continuity and the bound on every linear piece.

Use the following trial values and amplified gaps, all from the doubled inputs.

```math
 r\in\{8\|2u\|_\infty\}\cup\{|s_i(2u)|:0\le i\lt m\},
 \qquad q_i=3s_i(2u)=6s_i(u).
```

The first trial simply supplies a positive scale at nonzero points even when every gap vanishes. For each trial set

```math
 C=\min\left(r,\min_i\max(0,r-|q_i|,|q_i|-2r)\right).
```

When $`C\gt0`$, each gap is small with $`|q_i|\lt r`$ or large with $`|q_i|\gt 2r`$. Throughout $`|t|\le2r/K`$ every large sign stays strict, since the change of an amplified gap is at most $`12Hr/K\lt r`$. For analysis, freeze these comparisons to their indicated slots and all small comparisons to the right slot. Let $`n_i`$ be the original, unamplified gap row in this formal choice.

If the small rows span at most one dimension, there can be at most one cut. To see this, retain the same large signs and vary any of the small choices. Modulo the span of the frozen small rows the two slots at each small comparison are equal. Induction gives the same wire rows in that quotient for every such variation. Hence every possible nonzero small gap row belongs to that span. All their zero hyperplanes then coincide by homogeneity, and transversality gives at most one cut on the line. Off that plane all large signs remain strict locally, and induction makes each small comparison strict or identically tied locally. This also holds on neighborhoods of segment endpoints away from the plane.

At a nonzero generic wall point take the least positive trial. Exactly the zero gaps are small, and $`C=r`$. Freezing those ties to their right slots leaves every value unchanged. All nonzero frozen small rows thus vanish at the point, so they span at most one dimension by genericity. Moreover **any** positive trial with this rank property must have its common plane through the point. Without it the output would be locally linear, contradicting the wall. This argument also excludes rank zero at such a wall.

## The rank test has no division or discontinuous choice

The preceding freeze is a proof device. Here is the check that the published continuous expressions implement the needed restriction. Write $`[b]_a=\max(-a,\min(a,b))`$ and put

```math
 P_i=\max(0,q_i-r),\qquad E_i=\max(0,2r-|q_i|).
```

A probe at a vector $p$ passes its coordinates through the supplied addition wiring. At a comparison with incoming probe readings $L,R$, the outgoing reading and a separate recorded value are

```math
 R+[L-R]_{M P_i},\qquad o_i(p)=[L-R]_{M E_i}.
```

For $`C\gt0`$ each bound is zero or at least $`Mr`$. Provided the frozen gap magnitude is at most $`Mr`$, the first expression passes the left slot precisely for large positive gaps and otherwise passes the right. The second gives $`n_i(p)`$ on small indices and zero elsewhere. This is an induction on the actual graph, including repeated inputs.

Use probes at $`rv,rw`$, set $`U=\sum_i\alpha_i o_i(rv)`$, $`V=\sum_i\alpha_i o_i(rw)`$, and put $`Z=\sum_i|o_i(Uw-Vv)|`$ from the third probe. For the first two probes every frozen gap is bounded by $`Jr`$. Thus $`|U|,|V|\le m(\max_i\alpha_i)Jr`$, and every frozen gap on the third input is bounded by $`2m(\max_i\alpha_i)J^2r=Mr`$. The induction therefore applies to all three. On a small index this last reading is

```math
 r\sum_{j\ {\rm small}}\alpha_j
 \left(n_j(v)n_i(w)-n_j(w)n_i(v)\right).
```

The coefficient of $`T^{d^2j+a+db}`$ in the sum is the minor $`n_{j,a}n_{i,b}-n_{j,b}n_{i,a}`$. The exponents for ordered triples $`(j,a,b)`$ are distinct and the coefficients have magnitude at most $`2B^2\lt T`$. By the lowest-term argument, rank at most one gives $`Z=0`$, while higher rank gives $`Z\ge r`$. No probe guarantee is needed for $`C=0`$.

Consequently

```math
 \rho(u)=\max_{\text{trials}}\max(0,\min(C,r-Z))
```

is continuous, selects only safe segments when positive, and is positive at the specified wall points. It never exceeds the $r$ of a maximizing trial. No variable products occur.

## Accounting

Let $`L=s+d+1`$. All fixed integers have $`O(L^4)`$ bits, including $M$ and $`\alpha_i`$. There are $`O(L)`$ trials with $`O(L)`$ scalar operations per trial before expanding fixed multiples, by following the original edges three times and sharing the results. Each fixed multiple uses $`O(L^4)`$ binary additions by doubling and summing, with sign handled by subtraction from zero. Minimum is negated maximum of negations. The [pair identities](../../../../TRANSFER.md#1-the-two-algorithmic-implications) cost at most four positive gates per binary signed operation. The four copies, translated inputs, and closing operations fit in the same total $`O(L^6)`$ bound. Only $`O(L^2)`$ physical maxima are needed. No expense is charged to a list of formal rows, to a price-dependent graph or to an independent description of the even summand.
