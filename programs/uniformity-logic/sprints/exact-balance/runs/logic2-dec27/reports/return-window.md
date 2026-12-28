# Comparing return bits by windows ending at the first discrepancy

28 December 2026 · Supervisor deduction · [Realization](../../../../../OBLIGATIONS.md) · conditional candidate

**Claim.** Consider the unlabelled two-pass stream of [WIDTH](https://github.com/amcnamara/research-complexity/blob/fddd2beb343825234b5d5d937afa040ec0048549/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/return.md#experiment), with the aligned slots of [the scan verification](https://github.com/amcnamara/research-complexity/blob/fddd2beb343825234b5d5d937afa040ec0048549/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md). Use the guard turn. The $N$ arbitrary binary payloads are written outwards and read in reverse. There is no index in those payloads. Assume the verified movement and live-slot properties on supported observations, indexed time and phase premises, and the short row comparisons below. Then every corresponding timed pair agrees in support at simultaneous level
```math
 O_e\left(F+P+\left(1+N^{1/3}\log^{2/3}(8N)\right)
                  (1+\log(W+2))\right),
 \qquad (1)
```
truncated at the number $n$ of graph vertices. Here $P$ is the physical slot width, $W\ge P$ bounds the whole buffer prefix, and $F$ pays for the common base, a constant number of full indexed readings, comparisons, setup and pass verification. Costs of checking the premises continue to apply under the external observations below. This sharpens the square-root term on this family. The unrestricted logarithmic question remains open.

**Inputs.** Keep the one-isolate ordered named balls, prescribed winners, hidden positions, no inventory. Use a single positive setup base. Use the [conditional prefix length and two-way slot transport](https://github.com/amcnamara/research-complexity/blob/d4dc55e9189157c4fcc1cdfb1a233eac31d968fc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/return.md#a-moving-prefix) under every allowed refinement. The active prefix is strictly before the simulated mark, excluding the initial delimiter. On departure a last slot is appended with the deposited bit. On return a last slot is withdrawn with the first read bit. Stays, unchanged bits between accesses, buffer changes and the terminal guard obey the referenced rules. All relevant starts are locally recognizable, with their bit readable in bounded additional cost, and all are within the prefix bound before selecting a block. Successive starts in the same block are $P$ physical steps apart. The procedure only addresses this layout. It does not deduce the movements of a disputed step from a promise on genuine histories.

## Positive tests of adjacency

The [signed gap test](https://github.com/amcnamara/research-complexity/blob/2adac5246197e1f180e33fe370b62f8585076bda/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/windows.md#one-gap) suffices for the earlier deterministic labels. Here we will **condition** on a suffix of arbitrary bits. The following direct test makes its endpoints genuine positive observations.

Use the [short strip comparison](https://github.com/amcnamara/research-complexity/blob/734a30a9675ee8f96cc607f7ca8f0f4215dab33a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/local.md#measuring-the-short-residue) in one common available direction on a row. Use at least four steps and modulus above $`12(W+1)`$, or the [full key](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#horizontal-comparisons) when its strip is shorter. We work at sufficiently large sides. For two ordered starts $x,y$ in a block, the positive residue difference $\Delta$ is the conditional sum of the selected strip digits on the half-open interval from $x$ to $y$. This holds under all affordable refinements. To see it, insert one intermediate cell at a time. On the short strip any such cell also lies in a segment of conditional length at most $W$ by the full comparison. Thus the same no-wrap argument applies to each of the subarcs. Ordered differences add on triples since two arcs of length less than half the modulus cannot wrap. Successive differences equal the selected digits. Reindexing the two ends of each step in the interval sum cancels the interior terms. One disputed comparison uses full strips.

Use the [segment recurrence](https://github.com/amcnamara/research-complexity/blob/fddd2beb343825234b5d5d937afa040ec0048549/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/interval.md#digit-totals-of-a-segment) with the left endpoint included. Explicitly let $`Z_j`$ sum in conditional expectation the digits at height $j$ over the same base interval. Take heights in increasing order even if the base is the upper endpoint. One $`Z_j`$ is $\Delta$. At each uncut strip step,
```math
 p_j Z_j-q_j Z_{j+1}=A_j(y)-A_j(x),\qquad
 (p_j,q_j)\in\{(2,1),(1,3)\},
 \qquad |A_j(y)-A_j(x)|\le3 .
```
Indeed transport the horizontal edge of one base cell through the strip, using commutation, and sum the digit equation. Right carries cancel the next left carries. The endpoints and multiplier word determine every $`Z_j`$, including in the reverse calculation. All these numbers therefore persist under refinement. If $S$ is the conditional length in physical steps, $`S\le Z_j\le6S`$.

For $`P\ge5`$, two starts are adjacent exactly when $`\min_j Z_j\lt2P`$. Insert the actual path of $P$ steps from $x$ to its next start. If this is $y$, then $S=P$ after this test, since immediate comparisons leave no room in that path. If it is earlier, add the next path as well. Its end is at or before $y$ and $S\ge2P$. Use the same endpoint strips in either test.

To see the strict inequality in the first case, five consecutive totals cannot all lie in $`[2P,6P]`$. Two successive doublings give at least $`8P-9\gt6P`$. Two divisions give at most $`(2P+4)/3\lt2P`$. The remaining four-step words alternate and include division, doubling, division. The last total in that triple is at most $`(4P+8)/3\lt2P`$. Thus on every extension the result of following the physical path is already decided by the two endpoint strips. For bounded $P\lt5$ use the path directly.

## Suffixes without a full time reading per symbol

For each prefix length $i$ attainable on one pass, the last $u\le i$ starts in order can be inserted at unit mass with their bits. Start at the mark and sum a predecessor using the adjacency test. Under each further conditioning the actual path to the left gives one predecessor and excludes any second. It remains in the stream whenever a predecessor is due. Indeed, if the delimiter intervened early, the retained chain would exhaust the prefix by immediacy, contradicting its conditional length $i$. Repeat this operation $u$ times. One path suffices as a temporary check at each use. The retained starts and short strips, with the common measured row and mark, constitute an actual joint reading. No product of signed expressions is conditioned upon.

Read the outward pass forwards from empty to the turn and the returning pass **backwards** from empty to the same turn. Let $`A_i,B_i`$ denote the corresponding timed bits, indexed from zero. Write $`U_i^A(u),U_i^B(u)`$ for the two suffix readings of length $u$ just after index $i$ joins the respective prefix in these orientations.

For either orientation and a single coordinate $j$ of the suffix, the indicated bit agrees in support with its timed record at $`i-u+1+j`$. For the newly joined last bit this is the validated marked read or write. An earlier bit is the corresponding bit of the shorter suffix before this append. Insert both measured rows and transfer the shortened suffix by the inverse slot incidences and preserved order. A surviving start keeps its bit. At each stationary physical step the entire tested suffix transfers. Induct on steps, retaining the single disputed timed record. A positive violating pair at a later step would restrict after transport to one at the preceding step. The current pair of rows is discarded in this implication. This proof needs the identities with the retained dispute and the two temporary suffixes, without accumulating earlier measurements.

Consequently a joint observation of two suffixes can be tested against any one coordinate of each by inserting two timed records. To rule out disagreement anywhere choose one disputed coordinate in that joint observation. No common sampled word on all indices is assumed.

## Conditional moments of arbitrary windows

For a fixed external reading $E$ in budget, a binary word $v$ of length $u$ and $`0\le l\le m`$, the two evaluations of the turn satisfy
```math
 \sum_{i=u-1}^{N-1} i^l
 \big(\Pr(U_i^A(u)=v\mid E)-\Pr(U_i^B(u)=v\mid E)\big)=0 .
 \qquad (2)
```
Take $`0^0=1`$. This extends the single-pivot sum to windows with every payload tested.

At a measured row sum over $u$ consecutive starts in the prefix spelling $v$ and over $l$ arbitrary earlier starts strictly before the last of these $u$ starts. The $l$ choices are ordered with replacement and may coincide with other observed starts. Read a repeated name only once. Transport all starts by one step across a pair of measured rows. Old windows and their counters cancel by the two orders of reindexing. An added last element cannot be a counter for a surviving window. The new contribution is exactly the boundary suffix test after the append. Given that reading, the earlier starts have conditional mass $i$ under every further permitted choice. Summing out counters successively gives $`i^l`$. If fewer than $u$ starts are present, no such window can occur by the conditional length bound. Start both sums at zero and use the same turn, including transport through a stationary guard if necessary. This proves (2). The polynomial will be evaluated on the actual schedule indices in this identity.

## The gap on one side

Assume a disagreement has positive mass. Take the first possible index $a$ over the fixed base. Fix a positive term of the two differing timed records. For $i\lt a$, joint suffixes ending there agree on every coordinate under every affordable refinement by the two-record test. First suppose $a\lt p$, for a window parameter $`1\le p\le N`$. In (2) with $l=0$, subtract the totals for $0v$ and $1v$ from the total for $v$ of length $a+1$. The suffix readings restrict on the common last starts, so this isolates the initial word on each pass. Their conditional distributions must coincide. Their last bits are forced to differ. Lengths beyond $N$ simply have zero total.

Otherwise retain both suffixes of length $p+1$ ending at $a$ in a common positive term. Their first $p$ bits constitute a common word $X$ by minimality of $a$. The last bits are opposite. Keep this whole observation as $E$.

A period $t$ of $X$ means $`X_j=X_{j+t}`$ whenever both indices exist. All positive periods at most $p/2$ prescribe the same continuation bit $`X_{p-t}`$. For periods $r,t$ compare both prescribed bits to $`X_{p-r-t}`$. Choose this bit $c$ if such a period exists, and choose either bit otherwise. Orient the two suffixes so that side A ends in $c$. Use $v=Xc$.

On side B no occurrence of $v$ can end at $a+t$ for $`1\le t\le p/2`$. The two occurrences of $X$ would force period $t$ and the actual bit at $a$ to be $`X_{p-t}=c`$. This overlap is valid in the laws. If a common index disagreed, insert its timed reading against both suffixes to exclude that joint outcome. The argument uses **only a gap on side B**. The window may occur frequently on side A. Extending the window to the right can destroy cancellation before its endpoint. For instance $00001$ and $00010$ first differ at index three, but $0001$ already ends there on the second word and one step later on the first.

## Polynomial and costs

Put
```math
 D=\left\lceil\sqrt{N/p}\log(8N)\right\rceil,\qquad
 Q(t)=\left(\frac{T_D(1+(p-2t)/N)}{T_D(1+p/N)}\right)^2 ,
```
using natural logarithm and the Chebyshev polynomial of the first kind. Then $`Q(0)=1`$ and $Q$ is nonnegative. At $`p/2\le t\le N`$ the numerator before squaring has modulus at most one. For $x=p/N$, use
```math
 T_D(1+x)\ge\tfrac12(1+\sqrt{2x})^D
 \ge\tfrac12\exp(D\sqrt{x}/2)\ge\tfrac12\sqrt{8N}.
```
The first bound follows from the two reciprocal roots of the Chebyshev recurrence, the second from $`\log(1+y)\ge y/2`$ for $`0\le y\le1`$ applied at $`y=\sqrt x`$. Hence $`Q(t)\le1/(2N)`$ on that tail.

Apply (2) with degree through $m=2D$ to $`Q(i-a)`$. Earlier terms cancel. Index $a$ gives one and all following terms through shift $p/2$ are nonnegative. The remaining terms sum to at least $-1/2$. This contradicts zero. With
```math
 p=\min\{N,\lceil N^{1/3}\log^{2/3}(8N)\rceil\},
```
both $p$ and $m$ have the asserted order. Rounding the logarithm up to a binary bit count also works.

In simultaneous names the retained suffixes, a pair being transported, their counters and another disputed pair of suffixes use a constant multiple of $p+m+1$ starts, each with one short strip and bounded local fields. Add the cost of a constant number of full readings for the retained timed pair, the current step, one disputed bit or overlap, and the conditional length calculation under the already selected names. Use one or two physical slot paths for a disputed adjacency, then discard them. These are fixed nested allowances. Each use of an induction hypothesis is on a restriction to its own suffixes and timed dispute. With the [pass allowances](https://github.com/amcnamara/research-complexity/blob/1ba42858e80f0a481cc2e2de35be4d3ff1f8e2f3/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/passes.md#cost-nesting) this gives (1). Even using full strips and full slot paths at every start gives the weaker cost $`O_e(F+(p+m+1)(P+\log n+1))`$.

## Example and limits

In [the unlabelled application](https://github.com/amcnamara/research-complexity/blob/fddd2beb343825234b5d5d937afa040ec0048549/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#arbitrary-unlabelled-bits) take $`N=2^r`$, the same horizon, and $`u=\lceil(r+1)^{5/3}\rceil 2^{\lceil r/3\rceil}`$ unused zeros. Now $`\log(W+2)=O(r+1)`$ and $`\log n=\Theta(u)`$. Thus (1) is logarithmic for streams of length
```math
 \Theta\left(\frac{(\log n)^3}{(\log\log n)^5}\right).
```
For the [phase subsequence](https://github.com/amcnamara/research-complexity/blob/fddd2beb343825234b5d5d937afa040ec0048549/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/streams.md#phase-and-decision-costs) use multiples of three instead of even $r$. Again $`\log j(r+3)/\log j(r)=2+o(1)`$ and $`H^6=o(j)`$, so the same record-denominator calculation applies. These modes are easy to recognize arithmetically. The pair result does not assert efficient representation of the laws. On the short frames the [small-multiple obstruction](https://github.com/amcnamara/research-complexity/blob/59e297356f1290eab9b491190ec56fb82690b78c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-return/splice.md) and the new upper bound leave a gap. The [deck examples](https://github.com/amcnamara/research-complexity/blob/f1afbf55d80f15f70402772cbee7da58327084cd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-read/decks.md) alone concern observations with less information.

[ReturnWindow.lean](ReturnWindow.lean) checks continuation consistency, overlap, the four-step gap calculation and the residual arithmetic at trust zero. [return_window.py](return_window.py) tests 43,692 shifts, 2,884 polynomial tail evaluations, 21,590 ordered word pairs and 156 physical widths. Run `python3 -B return_window.py` here. The underlying laws, reindexing and asymptotics remain hand arguments. Independent review and priority are open.
