# Many possible NOT inputs at the same observation

**ESCAPE · further deduction.** [The final-gate comparison](host.md) admits a strengthening which also handles arbitrary interleaving. The condition below limits the number of possible vectors at any **one** observation. Which bits can vary, and how others depend on them, need not be fixed in advance. This uses averaging in place of a single assignment of the earlier NOTs. It still does not cover every separator in the desired size range with a useful bound.

## Claim

Use precisely the fixed host, constants, full closures, charged gates and observations of [the assigned experiment](host.md#frozen-comparison), with $`r=\Omega(P)`$ omitted ports. On word $z$ let $`p(z)`$ be the **actual** bits entering all $k$ NOTs in topological order, most significant first. Treat this word also as an integer in $`[0,M-1]`$, $`M=2^k`$. Let $`1\le m\le M`$ bound the number of distinct such integers on promised words with any fixed observation. Thus $m$ is a bound on the size of the image of each observation fiber. No labels or gate positions need be designated as unrestricted.

For $`n\ge2`$, $`1\le d\le n+1`$ and all sufficiently large $v$, a size $s$ circuit satisfying this condition gives
```math
\frac{m n^2}{\log_2(2n)}\le \frac{cv}{\log_2^2 v},
\qquad Md\le cv
\quad\Longrightarrow\quad
H(n,d)\le T s + T(T+1),\quad
R=2m,\quad T=2n(4R^2-2).
\qquad (1)
```
Here $`c\gt0`$ depends only on the fixed host and observation bounds. The [optional minor input](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#optional-sharper-size) allows $`\log_2 v`$ in the denominator on the right of the first condition. A sparse presentation with $E$ nonzeros uses $`m(n+E)`$ in its numerator on the left instead. The expression $H$ for this last variant concerns only those questions.

For instance, it suffices that all but $t$ gates are determined on the promise by their preceding actual inputs and the observations. At most $`2^t`$ transcripts are then possible per observation, by following the tree. It also suffices to permit at most $t$ unrestricted choices on any **path** through this tree, even at different positions on different paths. A binary tree with at most $t$ branchings on any root-to-leaf path has at most $`2^t`$ leaves. In contrast, the [supervisor's prefix comparison](https://github.com/amcnamara/research-complexity/blob/79f99408b301807cfc9377cbc7cce6b34a8452cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-180342-prefixes.md) charges the total number of exceptional prefixes and offers a smaller gate overhead when this number is small. One gate at the end can take $`2^{k-1}`$ exceptional prefixes but gives $`m\le2`$. For the assigned case the [two-copy proof](pair.md) has the cleaner and cheaper bound.

## Prepare copies with a common score

Fix a span predicate $f$ and an interval $`[u,h]`$ with $`h-u+1\le d`$. Write $`X,Y`$ for its true and false words in that interval. Assume both nonempty. Use $R$ disjoint copies, indexed from $0$ through $`R-1`$, with a bypass bit $`z_i`$ on every copy except the last. The new predicate is
```math
f(x_{R-1})\ \land\space
\bigwedge_{i=0}^{R-2}\big(z_i\lor f(x_i)\big).
\qquad (2)
```
Use a direct sum of targets and one extra target column in the appropriate block for each bypass, just as in [the two-copy proof](pair.md). The total data length is $`R n+R-1`$. A sparse presentation has size $`O(R(n+E))`$ by dropping vacuous rows. For the dense presentation compute the [block sums](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#from-columns-to-a-graph-of-local-affine-relations) independently **within each copy** after reducing its ambient dimension to at most $`n+1`$. Each extra target column adds $`O(n)`$ occurrences. Thus the subcubic presentation size is $`O(R n^2/\log_2(2n))`$, including the distinct leaves.

Apply the same [projection with freely placed switches](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/anywhere.md#why-the-same-projection-still-works) as in the assigned proof. Its routing budget is on presentation size, and its terminal budget is on the number of data leaves. By (1) the presentation fits and the number of leaves is $`o(v)`$. In the dense case use $`\log_2(2n)=O(n)`$. In both cases, including the minor variant, we can reserve $`L\ge c_0v`$ independent padding bits for a fixed $`c_0\gt0`$. Use $c$ sufficiently small that $`L\ge6Md`$. The projection is monotone by wires and constants. Every projected word is promised with answer (2), independent of padding. The observation is a function of the **sum of the weights** of the data and padding. In particular at any such score there are at most $m$ different transcripts, even across different stages below. We use no observation invariance outside the projection.

The integer transcript increases weakly on increasing inputs, by its first differing bit. For each $`a\in[0,M-1]`$ there is one monotone test on the host word of size at most $s$ for
```math
(p,\text{answer})\ \ge_{\mathrm{lex}}\ (a,1).
\qquad (3)
```
Replace every NOT output by the complement of the prescribed bit of $a$. Initialize a comparison wire to the resulting output. Scan the producer wires backwards, using OR with the wire at a prescribed zero and AND at a prescribed one. All earlier bits agree at the first mismatch so its producer is correct, and the suffix cannot matter there. On equality the output is correct. The $k$ binary gates of comparison replace the $k$ NOTs and the remaining binary gates are retained only once. This is the [fixed comparison](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#open-an-arbitrary-circuit) with the answer as the last bit.

## A monotone test with a gap for any two laws

For **every** pair of probability laws $`\mu,\nu`$ on $`X,Y`$ respectively, some monotone test $Q$ of size at most $s$ satisfies
```math
\Pr_\mu[Q=1]-\Pr_\nu[Q=1]\ \ge\ 1/R .
\qquad (4)
```
The test is allowed to depend on both laws. Suppose every test instead has strictly smaller gap.

### Align the scores for analysis only

At stage $`i\in[0,R-1]`$, sample the copies with index below $i$ independently from $`\nu`$, and all others independently from $`\mu`$. Set exactly the bypasses with index below $i$ to one. The answer is one. For every integer
```math
w\in J=[Rh+R-1,\ Ru+L],
```
adjust the number of enabled padding bits so that the total score is $w$, always enabling a prefix. This is possible for every sample, since its data weight is between $`Ru`$ and $`Rh+R-1`$. Let $`P_i(w)`$ be the resulting random transcript. It is weakly increasing in $w$ on every fixed sample.

Define the integer
```math
b_i(w)=\max\{a\in[0,M-1]:\Pr[P_i(w)\ge a]\ge 1-i/R\}.
```
The threshold level $`1-i/R`$ is positive. The maximum exists and has positive probability as a value of $`P_i(w)`$, since a gap in support could be skipped. Each $`b_i`$ is nondecreasing. At each fixed score $w$ at most $m$ distinct integers occur among **all** $R$ values, by the observation property.

For $`i+1\lt R`$ and $`w,w+d\in J`$ we claim
```math
b_{i+1}(w+d)\ge b_i(w)+1 .
\qquad (5)
```
Fix the other copies of stage $i$ and let $S$ count their ones plus the $i$ active bypasses. Set $`a=b_i(w)`$. For the test (3) leave only copy $i$ variable and take the fixed padding length
```math
l=w-S-u .
```
This is the padding required at weight $u$, so $`0\le l\le L`$. Thus each such choice really gives one monotone test of size $s$ on the original $n$ bits. In particular the padding **inside this test** does not depend on those bits.

* On a true word $x$, the padding used to form $`P_i(w)`$ has length $`w-S-|x|\le l`$. The test with padding $l$ accepts whenever $`P_i(w)\ge a`$, because the larger word still has answer one.
* On a false word $y$ the fixed-padding test has answer bit zero in (3). A test value of one thus implies transcript at least $`a+1`$. Enable bypass $i$. The score now equals $`w+|y|-u+1\le w+d`$. Increasing the padding to reach score $`w+d`$ is feasible and cannot decrease the transcript. The new input is exactly that of stage $`i+1`$ with this $y$ in position $i$.

The other copies have identical joint law at the two stages. Average the assumed strict failure of (4) for these fixed tests over them. It gives
```math
\Pr[P_{i+1}(w+d)\ge a+1]
\gt \Pr[P_i(w)\ge a]-1/R
\ge 1-(i+1)/R .
```
This proves (5), or already contradicts $`a=M-1`$. There is no need for a single law concentrated on one weight or for correctness of the tests on all words. Only the projected **separator** has to be exact.

### Repetitions force too much growth

Let $I$ be the initial part of $J$ leaving $`(R-1)d`$ further positions, so $`w+(R-1)d\in J`$ for $`w\in I`$. We have
```math
|I|=L+2-R(h-u+1)-(R-1)d
\ \ge\ L+2-(2R-1)d\gt0 .
```
Mark $`(j,w)`$ whenever $`w\in I`$ and $`b_j(w)=b_i(w)`$ for some $`i\lt j`$. There are at least $`R-m=m`$ marks at each $w$. Iterating (5) from that $i$ yields
```math
b_j(w+(j-i)d)\ \ge\ b_i(w)+j-i=b_j(w)+j-i.
\qquad (6)
```
Fix $j$. Starting at its least marked $w$, discard all marks of this curve in the half-open interval $`[w,w+(j-i)d)`$. Then repeat at the least remaining mark. Each such step removes at most $d$ times the gain of $`b_j`$ on that interval, by (6). The intervals have disjoint interiors, lie within $J$ including the right endpoints used to measure gains, and the curve is nondecreasing. Their gains sum to at most $`M-1`$. Hence the total number of marks satisfies
```math
m|I|\le (R-1)d(M-1)
```
since stage zero has none. But $`R=2m\le2M`$ and $`L\ge6Md`$ give $`|I|\gt 2d(M-1)`$. This contradiction proves (4).

## Convert the gap into a deterministic decision

Give every true and false word integer weight one. At each round normalize the current weights on each side separately and choose a test from (4). Multiply the weight of each true word passing this test by $`2R-1`$, and the weight of each false word passing it by $`2R+1`$. Multiply both kinds failing the test by $`2R`$. Write $`U,V`$ for the old total weights and $`A,B`$ for the two passing masses, respectively. The gap inequality gives $`R(AV-BU)\ge UV`$. The new product satisfies
```math
(2RU-A)(2RV+B)
=4R^2 UV-2R(AV-BU)-AB
\le (4R^2-2)UV .
```
If a positive word and a negative word had respectively $`a\le b`$ passing tests after $T$ rounds, their two weights would have product at least $`(4R^2-1)^T`$. For equal counts this follows by pairing factors, and increasing the negative count only helps. But the product of **all** masses on the two sides is at most $`|X||Y|(4R^2-2)^T`$, which is strictly smaller. Indeed for $`D=4R^2-2`$ one has $`(1+1/D)^D\ge2`$ by the binomial theorem and $`T=2nD`$, while $`|X||Y|\lt4^n`$.

Thus one threshold of the passing count separates every pair. Hardwire the $T$ tests and that threshold. The table of all prefix thresholds costs at most $`2\sum_{i=1}^T i=T(T+1)`$ binary gates. This proves (1). There is no sampling in the actual circuit and no run-time computation of weights. Compare [SYNTH's margin method](https://github.com/amcnamara/research-complexity/blob/a008163babec2de9964666206a30ca70b4a580f5/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-serial/margin.md#converse-including-the-equality-case), which allows a second test of opposite sign. The present argument gives a positive gap against every pair of laws and pays directly by integer updates.

## Cost for a growing number of transcripts

Suppose for some fixed $`0\lt\epsilon\le1`$ we have $`m=O(v^{1-\epsilon})`$ on every large host. With $`M=2^k=o(v)`$, choose $d$ the smaller of $`n+1`$ and $`\lfloor cv/M\rfloor`$ for (1). Take
```math
v=\left\lceil C(n^2\log_2(2n))^{1/\epsilon}\right\rceil
```
with $C$ sufficiently large. Then $`v^\epsilon`$ pays for the first condition and $`d\to\infty`$. At $`P^8`$ we get
```math
H(n,d)\le O(n v^{10-2\epsilon})
=O\left(n^{20/\epsilon-3}\log_2^{10/\epsilon-2}(2n)\right).
```
Indeed $`T=O(nv^{2-2\epsilon})`$ and $`T^2=O(Tv^8)`$. At $`P^a`$ use $`O(nv^{a+2-2\epsilon}+n^2v^{4-4\epsilon})`$. With the optional minor premise the same formulas in $v$ use $`v=\lceil Cn^{2/\epsilon}\rceil`$. On a subsequence only, take $n$ a sufficiently small multiple of $`\sqrt{v^\epsilon/\log_2 v}`$ or $`\sqrt{v^\epsilon}`$ respectively, rounded down. These give the corresponding bounds only on the resulting input orders. The [rank-only reverse](host.md#reverse-at-a-fixed-exponent) has $`m=1`$, so the equivalence over fixed exponents persists.

This condition can hold with unrestricted NOTs scattered through the circuit. It gives a stronger necessary test for any attempted escape from the window question. If there is no polynomial bound on growing windows on **any** subsequence, then a successful separator family must have $`m\gt v^{1-\epsilon}`$ eventually for each fixed positive $`\epsilon`$. This is conditional. The estimate permits $m$ as large as $M$, but for example $m$ of order $`v/\log_2 v`$ leaves no growing input order in the first condition of (1). No unrestricted lower bound follows from the argument alone. The quantile and repetition argument is a hand deduction requiring review.

## Verification

[Fibers.lean](Fibers.lean) checks the interval charging lemma by induction on a finite set of marks, induction of the gains from (5), the implication from a repeated value to a paid interval, and the integer product inequality. These four declarations report only subsets of `propext`, `Classical.choice` and `Quot.sound` with the [build used for the pair proof](pair.md#checks). In the charge lemma, extend each curve by its constant endpoint values to all natural numbers. Its upper parameter $v$ is the last score of $J$, independent of host notation. The projection, derivation of (5), counting across curves and final circuit are hand arguments.

[The finite test](fibers.py) uses four three-bit questions on weights one and two, three NOTs and one gate distinguishing raw labels. It tests this gate in all three positions. The other producers use the score and earlier complemented bits. It checks 7,128 fixed contexts per position including the comparator on the variable block, the two padding inequalities and the test gap whenever the quantile does not rise. The nonuniform laws have masses proportional to $`(14,1,1)`$ on true masks $`(1,3,5)`$ and $`(8,1,7)`$ on false masks $`(2,4,6)`$. They exercise strict rises even when the averaged test gap falls below $`1/4`$. A first more balanced example did not exercise that branch in every position. There were 7,276 curve checks with 1,478 tight, and 496 integer updates on eight points of a common layer. For the latter test an arbitrary restriction to the eight points can be implemented monotonically by its accepting minterms. These tests concern the scalar implications, with no claim of constructing the asymptotic graph.
