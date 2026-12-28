# CHECK of prefix counts for the unary table encoding

**Verdict.** I confirm the three-way equivalence under the stated exact image. If polynomial unary decision fails for this same predicate, I also confirm the single common set, its recognition cost, the progression and error statements, the two labels and the upper density bound.

| Implication | Verdict and dependency |
| --- | --- |
| (i) to (ii) and separately (i) to (iii) | Confirmed by exact accumulation with charged output. |
| (ii) to (iii) | Confirmed with smaller positive savings by summing the errors on the exceptional set. |
| (iii) to (i) | Confirmed using the unary table length bound, two windows, exact image and a fixed scale multiplier. |
| (ii) to (i) | Confirmed also directly by the absolute cost of a wrong majority. |
| (iii) to (ii) | Confirmed via (i). The estimator may change. The unrestricted outliers need no magnitude bound. |
| Failure of (i) to common slowness and recognition | Confirmed by finite stabilization and delayed boundaries for one effective sequence of stages. |
| Failure of (i) to long stretches and both labels | Confirmed with the quantifiers below. The label is common within each interval. The zero and identity estimators can force opposite labels. |
| Failure of (i) to upper density | Confirmed separately for every estimator and every fixed pair of positive savings. |

**Review boundary.** I checked `l2-decide` at `9b415c08615df37e88165c6129bac9bae40ccdfd`. The relevant statement is [fields.md, CLOCK case](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md) with its explicit substitutions in [core.md](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/core.md). From [prefix.md](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/prefix.md) I use the image inversion, spacing and cost arguments. The standalone consecutive blocks there use a different encoding. Here the indices form progressions and $`\rho=1/(2p)`$. No verdict on the other encodings, recodings, graph construction, any unconditional decision bound or any class separation follows from this check. The [replay and independent controls](checks.md) specify formal and finite coverage.

**Exposure and test.** I reused a CHECK session that had seen the historical universal clock, square images, two other graph arguments, the sprint, program history, padding and related literature. I did not recall examining this estimator or common set argument. I froze this disclosure and my test at 19:24:13 UTC on 27 December 2026 before accessing evidence for this assignment. I then pinned the designated revision. I tested whether horizon-dependent offsets, spikes near sparse hits, an endpoint tie, a single fast copy or a partial procedure answering just one label could invalidate the argument. The complete frozen record accompanies the verdict.

## Fixed model and accounting

For each positive $n$ there must be one simple undirected graph of maximum degree at most three on which one fixed two-variable sentence with a varying singleton mark succeeds at exactly half the vertices. Its existence contributes one bit $`B(n)`$, irrespective of multiplicities. Set $`B(0)=0`$. I assume, for fixed positive integers $c,d$ and every positive index $j$ with canonical binary numeral $`1y`$,

```math
S(j)=2c\big(2j+4+(j+2)^d\big)^2,\qquad
B(S(j))=U(y),\qquad B(n)=0\ \text{off the image},\qquad p=2d.
```

Here $`U`$ has exactly the given unary table grammar, two length fields $`P(e)P(w)`$ with $`P(z)=1^{|z|}0z`$, and trailing $`1^a`$. Malformed words reject. A branch can accept initially or through joint transition number $`2^a`$, inclusive. The estimator is one deterministic machine on $`1^X`$, producing a signed integer in binary for each $`0\le N\lt X`$. It can share arbitrary work and change all its entries at the next horizon. Charge preparation, all work, indexing and output in the polynomial total time bound. No advice, graph, witness or randomness is available.

A useful equivalence here is between (i) and deterministic time $`2^{O(m+1)}`$ for $U$ on $m$ bits. In the forward direction even writing the unary image takes only this much time. Conversely the strictly increasing integer polynomial is invertible on its image by comparisons on positive indices up to $n$. The inverse has $`O(\log(n+2))`$ bits. Reject misses and handle zero explicitly. Thus the time on the binary word fits a fixed polynomial in the unary length. This comparison uses no completeness theorem.

