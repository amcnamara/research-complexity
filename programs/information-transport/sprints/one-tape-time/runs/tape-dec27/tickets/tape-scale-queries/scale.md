# How many smaller queries can preserve a time gain?

**Main consequence.** Use the [deterministic model](queries.md) with a single append-only query buffer erased at each one-bit reply. For $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, fixed rational $`1/2\lt\mu\lt1`$ and a fixed target power $`0\lt\nu\lt\mu`$, let every valid length $`M=2^m`$ query have gate threshold $`s_m=\lfloor M^\nu\rfloor`$. Invalid lengths have constant reply. A globally exact reduction to that oracle takes worst-case time

```math
T=\Omega(N^{1+\mu-\nu}). \qquad (3)
```

This is a candidate lower bound for **actual access** even with a unit-cost reply. It allows arbitrary finite adaptive query counts, varying lengths, unrestricted polarity and one delayed decision. For few queries there is a stronger $`\Omega(NS)`$ work-motion conclusion. When there are many calls, (3) can come from their bill for writes. These statements address the [scale obligation](../../../../../../OBLIGATIONS.md) without resolving it.

## A price on a single path

Fix the common-prefix donor law from [queries.md](queries.md). First restrict to paths with $`D\le N^2`$ and query lengths at most $`N^2`$. Outside this restriction time is already greater than $`N^2`$. Write $`D`$ for the number of work moves after the three-quarter cut, $`R`$ for all rounds, and $`M_i`$ for the full length of query $`i`$. For named queries use the prices $`H_i=\sum_p h_{ip}`$ in (2), and $`p_i`$ for the number of incident packets writing bits. Give other calls, constant predicates and empty words price zero. A run costs at least $`\max(D,R+\sum_i M_i)`$ under the unit convention.

By [the finite bound (1)](queries.md), apart from mass $`2^{-\Omega(Sn)}`$, each such donor run satisfies

```math
N\le C_0\left(n(1+D/W+L/k)+\sum_i H_i\right).
```

Indeed all terms of (1) apart from visit fees and query labels sum to at most $`3L/16+o(L)`$, where $`L=N/4`$. Constants are independent of the path and the number of queries.

Set $`x=N+D`$, $`u_i=C_0 S n p_i`$, $`z_i=C_0 S H_i`$ and $`b_i=\lceil\log(|B_{M_i}|+1)\rceil/n`$. Since $`k,W=\Theta(Sn)`$, $`P\le1+L/k`$, $`V\le1+D/W+L/k`$ and $`\sum p_i\le 2V`$, enlarging a single fixed constant $`C`$ gives

```math
\begin{aligned}
NS &\le C x+\sum_i z_i, &
\sum_i u_i &\le C x, &
u_i &\le C N ,\\[0pt]
z_i &\le u_i b_i, &
z_i &\le C S M_i . &&
\end{aligned} \qquad (4)
```

These bounds hold on one and the same set of runs. For any $`a\ge1`$ and any nonnegative costs $`c_i`$ satisfying for every call

```math
z_i\le a u_i\quad\text{or}\quad z_i\le C a c_i ,
```

summing both allowances gives

```math
NS\le C a\left(2x+\sum_i c_i\right). \qquad (5)
```

[Charge.lean](Charge.lean) checks this inequality and two substitutions. The exceptional event need not be union-bounded over parameter choices.

## A uniform power with arbitrary lengths

For a valid query, circuit counting gives

```math
\log |B_{M_i}|\le (s_{m_i}+1)\log(m_i+s_{m_i}+2)+O(s_{m_i}+1).
```

For lengths up to $`N^2`$ it follows that $`b_i\le C_1 M_i^\nu`$ with $`C_1\ge1`$. No conversion of the exact threshold to $`2^{\lfloor\nu m_i\rfloor}`$ is being made. Powers may replace floors **in the estimates** because $`M_i^\nu/2\le s_{m_i}\le M_i^\nu`$ at valid lengths. An arity-zero exception can have any fixed reply.

