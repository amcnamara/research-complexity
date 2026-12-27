# Even the named distances miss both costs

**Candidate for the barrier obligation.** Take every sufficiently large integer $b$ and $`m=b^2`$. There are two total decisions on $`n=5m+12b`$ bits with identical observations in the [earlier raw-recovery comparison](https://github.com/amcnamara/research-complexity/blob/0385798b75050bc3a9aedd7df16428c85517311c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-method/recovery.md), **even after revealing every named column weight and every named pairwise Hamming distance**, with signs and address checks included. Their optimal worst-case costs are as follows.

| Exact resource | Easy decision | Hard decision |
|---|---|---|
| Paid binary De Morgan gates | $`\Theta(m)`$ | $`\Theta(mb/\log m)`$ |
| Work-head moves after common preparation | $`\Theta(m)`$ | $`\Theta(mb)`$ |

The same pair works for both rows of this table. Every fixed layout is allowed. The ratios retain the full orders $`\Theta(\sqrt m/\log m)`$ and $`\Theta(\sqrt m)`$. No extra rows are needed. One named three-column count can separate the pair. The full list of such counts over base rows recovers the array.

## Fixed test and implementation rules

I recorded the test before constructing witnesses, with prior knowledge of the earlier example. The earlier zero choice on free entries cannot work here. Its weights already force all those entries to vanish. We change both representatives.

Use indices from zero. A base row is $`(u,v)\in[b]^2`$ in lexicographic order, where $`[b]=\{0,\ldots,b-1\}`$. The $`3b`$ named base columns are $`U_j,V_j,W_j`$ for $`j\in[b]`$. The binary orientation table $B$ has
```math
\begin{aligned}
B_{(u,v),U_j}&=[u=j], & B_{(u,v),V_j}&=[v=j],\\[0pt]
B_{(0,v),W_j}&=[v=j], & B_{(1,v),W_j}&=0 .
\end{aligned}
```
Only $`W_j`$ at $`u\ge2`$ may vary. Write the word as $I,J,y,K,L$ of lengths $`2m,6b,m,6b,2m`$. The two one-hot fields $I,J$ specify a row $i=(u,v)$ and a base column $z$ respectively, each with a sign bit $`\alpha,\beta`$ by adjacent pairs. Reject unless both fields are one-hot and $K,L$ are the respective reversals of $J,I$. On a valid address accept just when
```math
\bigoplus_{d=0}^{m-1}y_d=B_{i,z}\oplus\alpha\oplus\beta .
```
The only output is this verdict.

The observer receives the following data, with no individual orientation disclosed.

1. Give all prefix versus suffix answer matrices in this order up to two coherent tree bijections, one from either end. They may toggle only the first payload bit and only by that end's address. Give the full layered graph of residuals with both terminals and every edge label except at this pivot, and all per-address payload tables up to the same left toggle. No toggling map is supplied.
2. Give all labelled conditional counts that leave a payload bit free or leave both copies of one whole address field free. Give the bit for **each** subset of named raw coordinates saying whether its restriction is injective on accepted words.
3. Additionally give the complete one- and two-column pattern counts of $B$, with names, also allowing independent complements of the columns. Include the corresponding counts with both signed copies of each row, where the second copy flips the row. This includes all requested signed weights and distances. Conversely two weights and a distance recover the four binary pair counts on a known population by first subtracting the distance from the sum of weights and halving to get the intersection.

For clarity, observations 1 and 2 coincide for **every** pair of allowed tables. From each end, toggle by the entrywise difference on valid local addresses, zero otherwise. The maps commute with shortening from the cut, and the side containing the pivot has the required addresses. On valid copies the toggles agree. This identifies all cut matrices, hence the equivalence classes of prefixes with identical continuations, and all indicated transitions. For counts, toggle any free payload bit, or pair opposite signs of the free address. Invalid outer fields always reject.

For raw recovery, each signed choice in an address field is seen when either copy of its position is tapped. Seen choices are singletons and all unseen choices form one class. Two missing payload bits permit a collision by flipping both. With one missing bit both address partitions must be discrete and this suffices. With none missing, parity must separate each product of classes. A product above size two fails, and a doubleton works for every other address precisely for opposite signs of the same base choice. Indeed each pair of different base rows both agrees and disagrees somewhere by $U,V$. The same holds for base columns by the indicator patterns and the fixed $`u=0,1`$ rows. This gives the same answer for every tap set, including both copies.

Follow the [original cost rules](https://github.com/amcnamara/research-complexity/blob/0385798b75050bc3a9aedd7df16428c85517311c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-method/barrier.md#observation-rule-and-costs). Circuits are nonuniform with binary AND and OR, unary NOT and constants paid once per gate. Wiring, inputs, output designation and fan-out are free. The deterministic machine has a pausable one-way input with permanent end marker, fixed finite control, one two-way work tape with a fixed finite alphabet and one head moving at most one cell per step. It has no external clock, position readout, jump or reset. The starting state, work contents and head position are arbitrary functions of the decision and length parameter, common to all inputs. Count all work moves through halt, including after input ends. Require halting and rejection on wrong lengths with that same preparation. An implementer may select any fixed permutation of the input slots for the whole decision. Fix sufficiently large constant state and alphabet bounds before minimizing. The lower bounds cover every fixed choice, with constants allowed to depend on those bounds.

## A common profile

Let $r$ be the least power of two with $`r^2\ge b`$. Put
```math
s=r\left\lfloor\frac{b-2}{2r}\right\rfloor,\qquad
d=2s,\qquad T=bd^2 .
```
Thus $`r^2\lt4b`$, $`b-2-2r\lt d\le b-2`$ and $`T=(1-o(1))b^3`$. Vary $W$ only on the square $`x=u-2\in[d]`$, $`v\in[d]`$, setting other free entries to zero. Write its $b$ columns as $`d\times d`$ sign matrices $`F_j(x,v)=(-1)^{B_{(u,v),W_j}}`$. Require

* zero sum in each horizontal and vertical line of every square,
* zero inner product between every two different squares, summing pointwise products over all $`d^2`$ cells.

These are mutually orthogonal binary frequency squares in sign notation. Every square has half ones in the bit convention, and every pair has all four patterns equally often. This fixes the new data for pairs in $W$. Pairs involving $U$ or $V$ need more than ordinary orthogonality. The intersection of a $W$ column with a specified indicator counts ones on **one specified line** inside the square plus a fixed contribution outside. The zero line sums fix every such number. The remaining pairs are fixed by definition. Complements just permute patterns. Adding the sign-flipped row copies adds the corresponding complemented counts. This proves equality with the names in place, including on the extra cut grouping $J,K$ together, whose nonempty row distances scale the signed base-column distances by $`2^{m+1}`$.

## An elementary count at the required dimensions

There are at least
```math
2^{T-O(b^2\log^2 b)} \qquad (1)
```
different labelled tables in this profile. All logarithms here are binary. The proof needs no external counting theorem.

Let $`P(h,k)`$ count $`h\times k`$ sign matrices with pairwise orthogonal columns. Repetition of row patterns is allowed. For any two such matrices $X,Y$, bucket the ordered pair by $`X^\top Y`$. There are at most $`(h+1)^{k^2}`$ buckets since a sign dot product has $`h+1`$ possible values. Choose a largest bucket and take **two arbitrary ordered members** $`(X,Y),(Z,H)`$ of it. Form
```math
\begin{pmatrix} X&Y\\[0pt] Z&-H\end{pmatrix}.
```
Within each column group the products add. Between groups the cross products cancel. The four blocks can be read back, so
```math
P(2h,2k)\ \ge\ P(h,k)^4/(h+1)^{2k^2}. \qquad (2)
```
Using two choices in the bucket preserves the leading exponent. Repeating just one member in both halves would lose a factor of two in that exponent at each step.

Write $`E(h,k)=hk-\log P(h,k)`$ on the positive counts used here. Dividing the deficit in (2) by $`(2k)^2`$ gives
```math
\frac{E(2h,2k)}{(2k)^2}\le
\frac{E(h,k)}{k^2}+\tfrac12\log(h+1).
```
Start with $`h=s^2/r^2`$, $`k=1`$, where $`P(h,1)=2^h`$. Double both dimensions $`\log(r^2)`$ times. The final deficit at $`(s^2,r^2)`$ is at most $`\tfrac12 r^4\log(r^2)\log(s^2+1)=O(b^2\log^2 b)`$. Keep the first $b$ columns, losing at most $`s^2(r^2-b)`$ bits in the log count, the total number of discarded entries.

Reshape each retained column into an $`s\times s`$ square in one fixed order. Group these tuples by **all** their horizontal and vertical sums. There are at most $`(s+1)^{2sb}`$ groups. Take four independent choices $`A,C,D,G`$ from a largest group. For each $j$ output
```math
F_j=\begin{pmatrix} A_j&-C_j\\[0pt] -D_j&G_j\end{pmatrix}.
```
Line sums cancel across the two halves in the appropriate direction. Pairwise inner products add four zeros since the quadrant signs are common across $j$. This assembly too is injective. The extra loss in the log count relative to four unrestricted choices is at most $`8sb\log(s+1)`$, proving (1). The largest group need not contain our easy example. Every assembly has that example's final profile.

## One cheap table

Write $`j=rj_1+j_0`$ with $`j_0,j_1\in[r]`$. On this alphabet let $`H(a,c)=(-1)^{\langle a,c\rangle}`$, using the binary dot product on $`\log r`$ bits. Choose
```math
F_j(x,v)=
(-1)^{[x\ge s]+[v\ge s]}\,
H(x\bmod r,j_1)H(v\bmod r,j_0). \qquad (3)
```
The two halves in each direction cancel because $s$ is a multiple of $r$. In a quadrant every residue pair occurs equally often. For distinct $j$ the product of the two characters has a nonzero frequency. Toggling one corresponding bit of the residue pairs cancels the sum. Thus (3) meets the common profile.

**Gates.** A linear scan of each one-hot field checks existence and uniqueness, forms the base indicators and captures the sign. Reverse-copy equality and payload parity also take $O(m)$ gates. Pool the base row indicators by $u$ and separately by $v$, spending $O(m)$ in all. Use these pools for $U,V$. On a $W$ request the sign in (3) is the product of a function of $u,j$ and one of $v,j$. For each function implement its bit by the OR of the indicated pairs of one-hot activities, each costing one AND. The two tables together cost $`O(b^2)`$. Apply the square membership tests, the $`u=0`$ exception by comparing $v,j$, and the fixed zeros elsewhere. XOR costs only constantly many gates. All checking and selection fits $O(m)$.

**Movement.** Here is a one-head implementation using the original order. Use $b$ consecutive work regions indexed by $u$, each with a strip of $b$ records indexed by $v$ and a local $`r\times r`$ copy of $H$, with row boundaries marked. Use a constant number of tracks on the strip. The preparation has $`O(b(b+r^2))=O(m)`$ cells including every copy. Tracks are components of one fixed alphabet.

1. At every strip record consume and save the corresponding pair from $I$, checking the one-hot condition and retaining its sign. Locate the selected region again by a sweep. Flag the selected record there.
2. Consume the $U,V,W$ parts of $J$ in three passes over this one strip, two bits per record on separate tracks. Check one-hot validity across all three and keep the sign. Record $j$ carries the indicator $`[u=j]`$ and the first factor $`(-1)^{[x\ge s]}H(x\bmod r,j_1)`$ when the row group is active. It can test $`[v=j]`$ directly against the selected row mark. Keep the selected $j$ marked. Fixed flags on the region and record specify membership in the square, the two exceptional groups and the half containing $v$.
3. Only for an active $W$ request, obtain $`H(v\bmod r,j_0)`$ with input paused. Mark the starts of consecutive blocks of length $r$ on the strip in preparation, allowing a shorter last block. The offsets of the selected row and column marks from the preceding starts, including a start at the mark itself, are the two required residues. To select the table row start a cursor at its first row. Move a copy of the first strip mark back one record at a time to its block start, advancing the table cursor one row per step of this countdown. Similarly move a copy of the second mark to its block start, advancing the cursor one cell at a time in the chosen row. Permanent marks remain intact. Each of fewer than $`2r`$ updates needs a constant number of scans of this region, charging every trip between marks. This costs $`O(r(b+r^2))=O(m)`$. Apply the remaining half sign.
4. Rewind and accumulate the parity of $y$, consuming one bit per strip record. Find the selected region and check the saved $W,V,U$ pairs against $K$ in reverse record and bit order. From the last region check $L$ similarly against all saved row pairs. Test the end marker and the verdict. Reject any premature marker, mismatch or surplus input.

All motion outside step 3 uses a constant number of sweeps. Region, block and table boundaries, marks and flags require only fixed finite control and alphabet. All head movement through the answer is included.

**Lower baselines.** Each payload bit is essential, so expanding the output cone of a fan-in-two circuit requires at least $`m-1`$ gates. Any accepting tape run must reach the marker because an unchecked extension would be accepted. With $Q$ states, alphabet size $g$ and $M$ moves, at most $`(M+1)Qg+M`$ advances can occur before the marker. Otherwise in a stationary stretch two arrivals immediately after advances repeat the state and work symbol. The whole work tape agrees at these arrivals. Repeating the consumed segment between them, including pauses, accepts a longer input. This proves the linear movement baseline even under permutation.

## One hard table in the same profile

The count (1) concerns a highly dependent family. We bound the **number** of bad tables in the entire cube of $T$ free square bits before comparing with (1).

**Gates.** On each square address with signs zero, correct copies and payload zero, the verdict determines that entry. Thus a decision circuit fits at most one table. Ordered descriptions of at most $a$ gates number at most
```math
(a+1)(n+a+2)\big(5(n+a+2)^2\big)^a .
```
This already permits all input wirings. At $`a=\lfloor cT/\log m\rfloor`$ for a sufficiently small absolute $c$ the count is less than $`2^{T/2}`$ for large $b$.

**Displacement.** Fix both signs and the $`m-1`$ nonpivot payload bits. For each of the $T$ square entries test the two valid queries varying just the pivot. Exactly one must be accepted. Fix a machine with $Q$ states and alphabet size $`g\ge2`$. With
```math
R=\left\lfloor T/(32\log g)\right\rfloor
```
list the queries that accept through halt without leaving radius $R$ around the starting cell. This list is determined by the layout, entry state and contents of the $`2R+1`$ cells. Neither the absolute location nor exterior contents matter. Simulate until halt, first exit or repetition of the complete local configuration including input position. A loop cannot yield an acceptance before exit.

Allow every fixed input permutation, even depending on the table. Over all choices of the two signs, nonpivot bits, layout and preparation, there are at most
```math
4\cdot 2^{m-1} n!\,Q\,g^{2R+1}
```
lists per transition table. Their log count is at most $`T/16+o(T)`$ for fixed bounds. Discard lists containing both members of a pair. Each remaining list with at least $`T/2`$ acceptances prescribes at least $`T/2`$ **specific** square entries. It therefore fits at most $`2^{T/2}`$ unrestricted tables, even when many of those tables would have incorrect runs elsewhere. The list itself names the entries.

We may include all transition tables with $`Q,g\le\lfloor\log m\rfloor`$. Their log count is $`O((\log m)^2\log\log m)=o(T)`$, and the list estimate is uniform in this range with the indicated radius for each alphabet. Altogether the two bad sets have union of size at most $`2^{(9/16+o(1))T}`$. By (1), a fraction $`1-2^{-\Omega(T)}`$ of the common profile escapes both. Choose one such table for each large $b$.

For each fixed control, eventually **more than half** of the required accepting runs for each fixed choice of signs and other payload bits leave the radius, for every exact preparation and layout. This forces $`\Omega_g(T)`$ actual moves on each such run. These blocks partition the positives on the square's $W$ addresses, a fraction $`d^2/(3m)`$ of all positives. This prices physical displacement with all rewrites and reuse allowed.

**Upper bounds for any table.** Partition the $b$ base $W$ selectors into chunks of width $`\lfloor\log b\rfloor`$, the last possibly shorter. In each chunk build every subset OR by adding one selector to an earlier subset. Their total cost is $`O(b^2)`$. Each base row now combines $`O(b/\log b)`$ such signals. Select by its row indicator, taking the OR over rows. Together with the other fields and checks this costs $`O(mb/\log m)`$ gates. On the tape replace the local Walsh copies by a length-$b$ record of $W$ values next to **each** base row. Use the same field checks, skipping these records on strip sweeps. Save the $W$ input pairs on the selected row's value record as it is read, testing the indicated bit, and return there for the copy check. A constant number of sweeps of this $O(mb)$ preparation suffices. These bounds complete the claimed optima.

## Exact boundary

An argument based only on the enlarged observations can certify at most linear costs on this hard example. In contrast, over base rows the count of $`(U_u,V_v,W_j)=(1,1,1)`$ is exactly $`B_{(u,v),W_j}`$. Any disagreement furnishes a named separating triple. Thus for these data there is a precise jump from order two to order three. If the observer were given only the row-doubled, sign-symmetrized counts, odd moments would cancel. The triple statement uses the base rows. One may also expose the differing individual orientation as in the earlier test.

Recovering a table by such observations is distinct from implementing it within a given cost. This is a restriction on proposed lower bounds, with a counting choice of hard tables and no uniform efficient construction of that sequence. It implies no unrestricted class lower bound.