## Checking the shared label

[The table lemma](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) needs linear **bit** length, independence from the outside word and absence of any later acceptance on a negative seed. I checked all three conditions.

* For seed $x$ of length $m$, take the least $`b\ge1`$ with $`b2^b\ge 2m+1`$. For $`b\gt1`$, minimality gives $`b2^b\lt 4(2m+1)`$. The remaining case includes the empty seed. Also $`b^2\le b2^b`$. These inequalities cover the unary state numbers as well as the tape triples.
* In the pinned description, after reading a counter address the position of each dedicated head is the number of mismatching address bits. This invariant starts from zero and gains one exactly on a mismatch. Only the matching address is at zero. The incorrect bit proposal attempts an illegal left move there. In the correct row each head moved left has positive position. After the restoring row, reversing the address scan removes precisely the outstanding increments. One-sided tapes and simultaneous literal triples are essential. No test for a visible left-end symbol on a blank dedicated tape is used.
* There are $`O(b)`$ states and rows. A pass is reused at every counter value. The unrolled position and remembered bit or carry give only a constant factor per position, and all dedicated heads always read blank. Ordinary scanned tuples have constant multiplicity, including all three possible letters at the stationary outside head. With $`2^b+O(1)`$ tapes each explicit row costs $`O(b+2^b)`$ bits including both unary states. The count header costs the same order. This gives $`k=|e_x|=O(m+1)`$ and polynomial listing time. Neither a random access instruction nor an implicit family of exponentially many scanned tuples is charged as one row.
* The restored bits reproduce the padded $`P(x)`$ in order. Delimiters on ordinary tapes suffice to rewind and discard padding, including when $x$ is empty. A fixed interpreter acts only on that copy. For a valid inner word the deadline exponent is at most $m$, all counts and row widths are bounded by the input length up to constants, and the visited region on each simulated tape grows by at most one per joint step. Polynomial overhead in the input length and bounded trace length is enough. Parsing failures, the initial final state, exact last step, forbidden exits and exhausted time can all be handled within the bound. The final state has no outgoing rows. No acceptance is permitted during preparation. A fixed integer $`K_0`$ bounds the branch time by $`2^{K_0(m+1)}`$ including preparation. Ignoring the outside tape except for preserving its first symbol makes this uniform in its length. Consequently no outside word or larger deadline can turn a negative seed positive. A positive seed need only succeed at the designated budgets.

This is a hand check of the row and branch bounds. I did not implement the interpreter or certify a compiled transition table.

## Window geometry and signed errors

Write $`J=2^\ell`$. Choose fixed $`h_0`$ with $`2^{h_0}\ge 2c(8+4^d)^2`$. For $`h=p\ell+h_0+j_0`$, $`0\le j_0\lt p`$, the horizon $`X=2^h`$ satisfies $`S(2J)\le X=\Theta(J^p)`$. Indeed $`4J+4\le8J^d`$ and $`(2J+2)^d\le4^d J^d`$. Throughout $`[J,2J]`$ the sizes are uniformly $`\Theta(X)`$. Factoring the difference of squares gives consecutive gaps at least $`G=J^{p-1}`$, since the inner difference is at least $`J^{d-1}`$ and the sum at least $`2J^d`$. This includes $`d=1`$.

For $`\ell\ge L(m+1)`$ with sufficiently large fixed $L$, the deadline $a$ is $`K_0(m+1)`$ or one more, chosen for parity. Set

```math
r=(\ell-2-a)/2-k\ge2,\qquad W=2^r,\qquad
D=2^{\ell-2k-1},\qquad Q=DG/4.
```

The numerals $`1P(e_x)P(w)1^a`$ with $`|w|=r`$ occupy $W$ indices of step $`2^a`$, retaining leading zeros of $w$. They lie in the second half of the bin of width $D$ starting at $A$ with prefix $`1P(e_x)`$. All have label $`U(x)`$.

Two independent checks protect the baselines.