Split at any $`X\ge1`$. For $`M_i\le X`$ use $`z_i\le C_1 X^\nu u_i`$. For $`M_i\gt X`$ use $`z_i\le C C_1 N M_i^\nu`$. In particular (5) gives, with constants independent of $`X`$,

```math
NS\le C_2\left((N+D)X^\nu+
N\sum_{M_i\gt X}M_i^\nu\right). \qquad (6)
```

Take $`X=N`$. Since $`N M_i^\nu\le N^\nu M_i`$ for long calls, we have $`NS\le C_2 N^\nu(N+D+\sum_i M_i)`$. Here $`N^\nu=o(S)`$, so the additive $`N`$ is absorbed and the maximum of actual movement and total writes gives (3). If **all** queries have length at most $`N`$, already $`D=\Omega(N^{1+\mu-\nu})`$. Arbitrarily many longer queries can shift this charge to writes. In either case the lower bound holds on all but $`2^{-\Omega(Sn)}`$ mass of the fixed YES donor law. The discarded cases above the quadratic cap also meet (3).

## Query counts and length regimes

For a general schedule at polynomial lengths with $`0\le s_m\le M`$ and $`B_i^*=\max(1,s_{m_i})`$ we have $`b_i=O(B_i^*)`$. Larger thresholds can simply use their actual catalogue size in (4). Invalid lengths with constant replies may be omitted from these sums.

* Whenever $`\sum_i B_i^*=o(S)`$ the [total catalogue criterion](queries.md) yields $`D=\Omega(NS)`$. It suffices to sum over the named queries. This is a small-sum condition, stronger than requiring only $`\max_i B_i^*=o(S)`$.
* If $`B_i^*\le U=o(S)`$ on all calls, (4) gives $`D=\Omega(NS/U)`$ with unrestricted count. In fact the argument works with $`U=\max(1,\max_i b_i)`$. For **any** oracle on short words $`M_i\le N^{o(1)}`$, $`\log(|B_{M_i}|+1)\le M_i+1`$ gives $`D\ge N^{1+\mu-o(1)}`$. Polynomially many possible positive words per length give the full $`\Omega(NS)`$ even for arbitrarily many long calls up to the polynomial length cap.
* For fixed $`\nu`$ and upper bounds $`R\le N^{\rho+o(1)}`$ and $`M_i\le N^{\alpha+o(1)}`$ the strict condition $`\rho+\alpha\nu\lt\mu`$ suffices for $`\Omega(NS)`$ moves. For $`\alpha\nu\lt\mu`$ alone the movement exponent is at least $`1+\mu-\alpha\nu`$. Equality in the first exponent test leaves the actual factors relevant.
* A supplementary count test follows if $`R\le r`$ with $`r\ge1`$. If $`D`$ is below a sufficiently small constant times $`NS`$, then (4) forces $`\sum_i M_i^\nu=\Omega(S)`$ and $`\sum_i M_i=\Omega(N)`$. Concavity gives $`\sum_i M_i^\nu\le r^{1-\nu}(\sum_i M_i)^\nu`$. Consequently

```math
T=\Omega\left(\min\left\{NS,\ S^{1/\nu}/r^{(1-\nu)/\nu}\right\}\right) .
```

This last time bound can be combined with (3) by taking their maximum. The single-round case recovers the [earlier single-output exponent test](../tape-scale-stream/scale.md) for the present oracle, now including negative use of the one reply.

## Test of the simulator degree

Separate the oracle's actual unit-cost answer from a proposed conditional budget for replacing it. Give a hypothetical simulation the optimistic bill

```math
G_j=T+\sum_{\text{valid calls }i} M_i\max(2,m_i,s_{m_i})^j,\qquad j\ge1 .
```

