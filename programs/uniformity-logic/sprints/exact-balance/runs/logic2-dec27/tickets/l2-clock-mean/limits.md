# Where the shell guarantee ends

CLOCK · [Graph comparison](mean.md) · [Crossing consequence](crossing.md) · [Arithmetic controls](waiters.py)

## Fixed mistakes at seams, moving mistakes everywhere

**Conditional control.** Starting with existence in [statement 1](mean.md#objects-and-statements), there exists a batch as in statement 4 with the following simultaneous failures.

* On one fixed easy table the mixed and individual window differences for the one deadline lose the entire target population at every sufficiently large power of two. The readout in (2), using a legal realization of the two delays, also gives the wrong promised answer there. In particular the normalized graph **mean** loss stays bounded away from zero along a subsequence of horizons.
* A single table chosen for each dyadic block suffers the same failures at **all** lengths of that block, including the two ends. Its width grows only as $`O(\log\log N)`$.
* The changes preserve the estimated total at the end of **each** band and the exact short rule. They can affect every offset of a selected window even though each fixed horizon sign in (2) is injective in the length.

This refines the [moving waiter control](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/control.md#a-waiter-next-to-an-illegal-move). The new claims use the original linear deadline, include sparse **fixed** errors, and test the subtraction of the two **delayed** observations as well. These are changes of a particular procedure. The underlying truth and graph compiler are unchanged.

## Actual tables and delays

Use two tapes, alphabet size $3+x$ for $`x\ge0`$, and a bill $`b\in\{1,49,129\}`$. In states zero through $b-1$, on either input letter or blank, keep the symbol. For the first $b-1$ ticks at each symbol stay and advance state. On the last tick at a letter move right and return to state zero. On the last tick at blank stay and enter the accepting halt $b$. The spare tape always reads blank and stays blank at zero. Its final triple on the accepting row is $`(0,0,1)`$. For a companion table replace only this triple by $`(0,1,0)`$. That final move is illegal since the spare head is still at zero. Thus the first table has the sole accepting time $`b(s+1)`$ on all words of length $s$, including $s=0$, and the companion never accepts.

List rows by state, with the two letters and then blank at each state. The two literals of each pair differ by two as integers, ending in 0010 and 0100. Their common width is $`k_b+x`$ with $`k_1=53,\ k_{49}=9077,\ k_{129}=54837`$. These are easily recognized spellings. A bill of one gives the source. The delayed accepting literals with bills 49 and 129 are an explicit simplification of (2) on these sources only, because

```math
 \max\{g(s+1)+(s+1),4(s+1)\}=(g+1)(s+1)
 \quad\text{for }g=48,128.
```

Use these two literals for the delays on recognizing such a source, with the general construction elsewhere. This is a fixed deterministic choice of the tables in (2), with the same resource bound and the actual widths of the issued queries. The example makes no assertion that every implementation of the delay compiler produces these bytes.

## The modification

Begin with the **termwise** construction in [mean.md](mean.md#from-3-to-4-by-a-summable-tail). Take all the above families exactly at every term by comparing the integer bill to the inclusive deadline and reading the last spare move. This can only remove charges from the termwise proof. For $`N=2^j`$, $`r\in I_N`$ put $`a=j+5`$. Take two schedules for large $j$.

1. Use $x=0$ at $r=N$ only.
2. Use $`x=\lfloor\log_2 j\rfloor`$ at every $`r\in I_N`$.

For each mark move the predicted $`2^r`$ successes of the bill-one literal at exponent $a$ to the corresponding positions in its companion. Also move all $`2^r`$ successes of the bill-49 literal at exponent $a+2$ to its own companion. Leave the bill-129 literal unchanged. These changes are computable from the address. Require the short cutoff to be exceeded, as it always is eventually for the selected terms. The exact short part stays intact. Each transfer is from occupied positions to empty valid ones at the same width, length and deadline in the same band. There are no changes to other predictions.

The original normalized source fraction is one since $`r+1\le2N\le32N`$. At $`4H=128N`$ the fast delayed target has succeeded and the slow one has failed. For $s\lt r$ the available budget is at least $16H$ and even $`129(s+1)\le258N`$ fits. For $`s\gt r`$ it is at most $H$ and even $`49(s+1)`$ exceeds it. Thus the true mixed difference is $`2^r`$. For a specified literal and bill, the map $`r\mapsto 2r+a`$ is strictly increasing including at $2N$. No other term in its bin is modified. After the changes the two mixed readings are equal, and thresholding their normalized difference returns zero.

The mixed difference of each depleted literal loses exactly $`2^r`$ at every paired offset. The same holds for the [individual windows (15)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#two-pairs-of-windows), since the whole selected word interval is empty in the prediction. All other terms in that bin are exact and earlier prefixes cancel in each subtraction. The sum of the two absolute endpoint errors is at least $`2^r`$ for every offset, including the last. This does not require both endpoints separately to err. Incoming offsets cannot cancel the following lower bound.

At a depleted literal of actual width $k$ and actual deadline $H'$ take its canonical $`h=p\ell+h_0`$. The two mixed windows are disjoint and have length $`Q=2^{p\ell-2k-3}`$. By (3) with the unscaled address,

```math
 z_h^1\ge\sqrt h\,2^{-\rho h-h} Q\,2^r
 = 2^{-3k-4-h_0-\rho h_0}\sqrt{h/H'}.
 \qquad (16)
```

Here $`H'=32N`$ or $128N$ and $`\ell\ge2N`$. The fixed marks give a strictly positive lower bound independent of $j$. At the moving marks (16) gives $`\Omega(j^{-3})`$, already larger than any fixed positive stretched logarithmic saving in $h$ along these horizons.

## Why the shell mean survives

Each mark adds at most $`2^r`$ to the supremum of the local absolute prefix error, even between the two literals. Dividing by $`W_\ell`$ this costs $`2^{-k-1}\sqrt{\ell/H'}=O(2^{-k})`$, since $`\ell\le5N`$ eventually. Along each of the four schedules (two bills and two choices of $x$) the band is strictly increasing. Fixed marks therefore cost only $`O(\log M)`$ through band $M$ because there is one per dyadic length block per bill. Moving marks cost $o(1)$ per band. Applying the summable delay (6) proves the vanishing shell mean of **maximum** losses, including horizons cutting through a transfer. Omitting the fixed marks, the moving modification alone even preserves convergence at every horizon if one starts with pointwise convergence and the termwise construction. Each fixed literal then appears in only finitely many edits.

An arithmetic procedure can bypass all these errors simply by recognizing the waiters and keeping their answers. On the separate easy square spectrum $`2c(s+1)^2`$, $`s\ge0`$, the true prefix is exactly $`\lfloor\sqrt{t/(2c)}\rfloor`$. Neither sparse supports nor the cost of displaying a graph is a lower bound on deciding a size.

[waiters.py](waiters.py) verifies 27 literal pairs including the spare moves and widths, 1,024 whole mixed subtractions and 7,140 timing and charge cases through block exponent 256. The computation uses these explicit schedules only. The limits and separation of quantifiers are hand arguments.

## The two upgrades still missing

First, to obtain pointwise convergence without a rate on **every** sufficiently large horizon, it is necessary and sufficient by [the pointwise comparison](mean.md#two-qualifications) to get one procedure eventually right at all promised lengths separately for every fixed table. The crossing result covers certain blocks and selectors. It gives no such coverage of all tables and blocks. For example, independent fair columns fail the crossing hypothesis despite being easy to answer.

Second, the [reviewed pointwise rate](https://github.com/amcnamara/research-complexity/blob/7158401c4132593449bad67054ef2ec839bace26/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-point/review.md) at [the original pin](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/point.md) requires quantitative control. For fixed rational $`0\lt\alpha\lt1`$ write $`m=\lceil\log_2(r+1)\rceil`$, $`u_v=\lfloor v m^\alpha\rfloor`$. For positive rational coefficients the reviewed implications are

```math
 \mathcal P_b\ \Longrightarrow\ \mathcal F_{b/5}\ \Longrightarrow\ \mathcal G_{b/5},
 \qquad
 \mathcal G_v\ \Longrightarrow\ \mathcal F_{v/4}\ \Longrightarrow\ \mathcal P_{v/120}.
```

Here $`\mathcal P_b`$ is the bound $`z_h^1=O(2^{-b(\log_2 h)^\alpha})`$ at every large $h$. At **all** sufficiently large lengths $`\mathcal G_v`$ requires the promised bit for **every** table of at most $`u_v`$ bits at the one inclusive deadline $`2^{m+u_v}`$. The fraction test $`\mathcal F_v`$ requires absolute error at most $`2^{-u_v}`$ for all exponents from zero through $`m+u_v`$ at the same width. All resources and onsets are uniform. Thus at some positive coefficient the precise missing implication can be asked just for the growing bit test. For the **particular** $`b=1/32`$ the necessary coefficient from this comparison is $1/160$, while $`v=15/4`$ suffices by the displayed reverse with its loss. The two coefficients cannot be identified by that argument.

The other reviewed sufficient condition for $`\mathcal P_{1/32}`$ is [the critical bound (14)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/critical.md#one-hypothesis-and-one-estimator) for fixed rational $`2/3\lt\alpha\lt1`$ and $`\eta\gt0`$ with $`\lambda\eta\lt1`$. Here $`\lambda=-\log_2 x`$ for $`x^3(1+x)=(1-x)^2`$ in $`(0,1)`$. On $`I_{2^j}`$ this means $`O(2^{\lambda\eta j-j^\alpha})`$ mistakes per table of width at most $`\eta j`$ at $`2^{\lfloor(1+\eta)\log_2(r+1)\rfloor}`$, with common constants. Even perfect removal of a sparse exceptional set for each fixed test at $H_0$ would still leave the change in width, deadline, onset and accuracy to justify. No argument here shows either upgrade impossible. Exact unary decision would imply every stated batch bound immediately. Whether the weak premise holds, and whether it forces a stronger existence statement, remain open.
