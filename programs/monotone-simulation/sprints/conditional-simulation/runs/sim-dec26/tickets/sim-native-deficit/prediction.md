# Charging predictions that depend on the noisy word

[The cover test](overlap.md) has a more flexible form. This matters when the static lists are long but nearly all their members can be excluded by local observations. We retain the same event, full weight law, $`R=P/k`$ and parameters $F,a,B,u,\eta$ of [condition (12)](overlap.md).

Consider any sequence of restrictions fixing $`o(P)`$ bits, including the empty restriction. Write $m$ for the remaining dimension. For each remaining label $i$ we may specify a finite set of tests, each paired with a collection of required positions. The choices may depend on the restriction and the original conjunction. Each collection uses at most $`uk`$ inputs in total. A test on a noisy word $Y$ is allowed to query adaptively at most $`dk`$ bits, for fixed $d$. Different tests need not query the same bits. Count all passing tests, including repetitions. Assume the following.

1. For **fair** $Y$ and uniform independent $i$, the expected number of passing tests is at most $B$. The bound is only in expectation.
2. For every high word $x$, every present pivotal label $i$ except possibly in a fixed set of $`o(m)`$ labels, and each position $g$ it breaks with $`r_g(x)\gt k\exp(-cF)`$, at least one passing test for $i$ includes $g$ in its collection with probability at least $`\beta\gt0`$. Use $Y$ obtained from $x$ by independent fair resampling with probability $`t=1/(32a)`$. Here $`0\lt c\lt\min(1,\eta/4)`$ and $\beta$ are fixed.

Then $`D=\Omega(R F)`$ with constants allowed to depend on the fixed parameters. In particular this permits reading a different set of local labels on each path. It does not posit any small circuit to perform the tests. These are counting conditions.

## Proof

Assume a subsequence with $`D=o(RF)`$. Use [the same pattern fixes and deletion estimate](overlap.md#apply-the-prediction-at-a-surviving-family) with $`A=o(F)`$. The assumed tests apply on this restriction because only $`o(P)`$ bits have been fixed. For $`X\sim Q`$ and uniform remaining $i$, the probability that $i$ breaks at least one position with more than $`r=k\exp(-cF)`$ present pivots, and is outside the exceptional set, is at least $`1/40`$ for large $k$. Choose one such $g$ before sampling $Y$. With probability at least $`\beta-o(1)`$, a passing collection contains $g$ and at least $`tr/2`$ of its pivotal labels are resampled. This follows by a union bound using the second assumption and the binomial lower tail. The conjunction of this collection is high at $X$ with at least $`tr/2`$ pivotal live inputs.

Bound the probability of success by the sum over tests and their accepting paths of the probabilities of that path and that many live pivots at a high conjunction. For fixed mask $J$, fresh bits and label $i$, each summand is determined by at most $`(d+u)k`$ bits of $X$. The path restricts only the queried values, and the collection is fixed for that test. Hence the sum is at most $`\exp((d+u)A)`$ times the corresponding sum under fair $X$. This comparison would not follow by treating the entire observed word as free side information.

Under fair $X$ the accepting paths are determined by $Y$, independently of $J$. Given $Y,J$, $X$ remains fair on $J$. As in [the reverse comparison](overlap.md#reverse-the-experiment), for each selected collection the expected number of present live pivots at acceptance, given $Y$ and averaging over $J$, is at most $`\sqrt{tuk}`$. The first assumption bounds the average number of collections tested. Thus eventually

```math
\frac{\beta}{80}\le \exp((d+u)A) B\frac{2\sqrt{tuk}}{tr}
=2\sqrt{32u}\,\exp((d+u)A+cF) B\sqrt{a/k},
```

which tends to zero by (12). This proves the assertion. In fact the same calculation lower bounds the expected number of passing tests needed on the surviving restriction if the deficit is small.

## A separation from the static lists

Use [the two-stage sorting map](overlap.md#two-stages-of-sorting) on $`b+1`$ blocks of odd size $b$, with $`k=2b`$. Change only the requirements. Keep the ORs in round $`h=(b+1)/2`$ and all rounds $`1\le j\le\lfloor b/4\rfloor`$. As before each is necessary by failing it on just the two corresponding blocks. The same family of paired counts $`h,h-1`$ gives at least $`P/4`$ pivotal labels. Every input pair within a block still has high incidence. For $`a\lt b`$ each static list touches at least $`\lfloor b/4\rfloor`$ different other blocks and needs $`\Omega_u(b)`$ collections. Larger $a$ already fails (12).

Choose $`a=1`$, $`t=1/32`$, $`F=(\ln k)/4`$. On any restriction fixing $`o(P)`$ bits, exempt labels in blocks with more than $`b/16`$ fixes. There are $`o(P)`$ such labels. Give exempt labels no tests. For other $i$ always include the OR in round $h$ involving its block. For each of the other required rounds include the corresponding OR precisely when the count on the block of $i$ at $Y$, with fixed values restored, is at most $`b/3`$. Every collection has one member, so $`u=1`$, and each test queries at most $b$ bits.

Under fair $Y$, even replacing all fixed values by zeros leaves a binomial with mean at least $`15b/32`$. Its lower tail at $`b/3`$ is exponentially small in $b$, so the average list length is at most two eventually. Conversely if $i$ breaks a lower-round OR at $x$, its own block count is exactly the corresponding rank, at most $`b/4`$. The expected number of replacements in this block is at most $`b/32`$. Markov gives probability at least $`5/8`$ that at most $`b/12`$ replacements occur. Then that test passes. Thus $`B=2`$, $`\beta=5/8`$, $`\eta=1`$ and $`c=1/8`$ work for large $k$. The deficit has order $`R\ln k`$ despite failure of the static cover criterion. This example is also covered by [the earlier two-block certificate argument](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks). Its purpose is to distinguish the tests.

Run `python3 -B prediction.py` for [integer tail checks](prediction.py) at all 511 odd block sizes from 3 through 1023. The script verifies the success bound throughout and the fair list bound from 129 through 1023. The asymptotic estimates and the adaptive-path argument are by hand.