This grants free composition solely for testing that estimate. Realizing it on one work tape would require a separate proof. Even if the estimate is available, these summands are **upper allowances** for the substituted routine. They do not prove an actual lower bound for executing that routine. The [earlier degree comparison](../tape-scale/comparison.md) fixes the integer $`j`$ before choosing the schedules.

For every fixed degree and $`0\le s_m\le M`$ we have

```math
G_j=\Omega_j\big(N S^{j/(j+1)}\big). \qquad (7)
```

Absorb the fixed constant from $`b_i\le C_1 B_i^*`$ into $`u_i`$ and $`C`$ in (4), and choose $`a=S^{1/(j+1)}`$. At calls with $`B_i^*\le a`$ use the incidence price $`a u_i`$. On the rest use the literal bound $`z_i\le C S M_i\le C a M_i (B_i^*)^j`$. Equation (5) and absorption of the lower-order $`N`$ give (7).

For the fixed power target there is also

```math
G_j=\Omega_j\left(N^{1+\mu-\nu/(1+j\nu)}\right). \qquad (8)
```

In (6) take $`X=N^{1/(1+j\nu)}`$. On valid long calls $`N M_i^\nu\le X^\nu M_i^{1+j\nu}`$ and $`M_i^{1+j\nu}\le2^j M_i\max(2,m_i,s_{m_i})^j`$. Invalid calls have zero price in (4), so they can be omitted from the sum in (6). This proves (8). In both estimates the lower bound is on this particular proposed bill on the same high-mass set of inputs. Taking a worst case only increases it.

For **fixed** $`\mu`$, (7) alone reaches exponent $`2\mu`$ when $`j+1\ge\mu/(1-\mu)`$. Thus this bill cannot beat that benchmark for every fixed simulator degree by choosing a smaller target threshold while holding the high source exponent fixed. For (3) alone the corresponding range is $`\nu\le1-\mu`$. This is a stricter requirement than $`\nu\le1/2`$ for the single materializer. The calculation leaves a gap to $`1+\mu`$ in general.

## Where the exponent argument stops

Letting the high source exponent approach one **after** the choice of degree changes this conclusion. For every positive integer $`j`$, the numerical conditions (4) themselves admit budgets strictly below $`N^{2\mu}`$. To see the limitation, allow arbitrary nonnegative real prices in (4). Choose rational powers

```math
\nu=\frac{1}{j+2},\quad
\sigma=\frac{1}{2j+2},\quad
\alpha=(j+2)\sigma,\quad
\mu=1-\sigma/2,\quad
\rho=\mu-\sigma .
```

Use $`R=\lceil N^\rho\rceil`$ calls of length $`M=2^{\lfloor\alpha n\rfloor}`$, all with $`s=\lfloor M^\nu\rfloor`$. The actual catalogue gives $`b_i=\Theta_j(N^\sigma)`$ by the [packing and counting estimates](../tape-scale-stream/cut.md) at arity $`m=\lfloor\alpha n\rfloor`$ and fixed exponent $`\nu`$. Set $`D=NR`$, $`u_i=C' N`$ and $`z_i=NS/R`$. For sufficiently large fixed $`C'`$ and then $`C\ge C'`$, the incidence and count inequalities in (4) hold, including $`z_i\le u_i b_i`$. The literal cap holds because $`\alpha\gt1-\mu+\sigma`$. The sum of the prices is exactly $`NS`$.

The formal allowance $`T=2NR`$ covers all stated write, round and movement costs. Since $`\alpha+j\sigma=1`$, its proposed bill has order $`NR=N^{1+\mu-\sigma+o(1)}`$, strictly below $`N^{2\mu}`$ because $`1-\mu=\sigma/2`$. This only realizes the inequalities. No accepting path or reduction has been constructed. A uniform exclusion from this type of estimate would need more than (4), for instance a constraint preventing so many different long queries from using almost every packet. This is the remaining [scale](../../../../../../OBLIGATIONS.md) issue.
