# Paying before or after a pair of matching tags

**LAYOUT · [reuse](../../../../../../OBLIGATIONS.md) · candidate.** On the [supervisor's crossed square](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) the two terms of the proposed crossing bound have matching deterministic upper controls. Each machine starts blank, with no length, and decides exact MCSP on **every** table. On **every** generated $F$ and every matching tag pair $aa$, even outside the selected tag set, the following costs hold through halt.

| Fixed machine | Through the cut after $Fa$ | Remaining work on $Faa$ | Total time |
|---|---|---|---|
| Check $F$ early | $`O(N\sqrt S)`$ steps | One forward tag comparison in $m+O(1)$ steps | $`O(N\sqrt S)`$ |
| Copy first | One step per bit up to constant initialization | $O(NS)$ steps, $O(S)$ crossings per edge internal to the copy of $F$ | $O(NS)$ |

Neither machine can reject merely because the tags differ. On the specified square a separate promise algorithm takes linear time for both answers. The lower bound comparisons below depend on the supervisor's hand argument. The upper bounds do not use that lower bound.

## Model and sufficient test

Use the [sprint machine](../../../../SPRINT.md), one local head on a two-way work tape and a separate pausable forward input with permanent marker. Fixed finite alphabet and control, no extra signal, one decision. Fix a rational $`0\lt\mu\lt1/8`$ and use the exact thresholds and rounding

```math
\begin{aligned}
N&=2^n,\qquad S=\lfloor 2^{\mu n}\rfloor,\qquad L=\lfloor\log_2 S\rfloor,\qquad
q=2^{\lfloor L/2\rfloor-4},\\[0pt]
J&=\lceil\log_2 L\rceil,\qquad w=2^{3J},\qquad
m=w\lfloor 3SL/(4w)\rfloor.
\end{aligned}
```

For $`\mu=a_0/b_0`$, binary search for the largest $s$ with $`s^{b_0}\le2^{a_0n}`$. This and the remaining integer calculations cost $`\mathrm{poly}(n)`$. Write $j=\log_2 q$, so $`q=\Theta(\sqrt S)`$ and $`n=O_\mu(j)`$.

The prefix $F$ consists of the first $N-2m$ entries of $`U[x,p_u(x)]`$ in binary address order $`(u,x)`$. The low field has $j$ bits. The coefficients of $`p_u`$ are consecutive $j$-bit fields of $u$ with zero padding of the partial field. Use the fixed order and a polynomial basis over the binary field. Our machines can handle **all** irreducible moduli of degree $j$ without being told which is used, with either direction for the coefficient order. Let $G$ denote the set of all such prefixes over all seed choices.

The sufficient YES test is $`F\in G`$ and equality of the two tags. For completeness, the degree is bounded in terms of $`\mu`$ alone. Convolution, binary linear reduction and Horner evaluation therefore cost $`O_\mu(n^2)`$ gates. Store the seed by a selection tree costing $`3q^2+O(n)`$ with $`q^2\le S/256`$. For the two tags use **one** lookup after determining the interval and subtracting its start in $O(n)$ gates. Put $v=L-6J$. Decode the low $`\log_2 w`$ bits to indicators, precompute all subset ORs within groups of at most $v$, and for each of the $m/w$ high blocks OR one wire per group, mask and merge. This adds

```math
m/v+\lceil w/v\rceil 2^v+O(n+w+m/w)=(3/4+o(1))S
```

gates as in the [packed lookup](https://github.com/amcnamara/research-complexity/blob/312495a66ce7521d00505a29e55e4032f14eef98/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/base.md). The high indicators use a shared tree rounded up to at most twice as many leaves. Binary AND and OR, unary NOT, free inputs, output choice and fan-out suffice. The allowance includes two paid constants and works with free constants as well. Disable the shortcut below a fixed sufficiently large length. If the sufficient test fails, the preserved table permits exhaustive exact decision at the same threshold.

## Early check

Here the exponential parameters require an explicit bound on the setup and the failed predictions in [the length-free method](layout.md). In phase $r$ with addresses $`[2^{r-1},2^r)`$, reserve the last $`2m_r`$ entries for literal tags, with parameters indexed by the tentative dimension. Use literal recording for initial small phases. On the rest of the phase try candidate dimensions $z$ from $r$ up through $Br$ in order, where $B$ is a fixed integer greater than $`2/\mu`$. Within each dimension try all irreducible moduli and the fixed order choices. Generate the list as needed. If it runs out, record the remainder literally.

For each trial use the last observed bit per seed cell, initially zero. On a mistake record the bit literally, update the predictor and start another segment. Discard the trial on mistake $`q_z^2+1`$. Runs without mistakes are recorded by their interval, model and seed. A truthful trial has at most one mistake per cell. All attempted positions on a target input lie in the actual $F$, including the earlier phases. If $`n\le Br`$, the true trial could cover the rest by itself, so we never pass dimension $n$. If $`n\gt Br`$, all such phases contain at most $`2^{n/B+1}=O(q)`$ entries together. In either case $`q_z\le q`$ on the fast paths.

**Cost of a run of correct predictions.** A slot is one $x$ and a batch consists of $`q_z`$ chunks of $`q_z`$ bits. For each slot the index is binary linear in the high word. Materialize the predictions for the batch in that slot using [the affine rearrangement](batch.md). The slot also has room for the entire high counter and its binary coefficient matrix, since $`z=O_\mu(\log q_z)`$ and $`z^2=O_\mu(q_z)`$. The offset for the current batch is computed locally in $`\mathrm{poly}(z)=O_\mu(q_z^2)`$ time. Mark the prescribed final batch by comparison with a local copy of its index. Thus a batch takes $`O(q_z^3)`$ steps including construction and the forward and return sweeps. No global log traffic occurs inside this loop. On an interval of length $H$ the leading cost is $`O(Hq_z)`$ with at most two edge batches and one interrupted batch extra. Direct polynomial-size bookkeeping for those batches is charged below. For example skip the unused part of an edge batch by following the same sweep without comparing or advancing.

**Cost of checking the records.** At each potential end compute whether the recorded prefix belongs to the corresponding $G$. Use [paired affine counts](layout.md#checking-a-possible-end-without-unpacking) with required distance zero. In the following bounds suppress factors polynomial in $n$ only. One can use the following conservative accounting on the fast paths.

* There are $O(q)$ trials per phase up to polynomial factors, since the number of monic binary polynomials of degree $j$ is $q$. Enumerating them and testing divisibility by lower-degree monic polynomials costs at most $O(q^2)$ polynomial-length operations. A recorded segment uses $O(q^2)$ bits up to the same factors. There are $O(q^3)$ segments, including literal pieces for mistakes, earlier tags and uncovered early phases. Thus the total storage is $`O(q^5\mathrm{poly}(n))`$ cells.
* Test at most $O(q)$ current models against $O(q^3)$ pieces and at most $`q^2\cdot q^2`$ pairs of cells per piece. For each pair, the dyadic intervals and binary systems need only $`\mathrm{poly}(n)`$ bit operations locally. Keep running totals for one target model at a time. There are at most $`O(q^8\mathrm{poly}(n))`$ elementary operations outside the full streaming batches. This also covers initialization and interruption of $O(q^3)$ segments, each with at most $O(q^2)$ cells to copy, polynomial arithmetic per cell and $O(q^3)$ steps per extra batch up to polynomial factors.
* Even charging a full storage sweep per such operation gives $`O(q^{13}\mathrm{poly}(n))=o(N)`$, since $`13\mu/2\lt13/16`$. One may store all data sequentially with binary counters and marked cursors. Searching for an indexed field by a traveling counter adds only polynomial factors in $n$. The full streaming batches pay $O(Nq)$ **in total** since the intervals consume disjoint input.

Finish the test while holding the last symbol of the proposed prefix, counted as a literal. If the input continues after a tentative end, the literal tags and the lossless record are available at the next phase. Place the first tag along a row of $m$ cells and return to its start before advancing off its last symbol. On the second tag, read the stored bit, write the new one on a spare track, compare in control and move forward. End flags handle the marker. Equality and the successful prefix flag give acceptance there. The early pre-cut cost includes allocating, marking and rewinding this row. From the same cut every second tag gets one comparison scan, although a failed shortcut may then require expensive work.

## Deferred check and the price of crossing each old edge

Copy the input verbatim in consecutive cells until the marker. There is no counting or prediction before the marker. Mark the two ends. Count backwards with a traveling binary counter to recover $N$ and $n$, rejecting malformed lengths. Moving $O(n)$ bits and doing binary arithmetic per cell costs $`O(N\,\mathrm{poly}(n))`$ time and $`\mathrm{poly}(n)`$ crossings per edge. Separate the last two tags and compare by shuttling between marked cursors confined to that region. This costs $O(m^2)=o(N)$, and may cross tag edges $O(m)$ times. The per-edge bound in the table concerns the earlier data, not those tags.

**Select a candidate before the long comparison.** Keep lengthy preparatory computations strictly to the left of the raw copy. The following steps handle an unspecified field modulus.

1. Sample whole chunks with just one full coefficient varying and all other coefficients zero. Also sample those with just the constant coefficient varying, if different. Use both orders if needed. These $O(q)$ chunks lie entirely inside $F$. Each chosen $u$ has at most $j$ ones, so its chunk is at distance at least $`2^{n-j}-q`$ from the end, exceeding $2m$ eventually. For each chunk, locate it by a traveling counter and mark its start. Bring its bits back by $q$ individual round trips with marked cursors. This costs $`O(N(q\,\mathrm{poly}(n)+q^2))=O(NS)`$ steps and $O(S)$ traversals per data edge. No factor of $n$ is paid for each step of an individual shuttle.
2. For each modulus and order, these samples determine the entire candidate prediction. At $`x\ne0`$ varying a full coefficient at power $i$ multiplies it by $x^i$, a bijection. At $x=0$ only the constant coefficient matters. If partial, its samples cover all reachable values. Set unused bits arbitrarily. Even inconsistent samples give a candidate by using the stated samples for the corresponding slots. A true model gives exactly the true predictions.
3. While two candidates remain, determine whether they disagree anywhere in $F$ by testing pairs of cells with different contents for a nonempty intersection. Use the same dyadic binary systems as above. Find an actual address by fixing the bits in order, keeping a feasible choice. If none exists, merge the identical predictions. Otherwise read that raw bit by a traveling counter and eliminate the predictor that misses. At most $O(q)$ probes suffice. A true prediction, if present, survives up to equivalence. The local computation with at most $O(q)$ pairs of models compared and $O(q^4)$ pairs of cells per comparison fits the earlier $`O(q^{13}\mathrm{poly}(n))`$ bound with room to spare. The probes add $`O(Nq\,\mathrm{poly}(n))=o(NS)`$. One candidate remains. Its agreement at the probes is insufficient for acceptance.

**Verify against every data bit.** Set up a window of $q$ records, each of width $W=Cq$ for a fixed sufficiently large integer $C$. Record $x$ holds the chosen seed row, $x$, the field parameters, its own counter $u$ initially zero and scratch. Transfer the window from the auxiliary area by one shuttle per cell. Overlay it on the raw track beginning at the first data bit. At step $i=uq+x$ of the comparison, its left end is at raw address $i$ and record $x$ is marked active. Compare the bit there to the prediction from that record. Update that record's counter, mark the cyclic next record, and shift the whole window right by one. The invariant follows since each slot is selected once per chunk in order. The raw data survive.

A fixed number of sweeps suffices per bit outside the active record. A one-cell shift uses a carried symbol and an end flag. Keep the raw bit in control. Inside the active record use $`\mathrm{poly}(n)`$ steps for evaluation and $`O(q\,\mathrm{poly}(n))`$ steps to select the indexed seed bit by advancing a small counter along the row. The latter procedure crosses any one local edge at most $`\mathrm{poly}(n)`$ times, since the counter occupies $O(n)$ consecutive cells and moves forward one cell at a time, with one return sweep. All scratch stays within the width, using additional tracks. The total is $O(NS)$ time and $O(N)$ visited cells including preparation. The raw copy alone has $N$ retained symbols at the marker with a separate blank code. Symbol changes including shifts cost at most the step bound.

For a fixed data edge the window covers it for $O(qW)$ consecutive iterations at most. The expensive local part can touch it at most once in a chunk, since the intervals

```math
[uq+x+xW,\ uq+x+xW+W)
```

are disjoint as $x$ increases. Such chunks span at most $W+1$ chunk indices, as checked in [Window.lean](Window.lean). Thus ordinary sweeps contribute $O(qW)$ crossings per edge and extra local work contributes $`O(W\,\mathrm{poly}(n))=o(S)`$. Moving the next-slot flag and touching neighboring endpoints can use the ordinary sweeps. The final comparison requires no return to the preparation. Rejecting a candidate only invokes fallback. On every generated $Faa$ that is unnecessary.

## Comparison and scope

The [supervisor inequality](../../reports/2026-12-27-144842-crossings.md) would force $`\Omega(N\sqrt S)`$ total time on almost all draws even allowing an arbitrary prefix investment, since the clipped sum is at most the remaining motion. With a linear prefix cap it would force $`\Omega(NS)`$ late movement on the same class of draws. The two upper implementations therefore realize the two orders **if that lower bound is correct**. I have not independently reviewed its splicing proof. The late scan pays for moving the array on every shift. Neither upper control uses the set $D$ of mutually conflicting tags.

On the promise $`F\in G`$ from the specified source and $`a,b\in D`$, just compare tags. In phase $r$ skip the data portion with a binary countdown, then store, rewind and compare the last two blocks as above. Decrement with low bit at the fixed head home, paying for the trailing zeros and the return. Their sum over a countdown of length $K$ is at most $K$ by counting multiples of powers of two. Thus the time including preparation, skipped data, possible wrong end guesses and final comparison is $O(N)$ with no supplied length. The promise is needed to conclude NO from inequality. For example an all-zero generated prefix and the two constant but different tags still admit a small circuit by an address comparison. An independent set selected by counting is not a rejection certificate supplied to a full-domain machine.

**Replay.** Run `python3 -B tags.py` from this directory with [batch.py](batch.py) and [predict.py](predict.py) alongside it. [tags.py](tags.py) checked 20 small-field cases with ordinary and reversed orders and a partial coefficient, 16 distinguishing probes, 16 ties and 512 batches including truncations. A separate interval calculation checked 65,532 window positions, with 87,348 edge cases touched by the active computation. This checks index arithmetic. Physical transitions still require the hand argument. From the checkout root run

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout
here="$PWD/$d"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true "$here/Window.lean")
node graph/github_math.cjs "$d/tags.md"
```

Lean 4.19.0 checked `TapeWindow.one_per_chunk` and `TapeWindow.chunk_span` using `propext` and `Quot.sound`. The tape implementations, gate counts and time accounting remain hand arguments. The first missing implication for a fast exact decision throughout the crossed square is an effective full-domain reason to reject the particular unequal tags. The promise calculation gives no such reason. Priority and independent review are open.
