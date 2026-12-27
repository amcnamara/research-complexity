# A fixed fraction of the address length leaves a tape gap

**Candidate for the barrier obligation.** Put $`m=2^a`$, $`k=\lfloor\delta a\rfloor`$, $`0\lt\delta\lt1`$ fixed, $`w\le a^2`$ and $`w/a\to\infty`$. For the [signed decisions and observations](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) of the preceding ticket, the following hold.

1. **Every profile** admits at most $`2^{O_\delta(ma)}`$ tables. The upper bound needs just the base pattern counts.
2. For **$`\delta=1/8`$** and every such width sequence, for all sufficiently large $a$ there is one profile with $`2^{(8-o(1))ma}`$ compatible tables. **Every member of this profile** has optimal gate count $`\Theta(m)`$. One member has optimal prepared head movement $`\Theta(m)`$ and another has $`\Theta(ma)`$. The hard sequence works against every fixed control, including a fresh choice of layout and preparation at each length.

Consequently the ratio hidden from a movement bound can grow like $`\log m`$ with all these observations. Comparing the number of tables in a single profile with the overall number of small circuits runs out of strength at linear gate size. The circuit bound in item 2 uses the particular forced columns in that profile.

## Decision and observations

Use $`c=a+1+w`$ named columns on the $m$ binary strings $x$ of length $a$ in lexicographic order. The table $B$ consists of the $a$ address digits, zero and $w$ data columns. Require distinct columns even up to complementation. Fields $I,J,y,K,L$ have lengths $`2m,2c,m,2c,2m`$ and total length $`n=5m+4c`$. Require exactly one set bit in each of $I,J$, indicating a row and sign $`(x,\alpha)`$ and a column and sign $`(z,\beta)`$, signs adjacent in order zero then one. Require $`K,L`$ to reverse $`J,I`$ respectively. With these conditions, accept exactly for
```math
\bigoplus_i y_i=B_{x,z}\oplus\alpha\oplus\beta .
```
Reject all malformed words. A disagreement in an entry gives different decisions even at zero signs with correct mirrors and zero payload.

Retain the following observations in the displayed order of fields.

* All prefix versus suffix answer matrices up to coherent bijections of the two trees, the residual graph with both terminals and all labels except at the first payload bit, and the per-address payload tables up to the same left toggle. The only allowed change of bits toggles this pivot by the local addresses at the corresponding end. The maps are hidden.
* All labelled verdict counts leaving a payload bit or both copies of one entire address field free. For every raw position subset, the bit saying whether projection to those positions identifies each positive uniquely among positives.
* Every named pattern count through order $k$ on the base columns, including the digits. Allow complements and the version adding a complemented copy of every row.

