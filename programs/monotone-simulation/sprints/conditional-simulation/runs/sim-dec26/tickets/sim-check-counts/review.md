# Recovering all bits from a fixed family of subset counts

**Confirmed for the assigned statement.** For each fixed $`0\lt\beta\le 1`$, all sufficiently large $N$ and every integer $`N^\beta\le m\le N`$, set $`g=\lceil\sqrt{\log_2 N}\rceil`$. One family of $`O_\beta(m/\log_2 m)`$ subsets works for every integer $`0\le a\le m`$. From their unary count thresholds alone, positive circuits recover all $m$ bits simultaneously when $`a\le |X|\le a+g`$. Each output is increasing in the coordinatewise order on arbitrary threshold assignments. One polynomial pays for measuring the counts and decoding every start. The proof uses nonuniform binary AND and OR of arbitrary depth with free constants, wires, sharing and fan-out. It needs no ordinary circuit hypothesis.

The source is [sim-table-terminal, decoder.md](https://github.com/amcnamara/research-complexity/blob/f317360fbcbf746bfb0ccd82abd9e96da436311c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.md) at `f317360fbcbf746bfb0ccd82abd9e96da436311c`. I checked (6)–(8), including the proof through (12) and its size accounting. I verified the 16 hashes of the default pin against `git show`. The verdict excludes the converse, signed applications and later work.

**Prior exposure.** I previously checked related band, threshold, mask, placement and size arguments in this run through `sim-check-degrees`. I may have encountered leads about count decoding. I had not deliberately verified this exact claim. The recorded exposure and adverse test preceded the deferred reading and disclosure. The first test was whether all counts could increase weakly while a true coordinate disappeared within one band. A separate size test was necessary even if no such pair existed.

## What the measurements rule out

Write $`q_D(X)=\sum_{i\in D}X_i`$. For actual words, coordinatewise order of all unary thresholds is equivalent to order of these counts. An injective row code alone can still fail the first test. The first recursion of (7) measures the three-bit total and the first two bits. Include the three within-row complementary counts. The words $`(0,0,1)`$ and $`(1,1,0)`$ give respectively

```math
(1,0,0,0,1,1)\ \le\ (2,1,1,0,1,1).
```

The last bit falls. Any increasing decoder for that bit would fail on a band containing both words.

In the proposed family the rows have a common length $b$ after padding. For a target in row $R$ and column $p$, let $`W_j`$ consist of the other rows on the integer line of slope $j$ through $R$, for $`0\le j\le g`$. Two different slopes sharing another grid point would give $`(j-k)(u-x)=0`$ for its first coordinate $u$ and that of the target $x$. Then $`u=x`$ and the second coordinates also agree. Thus the sets of neighbors are disjoint, including when some are empty.

Suppose all measured counts on $X$ are bounded above by the corresponding counts on $Y$, with $`|Y|\le |X|+g`$. Every row total can only increase. If all $`g+1`$ neighbor sets gained weight, the total would rise by at least $`g+1`$. So one set has the same subtotal, and every row in it has the same weight on the two words. On such a row each query and its within-row complement sum to that fixed weight. Both counts are ordered, hence both are equal. The row reconstruction proved below fixes every neighbor bit on this line. Comparing the measured column sums now gives $`X_{R,p}\le Y_{R,p}`$. This treats any number of deletions, balanced or clustered changes, and any final partial row. It proves the order condition directly. Obtaining small positive circuits still requires a construction.

## Row reconstruction and the number of subsets

Start with the one-bit query. Given an $`r\times d`$ binary matrix $A$, the three outputs in (7) on blocks $`x,y,w`$ of lengths $`d,d,r`$ are

```math
u=Ax+Ay+w,\qquad v=Ax+c\mathbf 1-Ay,\qquad c=|y|.
```

The second measurement block uses ordinary subsets because the columns for $y$ use the matrix complement of $A$. The parity of each component of $`u+v-c\mathbf 1=2Ax+w`$ gives the corresponding bit of $w$. Integer halving with the remainder discarded gives $`Ax`$, and $`u-Ax-w`$ gives $`Ay`$. Recursive recovery of both halves proves injectivity. This is an ordinary reconstruction on consistent counts. Its use inside the positive circuit is justified separately below.

The updates $`(r,d)\mapsto(2r+1,2d+r)`$ from $`(1,1)`$ give $`r_h=2^{h+1}-1`$ and $`d_h=1+h2^h`$. At the first $h$ with $`d_h\ge b`$ and $`b\gt1`$ we have

```math
b\le d_h\le 3d_{h-1}\lt3b,\qquad
\log_2 b\le 2h+1,\qquad r_h\le 2(d_h-1)/h .
```

This gives $`O(b/\log b)`$ queries per row for large $b$. Take $`s=\lfloor m^{1/4}\rfloor`$ and $`b=\lceil m/s^2\rceil`$. Then $`s=\Theta(m^{1/4})`$, $`b=\Theta(\sqrt m)`$ and $`m\le s^2 b\lt m+s^2`$. Pad rows and then the matrix inputs by fixed zeros. Restrict every query and its row complement to real positions. Repeated subsets may share thresholds, and empty subsets need only constants.

Count one total and twice the matrix height per row. On the integer grid of side $s$, the intercept of slope $j$ lies from $`-j(s-1)`$ to $`s-1`$, at most $`(j+1)s`$ possibilities. Each nonempty line contributes at most $b$ column subsets. Thus the total number of subsets is bounded by

```math
s^2(1+2r_h)+bs(g+1)(g+2)/2
=O_\beta\!\left(m/\log m+m^{3/4}\log m\right)
=O_\beta(m/\log m).
```

Here $`\log N\le(\log m)/\beta`$, so $`(g+1)^2=O_\beta(\log m)`$ even at the lower endpoint for $m$. The ratio $`(\log m)^2/m^{1/4}`$ tends to zero. All choices so far depend only on $`N,m`$. The count in (8) measures subsets. Each subset supplies multiple threshold wires whose gate costs are included below.

## Why positive decoding works

For the fixed target write $`n_j`$ for the true weight in $`W_j`$, $`L_j=b|W_j|`$, and $z$ for the weight in the remaining rows, including $R$. The partition gives $`z+\sum_j n_j=|X|`$. A unary vector representing an integer contains exactly that many ones. Thus one can sum the counts of disjoint pieces by a threshold on concatenated vectors.

For each $`0\le t\le L_j`$ and row query $`D\subseteq W_j^*`$, where the star denotes all positions of those rows, let $`d=q_D(X)`$ and $`e=q_{W_j^*\setminus D}(X)`$. Obtain $e$ from the complementary query in the same row and the totals of the other rows in this neighborhood. In particular, $`d+e=n_j`$. The positive wires

```math
[d\ge k],\qquad [e\ge t+1-k]
```

represent both signs of the first predicate at $`t=n_j`$. Thresholds outside the possible range are constants. Padding needs no additional measurements. The integer $`t+1-k`$ is a parameter of the gate. No subtraction of a measured count occurs.

In the source proof each gate of the ordinary reconstruction receives a pair of wires. An AND produces the AND of positive wires and the OR of negative wires, and OR uses the dual rule. An ordinary negation exchanges the wires. Induction at the correct subtotal gives the exact bit and its complement throughout. Other guesses can be inconsistent. The resulting circuit contains only positive gates.

The independent [circuit check](circuit.py) uses another implementation. For each feasible query value $k$ form

```math
F_{D,k}=[d\ge k]\wedge[e\ge t-k].
```

At the true subtotal exactly the flag with $`k=d`$ holds. In each pair of measurement rows, AND together the three selected value flags of $`u_i,v_i,c`$. For each possible triple, compute the two child counts and the remainder from the row identity **when wiring the circuit**. Discard out-of-range values. OR each valid term into the indicated child count flags and, for remainder zero, into the corresponding absence flag. The unique true triple at the correct subtotal supplies exactly the true child values. Recurse, using the zero flag for absence at a leaf. Thus even parity and halving can be eliminated from the evaluation of the circuit. There is no branching on measured data.

In either implementation let $`B_{j,t}`$ test whether the acquired column count on the line through $R$ plus the claimed absences in column $p$ of its neighbors is at least $`|W_j|+1`$. At $`t=n_j`$ every neighbor contributes exactly one, including a padded zero with its correct absence flag. This leaves the target bit as the deciding summand, also on a singleton line.

For each $`0\le i\le L_j`$ count one credit for

```math
\bigvee_{t=i}^{L_j}\big([n_j\ge t]\wedge B_{j,t}\big).
```

Let $`C_j`$ count these credits. All guesses above $`n_j`$ fail the guard. If the target is present, the exact guess supplies all $`n_j+1`$ possible credits through index $`n_j`$. If absent, even index $`n_j`$ fails, leaving at most $`n_j`$ credits. This argument allows arbitrary errors at every smaller guess. The final comparison is

```math
z+\sum_{j=0}^g C_j\ \ge\ a+g+1.
```

For a one the score is $`|X|+g+1`$, which passes even at the lower endpoint. For a zero it is at most $`|X|`$, which fails even at the upper endpoint. This covers $`a=0`$, clipped bands and $`a=m`$. Every target uses the same acquired family. The entire decoder is increasing on the full Boolean cube of threshold inputs by gate composition. No test of consistency or band membership is used, and correctness off the band is unspecified.

## Charging every gate

On a list of $`\ell`$ bits, set the threshold at zero to true and impossible positive thresholds to false. For prefix length $i$ and $`1\le k\le i`$ use

```math
T_{i,k}=T_{i-1,k}\vee (x_i\wedge T_{i-1,k-1}).
```

The last bit either supplies the missing one or is unnecessary. This proves the recurrence and gives $`\ell(\ell+1)`$ binary gates for **all** thresholds. In particular, the first stage costs at most $`\sum_D |D|(|D|+1)=O_\beta(m^3)`$ gates from the raw bits. Only the measured threshold wires enter the second stage.

* For one guess there are $`O(m^2)`$ row query signs because the neighborhood has $`O(m)`$ queries, each of length at most $m$. A fresh sum of length $`O(m)`$ for each sign costs $`O(m^4)`$ total. This budget also covers the neighborhood guard, line test and equality flags.
* In ordinary reconstruction there are $`2^{h+1}-1=O(b)`$ recursion nodes per row. Converting unary inputs to binary by exact-value flags at the root takes $`O(b^2\log(b+2))`$ gates. Each node uses at most $`O(b)`$ elementary additions, subtractions, shifts and parity extractions on $`O(\log(b+2))`$ bits. A constant number of extra bits suffices for all consistent intermediates. Dualization has constant overhead. Even copying across every neighbor fits $`O(m^4)`$ per guess.
* The alternative implementation also fits. At a node with $D$ columns there are $`O(D)`$ paired rows and $`O(D^3)`$ possible value triples per pair. Each triple uses a constant number of binary gates, including its contributions to ORs. Both children have fewer than $`D/2`$ columns, so the total over a row is $`O(b^4)`$ by a geometric sum. Summing over neighbors costs $`O(|W_j|b^4)=O(m^4)`$ because $`|W_j|b\le s^2 b=O(m)`$.

Disjointness gives a sharper bound than multiplying the largest range by the number of slopes. For one target the total number of guesses, also the number of credit wires, is

```math
\sum_{j=0}^g(L_j+1)\le bs^2+g+1=O_\beta(m).
```

There is no product of ranges. Suffix ORs take linear size, and one last unary sum of length $`O_\beta(m)`$ per target supplies every start by selecting a wire. Hence $`O_\beta(m^6)`$ gates suffice with sharing across starts. Even full duplication per start fits the source's $`O_\beta(m^7)`$ bound. Summing this latter bound over lengths through $N$ still fits $`O_\beta(N^8)`$. The exponent is independent of the start and length.

## Checks and limits

The [independent circuit](circuit.py) packs test instances into parallel bits. Each counted operation represents one binary gate in the same circuit across those instances. The test checks the acquisition cost against the exact sum above. For fixed dimensions and output indices the decoder receives only the threshold dictionary, uses every candidate regardless of the input word and produces outputs for every start. I compared in-band outputs against the raw bits and separately checked 64 ordered pairs of arbitrary threshold assignments per case, with no unary consistency condition.

| $N$ | $m$ | Words | Targets | Subsets | Acquisition gates | Decoder gates | In-band comparisons | Ordered comparisons |
| ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 16 | 16 | All | 16 | 60 | 424 | 16,116 | 3,145,440 | 17,408 |
| 64 | 17 | All | 17 | 60 | 454 | 23,098 | 8,909,955 | 19,584 |
| $`2^{65}`$ | 17 | All | 17 | 60 | 454 | 28,864 | 19,865,469 | 19,584 |
| 81 | 81 | Sample | 81 | 288 | 5,094 | 1,128,246 | 91,935 | 425,088 |
| 256 | 256 | Sample | 4 | 944 | 44,704 | 9,354,544 | 4,596 | 65,792 |

All 32,017,395 in-band and 547,456 ordered output comparisons passed. The large ambient length with 17 real bits permits $`\beta=1/16`$. The samples include concentrated and dispersed exchanges. At length 256 I checked targets 0, 2, 9 and 255 using zero-based indexing. In particular, replace bit 2 of row zero by bits 0 and 1 there and bit 2 in rows 4 and 5. The weight rises from one to four, exactly the allowed drift. Every measured row count weakly increases. Of the four lines through row zero, all with neighbors, slopes zero and one hide the deletion in column 2. Slopes two and three expose it. The circuit gets both words right. These finite sizes test the construction and circuit accounting. The asymptotic subset estimate follows from the inequalities above.

I also replayed the [pinned tests](https://github.com/amcnamara/research-complexity/blob/f317360fbcbf746bfb0ccd82abd9e96da436311c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/decoder.py). Their counters were 1,022 recoveries, 18,172 line checks, 112,128 scores, 112,017 band checks, 11,808 arbitrary-score checks and 75 short ties. Their tiny row truth tables serve as controls. The independent circuit uses value flags throughout the recursion.

**Formal coverage.** [Domination.lean](Domination.lean) verifies integer line intersection, the order test assuming row detection and the partition bounds, the equality flag and the line test given correct absences. The pinned [Score.lean](https://github.com/amcnamara/research-complexity/blob/f317360fbcbf746bfb0ccd82abd9e96da436311c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-terminal/Score.lean) verifies one recovery step, the threshold signs and the score argument assuming exact tests at the true subtotals. The finite score definition there truncates at the true subtotal. Guards force all omitted terms to zero. Both files passed Lean 4.19.0 with trust zero and warnings fatal. All nine axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The recursive circuit construction, connection to actual subsets, full partition, asymptotics and gate bounds remain hand proofs.

From the checkout root, the [Lean runner](check-lean.sh) expects a built project with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The replay commands use the sibling project here.

```sh
tickets=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets
rev=f317360fbcbf746bfb0ccd82abd9e96da436311c
git show "$rev:$tickets/sim-table-terminal/decoder.py" | python3 -B -
python3 -B "$tickets/sim-check-counts/circuit.py"
sh "$tickets/sim-check-counts/check-lean.sh" ../math
```

## Attribution and decision

[Cantor, opening definition](https://doi.org/10.4153/CJM-1964-009-4) asks for unique determination by intersection sizes. [Cantor and Mills, Section 4, Lemma 3, pp. 44–45](https://doi.org/10.4153/CJM-1966-007-2) use a signed matrix and parity in a recursive recovery step. The binary version in (7) uses the complementary block and an extra total. Unique determination by itself leaves the order obstruction exhibited above. The line measurements, guarded guesses and score comparison supply the positive recovery over multiple weights.

I searched the shared programs and history for positive count decoders and detecting matrices, and searched paper titles and semantic matches for coin weighing, additive group testing and monotone decoding. Coverage included S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and the July 2026 Crossref to arXiv snapshot. The local history was stale and several vector indexes fell back to lexical search. Neither classic DOI resolved to an S2AG corpus entry. The graph returned no outgoing references for `10.1109/TIT.2008.2008139` and displayed only part of the references for `arXiv:2012.00396` and `10.1016/j.dam.2021.11.016`. I checked the two classic papers directly. Priority remains open.

For the `reuse` obligation, accept the common family and the simultaneous positive recovery on the stated band. I found no failed premise within that implication. A separate use must justify access to these measurements and the band promise on all inputs where correctness matters. This review supplies no such application.
