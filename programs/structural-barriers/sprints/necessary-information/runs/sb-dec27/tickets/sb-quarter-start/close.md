# Arbitrary column positions with nearby row copies

Keep the [model and parameters](signals.md) and an arbitrary exact linear source. Drop the order condition on columns. Suppose that for every signed blue row, its two absolute source positions $`p\lt r`$ satisfy
```math
 r-p\le a^K
```
for a fixed $K$, allowing $`O(m/a^2)`$ exceptional signed rows. Then four equally likely preparations again suffice, on one fixed target layout, with **no false negatives**, pointwise false positive probability at most $`1/4`$ and worst movement $`O(m(\log a)^4)`$. Both slots of every column can occur after the earlier blue hit. Payload can occur anywhere. This includes a source arranged in adjacent row pairs even if the two copies of a given column are far apart.

The difficulty is that the target must fix where its first column signal goes before knowing which source prefix to use. When no selected column slot precedes $p$, that signal itself will time the virtual row hit. When an earlier column slot is needed, we learn the column from the same signal, then use a later signal to time the row. We preserve the discrepancy at the first signal using a count at each of two work sites. A subsequent test uses both counts without transporting either across the work tape.

## Fixed permutation and direct branch

Write $`H=\lceil m/a^8\rceil`$ and $`G=32H`$. Set aside all signed red rows and the exceptions. Set aside at most $`2G`$ more signed rows so that the two copies of the set-aside rows supply at least $`4G`$ slots. Call these slots guard slots. Extra literal records cost $`O((G+m/a^2)a^2)=O(m)`$ cells. For sufficiently large sizes this selection is possible. Write $n$ for the number of remaining signed rows. Use the following layout in order.

* All payload, then the first copies of the $n$ regular rows in increasing $p$.
* $G$ guard slots, then the first copies of all $`2c`$ signed columns in fixed order.
* $G$ guard slots, then the second copies of all columns in the same order.
* $G$ guard slots, then the second copies of all regular rows in the same order as the first copies.
* All remaining $`G'\ge G`$ guard slots.

