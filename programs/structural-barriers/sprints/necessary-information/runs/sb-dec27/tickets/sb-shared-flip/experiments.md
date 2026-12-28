# Exact checks and a finite budget

Run `python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-shared-flip/control.py` at the repository root. The [checks](control.py) use rational arithmetic, finite enumeration and integer comparisons.

## Prices

For $`1\le t\le3`$ use $`u=(t-1)/(t+1)`$. The sum of $`2u^j/j`$ over odd $`1\le j\le59`$ bounds $`\ln t`$ from below, with upper remainder $`2u^{61}/(61(1-u^2))`$. For $`b=(k+v)/2`$ and $`d=(k-v)/2`$ compare $`b\ln(4b/k)+d\ln(4d/k)`$ with $`(b+z)\ln3`$ to test $`F(k,v)\gt z`$. This reuses the [independent control's enclosure](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/control.py).

At $`(x,w)=(1.35045038744,0.14954961256)`$ both scores lie strictly below their targets at $`k=8.1993075486`$, and both lie above at $`k=8.1993075488`$. Varying the split to keep $`x+w=3/2`$ moves the scores in opposite directions, so this brackets the simultaneous solution. The second score at the lower count and $`w=0.1495496125`$ exceeds one. At the upper count and $`w=0.1495496126`$ it is below one. This certifies $y$ in (4).

For $`w=1/10,0`$ the first score alone brackets $`a(w)/2`$ in intervals of width $`10^{-10}`$ with left endpoints $`4.1724557697`$ and $`4.3184765087`$. In particular the coefficient saving at the assigned marginals satisfies

```math
0.0728019953\lt\frac{a(1/10)-a(y)}2\lt0.0728019955 .
```

The program also certifies $`8.19c\gt1.07`$, $`F(1,1/10)\lt0.09`$ and the count slope lower bound in the [two-edge test](construction.md#a-two-edge-test).

## Local fits and repairs

For block length one use one, two or three copies per horizontal. For length two use one or two copies. Over all $4688$ pairs of horizontal truths and full reply strings, impose the true parity in (8) and choose the lexicographically first minimizing fit. Direct minimization over opposite displacements verifies each two-edge implication, including ties. In particular, on a wrong displacement there is a cross-row pair with score at most minus the gap.

For an adverse check take **one crossing on each of two ladders**, three votes per edge, all truths zero and boundary rungs known. Use the exact combined check. Buy both blocks on disagreement or any gap at most one. Otherwise buy individual gaps at most three. All repairs are perfect in this test.

At $k$ wrong votes out of six the gap is $`|6-2k|`$. For $`k\gt3`$ the displacement is wrong. The original wrong event above gap three has probability $`19/4^6`$. A preliminary count included only six wrong votes. Enumeration also found the five-wrong case, contributing $`18/4^6`$. Exactly four wrong gives a wrong block which will be repaired on agreement, of probability $`135/4^6`$. Summing the two outcomes in either order gives

```math
\Pr(\text{only one wrong after repair})=\frac{2\cdot19\cdot135}{4^{12}},
\qquad
\Pr(\text{any wrong after repair})=\frac{2\cdot19\cdot135+19^2}{4^{12}}.
```

Thus demanding **two surviving errors** would already miss most of the probability in this small control. [Equation (10)](construction.md#the-cost-of-hidden-simultaneous-mistakes) uses two original errors.

## One more read can give an exact finite tie

Adapt the [two-path allocation test](https://github.com/amcnamara/research-complexity/blob/d6d6c78e1423a5b60b4fc7868c0fd497917ae8a4/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-early-parity/experiments.md#when-the-failure-flag-is-visible). There are $s$ independent paths, each with two fair differences. Observe both differences once with accuracy $`3/4`$. Each early XOR has crossover $`e=1/4`$, corresponding to $`\eta=1/1024`$ at exponent $`1/10`$. The flips are independent or shared within known pairs. Choose just one path for an extra vote on its first difference before all true XORs are revealed. Ask for the first difference of a uniform path. The table optimizes that placement given the first design, with all data available after placement.

Conditional on the original paid replies, let $`D_i`$ indicate disagreement between their XOR and path $i$'s true XOR. The indicators are independent Bernoulli $`3/8`$. On disagreement the first two votes for the target, once aligned by the exact XOR, tie. One extra vote decreases the conditional error from $`1/2`$ to $`1/4`$. On agreement it cannot overturn their decision. Thus if the chosen path has disagreement probability $p$, the final mean error is $`1/4-p/(4s)`$. The script enumerates $D$ and all flip vectors, groups by the apparent disagreements and maximizes the joint mass of selecting a true disagreement separately at each signal.

| Paths | Independent flips | Shared flips |
|---:|---:|---:|
| $2$ | $`193/1024`$ | $`193/1024`$ |
| $4$ | $`111569/524288`$ | $`27521/131072`$ |

For two paths the two laws give the same chance of selecting correctly when just one path has a disagreement. With one true disagreement, independent flips show the correct order with probability $`(1-e)^2`$ and a tie with probability $`2e(1-e)`$. This gives $`1-e`$ success after tie breaking, exactly the chance under a common flip. With two pairs, however, seeing a mixed pair certifies a true disagreement somewhere in that pair when flips are shared. The four-path risk drops by $`1485/524288`$. Neither finite result alone establishes the asymptotic comparison.

## One feasible protocol with all budgets

Take $`n=10`$, $`B=20`$, $`m=400`$, $`\eta=1/20`$ and the assigned shared flips. On each ladder use lengths $`5,5,5,4`$ in the [block construction](construction.md), with $`t=28`$, $`g=63`$. Request both ladders on disagreement of the combined parity or any zero gap in the pair. Otherwise request blocks with gap at most two. Cap at one whole pair and two individual blocks, using a stop on overflow.

* At most $`6\sum_{j=0}^2\binom{40}{j}=4926`$ lists fit in $13$ of $89$ menu bits.
* The first list uses $`380\cdot28+60\cdot63=14420`$ reads. At most $`76+20`$ horizontal edges receive fresh strong votes, giving **$`20468`$ reads** over any path.
* The report floor is $52$ bits, using $`H_2(1/3)=\log_2 3-2/3`$. A cover of radius $128$ fits by $`2^{52}\binom{400}{128}\ge401\cdot2^{400}`$. Use the public shift and mask.

Let $`P(k,u)`$ denote the probability that a sum of $k$ correctness signs is at most $u$, and set $`A(u)=45P(56,u)`$. At most $`\binom{10}{2}=45`$ pairs of horizontal edges occur in each block. For the whole request either a zero gap or a wrong fit suffices to identify some pair of nonpositive score. Thus the request probability is at most $`8A(0)`$ in the ideal experiment. Each individual request needs a gap at most two. The eight blocks of the queried pair have even gaps, so a surviving wrong block has gap at least four, with a distinct original wrong partner at gap at least two.

| Event | Bound | Rounded up |
|---|---|---:|
| Any strong error, including unused votes | $`440P(63,0)`$ | $`0.004213423`$ |
| At least two whole pairs | $`\binom52(8A(0))^2`$ | $`0.003114141`$ |
| At least three individual blocks | $`\binom{40}3 A(2)^3`$ | $`0.002838414`$ |
| First fit error on the queried block | $`A(0)`$ | $`0.002205867`$ |
| A surviving displacement error in its unit | $`56A(-4)A(-2)`$ | $`0.000007773`$ |

Individual overflow is bounded using independent original gaps, irrespective of which units were chosen. The sum before rounding plus $`128/400`$ is at most **$`0.332379616`$** for every fixed word and site. Even using $20$ fair bits reduced modulo $400$ for the shift adds at most $`400/2^{20}`$ in total variation and stays below $`1/3`$. This is a feasibility certificate only.