The [fixed observations argument](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#exact-comparison) applies verbatim to the first two items. The pivot side knows its end's addresses and can toggle by the table difference. The two toggles agree on valid mirrors. Invalid addresses or mirrors still reject. A free payload bit or opposite signs of a free address balance the conditional counts on structurally valid completions. The recovery argument uses that distinct base rows and distinct base columns each agree and disagree somewhere. The digits and zero ensure this for rows and the distinctness rule ensures it for columns. In the last item complements permute patterns, and adding flipped rows adds the corresponding flipped counts.

## Bounding every profile

All logs are binary. Take one compatible table with row set $Y$, let $U$ be the union of the row sets of **all** compatible tables, and let $`d=\lfloor k/2\rfloor`$. Assume $`d\ge1`$. Write $`V_j(U)`$ for restrictions to $U$ of real polynomials of total degree at most $j$. Equivalently this is the span of indicators specifying a pattern on at most $j$ coordinates, since those indicators expand into squarefree monomials and powers of bits reduce to bits.

**Rank transfer.** Every polynomial $P$ of degree at most $d$ that vanishes on $Y$ vanishes on $U$. Indeed the sum of $`P^2`$ over a table is determined by its pattern counts through order $`2d\le k`$. The sum is zero on $Y$, so every individual square on every other table must vanish. Thus restriction from $`V_d(U)`$ to $Y$ is injective and
```math
r=\dim V_d(U)\le m. \qquad (1)
```
This is the degree closure implication of [Nie and Wang, Proposition 5.2](https://arxiv.org/pdf/1402.3018v2#page=9), with the inclusion in the closure supplied here by positivity. Using a separate rank bound for each table would miss the common constraint.

**An elementary finite bound.** For any positive integer $q$ satisfying $`\binom{qd}{d}\gt m`$,
```math
|U|\le r^q\le m^q. \qquad (2)
```
In fact no set of $`qd`$ coordinates realizes all bit patterns on $U$. Otherwise the products on its different $d$-subsets would be independent in $`V_d(U)`$. Evaluating on patterns with ones exactly on each such subset gives an identity matrix. Larger sets cannot realize every pattern either.

On any such set $S$ missing a pattern, that pattern's indicator is zero. Two indicators whose patterns differ at just one coordinate sum to the indicator on the other coordinates. Walking from the missing pattern by one-bit flips shows that **every** indicator on $S$ is in the span of those on smaller sets. Equivalently, expanding the missing pattern expresses the squarefree monomial on $S$ as a combination of strictly lower degrees, since its coefficient is a sign. By induction all indicators lie in $`V_{qd}(U)`$, including point indicators. This space therefore has dimension $`|U|`$.

Split every pattern of size at most $`qd`$ into $q$ pieces of at most $d$ coordinates, allowing empty pieces. Its indicator is the product of the $q$ corresponding indicators. Expanding each in a fixed basis of $`V_d(U)`$ leaves at most $`r^q`$ ordered products spanning the whole space, proving (2).

Take $`q=2^{\lfloor a/d\rfloor+1}`$. There are at least $`q^d\gt 2^a`$ different $d$-subsets of a $`qd`$-set by taking one element of each of $d$ groups of size $q$. Since $`d/a\to\delta/2`$, this $q$ is bounded in terms of $`\delta`$ alone. The table is an ordered list of $m$ rows from $U$. Thus its profile contains at most
```math
|U|^m\le m^{qm}=2^{qma}. \qquad (3)
```
One can also partition $U$ by the address digits and bound the product of the $m$ part sizes by $`(|U|/m)^m`$. A stronger route to (3) uses [Golovnev et al., Corollary 1.4](https://arxiv.org/pdf/2405.10277v1#page=6). On the binary evaluation matrix of squarefree monomials of degree at most $d$, rank over the two-element field is at most real rank, since an odd determinant is nonzero over the reals. Their bound thus gives $`\sum_{i=0}^d\binom{\lfloor\log|U|\rfloor}{i}\le m`$. It implies $`\log|U|\lt 1+d\,m^{1/d}=O_\delta(a)`$ by $`\binom{j}{d}\ge(j/d)^d`$ for $`j\ge d`$. No external rank estimate is needed in (2).

## Matching the order of the count

Fix $`k=\lfloor a/8\rfloor`$ and use $`8a`$ active data columns. For large $a$ the remaining $`w-8a`$ columns can be filled as follows. Use the [block decomposition](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#many-choices-in-one-profile)
```math
t=\lceil\log a\rceil,\quad G=2^t,\quad H=G^2,\quad b=3t,\quad
\ell=a-b,\quad h=2^\ell,\quad m=GHh.
```
The first $b$ digits name one of $`GH`$ blocks of $h$ rows. Each padding column is the indicator of a different block. There are enough since $`GH\ge a^3`$. They have distinct supports of size $`h\lt m/2`$, so they are nonconstant, distinct up to complements and different from all digits in either polarity.

**The profile fixes every padding entry.** Eventually $`b+1\le k`$. For each assignment of the high digits the count of ones in a padding column is either zero or $h$, forcing the bit on the whole block. Thus every compatible table is specified by at most $`T=8ma`$ active bits.

Within a block vary an $`h\times 8a`$ array. Require nonconstant columns distinct up to complementation from each other and the $`\ell`$ low digits. This excludes at most a fraction
```math
2^{1-h}\left(8a(\ell+1)+\binom{8a}{2}\right)=o(1).
```
It also excludes collisions with any high digit, padding column or zero since all these are constant inside a block.

Group the surviving arrays by their counts of simultaneous ones on every subset of at most $k$ of their $`p=\ell+8a\le9a`$ low digits and active columns. Inclusion-exclusion recovers every other pattern on the same subsets. This saves the factor for bit assignments in the [earlier count](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#many-choices-in-one-profile). The number of coordinates satisfies
```math
D=\sum_{i=0}^k\binom pi
\le 72^k(1+1/72)^p
\le (72e)^{a/8}=o(h), \qquad (4)
```
where $e$ is the base of natural logarithms. Indeed $`72e\lt256`$ and $`h\ge m/(8a^3)`$. The log number of groups is at most $`D\log(h+1)=o(ha)`$.

A largest group thus has at least $`2^{8ha-o(ha)}`$ members. Repeat one member throughout for the easy table. Also take independent choices from this group in every block. A query involving any number of padding or high columns simply selects which blocks contribute. Within each of those blocks all the remaining named counts agree. This gives a single profile with
```math
2^{T-o(T)}\le\#\{\text{compatible tables}\}\le 2^T. \qquad (5)
```
The count is for distinct decisions because of the entry tests. No product structure on the entries of a chosen local array is assumed.

## Gate costs and the limit of counting

Charge every binary AND or OR, unary NOT and constant gate once, with free wiring, output selection, input access and fan-out in a nonuniform circuit. Every payload bit is essential, giving the $`m-1`$ lower bound by counting fan-in in the output cone.

For an arbitrary member of (5), validate both one-hot fields and their reverse copies and compute signs and parity with $`O(m+c)`$ gates. Combine sign pairs into base indicators. A balanced OR tree on the row indicators supplies block indicators and every digit by taking the OR of right-child signals at each level. The sum of level sizes is linear. Test the selected digit or padding column by gating its signal with its base column selector. Zero contributes nothing.

Partition the active column selectors into eight groups of $a$ each. In each group form all subset ORs by adding one selector to a smaller subset, at most $`2^a=m`$ gates per group with shared zero. Each row can now select eight wires according to its active entries, OR them and gate the result by the row indicator. Combine these results and the check-column contributions with the signs, parity and validity bits. This costs $`O(m)`$ for the **entire** profile, independently of how to find the table from its counts.

For an arbitrary profile, (3) by itself has a different consequence. The usual topological list of $s$ gates and an output has at most
```math
(s+1)(n+s+2)\big(5(n+s+2)^2\big)^s
```
possible descriptions. Its logarithmic budget already exceeds (3)'s log bound for a sufficiently large constant times $m$ gates. Even counting distinct easy decisions across profiles cannot fix this comparison. For any fixed integer $`L\gt q`$, leave $`La`$ active columns arbitrary and pad as above. All but an $`o(1)`$ fraction of those arrays obey distinctness by the same collision estimate. They give $`2^{Lma-o(ma)}`$ distinct decisions using $`O(Lm)`$ gates by the same subset construction. Here one may take a fixed upper bound on $q$ for the chosen $`\delta`$.

Thus a count comparing the size of one profile with **all** decisions of small gate size cannot force a superlinear gate bound. A count restricted to small circuits satisfying that profile, or another structural argument, could behave differently. No gate upper bound for general profiles follows from the length of an index into a family.

## Prepared work-head movement

Use a deterministic finite control with pausable one-way input and a permanent end marker. The work tape has a fixed finite alphabet and one head writing at its current cell and moving at most one cell per step. There is no clock, absolute coordinate, jump or reset. Allow arbitrary starting contents, state and head position common to all inputs of the decision, and any fixed permutation of the input slots. Count work moves through halt. Require halting, exactness and wrong-length rejection with that preparation. Fix sufficiently large constant state and alphabet bounds for pointwise optimization. Each upper bound uses one control for all parameters.

**Linear member.** Use the [repeated lookup reader](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#implementing-the-easy-decision) with the padding stored at block headers. In the original input order each column field has three pieces, high digits, then low digits with zero and active columns, then padding. The mirror reverses them.

Prepare $G$ regions each containing $H$ blocks. Each block has a header with separate runs for high digits and padding, and a strip of $h$ row cells. At the end of each region put one lookup table, with $h$ live records in local order storing the middle piece of the column values in the repeated array. All boundaries use marks and constant tracks on this tape. Each region occupies
```math
O\big(H(h+b+w)+h(\ell+1+8a)\big)=O(Hh)
```
since $`b+w=O(h)`$ and $`a=O(H)`$. All $G$ copies are charged.

1. Sweep all strips, checking and saving one pair of $I$ per cell. Return to the active pair, mark its block and place a scratch mark on each earlier cell of that strip.
2. Pause input. Sweep just that region repeatedly. Keep every second scratch mark starting with the second, and remember the parity of the old mark count. Retain live records whose zero-based rank among previously live records has that parity. Count survivors up to two, stopping at one. The target rank equals the mark count initially and both are halved with rounding down each round. Thus $`\ell`$ rounds suffice, without a clock or a length register.
3. For $J$ save the high pairs in the marked header, the middle pairs in the surviving record and the padding pairs back in that header. Check one-hot validity across all three pieces, retaining the selected bit and sign. Rewind and read $y$ with one parity update per strip cell.
4. Return to the marked block to compare $K$ against the saved padding pairs backwards, then the selected record backwards and the high pairs backwards. Reverse both bits within each pair as well. From the end compare $L$ against the saved strip pairs backwards. Check the marker and parity with the saved signs and entry. Reject any failed validity or copy check, premature marker or extra input.

All travel outside the repeated scans takes a constant number of full or partial sweeps, including changes of piece. The cost is $`O(m+\ell Hh)=O(m)`$ since $`G\ge a`$. For every table in (5) there is also a direct $`O(ma)`$ reader. Keep the same headers, put the middle record beside **each** row cell and use the active row's own record in steps 3 and 4, omitting step 2. Its layout costs $`O(m a+GH(b+w))=O(ma)`$ cells. The same validity and marker checks apply.

The [linear baseline](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#implementing-the-easy-decision) holds for all layouts. An accepting run must reach the marker. During a stationary work-head stretch, two arrivals after input advances with identical state and work symbol would permit repetition of the intervening input segment, accepting a longer word. The entire work tape agrees at those arrivals. Hence with $Q$ states, $g$ work symbols and $M$ moves there are at most $`(M+1)Qg+M`$ advances, forcing $`M=\Omega(m)`$.

**A single hard sequence.** Fix the two signs and all payload bits except the pivot. For each of the $`T=8ma`$ active entries use the two valid words varying the pivot. Exactly one must be accepted. For $`g\ge2`$ put
```math
R=\lfloor T/(32\log g)\rfloor .
```
For one control list the test words accepting through halt without ever leaving radius $R$ of the starting cell. The layout, state and $`2R+1`$ initial symbols determine this list. Stop a simulation at exit or at a repeated complete local configuration including the input position. Unvisited cells and an absolute starting coordinate supply no extra information.

Over all signs, nonpivot payloads, permutations and preparations at most
```math
4\cdot 2^{m-1}n!\,Q\,g^{2R+1}
```
lists are possible per control. Here the permutation term is substantial. Since $`n=5m+O(a^2)`$,
```math
\log(n!)\le (5+o(1))ma=(5/8+o(1))T,\qquad
(2R+1)\log g\le T/16+\log g.
```
Include all controls with $`Q,g\le a`$ at once. Transition descriptions use $`O(a^2\log a)=o(T)`$ bits. Smaller alphabets can be padded to two symbols. These estimates are uniform for the included controls.

Discard lists accepting both words of a pair. Each remaining list of at least $`3T/4`$ acceptances names and fixes at least $`3T/4`$ active entries. At most $`2^{T/4}`$ assignments in the unrestricted active cube agree with it. The union of bad assignments therefore has size at most
```math
2^{(5/8+1/16+1/4+o(1))T}=2^{(15/16+o(1))T}.
```
By (5) choose a surviving table at each large length. For every fixed control eventually every exact layout and common preparation must leave the radius on more than one quarter of the positives in **each** such active test set. Those runs move $`\Omega_g(ma)`$ even in physical displacement. This proves the worst-case gap. The active columns may form a vanishing fraction of all columns, so this argument gives no constant-fraction assertion over all positives.

**First extra observation.** The pair can even have a specified first difference at order $`k+1`$. As in the [parity-face variant](https://github.com/amcnamara/research-complexity/blob/f430184e6a5a7bd199f9913a4eda499990e6c178/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-marginals/marginals.md#a-specified-first-difference-for-the-separated-pair), include one extra count in the ordinary local grouping, namely the first $k$ low digits zero and the first active bit one. Reserve the block of high zeros. On its face with the remaining $`\ell-k`$ low digits zero use parity of those first $k$ digits versus opposite parity for that active bit. Set all other active entries there and off the face in the reserved block to zero. Through order $k$ a test seeing the change leaves a parity digit free. The extra base count differs by exactly one. Ordinary blocks still ensure distinctness. The extra count costs at most $`\log(h+1)`$ bits per block and the reserved block removes only $`8ha=o(T)`$ bits. A second lookup track with a header flag suffices on the easy side. All preceding orders of cost persist. Either parity choice can accompany a cheap table, so distinguishing these decisions alone does not certify the movement cost.
