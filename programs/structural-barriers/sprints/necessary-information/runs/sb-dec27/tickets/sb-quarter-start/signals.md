# Four preparations when the column pair is available early

In the [signed model and full logical comparison](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#model-and-idea) put
```math
 m=2^a,\qquad w=a^2,\qquad c=a+1+w,\qquad
 k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor .
```
The two tables $A,B$ have equal full profiles and linear paid gate cost. There are $m$ base rows named by their $a$ digits. Base columns are the digits, zero and the data, distinct up to complementation. There are two physical occurrences of each signed row and each signed column, and $m$ payload bits, in all $`N=5m+4c`$ slots. Require a single signed row pair $`(x,\alpha)`$ and a single signed column pair $`(z,\beta)`$, with all other selectors zero, and payload parity equal to $`B_z(x)\oplus\alpha\oplus\beta`$ for target acceptance. Reject every other finite word. A permutation can mix any of the slots.

The reader has a pausable one-way input with permanent marker and one local writable two-way work head. Each unit of work motion through halt is charged. There is no clock, position test or jump. Fix the target permutation at each size before sampling the initial tape, origin and state independently of the input. Control after this choice is deterministic and fixed across sizes.

**Conditional transfer.** Assume an exact fixed reader for $A$ of worst-case movement $`O(m)`$. Call a row blue if its data words agree, red otherwise. First suppose both slots of each signed column precede the earlier slot of each signed blue row in the source permutation. Then for any fixed integer $`s\ge 2`$ the target has a reader with the following guarantees.

* Use $s$ equally likely preparations with one common permutation and worst movement $`O(m(\log a)^4)`$ over all inputs and preparations.
* Every positive is accepted surely. Every negative is accepted by at most one of the $s$ preparations.

In particular $`s=4`$ gives error at most $`1/4`$ for the entire [previous separation family](https://github.com/amcnamara/research-complexity/blob/7d9ba6c9d4a5cf60c7cb6aa63ce5cbf856fe2ac1/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-movement-scale/separation.md#gates-and-a-linear-exact-source), including the instantiation for the [lower bound forbidding false positives](https://github.com/amcnamara/research-complexity/blob/a347fbec5ff2ea8a2ecb65950e0226d0091f13ed/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-random-start/sound.md). These lower examples cannot witness a separation at quarter error. In them adjacent row mirrors suffice for the source. The present transfer allows arbitrary row matching and payload placement. The gate upper bounds play no role.

## One permutation

Use zero-based positions. For each blue signed row let $`p\lt r`$ be its two **absolute** source positions. Put $`b=\#\{\text{signed blue rows}\}`$ and $`L=a^8`$. Place the target fields in this order.

1. All payload, then one copy of all signed columns in fixed order.
2. One copy of all signed rows, red first in signed address order, then blue in increasing $p$.
3. The other copy of the columns in the same signed order.
4. The other copy of the rows, red first in the same order, then blue in a new order specified below.

For a selected blue signed row and signed column let $j$ be its first row index within the blue list, $t$ its second index within the second blue list, and $u$ the column index within the signed column list. After the first row one, the remaining real input on correct selectors has the form
```math
 0^{g_1}1\,0^{g_2}1\,0^{g_3}\,\#,\qquad
 g_1=b-1-j+u,\quad
 g_2=2c-1-u+2m-b+t,\quad g_3=b-1-t . \qquad (1)
```
Here $`\#`$ is the marker. Assign $t$ so that except for $`O(m/a^6)`$ signed rows,
```math
 t=\lfloor r/L\rfloor+h, \qquad (2)
```
where $h$ can be specified by an index of $`O(\log a)`$ bits into a polynomial-size directory, and every gap in (1) is at least $`\lceil N/L\rceil`$ for any $u$.

Here is a packing argument. When $`b\le\lceil N/L\rceil`$, take all blue rows as exceptions. Otherwise process the $L$ classes of $`r\bmod L`$ in turn. Within each class the quotients $`\lfloor r/L\rfloor`$ are distinct modulo $b$. Rotate the unassigned quotients of this class modulo $b$ to hit the largest number of free slots and install all hits. If $v$ quotients remain, at least $v$ slots are free, so the average over rotations is at least $`v^2/b`$. Stop the class at $`v\le b/a^{14}`$. While above this threshold the decrease exceeds $`b/a^{28}`$, so at most $`a^{28}+1`$ rotations per class suffice. Store the rotation and wrap bit as a choice of $h$. At most $`Lb/a^{14}=b/a^6`$ entries are left to pair arbitrarily. Finally except the last $`\lceil N/L\rceil`$ first indices and the first and last that many second indices. This gives the asserted bounds. The packing requires no online computation of the matching.

## What the first scan supplies

Read the exact payload and first column field, requiring one hit and rejecting premature markers. Save the actual signed column index $u$ and use the **normalized** signed column $`(z,\beta\oplus\bigoplus_i y_i)`$ for the source. This permits an all-zero virtual payload. Read up to the first row one in field 2, rejecting absence. That hit fixes one signed target row even if the remainder is faulty.

Red hits use a direct exact check. The [aligned description](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md#recovering-complete-words) gives flags and all red words in blocks of $`q=2^{a-\lceil40\log_2 a\rceil}`$ consecutive addresses with fixed high digits, using $`O(q(\log a)^3)`$ cells per block and $`O(a^{24}(q+1))`$ moves for a selected bit. Keep the flags, descriptions and the red first-copy strip together by address block. Count to the marked first-copy site inside the block. The local signed rank gives the sign and identifies the row by selecting among set flags. A header gives all preceding counts. The second red rank is identical to the first. For blue exceptions keep the full word, sign and both ranks literally. In either case the local work area has all three gap lengths (using the actual global ranks), the column and the required parity bit. Check the exact suffix with local countdowns, including the marker, and return the exact verdict.

A regular blue hit supplies $p$, the index of $h$, and $`r\bmod L`$. Use a bitmap of length $N$ of the first blue positions in source order, with a short record at each set bit. Group it into blocks of at most $q$ positions with absolute offsets and prefix counts at block starts. The scan visits just one target slot per set bit, in the required order. Count within the marked block to recover $p$ and $j$. This leaves an $`O(\mathrm{poly}(a))`$ area at the hit for calculations. The long numbers stay there. In particular the full late position $r$ is unavailable. The next step explains why it is unnecessary.

## Spending a real gap

Let $P$ be the position immediately after the later slot of the normalized column in the source. On a blue query we have $`P\le p`$. Simulate the exact source prefix of length $P$ with just those two column ones, stopping before the next fresh request. Its script depends only on the signed column. The three required **virtual** zero counts after this prefix are
```math
 v_1=p-P,\qquad v_2=r-p-1,\qquad v_3=N-r-1 .
```
The separators are respectively a row one, another row one and the marker.

Choose rates $`(\lambda,L,L)`$, where the first rate $\lambda$ is uniform on $`L,L+1,\ldots,L+s-1`$. For each gap of rate $d$, set
```math
 D=g-\lfloor v/d\rfloor,\qquad R=v\bmod d .
```
Both can be computed at the original hit. In the expressions $`d g-v`$ for gaps two and three, substituting (2) cancels the long quotient of $r$. In detail, with $`r=L\ell+\rho`$,
```math
 \begin{aligned}
 Lg_2-v_2&=L(2c-1-u+2m-b+h)+p+1-\rho,\\[0pt]
 Lg_3-v_3&=L(b-1-h)-N+1+\rho .
 \end{aligned}
```
Thus $R$ is recovered as the least nonnegative residue of $`v-dg`$ modulo $d$, and $`D=(dg-v+R)/d`$. The margins ensure $`D\ge0`$. The first gap uses just $`p,P,j,u,b`$.

At the start of each gap return to the marked work area, leaving the virtual head marked. Spend $D$ actual zeros there by local countdown, rejecting on any other symbol. Return physically to the virtual head carrying only $d,R$ and finite control information. Feed $R$ virtual zeros, then $d$ virtual zeros for each remaining real zero. At the next real one for either of the first two gaps feed a single virtual one. In the last gap require the marker and feed the permanent virtual marker. An unexpected separator rejects. Always finish the current batch of virtual symbols before using the next real separator. Supply a virtual symbol only at a fresh request and respect pauses. If the source halts before reaching the marker it can only reject. Continue through halt after the marker.

On the intended input the virtual word has exactly the two selected pairs, length $N$ and zero payload. Thus every preparation is correct there, including at the incorrect payload parity.

## Two acceptances pin all the real gaps

For the same first hit, consider any actual suffix reaching acceptance. It must have exactly two ones. Write its three zero counts as $`g_1+d,g_2+e,g_3+f`$. All virtual counts are nonnegative because the local delays succeeded. Their changes are exactly $`\lambda d,Le,Lf`$. Since the source rejects **all** wrong lengths, each acceptance forces
```math
 \lambda d+Le+Lf=0 . \qquad (3)
```
Two different first rates give $`d=0`$. In one such acceptance the virtual input has weight four and includes the printed column pair and the earlier row hit at its precise slot $p$. Exact acceptance leaves just the true mate at $r$. In particular $`Le=0`$, so (3) gives $`f=0`$. This argument allows the guessed second column one in the real input to have been in a wholly different field. Its actual position is forced by the two lengths. All three gaps now agree with (1), so the actual input is structurally correct and accepted by the target. Consequently each negative causes at most one error, even without any bound on its length in advance.

## Work accounting

* Preparation uses one copy of the initial source tape out to its worst movement radius, with scratch tracks. Place it next to the strips above. Short records take $`O(\log a)`$ cells each, literal exceptions $`O(a^2)`$ each. The bitmap and red descriptions together with all strips cost $`O(m(\log a)^3)`$ cells. Polynomial-size headers at polynomially many blocks include local copies of all needed small directories, including the shifts. Exception records may be stored separately inside each bitmap block after its short strip, with short flags in the strip. Even $`q`$ full exceptions in that block cost $`O(qa^2)`$ cells. All counting with long registers to find a hit or an exception is local to its marked block, costing $`O(qa^4+\mathrm{poly}(a))`$ moves by scans with mobile binary counts and comparisons. One red lookup costs $`O(a^{24}(q+1))`$ in addition. The global scan and a constant number of trips between marked sites cost $`O(m(\log a)^4)`$. Shift a mobile register of $`O(\log a)`$ bits one cell by a sweep and return on a scratch track. Use fixed flags to indicate which way to find the other section and the parked head.
* For the prefix, use the [fresh-request script](https://github.com/amcnamara/research-complexity/blob/0b529cd51652c473ec1f9ab40eecd84b99dda749/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-interleaving/transfer.md#blue-hit-and-the-prefix-script). For each possible normalized column, print the work location and local fresh-request ordinal on its column-only dummy word for each column one and the stop at $P$. If the latter request is absent the source rejects before that bit on every continuation with the same prefix. Otherwise split the prepared initial tape into blocks of at most $q$ cells. Include the event offsets and ordinals in directories at those blocks. Reach the indicated blocks carrying just short labels. Set up a separate binary countdown per event at its cell using $`O(aq+\mathrm{poly}(a))`$ local moves each. Start at the marked source origin. On fresh requests at each such cell decrement all live counters there and execute the expiring action, supplying zero by default. This restores the actual state, head and written tape by induction. Counters can extend a few cells into the next block on their own tracks.
* A local countdown from $z$ with returns costs $`O(z+\mathrm{poly}(a))`$. Keep the low end fixed and mark the highest one. The number of trailing zeros summed over the decrements is at most $`\sum_{i\ge1}\lfloor z/2^i\rfloor\le z`$. Thus local gap delays, direct checks and script ticks cost $`O(m+\mathrm{poly}(a))`$ beyond setup. The stored long numbers never follow the head across the tape.
* For a uniform bound even on excessively long words, reject on a repeated state and current work symbol at fresh bit requests with no intervening work move. In a genuine accepting source computation such a repeat would allow insertion of the intervening nonempty input again, preserving all subsequent behavior at a different length. No exact acceptance is lost. The test requires fixed finite memory. Every simulated prefix through an abort can be continued as a run on some finite input up to that point. It has at most the linear source movement bound. Thus there are $`O(m)`$ virtual bit requests before abort or halt. Count the symbols in a virtual batch with $`O(\log a)`$ mobile bits, including during pauses. Stationary transitions on a held bit need no register change. The source halts on every finite word and its permanent marker. The total simulation charge is $`O(m\log a+\mathrm{poly}(a))`$.

Every strip and simulation uses the same physical work head. The control can take its parameters from the headers, and finitely many small sizes can be handled directly. The proof uses no independent repetitions on the same real stream.

## Sparse failures of the order condition

Order the signed blue rows by $p$. For each normalized signed column, the rows on which its second column slot is too late form an initial segment of this list. If the total number of these row and signed column incidences is $`O(m(\log a)^C)`$ for fixed $C$, store one answer bit and the short column index for each such incidence at its row. This costs $`O(m(\log a)^{C+1})`$ cells. A row with no base column having **both** signs early has at least $c$ such incidences. Give it a literal record with the whole word and both ranks after packing, affordable since $`c\ge a^2`$. Split the bitmap strips into more blocks if needed to bound each by $`O(qa^3)`$ cells of local records. The number of blocks stays polynomial in $a$.

For each remaining row store one early signed column for which this signed row on zero payload is positive. This exists by the two signs. If a late query has stored answer zero, reject. If its answer is one, substitute that early positive column **in the source only**. Keep the actual column index in (1). The same two-acceptance proof verifies the exact target structure without carrying $t$ from one end to the other. This gives $`O(m(\log a)^{\max(4,C+2)})`$ moves, still with disjoint errors. The guarantee also holds if the source's first $`O(m/a^2)`$ blue hits are exceptional or only polylogarithmically many columns are late.
