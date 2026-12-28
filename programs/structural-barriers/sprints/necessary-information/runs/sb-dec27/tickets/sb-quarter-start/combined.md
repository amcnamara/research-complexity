# A sufficient condition counted in row and column incidences

Use the [same signed comparison and movement model](signals.md). A **single** exact linear source and a fixed polynomial width $W$ in $a$ suffice for this test. It allows all three types of timing in one target permutation.

* A blue base row $x$ is long if **both** signed pairs have span greater than $W$. For such a row let $`p_*(x)`$ be the larger of the two earlier positions.
* A base column $z$ is split if **both** signed pairs have span greater than $W$ and both later slots lie outside the last $W$ positions. For such a column let $`c_*(z)`$ be the smaller of the two later positions.

Define
```math
 F=\#\{(x,z): x\text{ long},\ z\text{ split},\ p_*(x)\lt c_*(z)\}.
```
If $`F=O(m(\log a)^C)`$ for a fixed $`C\ge 0`$, there is a single fixed permutation with $`O(a/\log a)`$ preparations, pointwise error at most $`1/4`$ and worst movement $`O(m(\log a)^{\max(4,C+2)})`$. Errors can occur only on malformed words. All comparisons of positions are in the source. In particular a long row can have many split columns without using any stored answer bits for them, if an appropriate signed pair for each such column has already been read by the time the row is reached.

## Selecting a virtual query

