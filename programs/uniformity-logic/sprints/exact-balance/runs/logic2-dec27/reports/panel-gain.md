# A per-table error allowance of one in 128

Supervisor · [Decision](../../../../../OBLIGATIONS.md) · 28 December 2026 · conditional candidate

**Claim.** In the [moving-table implication, equations (7)–(12)](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/fractions.md) replace the eventual fraction $`2^{-36}`$ of wrong promised replies per eligible table by $`1/128`$. Keep one common onset and deterministic time exponent. The same conclusion (9) follows with the same parameters, assuming the cited CLOCK construction. This includes the tolerance used by the [sparse census](../tickets/l2-synth-census/clock.md#uniform-decoding). Here the output is a mean accuracy guarantee on arbitrary populations. Isolated wrong labels remain possible.

In detail, put $`N=2^n`$, $`\tau=\min(\eta,1)/128`$ for a fixed positive rational $\eta$, $`b=\lceil\tau n\rceil`$, $`q=2^b`$. Use the original inclusive times, literal table widths at most $`\eta\log_2 W`$ on $`[W,2W)`$ and total time $`2^{O(L+1)}`$ per unary input of length $L$ with a separate description. The promised bits are zero through fraction one third and one from two thirds. For each eligible source of at most $b$ bits, fixed deadline exponent $`0\le a\le\lfloor(1+\tau)(n+1)\rfloor`$ and binary prefix of at most $b$ bits, the fractions of all words that both start with that prefix and admit acceptance through tick $`2^a`$ have mean absolute estimation error at most $`3/q`$ over $`[N,2N)`$. Computing all such lists still costs $`2^{O(N)}`$. No common set of clean positions is assumed.

## Three additional choices of threshold

Use the [original separation proof](https://github.com/amcnamara/research-complexity/blob/ce95def685f5d7ef3024b7820ce0227553828c7f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/thresholds.md) **before fixing the suffix**. Two input strings of relative distance at least $`1/q`$ admit a schedule giving distance $`p\ge 2^{-32}`$ over its entire expanded coordinate space. Stop at $`p\ge1/16`$. Otherwise let $a_0,a_1$ be the fractions where both expanded strings have zero and both have one respectively. Then $`a_0+a_1=1-p\ge15/16`$.

With independent uniform draws of coordinates, count just the disjoint cases with exactly one disagreement and the other positions as indicated.

| Gate | Required common values on the other draws | Lower bound on disagreement |
|---|---|---|
| OR on two draws | zero | $`2pa_0`$ |
| AND on two draws | one | $`2pa_1`$ |
| Majority on three draws | different bits on the two agreements | $`6pa_0a_1`$ |

The largest bound is at least $`29p/24`$. If one common mass is at most $`1/3`$, the other is at least $`29/48`$. Otherwise expand $`(a_0-1/3)(a_1-1/3)\ge0`$.

## Fitting the extra coordinates

Let the previous coordinate $z$ have $m$ bits. Use the shift $\psi$ of the separation proof at field degree $`s=44+\lceil\log_2 m\rceil`$. Append three independent pairs of $s$-bit fields, one per draw. Read the previous string at $`z\oplus\psi(A_i,C_i)`$ for each draw, ignoring the last pair for a two-input gate. The pairs are uniform over the enlarged coordinate space. They are part of the enumerated address, so the sampled binary word needs no extra bits.

For an indicator $f$ of density $w$, let $Pf(z)$ average $f$ over a shift. The parity bound in the cited argument is at most $`m/2^s\le2^{-44}`$. Consequently
```math
 \mathbb E_z|Pf(z)-w|\le\|Pf-w\|_2
 \le 2^{-44}\sqrt{w(1-w)}\le 2^{-45}.
```
Given $z$ the three draws are independent. For each pattern in the table, telescope its product of up to three conditional probabilities against the product of densities. All other factors are in $`[0,1]`$, so the absolute error after averaging is at most $`3\cdot2^{-45}`$. There are at most six patterns for any gate. The best gate thus has distance at least
```math
 \frac{29p}{24}-9\cdot 2^{-44}\ \ge\ \frac98 p
 \qquad (2^{-32}\le p\le1/16).
```

Include all gate sequences of lengths zero through 200. The calculation $`(9/8)^{200}2^{-32}>1/16`$ gives a successful sequence for each pair of strings. No measured density or advice goes into the list. Only now fix every possible final suffix. One suffix preserves at least the mean distance. For a fixed leaf path, the appended fields are fixed even after the higher shifts since all changes on that path are XOR by constants. Each leaf is still a permutation of the original $N$ positions.

## Expense and accuracy

The extra levels use $`O(\log(n+2))`$ additional suffix bits, constantly many gate bits and an absolute factor $`D=3^{200}`$ in leaf count. The field construction for each extra level takes polynomial time in $`n+1`$. All three choices use positive threshold certificates. The original payload bound $`28b+O(\log^2(n+2))`$, time exponent $`1+25\tau`$ before logarithms and uniform inclusive simulation survive. The constants here are large and the conclusion is asymptotic.

Use the same $`W=8N`$, $`q^6`$ grid columns and $`q^{20}`$ trials as CLOCK. A clean row's leaf union error is now at most $`D/(4q^2)`$, eventually below one third. A good column has at most $`N/q^5`$ labels within $`q^{-7}`$ of its threshold. In every map its contaminated row fraction is at most $`D/q`$ by the leaf permutations. A wrong clean majority of eight uses at least four wrong forced replies. Per map the total row error is therefore at most
```math
 2/128+D/q\lt 1/32
```
eventually. Any minimizer of maximum report disagreement lies within strictly less than $`1/16`$ of the true image in every map. Separation forces input distance below $`1/q`$. At most $`q^5`$ grid columns can fail the goodness test. Counting all their labels as errors and including grid rounding gives $`2/q+1/q^6\le3/q`$.

At empty prefix the desired deadline exponent varies through at most three integers. Each forced bit error at the half threshold costs at least $`1/6`$ in absolute error. Thus the per-table loss is at most $`54N/q`$ labels. Under the exact graph image the [shell review](../tickets/l2-check-shell/review.md) then applies with positive exponent losses. No pointwise decision procedure is established.

[PanelGain.lean](PanelGain.lean) checks the gate choice, gain with the stated sampling error, 200-step arithmetic and decoding margin. The product comparison, permutation argument and integration with the parent construction are hand deductions. The parent finite tests are controls for the original stages. Neither an independent review nor priority is claimed.
