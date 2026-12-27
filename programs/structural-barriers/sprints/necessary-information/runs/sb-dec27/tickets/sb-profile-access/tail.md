# A live tail with and without a length guarantee

The [local records](local.md) report an XOR. One still needs the actual decision on rows where the XOR vanishes. Here is a quantitative obstruction if that lookup starts from a compact address. Even the **same named column** that changes on half the rows can exhibit it. The distinction between promised length and rejection at wrong lengths matters even when the tail is all zeros.

## One compact lookup

Set $`N=m/4=2^{a-2}`$. A fixed control with one local work head gets a public binary query $`(i,\beta)`$ for $`0\le i\lt N`$ and a bit $`\beta`$ in a small work window around the start. The question is whether $`F_i=\beta`$, for a prepared binary string $F$ of length $N$. The one-way input has $r$ zeros left, then the permanent marker. It can pause. Charge work moves through halt. Arbitrary common preparation is free. The control, state and work alphabet conventions are as in [the transfer](transfer.md). For the lower bounds allow query bits in a window of radius $`\sqrt N`$, in public form fixed independently of $F$, and arbitrary query-independent background everywhere. The starting location relative to the window and initial state are fixed across queries. For the upper bounds use ordinary binary digits at the origin.

There is **one sequence** of strings $F$ for which the following orders hold against every fixed control eventually. Optimize with sufficiently large fixed machine bounds. In either lower bound at least half of the $N$ *positive* queries require at least the stated order of moves. The upper bounds work on all queries and all strings.

| Contract | Optimal worst-case work moves |
| --- | --- |
| Promised $`0^r`$ for $`0\le r\le m`$ | $`\Theta\big(N(1+\log^+(N/(r+1)))\big)`$ |
| Accept exactly when the bit matches and the word is $`0^r`$, same range | $`\Theta(N\log N)`$ |

