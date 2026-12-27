# Exact reliability and timing checks

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/control.py`. The [script](control.py) uses standard Python. Only the displayed approximations of two logarithmic correction coefficients use floating point.

## Root and transition

For $`1\le t\le3`$ put $`u=(t-1)/(t+1)`$. Sum $`2u^j/j`$ over odd $`1\le j\le59`$. This bounds $`\ln t`$ from below with upper remainder $`2u^{61}/(61(1-u^2))`$. Use these rational bounds on the two log arguments multiplied by the Bernoulli masses and on $`\ln 3`$ before dividing by it. The [fixed-exponent coefficient](scale.md#answer-for-fixed-reliability-exponent) lies strictly between each stated value and that value plus $`10^{-10}`$.

| Exponent $`\alpha`$ | Lower endpoint for the coefficient |
|---:|---:|
| $0$ | $`4.3184765087`$ |
| $`0.01`$ | $`4.3039270615`$ |
| $`0.05`$ | $`4.2456138207`$ |
| $`0.10`$ | $`4.1724557697`$ |
| $`0.125`$ | $`4.1357623433`$ |
| $`0.149`$ | $`4.1004630039`$ |
| At or beyond saturation | $`4.0996537743`$ |

At the split $`(1.35045038744,0.14954961256)`$ the two scores at $`a=8.1993075486`$ lie below $`1/2`$ and one, respectively, and at $`8.1993075488`$ lie above. Monotonicity in (1) brackets the simultaneous solution. At the two extremes of this bracket the second score test also gives

```math
0.1495496125\lt y\lt0.1495496126 .
```

This separates the onset of saving at zero from saturation at $y$. The log corrections for the exact $z$ in (6) have coefficients approximately $`-0.060116656`$ on $`\log_3 L`$ and $`0.828207940`$ on $`\log_3\ln L`$. The negative first sign is also immediate from (1).

## Conditioning at the actual first record

Take one binary sign per group and one outside sign. Let their unconditioned first posteriors be independent with probabilities in $`\{1/10,1/4,1/2,3/4,9/10\}`$, realizable by one or two noisy votes. Use both hint values, crossover $`0,1/8,1/4,1/2`$, and second counts

```math
(0,0,0),\ (0,0,2),\ (1,0,0),\ (0,1,0),\ (1,1,0),\ (1,1,1).
```

For each of the $6000$ combinations the script enumerates all truths and second replies weighted by the observed hint likelihood. With the outside truth and exact total supplied, group by both revelations and take the smaller joint mass for the target sign in each cell. This agrees with the independent product calculation in (9), also when the second batch measures the outside sign. The script checks (10) and equality with the late formula at a fair hint.

## When the failure flag is visible

Use the [two-path control](https://github.com/amcnamara/research-complexity/blob/31c1472666f2d06408606a4431f8c928f026d211/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-circular-menu/experiments.md#why-the-third-crossing-matters) with the [flag timing change](timing.md#a-failure-flag-can-have-vanishing-entropy-and-still-change-the-leading-cost). There are two independent paths of two fair differences. Read each difference once and place one additional vote on the first difference of one path. Both exact XORs then arrive. Ask for the first difference of a uniform path. This small control optimizes that one placement for the given first design.

Given either pair of raw replies, the exact XOR disagrees with their XOR with probability $`\pi=3/8`$. In that case the two adjusted votes for the target tie and the extra copy lowers conditional error by $`1/4`$. Otherwise the extra vote cannot reverse their majority. The initial risk averaged over the exact XORs is $`1/4`$. If the selected path has a tie with probability $P$, the average final risk is $`1/4-P/8`$.

Let $e$ denote crossover of each early XOR. When exactly one path has a tie, choosing the apparent disagreement, breaking ties fairly, chooses correctly with probability $`1-e`$. This rule is optimal by the two posterior odds. With early replacement flags the optimal rule prefers a known tie to an unknown path to a known agreement. On exactly one tie it chooses correctly unless both paths were flagged and it guesses wrong. Thus the two respective values of $P$ are

```math
\pi^2+2\pi(1-\pi)(1-e),\qquad
\pi^2+2\pi(1-\pi)(1-2e^2).
```

The program separately maximizes over both placements at every observed signal using the joint law of ties, flags and replacement bits. At $`e=1/4`$ the hidden-flag risk is $`193/1024`$ and the early-flag risk $`371/2048`$. The ideal and useless endpoints give $`89/512`$ and $`13/64`$ respectively.

## A complete finite budget at one tenth

Take $`\eta=1/20`$, $`\alpha=1/10`$, $`n=10`$, $`B=20`$, $`m=400`$. The crossover is below $`3/8`$ since $`(3/4)^{10}\gt1/20`$. Use the [path construction](construction.md) with lengths $`5,5,5,4`$ on each open ladder, $`t=27`$ and $`g=61`$. On agreement buy individual gaps at most two and both paths in any pair of gap sum at most three. On disagreement buy individual gaps at most four. Ignore both late observations. Cap at three paths, aborting to the empty list on overflow.

* There are $`\sum_{j=0}^3\binom{40}j=10701`$ lists, representable by $14$ of the $89$ menu bits.
* There are $380$ horizontal edges, $60$ strong first votes and $150$ weak interior rungs. The first cost is $`380\cdot27+60\cdot61+150=14070`$. At most $30$ horizontal edges get fresh votes, making the cap **$`15900`$**.
* The report floor is $52$ bits by cubing the rate expression in exponentiated form. A cover of radius $128$ fits by $`2^{52}\binom{400}{128}\ge401\cdot2^{400}`$. Compression adds error at most $`128/400`$ with the public shift and mask.

Let $`P(k,u)=\Pr(S_k\le u)`$ for independent signs positive with probability $`3/4`$. Put

```math
A(u)=5P(54,u)+4\sum_{j=1}^4(5-j)P(54+j,u).
```

This overcounts all candidate pairs on a path of length four and counts them exactly on a path of length five. As in (15) it bounds the probability of a small gap at threshold $`u\ge0`$. For a wrong displacement at gap at least $u$ use $`A(-u)`$. Use independent ideal path fits and charge any strong error separately.

| Event | Upper bound | Rounded up |
|---|---|---:|
| Any strong error including unused copies | $`440P(61,0)`$ | $`0.005700334`$ |
| Four requests, each requiring gap at most four | $`\binom{40}4 A(4)^4`$ | $`0.004897641`$ |
| Original fit error in queried path | $`A(0)`$ | $`0.001769966`$ |
| Surviving wrong displacement on true agreement | $`12A(-3)A(0)`$ | $`0.000006581`$ |
| Same on false agreement | $`(3/8)4A(-3)`$ | $`0.000464767`$ |
| Same on disagreement | $`4A(-5)`$ | $`0.000345668`$ |

The last three charges are on the queried ladder without abort. The true agreement term requires a second wrong displacement. The false agreement term instead needs an independent hint flip. Before rounding the terms, the resulting total including compression is at most **$`0.333184955`$**. Reducing $22$ fair bits modulo $400$ adds at most $`400/2^{22}`$ in total variation and still fits $`1/3`$. Replacing $`3/8`$ by $`1/2`$ in exactly this certificate gives a sum above $`1/3`$. This shows the sensitivity of this proof of feasibility. It does not exclude other protocols or better error estimates.
