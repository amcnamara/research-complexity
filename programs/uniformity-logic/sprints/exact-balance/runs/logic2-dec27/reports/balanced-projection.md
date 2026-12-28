# Balanced messages can still share every projected report

28 December 2026 · Supervisor · [Decision obligation](../../../../../OBLIGATIONS.md) · Candidate, independent review open

## Source decisions

Retain [PRIOR's version warning](https://github.com/amcnamara/research-complexity/blob/50a8b16a1a08ca01f95c17c81ee7621e228874c2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/sources.md#monotone-coding-and-the-balance-restriction). Use Gopalan and Guruswami's **journal** Theorem 4 for the parameters. The [2008 conference text, p. 2](https://people.eecs.berkeley.edu/~venkatg/pubs/papers/det-NP-ccc08.pdf#page=2) prints local time $`o(n)`$. The indexed [2007 ECCC report, p. 3](https://eccc.weizmann.ac.il/report/2007/089/download/#page=3) agrees in the relevant passage. Its direct download returned a temporary-unavailability page during this comparison. The [journal author copy, p. 21](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=21) flags an earlier parameter error. [Page 3](https://www.cs.cmu.edu/~venkatg/pubs/papers/det-NP-journal.pdf#page=3) gives even $n$, message length $`2^n`$, encoded length $`2^n\cdot o(n)`$ and deterministic local time $`O(n^{8+o(1)})`$ for approximate decoding on balanced messages. The approximation guarantee there scales as an inverse power of $`\log n`$. The [CLOCK comparison](https://github.com/amcnamara/research-complexity/blob/580b46987362ac889bc73eadc48b04d1c20780f6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-moving/audit.md) already uses that edition.

In [Trevisan's 4 November 2004 text, p. 9](https://theory.stanford.edu/~trevisan/pubs/uniformamp.pdf#page=9), put $`S=2^h`$, $`H=h^t`$ and let $A$ of the $S$ strings be accepted. The filler size before integer rounding is $`mS/H`$. The choice $`m=\lfloor HA/S\rfloor`$ before Claim 8 gives zero on both halves at $`A=0`$. For a repair within that argument take
```math
 m=\lceil H(S-A)/S\rceil,\quad T=\lfloor mS/H\rfloor,
 \qquad S\le A+T\lt S+S/H.
```
The lower bound uses integrality of $`S-A`$ and the upper bound follows from the ceiling. Thus the combined imbalance as a fraction of $`2S`$ is below $`1/H`$. I have no separate verdict on the proceedings edition. Exact simultaneous balance with a common $T$ would force $`A=A'`$ for the two sources. The example below already has equal densities and exact balance. It isolates the cost of splitting a symbol into reports.

## A sharp threshold on one balanced family

Use [PRIOR's literal comparison](https://github.com/amcnamara/research-complexity/blob/98a547bcc7cbc27c7a7a615fafdaed288e456ee4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/literal.md) at
```math
 n=256b,\quad N=2^n,\quad q=2^b,\quad W=8N,\quad
 \epsilon=2^{-36},\quad b\ge37 .
```
There are $N$ labels $`0\le i\lt N`$. The source at label $i$ is run on words of length $`N+i`$ through tick $`2^{n+b}`$ inclusive. All its words there succeed or all fail. The bit vector records those answers. All claims below concern what can be recovered **from the reports alone**. The procedure choosing and reading the reports has no side channel carrying the identity of the vector.

A panel consists of $N$ Boolean functions of the vector, one per row. Its truth vector is repeated eight times and the report can change at most $`\epsilon W`$ bits, separately in each panel. Say that a label affects a row if changing that label alone somewhere on the cube changes the function. Bound the number of rows affected by each label in each panel by $d$. Separate permutations of the input as in the direct tuple projection have $`d=1`$.

Write $B$ for the even labels. For $`0\le a\lt q`$ form $`X_a`$ by reversing membership of both labels of pair $a$ in every consecutive period of $`2q`$ labels. Thus
```math
 X_a(i)={\bf1}_{i\ {\rm even}}\ \mathbin{\mathrm{XOR}}\space
 {\bf1}_{\lfloor i/2\rfloor\bmod q=a}.
 \qquad (1)
```
Each vector is exactly balanced. Each differs from $B$ in $`N/q`$ labels. Two distinct vectors have distance $`2N/q`$. A cyclic tuple of $`2q`$ consecutive labels distinguishes every two addresses at every row. This holds even if only a subset of the addresses is used.

**Low exposure.** If $`d\le\epsilon q`$, all panels can return their results on $B$ for every $`X_a`$. Indeed the changed rows are covered by the sets affected by the $`N/q`$ changed labels, hence at most $`dN/q`$ before repetition. This works for arbitrary Boolean functions, any number of panels and choices based on earlier reports. It uses no special arrangement of the permissible edits across panels. Any list guaranteed to contain a vector at distance **strictly below** $`N/q`$ from the truth must contain at least as many entries as there are possible addresses. This follows by the triangle inequality on the one common transcript. Allowing distance equal to $`N/q`$ would admit $B$ alone.

**One extra affected row per label suffices.** Set $`d=\epsilon q+1`$, so $`d\le q/2`$. Use one panel for each of the $b$ address bits. To test bit $j$, divide the $q$ pair indices into two halves by this bit. Within a half use cyclic order on the remaining $`b-1`$ bits. At output row $i$ take the $d$ labels of the same parity in its period at pair shifts $`0,\ldots,d-1`$ in that order, starting at its own pair. On even rows take AND, on odd rows take OR. Each shift is a permutation and each label affects exactly $d$ rows. All gates are positive.

On $B$ the output stays $B$. On $`X_a`$ it differs precisely at the two parities of each of the $d$ pair positions looking at $a$ in each period. All the changes are confined to the half containing $a$. After repetition that half has $`Wd/q`$ discrepancies from $B$, the other half zero. Each changed report bit reduces this lead by at most one. Its remaining lead is at least
```math
 Wd/q-\epsilon W=W/q\gt0 .
 \qquad (2)
```
Read the heavier half, independently at every bit. This recovers $a$ exactly. The constant number of permitted errors per unit length and the strict recovery radius both matter at the endpoint. The same argument works at any allowance $`0\le\epsilon\lt1/2`$ with $`d=\lfloor\epsilon q\rfloor+1`$ when $`d\le q/2`$.

For example, if the row width is the limiting resource instead, the same lower bound applies whenever each leaf position is a permutation. This threshold is for the specified family (1). The [all-input exchange cost](https://github.com/amcnamara/research-complexity/blob/8c197bfaa4ae56e8681052d6f6f75c1181d16a09/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/unrestricted-rows.md) concerns a larger family of pairs.


## Literal sources and the number of possible addresses

Let $`F_b`$ be the addresses in (1) represented on this shell by a [valid literal table](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) of at most $b$ bits, with the all-or-none condition on each length. Adding unused symbols to the alphabet pads such a table to **exactly** $b$ bits. At low exposure the minimum worst-case list size on this family at the strict radius above is $`|F_b|`$. The upper bound here is information only, by listing the represented vectors. The set is finite and can even be found by exhaustive testing without a time guarantee. Listing all $q$ possible addresses gives a simple alternative.

Here is a direct lower bound on $`|F_b|`$. Use [the row construction](balanced_projection.py) with $`k=\lfloor\sqrt b/20\rfloor`$ for sufficiently large $b$. Every address below $`2^{k^2}`$ works. Start with the three tapes for the length, counter and marks used in [PRIOR's construction](https://github.com/amcnamara/research-complexity/blob/50a8b16a1a08ca01f95c17c81ee7621e228874c2/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-panels/literal.py). Add $k$ tapes for the address.

1. Mark the first added tape at its origin with symbol 3 and advance all added heads. In $k$ steps write successive groups of $k$ bits, one bit per added tape, advancing all these heads. Use groups in decreasing significance, with the lowest bit of each group on the first tape. The input head stays at the first letter. Include both cases for this letter.
2. Count the length $`r=N+i`$ in binary, low digit at the origin encoded by 3 or 4, higher digits by 1 or 2. Increment once per input letter, returning to the low digit after carries. The high part has exactly $`256b`$ digits. Scan them, making a mark for each complete group of 256 digits above a special origin symbol on tape three. Return to the counter origin and leave the mark head at the last of the $b$ marks.
3. Retain the low digit in the state. Compare the next $b$ digits, lowest first, to the address. Move one added head left at a time in cyclic order and read and erase the exposed bit on the next step. All other added heads now face blanks. On a match consume a mark and a counter digit. After $`k^2`$ matches the first added head steps onto its origin marker. Erase it and compare the remaining digits with zeros. No left move is taken from an origin. A mismatch accepts exactly for even $r$, a full match exactly for odd $r$. There is still a counter digit at the end test. Since $`2q`$ divides $N$, this gives (1).

There are at most $r$ trailing ones in aggregate over the increments, by summing $`\lfloor r/2^j\rfloor`$ for $`j\ge1`$. Thus the cost including return scans is at most $`k+5r+O(n)`$ ticks, below the deadline eventually. The code lists $`5k+265`$ states, $`k+3`$ tapes, alphabet size five and $`14k+558`$ rows. Each row has two unary state fields of cost at most $`5k+265`$ each and triples of cost at most 13 each. Counting the header gives width at most $`322k^2+O(k+1)\lt b`$ eventually. Listing takes polynomial time in $b$. In particular
```math
 \lfloor\sqrt b/20\rfloor^2\le\log_2|F_b|\le b .
 \qquad (3)
```

### Sharper estimate conditional on CLOCK

Write $`D(b)=(b\log_2 b)^{2/3}`$ and $`\lambda=-\log_2 x`$ where $`x^3(1+x)=(1-x)^2`$ and $`0\lt x\lt1`$. Assuming the [deadline predicate count (1)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/count.md) and the [bank construction (8)–(11)](https://github.com/amcnamara/research-complexity/blob/d3071c7f6fefe476c6b5a1b960767eb9b6caca3c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-deficit/bank.md), I obtain
```math
 \log_2 |F_b|=\lambda b-\Theta(D(b)).
 \qquad (4)
```

Different addresses differ on this shell at the common deadline, so the predicate count applies. Conversely take $`p=\lfloor\lambda b-C D(b)\rfloor`$ for a sufficiently large fixed $C$. Then $`0\lt p\lt b`$ eventually. Load any $p$ address bits, including leading zeros, for $`p/\lambda+O(D(p))`$ bits. The bank requires a specified first input letter. In a new initial state, on either binary letter write the letter for zero and stay, preserving length. Increment all old state indices by one. For $`K=\Theta((p\log p)^{1/3})`$ bank tapes, the two new rows and relabelling cost $`O(K+p/K)`$ bits by the row and tape counts of (11), within the loss in (4). The one successful load leaves the bank heads passive on blanks. A fixed continuation counts the length, compares the digits as above using the loaded tape with blank terminator, and takes higher address bits zero. This costs $`\mathrm{poly}(b)+O(r\,\mathrm{poly}(b))`$ time. Every other path fails. Thus all $`2^p`$ addresses are available within width $b$ for this choice of $C$. The two CLOCK ingredients for (4) await independent review. Neither is needed for (3) or for the finite threshold.

## Cost of the recovering panels

For a source description $e$ of at most $b$ bits, a panel needs $e$, the index $j$, $b$ and delimiters, a total of $`b+O(\log(b+2))`$ payload bits with binary length fields. Use the [movement loader (9)](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md) for a fixed interpreter. Its rate $`\nu\gt2/5`$ gives width at most $`(5/2)b+o(b)\lt(\log_2 W)/2`$ eventually, including restoration of the input.

Length $`W\le\ell\lt2W`$ represents row $`(\ell-W)\bmod N`$, giving exactly eight copies. Compute the period, parity, half and shifted pair indices by binary arithmetic. For AND require every shifted label, one at a time. For OR guess one of the $d$ allowed shifts and require its label. At each label $i'$ replay $e$ on the first $`N+i'`$ bits of the same word, always available. Include the initial state and the last tick $`2^{n+b}`$. Each replay uses a single legal row choice across all tapes at a step. A branch must supply all the histories it uses. The all-or-none hypothesis makes each row's result exact on every word, even though the prefixes overlap.

With the [joint history and reset costs](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md), each branch including setup, prefix copying and rewind costs
```math
 O\big(d(N+Nq)\,\mathrm{poly}(n)\big)
 =O\big(Nq^2\,\mathrm{poly}(n)\big)
 =o(N^{3/2}).
```
This fits even the rounded deadline $`2^{\lfloor(3/2)\log_2(\ell+1)\rfloor}`$. Listing the $b$ panels, charging all $`bW`$ calls and comparing counts take $`2^{O(N)}`$ total bit time under the moving per-table premise with a common exponent and onset. This costed implication uses the indicated loading and replay results. The exposure bound concerns decoding from separately editable reports. It gives no lower bound with direct access to $e$ and supplies no procedure achieving the error premise. The [independent threshold verdict](https://github.com/amcnamara/research-complexity/blob/a5d1ce655dea95a06ef83179422586bb56bd3906/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-thresholds/review.md) has its original scope.

## Checks and open review

Run `python3 -B balanced_projection.py` here. The first reduced replay caught a missing tape mark in the implementation, corrected before these checks. There were 1,056 full scans with group size one and 98 tests of group size 256 starting the counter at the post-count configuration after actual bank initialization. At $`k=16`$ the zero and all-one addresses used 345 states, 19 tapes and 782 rows. The respective unpadded widths were 350,665 and 351,177 bits. Parsing after padding to $`2^{20}`$ bits preserved both tables. No full scan at that size was attempted. Other checks covered 321 permutations, 1,914 panels, 798,466 bounded edit sets, five endpoint scales and complementary filler rounding.

[BalancedProjection.lean](BalancedProjection.lean) checks the filler inequalities, common filler identity, union bound for affected rows, separation of list entries and the recovery margin at trust zero. The PRIOR literal, noise and exchange controls and CLOCK's first-move and bank controls were replayed. These checks leave the literal construction, asymptotic costs and source applicability as hand arguments. Review (1)–(3) independently of the extra premises for (4) and the costed implication. Decision and priority remain open.