For every blue row choose a sign $`\alpha'`$ with span at most $W$ if possible, and otherwise one attaining $`p_*(x)`$. Denote the chosen positions by $`p\lt r`$. For every column choose a sign $`\beta'`$ usable in the [prime extension](columns.md#allowing-more-preparations) if possible, otherwise one attaining $`c_*(z)`$. Its slots are $`c_1\lt c_2`$. Both actual signs can use the **same** virtual pair. For blue queries simulate the resulting source word with zero payload. Invert its verdict if
```math
 \alpha\oplus\beta\oplus\bigoplus_i y_i\ne\alpha'\oplus\beta'.
```
The equivalence follows directly from the parity equation. This inversion uses the separate structural checks below.

For each of the $F$ incidences store the actual common entry with the column index at the row. Two copies, one for each actual sign, take $`O(F\log a)`$ cells. It is convenient to store short sorted lists, each of length at most $c$. Red rows still use the aligned descriptions.

## One joint placement

Use the two lists and guard supply of [the column construction](columns.md#two-ordered-lists). Make the following choices before drawing the prime.

1. For nonsplit columns use just the chosen sign to form the short interval and possible terminal slot. Remove blue base rows with a chosen hit in these intervals or the terminal range to the guard branch. This removes polynomially many rows. Use direct records also for the small exceptional sets arising in packing and guard allocation as in that construction.
2. Order the two actual signed copies in the first list consecutively at the same chosen $p$, one per sign. For nonsplit columns insert both actual first-list slots at their interval cut. For split columns insert both at the cut $`c_2=c_*(z)`$. Thus these slots precede a row exactly when both chosen source column hits are before it. Here and below slots at a cut are ordered with guard spacing as needed. No selected row slot equals a column slot.
3. At the very start of the second list put all split columns. Then interleave the nonsplit columns and the long rows by the same parts as in [the column construction](columns.md#dividing-the-row-slots). For long rows apply the packing separately to each actual sign within each part, concatenating the two resulting sublists there. This keeps the quotients distinct within a residue class of either packing, even though two actual signs use one $r$. Only a constant factor is lost. The shift directory includes the offsets of the sublists. Finally put all remaining short rows at the end of the second list in their first-list relative order.
4. As before, put the guard slots around the columns, between lists and at the end. Ensure the residue of each first-list column slot specifies its actual signed name. Additional cuts at split columns require no increase in the count of column slots. In the first strip, records at a chosen $p$ now have two actual signs. Keep the constant number of needed ranks by block headers and local counting. For a short row the rank among preceding short rows gives its **exact** second-list position. For a regular long row the position still has the form $`T=\lfloor r/L\rfloor+h'`$ with a short shift index and known residue of $r$. Both signs carry the sign of their virtual pair.

As in the separate constructions, keep packing exceptions in their assigned slots with literal checks, and resolve rows in the guard subsequence directly. If a complete part for one sign is too small for packing, move its rows to direct checks or leave them in a literal sublist with both ranks supplied. Headers for printed ranks and position residues can be prepared after these choices. No row has to change its position when the prime is sampled.

## Signal assignment on intended structure

The prefix through the first set first-list row slot checks the regular branch as before. A first-list column one seen before this row already supplies the actual index. Otherwise use the next real one, recovering the signed index by absolute position modulo $`2c`$ with the [variable distance receiver](columns.md#reading-the-selected-column). When it is unclear which branch will be used, set up the receiver on the all-zero dummy path as in [the nearby-row construction](close.md#receiving-the-first-signal), including the convention for missing requests. This step only collects counts. After learning the column, a source prefix with earlier column hits can still be installed. The following table gives the next assignments. A final signal for the marker is present in every case.

| Row and column | Signal assignment |
| --- | --- |
| Long, nonsplit | Use the [early or late procedure](columns.md#reading-the-selected-column). The second-list order relative to the chosen row is unchanged by the other insertions. |
| Long, split, $`c_2\lt p`$ | Both source column hits are early. The actual first-list column hit precedes the first row, and its second-list hit precedes the second row. Script the selected column prefix and time $p,r$ with those two remaining nonterminal signals as in [the first construction](signals.md#spending-a-real-gap). |
| Long, split, $`p\lt c_2`$ | Read the stored entry. No virtual execution is required. Finish the real checks below. |
| Short, column already known | At least one selected column hit precedes the pattern. Script the prefix. Use the second-list column signal to time the pattern, then the second-list row signal for a remaining column one, if any. |
| Short, column learned at the receiver, $`c_1\lt p`$ | Discard the received count after decoding the index. Script the prefix and proceed as in the preceding row. |
| Short, column learned at the receiver, $`p\lt c_1`$ | Use the received count to reach the pattern on the all-zero path. Use the two second-list signals for up to two later column ones. |

For short rows the pattern from $p$ through $r$ contains both row hits and every intervening column one. An unused real signal can be checked by counting the exact gap locally. All target ranks and required virtual gaps are available at the first site once the column is known. For long rows, each use of the unknown $r$ occurs in a gap paired with $T$ at the same rate $L$. The rate for the earlier row is also $L$ when fed by a second-list column. The [quotient cancellation](columns.md#why-the-checks-work) is unchanged by the known extra offsets. There is no need for two-rate rigidity in this proof.

## Checks, including inverted answers

Use the [prime comparison and real length cap](columns.md#allowing-more-preparations) everywhere on simulated branches. In particular, remember $`T\bmod l`$ at the first site for the selected prime $l$. The true order of the row and column slots in the second list follows from the recorded part on a long row, and on a short row the column always comes first there. A direct stored entry on a regular row uses the same check of the remaining positions modulo $l$, with a stationary cap of $`N+1`$ bits for the rest. A source rejection, including a missing required dummy request, must also complete the real checks before returning an inverted answer. If a real shape fails a check necessary for a valid word, reject. A missing all-zero request matters for the source verdict only if the chosen prefix actually has no earlier one.

For a given input all successful runs decode the same actual labels, independent of the chosen prime. The residue of the first-list column position uses the fixed modulus $`2c`$. Any possible erroneous acceptance therefore needs a prime dividing the same nonzero position discrepancy, bounded by $`O(m)`$ as before. The fraction is at most $`1/4`$ eventually. Correctly structured words are evaluated exactly.

The extra lists fit in $`O(m(\log a)^{C+1})`$ cells. Each block of $q$ positions receives at most $`O(qa^3)`$ additional local cells. A long count within that block and local column comparisons still take $`o(m)`$ moves plus polynomial work. All long trips use the same short registers as before. This gives the stated movement bound. There is no simultaneous simulation and no second physical layout.

Consequently a pair refuting every polylogarithmic transfer would have to evade this bound for **every** exact linear source witness and every fixed polynomial $W$. A large $F$ only obstructs this literal storage estimate. Even a table with a linear exact reader could be presented in an inconvenient order.

## Larger local spans

The same sufficient test for **some** fixed polylogarithmic loss works with
```math
 W=2^{\lceil(\log_2 a)^D\rceil}
```
for any fixed positive integer $D$. Write $`J=1+\lceil(\log_2 a)^D\rceil`$. There are still only $`O(c)`$ intervals and $`O(c(W+1))=o(m/a^6)`$ blue removals due to their widths or the terminal range. Give every stored short span and every mobile pattern or terminal count $`O(J)`$ bits. The local algorithms calculate endpoints in $`O(a)`$-bit arithmetic and the simulations feed the patterns by countdown, spending at most $`O(J)`$ moves per fresh supply or simulated work move. A refusal or abort can stop a pattern early. No directory indexes all displacements through $W$. Only the actual displacement at a chosen row or column is recorded.

All affected tape blocks still fit the polynomial local overheads above since $`J\le a`$ eventually. Globally the total length is
```math
 O\big(m((\log a)^3+J)+F\log a\big).
```
Shifting a register of $`O(J+\log a)`$ bits on every long search or scan is sufficient. Thus the conclusion holds with exponent $`\max(3,D,C+1)+\max(D,1)`$ on $`\log a`$. This version leaves only rows and columns with much larger separations relevant to a possible lower example. A presentation with widely spaced slots by itself still says nothing about the **best** source witness.

## A necessary distribution inside a profile

The aligned records can also be used with **other members of the profile**, without any assumption on their machine costs. This gives a further restriction on a possible counterexample.

Suppose the target admits no family of quarter-error readers of movement $`O(m(\log a)^C)`$ for any fixed $C$. Fix any exact linear source witness and any fixed positive integers $D,h$. Take the larger width above and set $`b=\lceil(\log_2 a)^h\rceil`$. For infinitely many sizes there must exist a probability distribution $\mu$ on long blue rows, each with **more than** $b$ split base columns satisfying $`p_*(x)\lt c_*(z)`$, such that
```math
 \begin{aligned}
 \Pr_{x\sim\mu}[A(x)\ne U(x)]&\lt 1/b
       &&\text{for every table }U\text{ of this full profile},\\[0pt]
 \mu(E)&\lt 1/b &&\text{for every set }E\text{ of at most }\lfloor m/a^2\rfloor\text{ rows}.
 \end{aligned}
```
Here $`A(x)`$ denotes the entire data word. This condition alone leaves the movement optimum open.

**Proof.** On the indicated rows make a finite family of sets. Include the rows differing from $A$ for each profile member $U$, and also every set of at most $`\lfloor m/a^2\rfloor`$ rows. If the indicated rows are empty the preceding incidence bound applies. Otherwise either the claimed distribution exists or there is a probability distribution on these sets covering each indicated row with probability at least $`1/b`$.

For the alternative, let $K$ be the convex hull of the set indicators. If it misses the orthant of vectors with every coordinate at least $`1/b`$, take a closest pair $`v\in K`$ and $w$ in that orthant. The closest $w$ is the coordinatewise maximum of $v$ and $`1/b`$, so existence follows by compactness of $K$. The nonzero vector $`d=w-v`$ is nonnegative. For every $`u\in K`$ minimizing along the segment from $v$ to $u$ gives $`d\cdot u\le d\cdot v\lt d\cdot w=\sum_j d_j/b`$. Normalize $d$ to get the claimed distribution. If the sets cover fractionally, their indicator mixture is already in the orthant.

In the covering case draw $`\lceil4b\ln a\rceil`$ independent sets. The expected number of uncovered indicated rows is at most $`m\exp(-4\ln a)=m/a^4`$. Fix one such collection leaving at most this many. The collection is chosen **before** fixing the permutation. It adds no random starts. Put all rows so treated into the direct guard branch as follows.

* Store the uncovered rows and the rows from selected small sets literally. The total cost is $`O(m b\log a)`$ cells.
* For a selected profile member store one further [aligned description](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md#recovering-complete-words) for $`A,U`$ in every address block. At a covered blue row where they differ, this recovers $`A(x)=B(x)`$. Keep the chosen local record index with the direct flags. Locate the address using those flags just as in the red check, and then use only one local lookup.

Order the combined direct subsequence by address, with paired copies. Polynomially many additional headers suffice. Total new storage is $`O(m b(\log a)^4)`$, with at most $q$ literals per aligned block and polylogarithmically many descriptions per block. The same direct movement calculation still gives $m$ times a fixed power of $`\log a`$. The remaining blue rows each have at most $b$ unresolved incidences. Use the combined construction on them with $`F\le mb`$. If the claimed distribution failed to exist at every sufficiently large size this would supply one fixed reader with polylogarithmic loss, a contradiction.