Order the guard subsequence by listing red signed addresses in increasing order and then the literal exceptions, with each signed pair consecutive. With no regular first-copy hit, scan for a matched guard pair and column pair, all other selectors zero, and the exact marker. A guard hit must be at a first copy, followed by a hit on the next guard slot, with no further guard hit. A mark for this pair, payload parity and the column index suffice by the [direct lookup and counting costs](signals.md#work-accounting). This works also for $`n=0`$. The first scan reads the payload and the first regular field exactly up to that field's end or its first one, rejecting premature markers.

## Four real gaps

At a regular first hit $`0\le j\lt n`$, in order of arrival, recover $p,r,j$ at the marked work site as in the first scan in [signals.md](signals.md#what-the-first-scan-supplies), keeping the small difference $`r-p`$ at each set bit of the bitmap. Write $u$ for the intended actual signed column index starting at zero. On correct structure there are three more real ones, then the marker. The numbers of zeros before those four signals are
```math
 \begin{aligned}
 g_0&=n-1-j+G+u,& g_1&=2c-1-u+G+u,\\[0pt]
 g_2&=2c-1-u+G+j,& g_3&=n-1-j+G'.
 \end{aligned}
```
Write $`g_s+e_s`$ for the observed zero counts. Accepting runs always see exactly those three ones and the marker. Define $u$ even on a faulty suffix of this form by reducing the observed first count minus $`n-1-j+G`$ modulo $`2c`$. This makes $u$ independent of the preparation. Other suffix shapes cannot accept. For simulation use the signed column obtained by adjusting the sign of $u$ by the actual payload parity. Its two absolute source positions are $`c_1\lt c_2`$. The desired virtual word has ones precisely at $`p,r,c_1,c_2`$ and length $N$.

The preparation selects a rate index $`i\in\{1,2,3,4\}`$. We explain the calculations on runs surviving their local checks. Correct selector structure always passes the checks that produce the required counts.

### Receiving the first signal

On the all-zero source word, let $`M_p`$ be cumulative work movement just before the fresh request for slot $p$. Group the present requests by
```math
 \left\lfloor(p+M_p)/H\right\rfloor .
```
There are polynomially many nonempty groups. Each is an interval of positions with span and internal movement both less than $H$. Treat absent requests by separate groups of at most $H$ consecutive positions, with no simulation needed on this dummy. Denote the group start by $P$. Place a receiving area at the source work location for request $P$, or any designated site for an absent group. The chosen site can be marked by going to a block with its short name and counting an offset within the block, using prepared directories as in [the prefix setup](signals.md#work-accounting). Only one site's counts are active.

At the first hit calculate $`h=\lfloor(p-P)/i\rfloor`$ and $`v=(p-P)\bmod i`$. Spend $`n-1-j+G-h`$ real zeros there. Walk to the receiving site carrying the group label, $v$ and $`h\bmod 2c`$. Count the remaining zeros to the next one, rejecting on overflow past $`H+2c`$ or a premature marker. The count is $`h+u+e_0`$. Subtract the transported residue and reduce modulo $`2c`$ to get $u$. Subtract $u$ from the full local count to obtain
```math
 h'=h+e_0 .
```
Require $`0\le h'\le H`$. The first hit retains $h$. Both sites retain their own values. Now the normalized column and its order relative to the two row positions can be determined by short labels and calculations at the first hit. In particular we can select the branch after observing the first signal.

### Later signals and fixed events

For any required gap of $V$ virtual zeros at a later signal $s$, choose a positive rate $d$ between $`a^{10}`$ and a fixed polynomial in $a$. The first hit knows $V$ and $`g_s`$. As in [the gap calculation](signals.md#spending-a-real-gap), spend $`D=g_s-\lfloor V/d\rfloor`$ real zeros at the first hit. Feed $`V\bmod d`$ virtual zeros and $d$ per remaining real zero up to the signal. The virtual count becomes $`V+d e_s`$. A countdown which encounters the wrong symbol rejects. The guard size gives $`D\ge 4H`$ eventually.

A compensated version spends $`D-ih`$ at the first hit and $`ih'`$ at the receiver. Both local counts are nonnegative. This gives $`V+d(e_s-i e_0)`$. A signal unused in the source can be checked exactly by counting $`g_s`$ real zeros then requiring the separator. The compensated exact check counts $`g_s-ih`$ and $`ih'`$ at the two sites instead. It forces $`e_s=i e_0`$.

At a virtual first row hit, feed the entire pattern from $p$ through $r$, including any column ones there. This costs a counter of $`O(\log a)`$ mobile bits, since the span is polynomial. An error in the start of the pattern translates all its positions together. The remaining virtual gaps are the runs of zeros between this pattern, any later column ones, and the marker. Each is calculated from the **intended** positions. Require every real separator as specified, even for the exact checks. An ordinary or compensated gap feeds its intended next symbol, or starts the row pattern, or supplies the marker as applicable.

For use below, there is a polynomial-size positive integer $L$ at least $`a^{10}`$ that divides no nonzero difference of two column positions. To see this, the absolute product of those differences has $`O(c^2\log N)`$ bits, taking each unordered pair once. Some integer at most $`a^{10}`$ fails to divide this product. Indeed the least common multiple of the integers through $k'$ is at least $`2^{k'}/(k'+1)`$. Each binomial coefficient of order $k'$ divides this least common multiple, since the exponent of any prime $\ell$ in the coefficient is a sum of floor differences of zero or one, one per power of $\ell$ through $k'$. Apply this to a largest coefficient. Multiply the nondivisor by $`a^{10}`$ to get $L$. The same argument produces a rate avoiding any two additional nonzero differences of absolute size at most $N$. In that case prepare the short rate with the row or compute it by polynomial work at the first hit after learning the column.

## No column before the row

If $`p\lt c_1`$, the source prefix to the row pattern is all zeros. A missing dummy request at $p$ implies rejection on every intended continuation. Otherwise restore request $P$ by the prepared script. At the receiver calculate $`p'=P+ih'+v=p+i e_0`$, require it in the same group, and use a local replay with a long mobile counter to reach request $`p'`$. The replay costs $`O(aH)`$ moves by the bounds on the group. Start the pattern there. Use signals 1 and 2 for the column ones strictly after $r$ in order, checking unused ones exactly. Use signal 3 for the marker. Use ordinary rate $L$ throughout these later gaps.

For two acceptances all unused discrepancies vanish. Exact source length requires
```math
 i e_0+L(e_1+e_2+e_3)=0 .
```
The two rates force $`e_0=0`$. The virtual word now contains both correct row slots. It has weight four, so every remaining one must be at an actual column slot. Every later virtual column one has moved by a multiple of $L$. By choice of $L$ it stayed in place. This pins the gaps leading to these ones in order. Length fixes the last gap.

## At least one earlier column

If $`c_1\lt p`$, preserve the count $`h'`$ but use a prefix script on the selected column-only dummy, stopping immediately after the last selected column one preceding $p$. As in [signals.md](signals.md#spending-a-real-gap), the script depends on just a signed column and which of its occurrences is last in this prefix. Start from the prepared initial source tape. The first signal only established counts, so it has made no changes on the simulated track.

Use signal 1 for the gap to the row pattern at ordinary rate $`iL`$. There are two cases.

* **No column one after the pattern.** Use signal 2 for the compensated exact check and signal 3 for the ordinary final gap at rate $L$. Two acceptances give $`e_2=i e_0`$ at two different indices, hence $`e_0=e_2=0`$. Exact source length gives $`i e_1+e_3=0`$ at both indices, forcing the other two discrepancies to vanish.
* **One column one after the pattern.** Choose $L$ also avoiding the two differences $`c_2-p`$ and $`c_2-r`$, the same choice at every rate index. Use signal 2 for the ordinary gap to the later column one at rate $L$, then signal 3 for the compensated gap to the marker at rate $L$. Acceptance leaves the earlier column one fixed, requiring its true mate at $`c_2`$. Neither translated row hit can occupy that slot by the choice of $L$. Hence the later column one is precisely in place, giving $`i e_1+e_2=0`$. Exact length now requires $`e_3-i e_0=0`$. Together the two indices force all four discrepancies to vanish.

Thus two acceptances imply exact structure and the intended normalized source word in every case. On intended structure all virtual counts are exact, so every preparation gives the target verdict. This proves the pointwise guarantee.

## Cost and boundary

The work tape has the two marked sites, the strips in [the earlier accounting](signals.md#work-accounting), polynomial-size directories in blocks of $`O(q)`$ cells and one simulated source tape with scratch tracks. The receiver may coincide with the simulated head or an event counter. Give its marks and counts their own tracks. Walk to and from the parked sites by a bounded number of searches from a marked tape end, carrying only short labels, rates, residues, pattern offsets and finite control information. The real input can pause. Every search including register shifts costs $`O(m(\log a)^4)`$. Only one prefix script runs. The only long moving counter in the continuation to the first row is confined to one group. Its cost $`O(aH)`$ fits the budget. Prefix setup, local scans, the direct branch, batch counters and the bound on fresh arrivals for excessively long words use exactly the bounds in [signals.md](signals.md#work-accounting). A held virtual marker is supplied permanently. The preparation is fixed across all real inputs.

If the row span is unbounded by any polynomial in $a$, carrying it while feeding the pattern need no longer be cheap. In particular, an early column with its other copy far beyond a widely separated row pair could require separate signals for both row ones, the later column and the marker **after** learning the signed column. The present argument has only three signals there. This is a restriction of the construction.
