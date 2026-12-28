# Repeated histories and left interval counts

28 December 2026 · Supervisor receiving decision · [Decision](../../../../../OBLIGATIONS.md)

**Retain both restricted obstructions as candidates.** I compared [DECIDE (17) and (19)](https://github.com/amcnamara/research-complexity/blob/32c0ee44d54da9d9bd589e54bef3a99306e3155d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/weights.md) with the [completed ticket](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md). The weights files are unchanged. The later edit to the descent proof repairs a citation. The above-mean test needs a separate review from the reference test.

Use $`N=2^n`$, $`L=2^{\lceil 3n/5\rceil}`$, the printed literal $`|e|\le n/32`$ and labels $`0\le i\lt N`$. A label is high if at least two thirds of all words of length $`r=N+i`$ have some legal accepting history through inclusive tick $`2^{\lfloor(9/8)\log_2(r+1)\rfloor}`$. Count each word once and require at most one high. A fixed one-sided routine on binary $N,e,t$ in slots $`0\le t\lt L`$ may return a label, pad or fail, with no advice, preprocessing or counted word. Let $m_i$ count actual terminal histories returning $i$ over all slots, without unused choice multiplicity. On every sufficiently large qualifying input allow per branch $`O(N^{3/2})`$ time, $`O(N^s)`$ work cells including output, and $`O(N^b)`$ binary choices. No guarantees elsewhere.

In (17), with $`2b\lt1`$ and $`b+s\lt5/8`$, the lower-count child at every split yields a leaf with $`Nm_i\le\sum_j m_j`$, even with ties or zero total. The decisive cost is the length of the signed comparison, which ranges across all choice bits. At the larger bounds $`0\le b\lt1`$, $`0\le s\lt5/8`$, (19) instead uses a counted reference $\lambda$ from a fixed predicate on $N,e$ under the same bounds. All tests must apply to capped trials before using any promise.

## A weaker reference condition

Assume the [signed record construction](https://github.com/amcnamara/research-complexity/blob/32c0ee44d54da9d9bd589e54bef3a99306e3155d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#encoding-a-signed-sum) and [product implementation](https://github.com/amcnamara/research-complexity/blob/32c0ee44d54da9d9bd589e54bef3a99306e3155d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/descent.md#a-single-signed-test) with the larger bounds. Fix any positive integer $d$, put $`a=(n+1)^d`$ and $`M=2^a`$. It is still impossible to guarantee $\lambda\gt0$ and the existence of nonnegative integers $v_i$ totaling strictly less than $N$, positive at every high, with just the following comparisons. For every left child $I$ of a dyadic node in the binary tree on the labels require
```math
 4M\left|\sum_{i\in I}(m_i-\lambda v_i)\right|\le(2M-1)\lambda .
 \qquad (1)
```
There is no separate test of the full sum, right children or total absolute error. The normalized tolerance approaches half. The old condition implies (1).

At each turn of a proposed label path write $h$ for the size of the left child, $c$ for its actual capped count and $`\sigma=1,-1`$ for a proposed left or right move respectively. Use
```math
 x=2M\sigma((2h-1)\lambda-2c),\qquad
 P(x)=\prod_{q=0}^{n+2+a}(x+2^q\lambda)^{2(n+1)} .
```
Take the product over all turns and subtract the sum over single reflected turns as in (13). Before any promise, use the capped reference, possibly zero. If a turn has $`x\le0`$, its reflected product dominates the original and all other subtracted terms are nonnegative. Opposite turns at a first difference negate $x$. Thus positive scores occur at most once, so the self-input qualifies by the strict word-count test (5).

Now descend left if the ideal count $`c^*`$ is below $h$ and right otherwise. At each step the new ideal total is below its new capacity, so the selected leaf has $`v_i=0`$. On this path $`1\le\sigma(2h-1-2c^*)\le2N-1`$. Replacing $c$ by $`\lambda c^*`$ changes $x$ by at most $(2M-1)\lambda$. Thus
```math
 \lambda\le x\lt4NM\lambda .
```
The grid includes some $`x/2\lt 2^q\lambda\le x`$. Hence $`3|x-2^q\lambda|\le x+2^q\lambda`$. Each reflected product is at most $`9^{-(n+1)}`$ times the strictly positive original. This leaf is high, contradicting the guarantee.

For a reflected or unreflected linear factor the two signed coefficients are $`2^q+2M\sigma(2h-1)`$ and $`-4M\sigma`$ with the appropriate orientation. Use a field of $`n+a+4`$ bits to count copies for either the reference or the interval trial, preserving the zero-tail rule. These coefficients have polynomial bit length in $n$ and the number of factors is $`2n(n+1)(n+3+a)`$. Both changes cost only powers of $n$ in (15), absorbed by its strict slack. No value of $v$ or $\lambda$ is read as advice.

For a fixed reference of four, repeat the blocks $`v=(1,0,1,0)`$ and $`m=(5,0,3,0)`$. Every left error is at most one, while even the nearest coordinatewise multiples of four cost total absolute error $N/2$. This distinguishes the count conditions for that reference. At exact normalized error one half, $`h=1`$, $`c^*=0`$, $`\lambda=2`$, $`c=1`$ give a zero score input to the turn. This limits the strict-sign argument.

## Coverage

[Finite checks](left_counts.py) passed on 1,580 four-label instances, 13 alternating examples and the tie. Run `python3 -B left_counts.py` here. I also replayed the completed DECIDE controls and all 20 printed declarations in the three pinned Lean files at trust zero. The new interval application and clock costs are hand arguments, with prior exposure. Independent verification and priority remain open. The [easy controls](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md) still apply. The longer field is part of the external word, and the record defect choice has only polynomially many locations. These specific sources permit direct block enumeration in $`2^{O(N)}`$. No unrestricted decision consequence follows.

## Verification correction on 28 December 2026

The [earlier supervisor count](https://github.com/amcnamara/research-complexity/blob/9e811468b602c933f53b656b03610367e8708b39/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/left-counts.md#coverage) counted only lines reporting axiom dependencies. The [pinned final ticket](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/checks.md#verification-and-next-decision) correctly reports 20 printed declarations. The replay with Lean 4.19.0 at trust zero and warnings as errors gave eight in `Records.lean`, eight in `Descent.lean` and four in `Weights.lean`. `EntryDescent.single` uses no axioms, accounting for the earlier count of 19. All nine evidence files and the result matched live main at `9e811468b602c933f53b656b03610367e8708b39`. The ticket was published before cutoff.

For [the existing sign calculation (5)](https://github.com/amcnamara/research-complexity/blob/b5366dcbb3933287afe4a261b595274ab2e9790a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-entries/records.md#encoding-a-signed-sum) I also replayed the two tags against [a reduced capped machine](entry_replay.py). Run `python3 -B entry_replay.py` here. Each of eight choice strings has one valid record among 4,096. The examples include two return values, a nonhalting path stopped at the cap, malformed output, early halt, last-tick acceptance and failures on work, choice or motion limits. Of 32,768 records, 32,560 exposed multiple defective pieces. These still yielded just two external words each. The 24 signed endpoint comparisons passed. This tests clipping and counting on a small state space. The full literal simulation, physical resource bounds and promise argument remain hand proofs.

The linked reviews of entry generation, descent, the mean condition and the interval variant were parked at cutoff. This exposed supervisor replay supplies no independent verdict. Generation with only the time bound and the unrestricted decision question remain open.
