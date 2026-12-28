# Fewer simultaneous readings for a nested stream

28 December 2026 · Supervisor deduction · [Realization](../../../../../OBLIGATIONS.md) · conditional candidate

**Decision.** Retain the [WIDTH comparison](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/result.md) with the stated tests on the laws. The original [single-pair proof](https://github.com/amcnamara/research-complexity/blob/d4dc55e9189157c4fcc1cdfb1a233eac31d968fc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/return.md) gives the square-root price. It retains a positive term at the earliest disputed index. That makes the leading difference exactly one, whereas its two unconditional bit means might coincide. The squared polynomial bounds the absolute tail by $1/8$. A common schedule only on genuine runs would leave the first disputed move unverified.

For the [unlabelled counter example](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md#a-fixed-table-with-a-forced-rejection) with the increment and decrement completed **before** each movement, I obtain a smaller sufficient level. The order on the short frames drops from $`N^{1/3}\log^{5/3}(4N)`$ to $`N^{1/3}\log^{4/3}(4N)`$. On padded frames, logarithmic level now suffices for
```math
 N=\Theta\left(\frac{(\log n)^3}{(\log\log n)^4}\right)
 \qquad (1)
```
independent unlabelled choices. The denominator exponent in the [previous window calculation](https://github.com/amcnamara/research-complexity/blob/f807f1cd2e645739cf6c96a957a3ddb99b654dc5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/return-window.md) was five. Neither calculation settles the unrestricted logarithmic level.

## What is assumed

Use the exact joint ordered named balls of the one-isolate square, prescribed winners, no inventory or public columns, on $`n=2cs^2`$ vertices. Keep the [setup, finite phase condition and synchronized literal passes](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md) under all indicated refinements. The stream has $N$ arbitrary binary slots in one block. Use a verified fixed sequence of outward moves, a guard turn, and the reverse moves, allowing stays. Write $`A_i`$ for the last departing write and $`B_i`$ for the first returning read, with $`0\le i\lt N`$. Use one common positive setup base. The probes below retain actual positive observations.

Specifically use the [joint list and moment calculation](https://github.com/amcnamara/research-complexity/blob/dafc532cd89e41a46a486db524d9a2dae0bf15f5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/blocks.md#moments-for-actual-payload-words). Given an external observation $E$, define $`D_i(w)`$ to be the difference between conditional probabilities of a copy of $w$ ending at $i$ on the two passes, both indexed in outward order. Either sign convention works if fixed. Positions too early for a copy contribute zero. We need
```math
 \sum_{i=0}^{N-1} i^\ell D_i(w)=0
 \qquad (0\le\ell\le m,\quad 1\le |w|\le p+1).
 \qquad (2)
```
This follows by carrying ordered windows and earlier starts with repetition through the two prefixes, first forward on departure, then backward on return. At a new end the earlier starts have conditional mass $i$ after every permitted refinement. At the turn the two sums agree. An ordered switch list between measured endpoints gives the payloads of a window. On withdrawal the arrival switch sees the new mark before any overwriting hold. Short comparisons identify the block and the moving mark. A temporary full time test identifies a disputed entry. The lists restrict on payloads and agree on overlaps. These are important hypotheses for using (2) after selecting more observations. The positive adjacency proof in [the earlier note](return-window.md) supplies another interface to (2).

Let $P$ be physical slot spacing and $W$ bound the whole buffer prefix. Put $`l_0=1+\lceil\log_2(W+2)\rceil`$. Let $F$ pay for setup, verification and constantly many full time and path tests as in [the pass budget](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md#cost-nesting). If $C$ pays for one retained bit probe at a specified index, the sufficient level for equality in joint support, truncated at $n$, is
```math
 O_e\big(F+P+(N\log(8N))^{1/3}l_0+C\log^2(8N)\big).
 \qquad (3)
```
One can always take $`C=O_e(1+\log n)`$ using a full indexed reading. The example below uses a cheaper probe. The constant depends on the fixed implementation. For bounded $N$ use the original pair proof.

## Conditioning on a sparse set of bits

Take $`2\le p\le N`$, $`h=\lfloor p/2\rfloor`$ and $`T=\lceil\log_2(8N)\rceil`$. Suppose a mismatch is possible. Take its **earliest possible** index $a$ over the base and fix a positive term giving that disagreement. Every pair at an earlier index agrees under every further affordable observation. Earlier window probabilities therefore coincide by inserting the two lists together and checking each alleged discrepancy separately.

If $`a\lt p`$, retain both initial words through $a$. Use (2) at degree zero with the first word $v$, subtracting the two equations for $0v$ and $1v$. Only initial occurrences remain, giving a difference of one, impossible. For $`a\ge p`$ retain both length-$`p+1`$ windows ending at $a$. They have a common prefix of length $p$. Choose an extension $w$ having no period between one and $h$. Such an extension exists by the [two-period argument](https://github.com/amcnamara/research-complexity/blob/dafc532cd89e41a46a486db524d9a2dae0bf15f5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/blocks.md#keeping-the-first-mismatch). Indeed periods $d,f$ on opposite extensions would force the two end letters to equal the common letter at index $`p-d-f`$. Orient (2) so $`D_a(w)=1`$.

Partition the next $Th$ possible offsets on each pass into $T$ intervals $`jh\lt t\le(j+1)h`$, numbered from $j=0$. Clip them at $`a+t=N-1`$. Treat the passes separately, carrying the same growing observation. A candidate is an offset in the current interval where a copy can still occur with positive mass on that pass.

Use the column choice from [Vishkin, Deterministic Sampling, §3, Step 2, p. 29](https://users.umiacs.umd.edu/~vishkin/TEACHING/ENEE651S18/SLIDES/V91DeterministicSampling.pdf#page=8). When at least two candidates remain, the extreme placements disagree at some index in their overlap. Otherwise their separation would be a period at most $h$. Every intermediate placement covers that index. Pick the bit prescribed there by the smaller nonempty group of candidates, breaking ties arbitrarily.

**Why this can be conditioned on.** A candidate in the chosen group has a positive copy term. Insert the specified bit probe into it by the conditional unit rule. Every resulting term has the prescribed bit by agreement with the indexed record. Select one positive term and project away the copy test, keeping the old observation and the probe. The result is positive. Any candidate prescribing the other bit is now impossible, since a positive copy against the retained probe would fail that same comparison. Additional restrictions can remove more candidates, including the last one in a previously treated interval. They cannot restore an excluded one.

After at most $`2T\lceil\log_2(h+1)\rceil`$ retained probes there is a single positive observation $E$ with at most one possible offset per pass per interval. There is no need for a joint reading of all candidate windows, a uniform lower bound on the positive probability of $E$, or an efficient way of locating it. This use of the minority choice relies on support and restriction. It does not identify a match in an arbitrary specified text.

## Suppressing the remaining offsets

Let $Z$ be the union of the remaining possible positive offsets through $Th$. Define
```math
 G(t)=\prod_{z\in Z}(1-t/z),\qquad R=\left\lceil 2\sqrt{N/(hT)}\right\rceil,\qquad
 K_R(X)=\frac{1-T_R(X)}{1-X}.
```
Here $`T_R`$ is the Chebyshev polynomial of the first kind. The [quotient calculation](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/Return.lean) gives degree at most $R-1$, value $`R^2`$ at one and modulus at most $N/t$ at $`1-2t/N`$ for $`1\le t\le N`$. Use in (2) the polynomial
```math
 Q(t)=G(t)\left(\frac{K_R(1-2t/N)}{R^2}\right)^{4T},
 \qquad t=i-a,\qquad m=2T+4T(R-1).
 \qquad (4)
```
It has degree at most $m$ and value one at zero. Up through $Th$ each later contribution vanishes by a root or by support, even when the opposite pass can match just one step later.

For $`Th\lt t\le N`$ write $`x=hT/t\in(0,1)`$. Bound $`|G(t)|x^{2T}`$ by assigning two factors to each interval, filling missing factors by ones before multiplying each factor by $x$. In interval zero each scaled factor is at most $N$. In interval $`1\le j\lt T`$ each is at most $T/j$, since $`z\gt jh`$. Now
```math
 \prod_{j=1}^{T-1}\frac Tj
 \le\prod_{j=1}^{T-1}\frac{T+j}{j}
 =\binom{2T-1}{T-1}\le 4^T .
```
Thus $`|G(t)|x^{2T}\le N^2 16^T`$. The normalized quotient in (4) has modulus at most $`N/(R^2t)\le x/4`$. Consequently
```math
 |Q(t)|\le N^2\,16^{-T}x^{2T},\qquad
 \sum_{Th\lt t\le N}|Q(t)|\le N^3\,16^{-T}\lt 1 .
```
Since all coefficients have absolute value at most one and those before $a$ vanish, the sum in (2) against (4) cannot be zero. The crucial saving comes from the product of the interval numbers in the denominator. Bounding every linear factor by $N$ throughout would lose it.

Set $`p=\min\{N,\lceil(NT)^{1/3}\rceil\}`$. Then $`m\le2T+8\sqrt{NT/h}=O(p)`$. The two initial lists, temporary copy tests, counters, disputed bit and moment proof use $`O_e(F+P+(p+m+1)l_0)`$ names under the retained probes. The full measurement to test one probe's agreement can be discarded each time. Include the retained probes also at the larger conditioning limit for the lengths, pass tests and preparation. Those multipliers are fixed. This proves (3), using the full graph directly if the level reaches $n$.

## Counter readings for the padded example

Use the explicit version of the [sampled-parity stream](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md#a-fixed-table-with-a-forced-rejection) with $`N=2^r`$. Use the [two modes](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#arbitrary-unlabelled-bits) and the same fixed simulated horizon formula, increasing its fixed constant if necessary. Specify unit stream moves **after** a complete carry-independent sweep with the stream head held. Keep the counter digits unchanged at each moving switch. On outward departure from index $i$ the digits show $`i+1\bmod N`$. On return arrival at index $i$ they show $i$, by decrement before each left move starting from zero on the guard. Holds can include the first read at arrival's destination. At a switch of arrival the data bit is the one copied into the destination before that next access. The two counter conventions each use zero once. This is a convention on the inner table. There is no additional stream letter or new graph observation.

Retain full endpoint times bounding exactly the moving switches of each pass. This costs constantly many readings in $F$. To probe an index retain the [short switch observation](https://github.com/amcnamara/research-complexity/blob/dafc532cd89e41a46a486db524d9a2dae0bf15f5/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/blocks.md#paying-for-a-list) in the indicated interval. Use the old mark missing the new flag on departure and the new mark missing the old flag on arrival, so stays are excluded. Require the [sorted list of nonblank counter starts](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md#short-counter-and-the-absence-of-earlier-exits) in that same row on the designated live buffer, with its delimiters and the indicated digits.

Partition this sum by inserting the full time of the one disputed representative. Its position between measured endpoints keeps it inside the measured range. At each time the sorted counter list has mass one and its symbols are determined, including under further conditioning. The actual stream mover, mark and bounded symbol test have unit mass there when a move is scheduled. Exactly one moving time of this pass qualifies. Thus the restricted sum has conditional mass one. A term disagreeing with the indexed bit would retain that disagreement on inserting its full time and the actual record, contradicting the switch and first-read tests. These temporary measurements can be used on one term at a time. We may therefore take $`C=O_e((r+1)l_0)`$ here. Merely knowing that the true computation has a counter would be insufficient without the sorted-list property on the laws.

On the short frames $`b=\Theta(r)`$. Both these and the padded frames below have $`l_0=O(r+1)`$. The additional probe charge is $`O_e((r+1)^4)`$, dominated asymptotically by $`(NT)^{1/3}l_0`$ on these examples. Take
```math
 u=\lceil(r+1)^{4/3}\rceil\,2^{\lceil r/3\rceil}
```
unused zeros after the separator. Now the frame length $b$, the bit length of the guess $j$, and $`\log n`$ are all of order $`(r+1)^{4/3}2^{r/3}`$. This gives (1) at level $`O_e(1+\log n)`$ including $`P=b+O_e(1)`$ and $`F=O_e(1+\log n+b+(r+1)l_0)`$. Keep multiples of three for $r$. The ratio of successive $`\log j`$ tends to two and the horizon $H$ has $`H^6=o(j)`$. The [record-denominator argument](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#phase-and-decision-costs) at threshold $`j^{9/4}`$ gives infinitely many sides passing the finite phase test in either mode. The [three-record argument](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#how-many-records-are-charged) then applies for existence. It uses the deterministic counter and input checks before omitting their edges.

## Limits and checks

The modes are easy to decide by parsing and cancellation of parity. The small-multiple obstruction on short frames still leaves a gap to sufficiency. This result is about simultaneous observations on these laws. It gives no cost bound for representing them and no lower bound for an arbitrary algorithm on graph sizes.

I checked that the first proof is unchanged at the [final owner revision](https://github.com/amcnamara/research-complexity/blob/9ebf46530b5deb376c14890e4ae2044175705380/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/checks.md). The owner controls and earlier window replay passed. [ReturnProbes.lean](ReturnProbes.lean) checks the common conflicting coordinate, minority size, number of halvings, scaled factor and tail inequality. These and the five parent quotient and separation declarations passed with Lean 4.19.0, trust zero, warnings as errors. [return_probes.py](return_probes.py) checks 212,452 candidate sets, 6,048 conditioning cases with 3,292 splits, 12,154 exact tail terms in 45 sums and 4,092 movement switches including 20 zero-counter readings. Run `python3 -B return_probes.py` here. The controls use small genuine supports and arithmetic models. The conditional transfer, switch observations, growth rates and graph consequence remain hand arguments. Independent review of the extension and priority remain open.