1. Any valid table ends in zero because every integer has a unary terminator, even for zero rows. Incrementing the fixed-width description stays in range and ends in one. In this grammar the entire next table is therefore invalid.
2. Even if that neighbor could accept every framed suffix, the first quarter of each bin has suffix beginning `00`. This forces the empty word followed by an illegal deadline. More precisely the first possible framed suffix has offset $`D/2-1`$, the empty word followed only by ones. All nonempty words start in the second half. This gives an adverse control independent of table semantics.

Thus the two raw windows of length $Q$ starting at $`S(A)`$ and $`S(A+D)`$ lie strictly before their respective quarter ends and below $X$. They are disjoint. Since $`C(N)=\sum_{1\le n\le N}B(n)`$ includes its endpoint, invalidity at each start also matters. Both true windows are constant, and **any** cross-window difference, right minus left, counts precisely the hits in the first bin. This is zero for a negative seed and at least $W$ for a positive seed. Additional deadlines can only increase the latter count. An additive offset common to both windows cancels even if changed independently at each horizon.

For equal-offset pairs the parent votes one at an estimated difference of at least $`W/2`$, with majority ties also going to one. A wrong pair has signed endpoint errors whose difference has magnitude at least $`W/2`$. Hence its absolute error sum is at least $`W/2`$ and some endpoint has error at least $`W/4`$. A wrong majority costs at least $`Q/2`$ **distinct** such entries and at least $`QW/4`$ total absolute error. The latter also follows by charging the two errors together before picking the larger one. This rules out success by concentrating all errors on sparse image points. The [finite tie witnesses](checks.md) show why the non-strict error comparison matters.

## The implication checks

For (i) to each estimate guarantee, compute the exact integer totals by one pass with at most $X$ calls and $`O(\log(X+2))`$ bits per total. Even writing all the unary queries and outputs is polynomial in $X$. For (ii) to (iii), use threshold $`X^{\rho-\epsilon/2}`$ if (ii) holds with saving $`\epsilon`$. The sum bound gives at most $`O(X^{1-\epsilon/2})`$ exceptional entries. This is strictly fewer than $`X^{1-\epsilon/4}`$ eventually, including the implicit constant.

For the reverse implications, the window calculation gives exact losses at both thresholds.

```math
\begin{aligned}
\rho h-\log_2(W/4)&=(h_0+j_0)/(2p)+k+a/2+3,\\[0pt]
h-\log_2(Q/2)&=h_0+j_0+2k+4 .
\end{aligned}
```

Both are $`O(m+1)`$ with constants independent of $h$. Take $`\ell=R(m+1)`$ for a sufficiently large **fixed** integer $R$ and take residue zero. For any preassigned $`\eta\gt0`$ the two losses can then each be bounded by $`\eta h`$. A wrong majority would entail

```math
\#\{N:\ |H_X(N)-C(N)|\ge X^{\rho-\eta}\}\ge X^{1-\eta},
\qquad
X^{-1}\sum_{N=0}^{X-1}|H_X(N)-C(N)|\ge X^{\rho-2\eta}.
```

For (iii) take $`\eta\lt\min(\epsilon,\delta)`$. The count contradicts the strict tail guarantee. For (ii) take $`2\eta\lt\epsilon`$ to absorb any constant in the mean bound. In either case the vote is forced correct on every sufficiently long seed. The same machine and scale multiplier apply to all of them. The full table, unary input, binary arithmetic, even repeated scans to access every pair, fit $`X^{O(1)}=2^{O(m+1)}`$ time because the total output length is charged. Finite exceptions can be fixed once. The image comparison then yields (i). This uses no procedure for finding the savings from the code of an estimator. In particular the implication from (iii) to (ii) uses exact accumulation after this argument, with no bound on the average error of the original exceptional values.

## One set for all sound partial machines

