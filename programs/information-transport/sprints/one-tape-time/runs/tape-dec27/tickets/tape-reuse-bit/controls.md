# Two linear layouts and the price of choosing

Use [the machine and language](bit.md) with the work tape blank and both heads at their starts. The following controls count **total time** on every input of actual length $`N`$, including the header, any repositioning and the one answer. Use fixed tracks and a fixed finite control. No length, random access or previous computation is supplied.

## Selector immediately before the data

Use $`1^m0\,b\,x\,y`$. Mark one work cell per pair of consecutive header ones in a left-to-right pass. Give the first and last cells flags, which can coexist. Reject a missing delimiter, zero pairs or an incomplete pair. At the delimiter return to the first cell with the input held. There are $`m/2`$ cells, each with two bit fields. Read the selector and keep it in the control.

* For zero, store the next two bits per cell in one sweep. Cell $`j`$ holds $`(x_{2j},x_{2j+1})`$.
* For one, make a sweep filling the first field, return and make a sweep filling the second. Cell $`j`$ holds $`(x_j,x_{j+m/2})`$.

Return to the first cell. Read $`y`$ two bits per cell. Multiply each bit by its corresponding field and accumulate parity in the control. For selector one, $`\pi_1(j)=2j`$ and $`\pi_1(j+m/2)=2j+1`$, which is exactly this pairing. A required bit encountering the marker causes rejection. At the end require the marker immediately and answer by the parity. Reject any extra input. Early rejection may drain the rest. There are constantly many traversals of the marked cells, all paid, giving $`O(N+1)`$ time on every word.

## One binary guess, checked at the end

On the original $`1^m0\,x\,y\,b`$, replace reading the early bit by one binary choice immediately after the valid header. Follow the same layout and parity sweep. Now require exactly one selector bit followed by the marker. A mismatch with the guess fails the branch. On a correct guess return the computed bit. For ordinary membership accept exactly when that return is one. Every malformed input is rejected, and every branch including wrong guesses takes $`O(N+1)`$ total time. There is one successful choice to certify the correct answer on each well-formed word. The control keeps the guess until checked, so the two paths have different states just before the selector even if their tape contents happen to agree.

The lower bound concerns agreement **before** the selector. If the machine could freely update a state in a table of complete input histories, a transition to a new history on each symbol and a lookup at the marker would suffice. The local tape provides no such operation. Straightforward deterministic delayed evaluation can store both words on tracks, then after the marker use a sweep per matched pair in $`O(N^2+1)`$ time, e.g. by advancing flags for the first and second half of $`x`$ and successive pairs of $`y`$. Identity alone is one linear sweep.

## Finite tests

Run `python3 -B check.py` here. The control simulation uses lists for the marked cells and an iterator for the one-way input. It checks both selector placements and both guess branches against the formula for all 32,767 words through length 14 and another 139,808 well-formed tests through $`m=8`$. The two invalidity checks cover truncated data and surplus bits. This tests the logic of the traversals. The constant-track implementation and time counts are by hand.

The same file checks 73,787 assignments of labels, using all partitions at $`m=2,4`$ and all binary assignments at $`m=6,8`$. Of 22,694 assignments satisfying the first-word size bound, seven have both matchings intact and a positive count of changed adjacent pairs. The routing check covers every start and choice string for even $`m`$ through 256, totaling 3,616,964 cases. It checks both the terminal index and the incoming multiplicity. No finite test is used to assert the asymptotic bound.