Here $`\log^+ x=\max(0,\log_2 x)`$. The exact lower bound needs only rejection at the other **unary** lengths. In particular, a full payload remaining can reduce this price to linear under the promise, while $`\Omega(ma)`$ persists for the exact test. The zero-tail case extends the [earlier compact replay comparison](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/replay.md#an-elementary-cut-bound).

**Upper bounds.** In the promised case let $B$ be the greatest power of two at most $`\min(N,r+1)`$ and write $`i=Bj+u`$, $`0\le u\lt B`$. In local scratch consume $`r-u`$ zeros using a binary countdown. This costs $`O(r+\mathrm{poly}(a))`$ with the marked highest one as in [the live lookup](local.md#building-and-reading-the-records). Carry only the block number $j$ and sign along a strip of $N$ answer bits in order. Mark block starts in preparation. Decrement the block number at boundaries and stop at the requested block. With sweeps to move the register one cell at a time this costs $`O(N(1+\log(N/B)))`$. Starting on the first bit of the block advance both heads once per remaining zero. The marker selects exactly offset $u$. For the exact test first check $`0^r`$ locally with the counter and read the whole index along the strip as a moving countdown. This costs $`O(N\log N)`$ including wrong lengths and nonzero inputs. Early rejection upon a fault is allowed.

## Two boundaries for fast positives

Take binary logs. For either contract fix $r$, a control of $Q$ states, a work alphabet of size $`g\ge2`$ and a preparation. Put
```math
 b=\left\lfloor\frac{N}{64\log g}\right\rfloor,\qquad
 T=\left\lfloor\frac{b(s+1)}{16}\right\rfloor .
```
The crossing budget $`s\ge0`$ will be specified separately. We include $`Q,g\le a`$ simultaneously. For large $a$ the query fits strictly inside radius $b$.

Suppose at least $`N/2`$ of the positive queries use at most $T$ moves on $`0^r`$. On each side of the origin choose one of the $b$ boundaries at distances $`b,\ldots,2b-1`$ to minimize total crossings by these fast positives. Their mean combined crossings at the two chosen boundaries is at most $`2T/b\le(s+1)/8`$. Thus at least $`7N/16`$ positive queries cross at most $s$ times in total.

Record these boundaries and the initial interior, including the query-independent tracks under the query window. This takes at most $`(4b+1)\log g+O(\log N)\le N/16+o(N)`$ bits. The control, initial state, parameters and choice of $r$ cost $`O(a^2\log a)=o(N)`$ bits. The output of each exterior description below lets a decoder recover a set of positive queries including **all** the positives with at most $s$ crossings, with no false positives. For each index try both signs. A recovered positive identifies $`F_i`$. Append one bit per remaining index in order, at most $`9N/16`$ bits. No list of fast indices is supplied.

Use the convention of writing before moving. Each exterior visit begins on its own boundary cell in a known state. Symbols in that exterior persist between visits. A halt on a crossing can be represented by a terminal state at the destination. The input position has no readout. Its current symbol and changes upon advances are all that a transition can observe.

## Exact length permits erasing the count

Set $`q=Q+2`$ and $`s=\lfloor\log N/(16\log(4q))\rfloor`$. Replace the unary input during decoding by a finite nondeterministic rule. It starts either on a zero or on the marker. A pause keeps the symbol. An advance from zero can preserve zero or reach the marker. The marker is permanent. A finite accepting history under this rule is realizable on **some** finite unary word. Count advances up to the transition to the marker, or add a final unexamined zero if no marker was encountered. Conversely every genuine accepting history is allowed. Since the actual machine rejects every other unary length, existence of such a history implies the required positive answer at the required length.

For each exterior record a bit for every possible list of up to $s$ visits, specifying whether the whole list can be realized from the common initial contents under this rule. A visit record contains entry state and input symbol, return state and input symbol or a terminal result. Include a final halt in the exterior. Feasibility concerns the entire list with its persistent tape. No compatibility across different lists is assumed. The two bit tables together use at most
```math
 2\sum_{j=0}^s(4q)^{2j}=o(N)
```
bits. Each visit has at most $`2Q(2Q+2)`$ records.

Determine whether a finite accepting history with at most $s$ crossings exists in the interior with these exterior choices. This is finite reachability on the interior contents, finite control, head position, current input symbol, accumulated visit lists and crossing budget. At return the outside supplies exactly the stipulated state and symbol. Check the final two lists against their feasibility bits. If successful, splice a witnessing history for each side into this interior history in chronological order. Symbols on each side have the required persistence, and the successive input symbols fit a **single** path of the rule because endpoints agree at every crossing. There is no independent reset of the input. This proves both exactness of a recovered answer and recovery of all the required positives. The decoder need only have a finite description of the exterior behavior. Preparing these bit tables effectively is unnecessary for the count.

Thus the descriptions including appended bits occupy at most $`(10/16)N+o(N)`$ bits. The movement threshold is $`\Omega_{Q,g}(N\log N)`$. The proof would fail under a length promise because an accepting history at another length need have no meaning at length $r$.

## Promised length needs only one transition to the marker

Write $`D=N/(r+1)`$. Choose a sufficiently large absolute constant $`D_0`$. Use $`s=0`$ if $`D\lt D_0`$, otherwise put
```math
 s=\left\lfloor\frac{\log D}{16\log q}\right\rfloor .
```
When $`s=0`$ keep the exact input cursor inside the decoder and stop before any crossing. No exterior data are needed. This already gives a linear threshold.

For $`s\ge1`$ use deterministic response tables. In a particular exterior the number of visits in any run with at most $s$ crossings is at most $s$. Index an entry by the sequence of states in which that side has been entered so far, including this visit. The total number of such sequences is at most $`2q^s`$ per side. For each store the following information.

1. Suppose the marker has not appeared through the previous visits and **infinite zeros** are supplied on this visit. Give the state at the next return, a halting answer or divergence, and the number of advances during the visit capped at $`r+1`$. For a nonreturning infinite history the capped number is the supremum of the capped counts on finite prefixes. The earlier visits on this side can be reconstructed on infinite zeros, since each ended before the marker. Until the marker appears the absolute input position does not affect the work symbols.
2. For each choice of the **first visit on this side that sees or reaches the marker**, including this one as a possibility, and each number $`0\le u\le r`$ of zeros left at entry to that visit, give the actual response for the current visit. Simulate earlier visits on zeros, the specified visit starting with $u$ zeros left, and later visits on the permanent marker. After the specified visit no counts are needed. The case $`u=0`$ covers a marker first reached in the interior or on the other side. Inconsistent keys may have dummy values.

The decoder tracks the actual remaining length. Before a side has reached the marker, if the remaining count is positive and the first table uses **strictly fewer** advances, take that response and subtract the advances. Otherwise that side is reaching the marker on this visit or starts there. Use the second table, including if the marker is reached on the very return transition. The new remaining count is zero. On future visits to this side use the same first-marker key with the longer entry history. These rules reconstruct each exterior response up to the crossing bound. A diverging response cannot lie on a genuine halting run. Stopping before an excess crossing or a repeated complete interior description is safe. Keep the remaining count, both entry histories, first-marker keys and crossing budget in this description.

The total exterior cost is bounded by an absolute constant times
```math
 q^s\big(\log(r+2)+\log q+s(r+1)\log q\big).
```
The first two terms with their prefactor are $`O(N^{1/16}\log N)=o(N)`$ uniformly. The last is $`O(ND^{-15/16}\log D)`$. Fix $`D_0`$ large enough that it costs at most $`N/16`$ whenever included. Thus the descriptions cost at most $`(11/16)N+o(N)`$ bits. For each fixed control and alphabet, $`s+1=\Theta_Q(1+\log^+ D)`$ including the case of bounded $D$.

The union of the two sets of short descriptions omits a string of length $N$ for all sufficiently large sizes. The choices of length and machine have already been charged. Use one omitted string per size. This proves both rows of the table simultaneously, with arbitrary preparations even when chosen afresh for each tail length.

## Embedding in the full profile

Use the first $a$ data columns as active. On the half with leading digit zero, every active entry is the parity of the last $`a-1`$ digits for $A$ and its complement for $B$. On the quarter $`10i`$ all active entries equal $`F_i`$ in both tables. In the quarter beginning with $`11`$ give each active column a different singleton. Use other singletons there for the $`a^2-a`$ remaining columns, which are zero elsewhere. This fits eventually. Parity on the first half distinguishes active columns from digits, constants and the other columns in both polarities. Singletons distinguish active columns from one another and all remaining columns meet the same distinctness conditions.

A test with any active entry through order $k$ leaves a free parity digit on the changed half. Every tested active entry there sees the **same** fair bit. All other entries are fixed there once the tested digits are fixed. On the rest the data agree. This proves all joint pattern counts, hence also their complemented and doubled versions. The [original observation argument](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) applies to the other tests. Valid entries correspond by toggling the first payload bit at the ends, malformed addresses never accept, free signs and parity give the labelled balances, the digits and zero distinguish base rows and the columns meet the separation test. Exactly $a$ columns differ.

Both decisions have **linear optimal cost in both models**. Check the signed selectors and copies and compute the parity with linear gates. OR the row indicators having the designated common answer for the first three quarters and gate by the union of active selectors. Test the singletons with their selectors by $`O(a^2)`$ gates. Recover the address digits by the shared balanced OR tree, taking the OR of the right children at each level. Include the digit selectors and constant zero. The total is $`O(m)`$ with the original gate prices, and the essential payload bits require at least $`m-1`$ binary gates.

For movement use adjacent mirror pairs in row order first. Scan one work cell per address with the shared answer already there, marking the hit. Split into polynomially many equal regions of size at most $`m/a^2`$ with small marked directories. Recover the address in its region by halving as in [the local lookup](local.md#building-and-reading-the-records), including the high bits at that region. Read paired columns there, check digits and singletons locally, and count the payload with a marked countdown. Check both signs, all copies, uniqueness, length, marker and parity. All returns and local operations cost $`O(m)`$ in total on every input. The [stationary bound](https://github.com/amcnamara/research-complexity/blob/e4180948485b2484826cf739bcfc5386f9481363/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-closure/closure.md#prepared-work-head-movement) gives $`\Omega(m)`$ for the optimum.

Now present the compact query for signed row $`(10i,0)`$, any one fixed active column with sign $`\beta`$, both mirrors and a remaining payload of $m$ zeros. For either table the verdict is precisely $`F_i=\beta`$. Exact rejection for payload lengths other than $m$ gives the exact lower bound even though the **whole payload is still live**. Serving the compact problem on all binary payloads costs at most $`O(ma)`$ by scanning the bits for parity and length and using the exact lookup. If restricted just to $m$ zeros under a promise, the other bound gives linear cost. No such promise has been made in (3).

These queries address a genuinely changed column but a common entry. A lower bound for looking up that entry from a public compact query does not lower-bound the XOR on this example, which is just a leading-digit test on active columns. Nor does it apply to a reader that already used the row stream to retain the answer, or one whose query-dependent tape outside the window need not be reset.
