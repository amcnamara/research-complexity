# One family separating fixed and divergent margins

**Quantifier control for HOST and BAND.** Fix the source exponent $`a\gt1`$ first, with $a=2$ allowed. Use the exact [model and notation](copies.md) and put $`p_0(N)=L_N-r_N`$. Assume that for all large $m$ there is an increasing bit $`g_m`$ of ordinary size at most $`m^A`$ and positive size at least $`2^{\lambda m}`$ for fixed $`A,\lambda\gt0`$. This is the linear-log premise in [the supervisor comparison](https://github.com/amcnamara/research-complexity/blob/ab2962fe672f5ee2fd5f305389c277c4a36ca3fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-eventual.md#statement). The [sparse host conversion](https://github.com/amcnamara/research-complexity/blob/e4cbf6daf035dc1fe02eab1f8f1c13c889b3ba4a/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/audit.md) or the distinct [span premise](https://github.com/amcnamara/research-complexity/blob/5da21bb09ab0ea735d3a211359f6f3da68001f0e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/inputs.md#a-different-source-of-linear-log-hardness) suffices. This is conditional, with no uniformity claim.

There is **one** family $`f_N`$ essential in all $N$ inputs with the following properties at every sufficiently large length. The family is chosen before the margin.

1. $`C_{p_0(N)}(f_N)\le N^a`$. Hence it fits the prescribed source budget $`p_c(N)+d(N)`$ for each fixed $c$ and any $`d(N)\to\infty`$, including schedules below full inversion.
2. For every fixed integer $c$ there exists $`B_c`$ with $`C_{p_c(N)}(f_N)\le N^{B_c}`$ eventually.
3. For every fixed $B$ there is a fixed $`c_B`$ with $`C_{p_{c_B}(N)}(f_N)\gt N^B`$ eventually. Consequently **every** integer schedule $`c(N)\to\infty`$ with $`p_{c(N)}(N)\ge0`$ eventually has superpolynomial target cost on this same family at all large lengths.

The last consequence uses monotonicity in the NOT allowance. When the margin varies, assertion 1 only gives the corresponding prescribed source cap directly if $`d(N)\ge c(N)`$. In particular, 2 and 3 are compatible for actual circuits under the premise. Even hard instances for every divergent margin on one common family need not witness failure of any one fixed margin.

## Build all groups together

Write $`L=L_N`$, $`r=r_N`$ and $`K=2^{L-r}`$. Choose a sufficiently large fixed integer $`i_0\ge2`$ as below. For each $i$ from $`i_0`$ through $r$, use

```math
T_i=K/2^{4i},\qquad b_i=2^{3i},\qquad D_i=\lfloor L/2^i\rfloor,\qquad
m_i=b_iD_i-1.
```

These are positive integers for large $N$ since $`L\ge5r`$ eventually. OR together $`T_i`$ disjoint copies of $`g_{m_i}`$ per group, also disjoint between groups. All seeds are long enough since $`2^{2i-1}L\le m_i+1\le 4^i L`$. The data and interval counts obey

```math
\sum_i T_i m_i\le KL\sum_{i\ge i_0}4^{-i}\le N/2,\qquad
\sum_i T_i b_i=K\sum_{i=i_0}^r 2^{-i}\le K/2.
```

Here $`KL\lt2N`$. Use the [guard](https://github.com/amcnamara/research-complexity/blob/5da21bb09ab0ea735d3a211359f6f3da68001f0e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-schedule/inputs.md) on the remaining positions for full support at $N$ additional gates. Arbitrary unused seed coordinates are harmless. For finitely many smaller lengths take OR.

## A single source price

Rank one ballot by grouping the $`m_i+1`$ weights into $`b_i`$ consecutive intervals of thickness $`D_i`$. Each even score cut is a weight threshold. Each odd cut is the increasing bit clipped to one such interval. These cuts have positive size at most

```math
2^{O_A((1+i)L/2^i+\log L)}. \qquad (4)
```

To check the dependence on $i$, use [Artsemyeu v1, Theorem 1.6(ii)](https://hexagonmath.org/pdf/2612.06086#page=4), **the general band estimate**, with endpoint difference $`e=D_i-1`$. For $`e\ge1`$ and upper endpoint $`v\le m_i`$, the exponential factor there is $`(18(\lfloor v/e\rfloor+1)^2)^e`$. We have $`v/e\le2b_i`$, so its log is $`O((1+i)D_i)`$. The remaining factors are polynomial in $`m_i`$ and ordinary size, with $`m_i\le L^3`$. When $e=0$ use the single-weight construction in [the copy transfer](copies.md#consequences-and-the-order-of-the-quantifiers). The same order in (4) also follows from the [subset estimate](https://github.com/amcnamara/research-complexity/blob/ab2962fe672f5ee2fd5f305389c277c4a36ca3fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-eventual.md#choose-the-length-first) with $`b=b_i`$ and $`w=D_i`$.

Choose $`i_0`$ so large that all these cuts cost at most $`N^{(a-1)/2}`$ eventually, since $`(1+i)/2^i`$ decreases to zero. The implicit constant in (4) is independent of $i,N$. There are at most $`2\sum_i T_i b_i`$ local cuts. The two sorts and the common bisection of [the copy construction](copies.md#transfer-at-individual-lengths) work unchanged with unequal widths. The total number of possible sums is at most $`1+\sum_i T_i(b_i-1)\le K`$. The extra gate charge is $`O(K\log^2(2K))+N`$. This gives the claimed $`p_0(N)`$ source of size at most $`N^a`$ eventually.

## A different implementation at each fixed margin

For fixed $`c\gt0`$, take $`j=\max(i_0,c+2)`$. In all groups with $`i\lt j`$ compute each ballot by positive DNF. There are at most $N$ ballots and at most $`4^j L`$ variables per such ballot. Each DNF costs at most $`O((4^j L+1)2^{4^j L})`$, polynomial for fixed $c$. In the remaining groups use the common rank construction. Its width plus one is at most

```math
1+K\sum_{i\ge j}2^{-i}\le1+K/2^{c+1}\le 2^{p_c(N)}
```

eventually. OR the two parts and attach the same guard. Margins $`c\le0`$ already allow the original source. This proves 2 by explicit redesigned circuits.

## Why the powers are unbounded across fixed margins

Fix $`i\ge i_0`$ and take $c=4i$. Eventually group $i$ is present. Set the guard, spare bits and every other group low. The remaining bit is the OR of exactly $`T_i=2^{p_c(N)}`$ disjoint copies of $`g_{m_i}`$. For any redesigned target at this budget and size $s$, [Fathi's Lemma 7 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=9) give $`T_i w_s(g_{m_i})\le T_i-1`$. Width zero at this cut budget forces $`s\ge2^{\lambda m_i}`$. For fixed $i$, $`m_i/\log_2 N\to4^i`$. Choosing $i$ with $`\lambda4^i\gt B`$ proves 3.

This gives a control for the quantifier in [the middle-layer implication](layers.md). The same family would be consistent with a polynomial answer for every fixed logarithmic coefficient. A genuine contrary test must exclude all powers at a common fixed margin or directly exclude a common polynomial on one fixed logarithmic band. The construction does not decide either test.