Assume (i) fails. I checked [the stage argument](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/core.md#the-finite-test) with the progression and vote above, including the following order of choices.

**Fixed finite prefix.** Dovetail refutations of deterministic partial unary bit machines. A single incorrect bit on any input suffices. Malformed machines may be silent. The comparison is computable by finite search for $B$. No truth query counts as one step. At input size $n$ use only reports completed within the first $n$ steps of the fixed dovetailing procedure. For each fixed prefix of $s$ machines, all unsound ones in it are eventually listed, while every sound one is always unlisted. No uniform time to recognize this event is assumed.

Call a size free at stage $s$ if none of the first $s$ still unlisted machines returns a bit in $`(n+1)^s`$ steps there. The test costs $`(n+2)^{O(s)}`$ for $`1\le s\le n`$ including the enumeration prefix, machine descriptions and polynomial universal simulation overhead. The scheduled estimator is one of an effective repeating list of deterministic programs with explicit polynomial clocks. Timeouts and malformed outputs can give zero tables. Every allowed estimator has at least one adequate global clock and recurs with it infinitely often.

**Existence at a stage.** Fix $s$, its estimator and a lower cutoff $T$. For one seed of length $m$ use all integer exponents from

```math
u=p(L+s)(m+1)+h_0,\qquad
v=p(s+1)(L+s)(m+1)+h_0-1.
```

The stage requires all designated progression sizes at every such exponent to be at least $T$ and free, and at least half of the exponent majorities to be wrong against the one bit $`U(x)`$.

Suppose qualifying lengths were bounded. For all sufficiently large $m$ every designated size exceeds both $T$ and the stabilization threshold for this finite machine prefix. A single bounded response from an unlisted machine, on **any** designated copy at **any** exponent, gives the correct seed bit. This includes procedures that respond on just one label. If no such response occurs, all sizes are free. Failure of qualification then means **strictly more than half** of the exponent majorities are correct. Their majority gives the same seed bit. An even split would have qualified. No estimator needs to agree with itself across horizons.

These alternatives use only bounded computations on the large inputs. For fixed $s$, $`2^v=2^{O_s(m+1)}`$ and both the number and cost of computations are polynomial in $`2^v`$. This includes repeated truncated enumeration, checks of every copy, polynomially clocked simulations, full estimator runs at every exponent and all output scans. The cutoff and initial exceptions may depend on this fixed stage. Exact truth and the stabilization threshold are unnecessary as runtime oracles. This would give the deterministic exponential bound excluded by failure of (i). Hence each stage has qualifying seeds of arbitrarily large length.

**Delayed recognition.** Use the first qualifying seed in a fixed effective order by length and then lexicographically. The actual search on $`(s,R_s)`$ can spend unbounded finite time checking the truth of each candidate. It neither consults membership in $K$ nor needs its own eventual runtime. With $`R_1=2`$, let $`t_s`$ count its steps and $`X_s=2^v`$ be the largest selected horizon. The next cut is

```math
R_{s+1}=\max\{2^{R_s},t_s+1,X_s+1\}.
```

On $`[R_s,R_{s+1})`$ include **all** free sizes at stage $s$, excluding sizes below two globally. This contains the selected sizes because they are free, at least $`R_s`$ and at most $`X_s`$. No final membership test must reconstruct the chosen seed.

For a query $`n\ge2`$ advance past a reached stage exactly when $`2^{R_s}\le n`$, $`t_s\lt n`$ and $`X_s\lt n`$. If the tower is too large, stop. Otherwise at most $n$ steps of search suffice. Timeout, time equal to $n$, or horizon equal to $n$ all keep the query in this stage. Tower equality alone allows advancement. Compare powers via bit lengths before expansion. Cap the **boundary arithmetic** above $n$, preserving the actual bounded search simulation. A conventional step simulation stores at most polynomially much configuration in this prefix, and its output exponent, if present, can be compared before expanding $`2^v`$. This justifies the truncated report used in [Delay.lean](Delay.lean).

There are $`O(1+\log^* n)`$ visited stages by the iterated exponential lower bound, with polynomial work per visited stage before the final free test. The stage index is at most $n$. Thus the total unary time is $`(n+2)^{O(1+\log^* n)}`$. Every fixed sound machine stays unlisted, and eventually both its index and any fixed polynomial time bound are covered forever. Earlier stages contain only finitely many sizes. The single $K$ therefore has the asserted simultaneous slowness, including for machines silent on all but one label.

## Stretches, labels and density

Fix an estimator and pass to stages with one adequate clock for it. Here $`s\to\infty`$, $`u\to\infty`$ and $`v+1=(s+1)u-sh_0`$, so $`v/u\to\infty`$. The same seed gives the same label throughout a stage. For every $h$ in the interval, $`(m+1)/\ell\le1/(L+s)`$. The displayed loss identities yield relative losses $`O(1/(L+s))`$ uniformly over this interval, even if adjacent exponents use different deadlines for parity. Thus at every exponent $K$ contains the stated progression of $`X^{\rho-o(1)}`$ indices mapped to sizes $`\Theta(X)`$. At least half of the exponents also give $`X^{1-o(1)}`$ distinct raw entries with error at least $`X^{\rho-o(1)}`$. The raw error locations need not belong to $K$.

The all-zero estimator always votes zero and forces a positive selected seed. The identity estimator always votes one because the starts differ by at least $`DG\ge W`$, and forces a negative seed. Both repeat infinitely often. There is no prescribed alternation or requirement that one estimator witness both labels.

For each fixed positive pair of savings, all sufficiently late wrong majorities on this subsequence violate (iii). If $`F`$ denotes the violating exponents, then $`2|F\cap[1,v]|\ge v-u+1`$ along those endpoints. Division by $`2v`$ gives upper natural density at least one half. This argument supplies neither a lower density estimate nor errors at every exponent.

## Related work and decision

* [Hemachandra and Rudich, 1990, proof of Theorem 2.1, Definition 1.2 and Theorem 5.1](https://www.sciencedirect.com/science/article/pii/002200009090038M) already use a difference of two ranks surrounding a block and study short lists containing the true rank. [Goldsmith, Ogihara and Rothe, 2000, Section 4 and Theorem 4.2](https://www.cs.uky.edu/`goldsmit/papers/tallysets.pdf#page=16) give a related exact-list criterion for a class of counting functions. Here one fixed unary predicate has one additive estimate per raw argument. Even a large collection of completely wrong values is allowed. The two wide windows and explicit loss exponents address this distinction.
* [Orponen and Schöning, 1986, Proposition 3.2 and Theorems 3.4, 4.3 and 4.6](https://www.sciencedirect.com/science/article/pii/S0019995886800249) establish the general core method, including low recognition cost for recursive problems outside polynomial time and nonsparse cores under extra assumptions. Bare existence with a slow superpolynomial time budget is already classical. Ordinary string sparsity would hold for every unary subset here. The extra requirement checked above is simultaneous coverage of same-label progressions for sound partial procedures together with large errors on raw entries for a recurring estimator.
* [Fortnow and Santhanam, v1, Definitions 1–3](https://arxiv.org/pdf/1012.2034v1#page=5) ask for agreement throughout stretches of input lengths. Here the fraction controls failures at dyadic exponents, and progression coverage applies at every exponent in the interval. These are distinct quantifiers.

I searched the local program and historical records, semantic search, academic graph and public texts for cores, padding, robust simulation, census and ranking. I checked both citation directions under the journal identifiers above and also `arXiv:cs/9809002` and `arXiv:1012.2034` where linked. The local coverage included S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv snapshot 316 with metadata through 2026-12-25, Crossref to arXiv from July 2026 and selected updates. Reference lists were incomplete. I used the published ranking, core and census articles and the robust simulation preprint. I did not compare every edition or exhaust citation chains. Priority remains open.

**Decision for the register.** Retain the implications under the exact-image premise. Reassess the windows if the grammar, index order or image changes. The next missing step for a decision result is evidence for either side of (i) for this fixed predicate. A separate realization argument is needed to instantiate the exact image. The checks here settle neither question.
