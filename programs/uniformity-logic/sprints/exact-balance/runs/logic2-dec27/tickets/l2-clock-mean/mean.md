# A vanishing shell mean at the exact image

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · Conditional comparison · [Finite checks](mean.py) · [Proof fragments](Cells.lean)

**Result.** The graph condition [(22)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/control.md#starting-with-just-vanishing-mean) is equivalent to [density-zero promised errors separately for each fixed table](https://github.com/amcnamara/research-complexity/blob/6e7758e8e8a01d43742b74119aae7b375d76f1fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/transfer.md#statements). Even with the maximum prefix loss inside the shell average, a consistent sequence with exact short histories suffices. No rate, joint onset or restriction to a subclass of the fixed tables occurs in this equivalence. It concerns existence of procedures. The argument also identifies the distinct pointwise version without a rate.

## Objects and statements

Assume the [exact image](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#transfer-to-one-graph-size) for the fixed sentence under the [reviewed layout and its compiler premise](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). At a positive size $n$ the bit $B(n)$ records existence of one simple undirected graph of maximum degree three with exactly half of its singleton markings successful. Set $B(0)=0$. The only possible successes are at

```math
 S(i)=2c(2i+4+(i+2)^d)^2,\qquad i\ge1,\qquad p=2d,\qquad \rho=1/(2p)
```

for the original positive integer constants $c,d$. For the numeral $1y$ of $i$, success is exactly the [literal CLOCK test](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) on $`y=P(e)P(x)1^a`$, where $`P(w)=1^{|w|}0w`$. Bad frames reject. At table width $k$, word length $r$ and deadline $`H=2^a`$ we have

```math
 2^\ell\le i\lt 2^{\ell+1},\qquad \ell=2k+2r+a+2,\qquad a,r\ge0 .
```

Accept if some legal path reaches the halt from time zero through tick $H$, inclusive. Each joint row takes one tick. All tapes start at zero and no head may cross left of zero, even on that last row. Count each word once. Write $`A_e(r,a)`$ for this number. More generally $`A_e(r,a;l)`$ counts successes among the first $l$ words in increasing binary order, with leading zeros retained.

On $`1^X`$ a deterministic polynomial batch writes one binary integer for every $`0\le t\lt X`$, with no other input or outputs. Set $`C(t)=\sum_{n=1}^t B(n)`$, $`E_h(t)=|\widehat C_{2^h}(t)-C(t)|`$. For positive integer $h$ set

```math
 z_h^1=\sqrt h\,2^{-\rho h-h}\sum_{0\le t\lt2^h} E_h(t),\qquad
 z_h^\infty=\sqrt h\,2^{-\rho h}\max_{0\le t\lt2^h} E_h(t).
```

Write $`I_M=[M,2M)\cap\mathbb Z`$ for dyadic $M$. Take all shell limits through powers of two. Consider the following existence claims.

1. A batch has $`M^{-1}\sum_{h\in I_M} z_h^1\to0`$.
2. A bit procedure on $`1^r,e`$ has upper natural density zero of promised errors for each fixed valid $e$. Use $`H_0(r)=16\cdot 2^{\lceil\log_2(r+1)\rceil}`$. If the fraction $`p_e(r)=2^{-r}A_e(r,\log_2 H_0(r))`$ is at most $1/3$ require zero, if at least $2/3$ require one. The open middle is free.
3. One procedure on $`1^r,e,a`$ writes a bit for each word, estimating all word cuts by their cumulative sums $`\widehat A_e(r,a;l)`$. For each fixed valid $e$ and every fixed $`0\lt C_0\lt\infty`$, with empty maximum zero,

```math
 d_{e,r,a}=2^{-r}\max_{0\le l\le2^r}
 |\widehat A_e(r,a;l)-A_e(r,a;l)|,\qquad
 \frac1N\sum_{r\in I_N}\ \max_{2^a\le C_0(r+1)}d_{e,r,a}\ \longrightarrow\ 0 .
 \qquad (1)
```

4. A batch has $`M^{-1}\sum_{h\in I_M} z_h^\infty\to0`$. It outputs the cumulative sums of **one** bit sequence at all horizons, supported on syntactically valid frames at $S(i)$, exactly correct when $`(k+1)2^a\le\ell`$.

Statements 2 and 3 use total deterministic time $`2^{O(r+1)}`$ with one exponent across all descriptions, lengths, auxiliary parameters, input access and output. Use separators after unary length and bounded field scans with defaults. No ratio bound is given. The exponent can change by a fixed constant between reductions. Upper density zero in 2 is equivalent to $o(N)$ errors on each $I_N$ by prefix counting and geometric summation. Likewise, a nonnegative sequence with vanishing shell mean sums to $o(M)$ through $CM$ for each fixed $`C\gt0`$. Bound the finite head separately and the remaining dyadic sums by an arbitrarily small constant times their lengths, including the full last shell.

## From 1 to 2 by two fixed bins

For $`N=2^j`$ and $`r\in I_N`$, $`N\lt r+1\le 2N`$. Thus the source exponent is $`a=j+5`$ and $`H=32N`$ throughout. Apply [DECIDE's two delays](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/isolate.md#isolating-the-data-length), [reviewed here](https://github.com/amcnamara/research-complexity/blob/f67b12d915052c72e02ae0dbf7533de7eb340e11/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-census/review.md), with $`z=4,\ b=2,\ D=4,\ q=16`$. On $s$-bit words the two fixed tables $`v_-,v_+`$ map every original success time $t$ to

```math
 \max\{g(s+1)+t,4t\},\qquad g=48,\ 128
```

respectively. The [paid scan](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/isolate.md#a-table-with-a-delayed-start-and-an-exact-final-time) restores the input, crediting a unit simulation for each three ticks of preparation with the residue absorbed by the first slower row. Initial success uses the final preparation tick. The simulated accepting row finishes without a cleanup tick.

For each sign take the actual width $K$ of that table $v$ and

```math
 \ell=2K+2r+a+4,\qquad
 T_v(\ell)=\sum_{2K+2s+b'+2=\ell} A_v(s,b') .
```

The sum uses nonnegative $s,b'$. At $s=r$ the deadline is $`4H=128N`$. The longer preparation exceeds it and the shorter plus $H$ fits even at $`r=2N-1`$. A final success at $H$ survives, one at $H+1$ fails. Shorter lengths have deadline at least $16H$, and both tests pass exactly the times fitting the fourfold clock since $`128(s+1)\le 8H`$. Longer active lengths have deadline at most $H$ and even the shorter preparation exceeds it. Taking existence over legal paths gives

```math
 T_{v_-}(\ell_-)-T_{v_+}(\ell_+)=A_e(r,a).
 \qquad (2)
```

Use [mixed windows (14)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#two-pairs-of-windows). With $`J=2^\ell`$ take $`h=p\ell+h_0`$ where a fixed nonnegative integer $`h_0`$ ensures $`X=2^h\gt S(3J)`$. The bin starting with $`1P(v)`$ is $`[A,A+F)`$ for $`F=2^{\ell-2K-1}`$. Read at $`S(A)+s`$ and $`S(A+F)+s`$ for $`0\le s\lt Q=FJ^{p-1}/4`$. The first quarter is invalid because the next bits 00 specify an empty word and then a bad suffix. The adjacent bin replaces the terminal zero of $v$ by one and is invalid throughout. Gaps between consecutive image sizes in the band are at least $`J^{p-1}`$ by positivity of the polynomial coefficients. Thus the two windows are disjoint, the left always precedes every success in the bin and the right has counted them all, including at the last offset. This uses actual prefix values also off the image. The average of right minus left estimates $`T_v(\ell)`$ with absolute error, divided by $`2^r`$, at most

```math
 \frac{X}{Q}\frac{2^{\rho h-r}}{\sqrt h}\,z_h^1
 =2^{\,3K+5+h_0+\rho h_0}\sqrt{H/h}\ z_h^1 .
 \qquad (3)
```

The multiplier is bounded for each fixed $v$. No cancellation is used. The maps $`r\mapsto h_\pm`$ are strictly increasing for each sign, gaining $2p$ within a block and $3p$ from its last length to the next first. The two signs may collide with each other. Their separate sums over $I_N$ are each $o(N)$ by 1 since all queried exponents are $O_e(N)$. A mistake after subtracting and comparing the normalized estimate with half costs at least $1/6$ in summed normalized absolute errors. This proves 2.

Bound the description scan and each fixed compilation by $r+1$ bits or steps plus delimiters, and default at zero length or on failure. Require $`h\le8p(r+1)+h_0`$. For fixed $e$ these guards eventually pass. Both unary inputs, two complete batch runs and reads, arithmetic even on outputs of length polynomial in $X$ and the final comparison fit the common exponential clock.

## From 2 to 3 by nested integer intervals

First use the exact short rule of 4 whenever it applies and $`k\le r+1`$. This is affordable here since then $`2^a\le\ell=2k+2r+a+2`$ forces $`a=O(\log(r+2))`$. For fixed $e$ all sufficiently small ratios are covered. On the remaining terms in (1),

```math
  \ell/(k+1)\lt H\le C_0(r+1),\qquad a=j+u,\quad N=2^j .
```

For fixed $e,C_0$ only finitely many integer offsets $u$ occur. The procedure computes $u$ from its input. There is no enumeration up to an unknown bound.

At depth $g\ge1$ take $`q=2^{2g+2}`$. For each of the $`2^g`$ prefixes $w$ of length $g$ estimate the fraction $P_w$ of **all** words which start with $w$ and succeed by tick $`2^{j+u}`$. Use the [sliding grids](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) for indices $`1\le i\lt q`$. For fixed $e,u,g,w,i$ this is a single fixed table at length

```math
 L=2r+M_q-1,\qquad M_q=2q^2.
```

Here are the clock details. From the seed length recover $r$ by subtracting a constant and halving, checking the format. For $`r\ge1`$ find the largest dyadic $`N\le r`$ by doubling from one with unary comparisons costing a geometric sum. Double $u$ times or halve $-u$ times as appropriate, rejecting if $`j+u\lt0`$. Produce exactly $`2^{j+u}`$ marks. On the last length before doubling $N$ this remains the old tally. Split the seed into an $r$-bit mask and a string of length $`r+M_q-1`$. Add the mask bitwise modulo two to each of the $`M_q`$ successive $r$-bit windows. For two different starts, a prescribed window difference determines one fresh later bit at every position after the free initial bits. Hence the difference is uniform and the independent mask makes the two words independent and uniform.

Choose $`iM_q/q`$ distinct indices and demand the prefix and a successful path on each selected word. Copies of equal words at different indices may qualify. Check the initial state and each legal transition including the last, rejecting on a missed deadline. Construction and verification take at most $`B(L+1)`$ joint ticks for an effective constant depending only on the fixed test, by a fixed number of scans and fixed-table simulations. Use the [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) with group size $`K\ge B`$. For a success at raw time $t$ the grouped bill is $`\max(8(L+1)+8s,16s)`$ with $`s=\lceil t/K\rceil`$. This fits $`H_0(L)`$ including at $`L+1=2^m`$. If $`L+1=2^m+1`$ the external deadline doubles, but no new success can enter because the internal tests are already stopped. The compiled description depends on no block index.

The empirical success fraction has variance at most $`1/(4M_q)`$. Thus $`P_w\le(i-1)/q`$ forces a low promise and $`P_w\ge(i+1)/q`$ forces a high one by Chebyshev with error at most $1/8$. With $d'$ the largest index returning one or zero by default, use the interval

```math
 [\max(0,d'-1),\min(q,d'+2)]/q .
```

Its width is at most $3/q$. Correct promised replies put the truth inside by the replies at $d'$ and $d'+1$ when present. This argument imposes no monotonicity inside the gap.

**One feasible tree.** Start with the full range of root counts. At each depth multiply all new intervals by $`2^r`$, intersect with the integer capacities $`[0,2^{r-g}]`$ and keep all earlier constraints. A parent count must equal the sum of its children. Propagate feasible integer intervals up by adding the child intervals and intersecting with the parent constraint. Every integer in the resulting range splits, since for child intervals $`[a,b],[c,d]`$ and parent total $t$ one can take $`\max(a,t-d)`$ on the left. Abort the entire new depth before any empty interval or incomplete test is retained. At the last feasible depth choose the least feasible root count, split deterministically downwards and fill each final cell from its left with that many ones. A depth-zero fallback gives zeros.

Fix any depth $g$. On $I_N$ each grid length map through this fixed depth is injective and eventually below $6N$. For each fixed offset and each of the finitely many tests, 2 therefore loses $o(N)$ lengths even if all errors concentrate on this progression. Off their union the true counts are feasible through depth $g$. Any subsequent feasible refinement keeps all those intervals. At every cut, complete cells cost at most $3/q$ apiece in normalized error and one partial cell costs at most its normalized capacity. Thus even for the maximum in (1) the error outside that union is at most

```math
 2^g\,3/q+2^{-g}=\tfrac74\,2^{-g}.
 \qquad (4)
```

Elsewhere it is at most one by capacity. First let $N$ and then $g$ tend to infinity. This proves (1) with no precision selected by the proof as input to the algorithm.

Use length first, with $r+1$ caps on both fields, including a unary deadline exponent, and polynomial validation after bounded scans. Default outside these caps or for $r=0$. Attempt depths in order only for $`g\le r`$ and $`M_q\le r+1`$, limiting each compilation to $r+1$ steps. Every fixed finite prefix eventually fits. There are polynomially many calls with $`L\le3r`$. Exact integer feasibility, full bit output and all tests cost $`2^{O(r+1)}`$. A separate full word per sample in the seed would put the grid size in the time exponent.

## From 3 to 4 by a summable tail

For every valid term in band $\ell$ first implement the exact short rule, regardless of width. With at most $k$ rows, list indexed histories padded by a stop symbol. The number per word is at most $`(k+1)^{2^a}\le2^\ell`$ in that regime. All joint checks, including initial acceptance and the final move, cost polynomial time in $\ell$ per list. Count the word once. For every other term use 3, including its defaults, to set bits on the ordered word positions. Give zero to all other indices and off-image sizes. Each bit now depends only on the band and address.

Set $`W_\ell=2^{\ell/2}/\sqrt\ell`$ for $`\ell\ge1`$. Use $`Y_\ell`$ for the worst absolute cumulative error **within** a band started at zero, including its final total, divided by $`W_\ell`$. Every cut intersects an initial segment of the words for each term. Hence the normalized cost of that term is at most $`2^r d_{e,r,a}/W_\ell`$. By [the capacity bound (20)](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/prefix.md#a-consistent-prefix-construction), any subset of residual terms at one literal with smallest deadline $`H_*`$ costs at most

```math
 \frac{\sum 2^r}{W_\ell}\le 2^{-k}\sqrt{\ell/H_*}\le 2^{-k}\sqrt{k+1}.
 \qquad (5)
```

Indeed there is one exponent per length, the largest length gives the smallest deadline and the population sum is at most twice the largest population. For the literal counts $`n_k`$ use $`\sum_k n_k 2^{-k}\sqrt{k+1}\lt\infty`$ from [the raw grammar estimate](https://github.com/amcnamara/research-complexity/blob/cd05a48079fd381b8d155aea9722578d464a61a5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-point/batch.md#charging-every-literal-spelling). At $`v=64/125`$ the triple mass $`v^3(1+v+v^2)/(1-v)^2`$ and the two state fields with one bit of row count $`v^3/(1-v)^2`$ are both below one. Summing ordered rows and unary headers at this $v\gt1/2$ gives the required slack. Duplicates are charged.

Given any positive tolerance, take a fixed width cutoff $K$ large enough to make the tail of (5) smaller than that tolerance **in every band**. For $`k\le K`$ discard in the estimate of cost all deadlines $`H\gt D\ell`$ at additional cost at most $`D^{-1/2}\sum_{k\le K}n_k2^{-k}`$, for any large fixed $D$. These cutoffs are analytical only. For the remaining residual terms and $`\ell\in I_M`$,

```math
 \ell/(K+1)\lt H\le D\ell,\qquad M/4\le r\lt M
```

eventually, since $`a=O_D(\log M)`$. In particular $`H\le8D(r+1)`$. For each $r$ there are only boundedly many possible exponents in this range, independently of $M$. Each triple occurs in just one band. For a fixed literal sum the errors from (1) on $`I_{M/4}`$ and $`I_{M/2}`$ with the fixed multiplier from (5) and this bounded multiplicity. They total $o(M)$. There are finitely many remaining literals. Let the two tail costs decrease to zero. We obtain $`\sum_{\ell\in I_M}Y_\ell=o(M)`$. In particular no logarithmic loss multiplies an unknown convergence rate.

At horizon $`2^h`$ only bands with $`p\ell\le h`$ can occur, since $`S(i)\ge i^p`$. Band zero is invalid. Charge every earlier total and the current partial cut by the triangle inequality. With delay $`m=h-p\ell\ge0`$, the multiplier of $`Y_\ell`$ is

```math
 \sqrt h\,2^{-\rho h}W_\ell
 =\sqrt{p+m/\ell}\,2^{-m/(2p)}
 \le (p+m)2^{-\lfloor m/(2p)\rfloor}.
 \qquad (6)
```

This series converges. Each band pays each delay at most once, so summing over $`h\in I_M`$ costs at most the series sum times $`\sum_{\ell\le2M/p}Y_\ell=o(M)`$. This includes prefix offsets from every earlier band. At arbitrary $X$ enumerate the relevant whole bands and truncate their bits at $X$. Time per band is $`2^{O(\ell+1)}`$ including literal scans and repeated bit calls, with $`\ell\le\log_2 X`$. Writing all $X$ cumulative counts takes $`O(X\log(X+1))`$ output bits. This is one polynomial. Statement 4 implies 1 directly.

## Two qualifications

* By [PRIOR's transfer](https://github.com/amcnamara/research-complexity/blob/6e7758e8e8a01d43742b74119aae7b375d76f1fb/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-promise/transfer.md#statements), one may also replace 2 by separate unary programs per table and per positive rational error tolerance, with upper promised-error density below that tolerance and cost $`b_{e,\epsilon}2^{C(r+1)}`$ for a common $C$. That direction uses their bounded refutations and Miller comparison. The direct equivalence above starts with one procedure.
* Replace the two shell averages by convergence at **each** $h$, (1) by convergence of the indicated maximum at **each** $r$, and density zero in 2 by finitely many promised mistakes for each fixed table. These versions are also equivalent. In (3) both errors now vanish pointwise. In (4) every fixed finite set of grids is eventually good at all lengths. After cutting off the two tails in (5) only boundedly many terms remain per band, so $`Y_\ell\to0`$. In (6) the finite band head has decaying multipliers and the rest costs at most the series sum times an arbitrarily small tail supremum. The reverse to the graph mean is immediate. This pointwise comparison involves no asserted decay rate.

## Checks and scope

[Cells.lean](Cells.lean) proves the integer tree recurrence for arbitrary finite trees including impossible children, the scaled cut bound, the target deadline comparison and an injective sum inequality for natural charges. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports `propext`, `Classical.choice` and `Quot.sound` for each displayed theorem. [mean.py](mean.py) checks 126,969 timing cases, 442,368 grouped bills, 16,384 horizon charges, 15,288 feasible and 28,452 infeasible small trees, 138,880 cuts with later grids unrestricted in the bound, and 10,764 mass sums. It tries arbitrary finer replies, including 480 failed refinements. The tests are finite arithmetic, with no source of accurate estimates assumed available for computation. The compilation, uniform algorithms, asymptotics and graph interpretation are hand arguments for review.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mean
python3 -B "$D/mean.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true "../$D/Cells.lean"
)
```
