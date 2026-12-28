# A linear scan sampler for all upper crossings

SYNTH · Decision · [Scalar premise and delivery](event.md) · [Approximation](weighted.md) · [Finite inequalities](Support.lean) · [Tests](scan.py)

## Result

Under the [unchanged scalar premise](event.md#question-and-result), bounded exceptions, ordinary fractions at most half and

```math
\lim_{m\to\infty}\limsup_{N\to\infty}\frac{\mathbb E\log T_m}{m}=0,
\qquad (1)
```

**the uniform promised-bit conclusion holds without the polynomial pattern hypothesis.** In fact one procedure recovers $`(p_r-1/2)_+`$ with vanishing maximum error on the qualifying blocks in common time $`2^{O(r+1)}`$. Here $`N=2^J`$, the lengths are $`N\le r\lt 2N`$, $`p_r`$ is the projected acceptance fraction at the original inclusive deadline and $`T_m`$ counts distinct ordinary sets as seen on $m$ independent words. Each set uses the unchanged prefix. The scalar premise concerns errors of upper density zero separately on every fixed table. Nothing here supplies that premise.

The sampling statement is unconditional. For every fixed $`k\ge2`$ there is a deterministic linear-time generation rule from at most $4N$ independent bits giving $k$ uniform $2N$-bit words with the following property. Take **any family of at most $N$ events on one word**, even without (1). For each event look at its $k$ membership bits and apply an arbitrary Boolean predicate specific to that event. The probability that some predicate accepts differs from that for independent words by $`o(1)`$, uniformly over all such choices. In particular the **maximum empirical count** has vanishing total variation discrepancy for fixed $k$, by differencing its finitely many upper tails.

The rule uses an expander code in the generation of each increment. The constant numbers of tapes, states and transitions per input symbol may depend on $k$ and the particular generator. Neither the seed coefficient nor the final exponent does. We give an effective family of trials in which every trial is calibrated at each individual length and at least one works simultaneously. This avoids needing numerical expansion constants or a recognition test.

## An ordered regular graph

We need the following consequence of [Bourgain and Yehudayoff, Monotone expansion, Theorem 0 and the paragraph following it, pp. 1–2](https://arxiv.org/pdf/1108.2555v1#page=1). For any fixed $`\rho\gt 0`$ there is a fixed power of two $D$, arbitrarily large, and on two ordered sides of size $s$ a $D$-regular bipartite multigraph whose normalized adjacency from left to right has norm at most $`\rho`$ on mean-zero vectors. Use one edge per port at each vertex, numbered $`1,\ldots,D`$. The edges can be partitioned into **a constant number of partial increasing matchings** with fixed left and right port numbers per matching. Given $s$ and a left vertex, the right endpoint or absence in any one matching is computable in polynomial time in $`\log(s+1)`$.

Here are details obtaining all these properties from the cited continuous theorem.

1. Use its fixed increasing maps with rational evaluation in polynomial bit time and derivatives bounded above and bounded away from zero. Partition the interval into $s$ equal cells. For each map join a source cell to every target cell whose interior overlaps the image in positive length. Ignore endpoints of measure zero. The measure expansion on unions of source cells gives at least $`(1+c)|S|`$ neighbors for $`|S|\le s/2`$, for fixed $`c\gt 0`$. Both degrees per map are bounded by constants from the derivative bounds. For each map order the targets at a source and the sources at a target. Split edges by both ranks. Each piece is a partial matching increasing on its domain by monotonicity. Rational endpoint comparison and binary search on indices suffice to compute the ranks and images in the asserted time.
2. Identify the sides by index. For each partial matching take two step options, the map and its partial inverse. At a point where an option is undefined, use a loop. Each actual traversal has the opposite option as its reverse, and a replacement loop has its own option as reverse. Thus there is a bijection on ports to reverse each step. Add identity options so the total $`D_0`$ is a power of two with at least half the options identity. The uniform transition $P$ is symmetric and lazy. For $`|S|\le s/2`$, at least $`c|S|`$ neighbors are outside $S$, so the outgoing weight is at least $`\phi|S|`$ with $`\phi=c/D_0`$.
3. For completeness put $`\mathcal E(f)=\sum_{i,j}P_{ij}(f_i-f_j)^2/2`$. For $`f\ge0`$ supported on at most half the vertices, integrate the cut bound on superlevel sets of $`f^2`$. Then

```math
2\phi\|f\|_2^2
\le\sum_{i,j}P_{ij}|f_i^2-f_j^2|
\le 2\|f\|_2\sqrt{2\mathcal E(f)}.
```

The last step is Cauchy–Schwarz. For a mean-zero vector subtract its median and apply this to its positive and negative parts. Their energies sum to at most the original energy, and their squared norms sum to at least the original squared norm. Thus the gap is at least $`\phi^2/2`$. Laziness ensures nonnegative spectrum.

4. Use all walks of a sufficiently large fixed length $a$ as edges from a left copy to a right copy. The degree is $`D=D_0^a`$, and $`P^a`$ has the required norm. The outgoing port is the string of options and the incoming port is the string of reverse options in reverse order. Split each string further by the record of which steps took replacement loops. Each resulting route is a composition of partial increasing maps, with both ports fixed. The list is finite independently of $s$. Reversing ports, composing the steps and detecting replacement loops cost only a fixed number of polynomial bit computations.

## Sparse supports are removed by local checks

Fix $k$. There are a constant $`\delta\gt 0`$, a graph as above with $`\rho\le\delta/2`$ and a binary matrix $H$ of $h$ rows and $D$ columns with

```math
32 k h\le D,\qquad
H u=0,\quad u\ne0\quad\Longrightarrow\quad |u|\ge\delta D,
\qquad (2)
```

where $`|u|`$ denotes Hamming weight. To see this choose $`0\lt \delta\lt 1/2`$ with binary entropy less than $`1/(64k)`$. Take $D$ sufficiently large as above and $`h=\lfloor D/(32k)\rfloor`$. A fair independent matrix kills a given nonzero vector with probability $`2^{-h}`$. The number of vectors of weight below $`\delta D`$ is at most $`2^{D H_2(\delta)}`$, by summing their probabilities under independent bits of mean $`\delta`$. The union bound is below one. The matrix is a fixed finite object.

Use one $n$-bit block per edge with coordinates indexed by the **left** vertex and its port. For each vertex on both sides draw $h$ fresh independent $n$-bit strings. Apply the transpose of $H$ at that vertex in each bit position and XOR the endpoint contributions on each edge. Call the resulting random array $Y$. This is the transpose of the checks of a bipartite expander code, applied to uniform check bits. Compare [Zémor, Section II and Lemma 4](https://courses.grainger.illinois.edu/cs598sgt/sp2015/zemor.pdf#page=1). We only use the following support argument.

For any nonzero character mask $w$ on all the blocks, the sign $`(-1)^{\langle w,Y\rangle}`$ has mean zero if any vertex in any bit position has an incident mask vector with nonzero syndrome under $H$. Toggling one corresponding check bit pairs opposite signs. Otherwise choose a bit position with some nonzero entry. In that bit plane let $z$ be the fraction of active edges, and $`u,v`$ the fractions of left and right vertices incident to those edges. By (2) and the graph norm bound,

```math
0\lt z,\qquad
\delta\max(u,v)\le z\le uv+\rho\sqrt{uv}.
\qquad (3)
```

For the upper bound count all edges between those vertex sets, splitting their indicators into means and centered parts and using Cauchy–Schwarz. Put $`t=\max(u,v)\gt 0`$. Then $`\delta t\le t^2+\rho t`$, so $`t\ge\delta/2`$ and $`z\ge\delta^2/2`$. In particular at least this fraction of **blocks** are nonzero in $w$. This analysis includes loops after identification of the sides and repeated edges, counted by their distinct ports.

## Dense supports and the seed budget

Take

```math
s=2^{\lfloor 2J/3\rfloor},\qquad
m=sD,\qquad n=2N/m,\qquad
B=2^{\lceil\log_2(32k)\rceil}.
```

Here $m$ is the number of blocks, unrelated to the independent sample count in (1). Eventually $n$ is an integer power of two at least $`B^2`$. In every block independently, and independently of $Y$, use one [short stride increment](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) on $n$ bits. In detail put $`l=n/B`$, $`q=l/B`$. Pick a uniform source of $2l$ bits and a uniform $`0\le b\lt q`$. At chunk $j$ for $`0\le j\lt B`$ use the $l$-bit window starting at $jb$. The seed cost per block and bias bound for every nonempty parity there are

```math
c_n=2l+\log_2 q\le 3n/B,\qquad \lambda_n=(B-1)/q.
```

Indeed let $`P_j(X)`$ denote the character mask polynomial in chunk $j$ over the binary field. The source sign averages to zero unless $`\sum_j P_j(X)(X^b)^j=0`$. There are at most $`B-1`$ possible strides giving this identity by the root bound in the fraction field. For all large blocks $`\lambda_n\le1/2`$.

XOR the stride array and $Y$ to obtain one increment. For every nonzero mask, either its mean sign vanishes by the check bits, or the independent stride signs multiply over at least $`\delta^2m/2`$ nonzero blocks. Thus the absolute mean sign is at most

```math
\Lambda_N=2^{-\delta^2m/2}
           =\exp(-\Omega_k(N^{2/3})).
\qquad (4)
```

Start at a uniform $2N$-bit word. Use fresh independent copies of the increment to go between the $k$ observations by XOR. Even charging $k$ increments, the total bits used are at most

```math
sDn+k(sD c_n+2shn)\le 2sDn=4N.
\qquad (5)
```

This uses $`32k c_n\le3n`$ and (2). For the finitely many ineligible sizes of any fixed generator, reuse the initial uniform word. [Support.lean](Support.lean) checks the numerical support implication, toggle cancellation, seed inequality and the two-sided estimate used below.

## From parity bias to an arbitrary disjunction

The transition is convolution on binary strings. The parity characters form an orthonormal eigenbasis under uniform measure with eigenvalues their increment means. Hence (4) bounds the operator on centered functions. For any $`R'`$-cell partition of a word, [replacing transitions from last to first](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#charging-the-common-computation) bounds the total variation discrepancy of the sequence of observed cells by $`(k-1)\Lambda_N\sqrt{R'-1}/2`$. This requires no product structure within one increment.

Assign each of the at most $N$ predicates a weight $`1/N`$, adding always-false predicates to fill vacancies. Let $X$ be the weight accepting on the tuple. For the difference $`\mathcal D`$ of walk and independent expectations and $`E=(k-1)\Lambda_N/2`$, the [small partition argument](weighted.md#price-of-a-moment) gives

```math
|\mathcal D X^j|\le E\,2^j.
```

Indeed each ordered $j$-tuple of predicates depends on the rows of a partition with at most $`2^j`$ cells. Repeated predicates are allowed. This applies to arbitrary Boolean functions of each column since intersection is a test of those rows.

Use $`d=\lceil N^{7/12}\rceil`$ and $`R=T_d(1+1/N)`$, with $`T_d`$ here the Chebyshev polynomial. Let $`P,Q`$ denote the respective probabilities of $`X\gt 0`$. On that event $`X\ge1/N`$ under either law. Thus the [one-sided estimate](weighted.md#approximation-with-a-lower-threshold) applies in both directions with the same event. It gives

```math
\begin{aligned}
(R-1)P&\le (R+1)Q+13^d E,\\[0pt]
(R-1)Q&\le (R+1)P+13^d E,\\[0pt]
|P-Q|&\le\frac{2+13^d E}{R-1}=o(1).
\end{aligned}
\qquad (6)
```

In fact $`R-1\ge d^2/N\to\infty`$ while $`d=o(m)`$, so $`13^d E\to0`$. The polynomial, its moments and the arbitrary predicates in this probability bound cost no machine steps. The compiled application uses only the positive threshold predicates below. The extra randomness for the stronger contraction has already been paid in (5). The estimate concerns disjunctions. The [full-pattern failure](visible.md#why-the-entire-sequence-fails-to-transfer) is for the earlier fixed-power walk.

## Routing in linear tape time

A single list of trials can be produced effectively. In addition to $k$ and the test parameters of [the delivery procedure](event.md#uniform-implementation), enumerate the following finite data.

* Choose power-of-two $D$, number $h$ satisfying $`32kh\le D`$ and the binary $h$ by $D$ array. Require positive sizes. Each entry can be built into finite control.
* Give a finite list of routes. Each has two fixed ports, a deterministic program on binary $s$ and a left index $i$, and a declared polynomial step limit in $`1+\log_2 s`$. Its output is either a right index or no edge. Use a clocked simulation, dropping timeouts, malformed outputs and targets outside the range. For each route keep only strictly increasing targets in order of left index, dropping targets no greater than the last retained one. If multiple contributions target the same left port, add them by XOR. The good list constructed above loses no edges.

No trial has to prove expansion, distance, or even that the routes cover the ports. For all lists draw the check bits independently of every stride and compute an additive array from the check bits alone. Use the left local contribution once per port and add the right contributions of all retained routes.

Here is an explicit scan schedule on finitely many work tapes for any fixed trial.

1. Find the block size from the external length by [the block convention](event.md#uniform-implementation) and geometric halving. Compute the powers of two in binary. If $n$ is not an integer at least $`B^2`$, use the fallback. Otherwise prepare unary tallies of length $n$ by doubling and reuse them with rewinds. Extract the starting word and the bits for each increment in fixed consecutive sections, ignoring the rest.
2. Lay out the check bits by side, then vertex, with $h$ strings of length $n$ per vertex. By scanning the $h$ strings together, form each of $D$ output strings by the prescribed XOR. One can use separate tapes for the $h$ inputs and the $D$ outputs and then interleave by vertex and port. All repetitions are constants. Prepare the stride array by independent a fixed number of chunks inside each block, including conversion of the stride to unary by doubling and the window copies. A constant number of scans per block suffices.
3. For each route scan the left array in vertex and port order. Advance through the right array only forward to read the target vertex and port. Add its string to the indicated left string in a fresh copy, preserving the others. The right head crosses at most the length of its array per route. Binary counters need updating and comparing only at block boundaries. To skip to a specified vertex one may count whole strings, spending $`O(n)`$ steps per skipped string plus a polynomial in $`J+1`$ per boundary. Rewind between routes. This works for partial matchings including long gaps. Arbitrary permutations would not give this bound.
4. Combine the check and stride arrays, and form the shared observations by linear scans. The cost is bounded by a computable constant times $`N+s(1+J)^a`$ for a fixed integer $a$ depending on the declared clocks and simulations. This is effectively $`O(N)`$, since $`s\le N^{2/3}`$ and $`(1+J)^a 2^{-J/3}`$ has a computable upper bound, for instance by a geometric ratio after $`J\ge 12(a+1)`$. There is no binary-index update charged at every bit. The timeouts and the scan limits apply also to bad trials.

## Calibration, selection and the promised bits

Every fixed trial has one-event discrepancy tending to zero, even if all its extra checks are ineffective. A nonzero parity mask hits at least one block, so the independent stride array gives the bound $`\lambda_n=O_k(1/n)`$ for that parity. Multiplying by the mean sign for any independent check contribution cannot increase it. The two-cell replacement estimate therefore calibrates every fixed trial at every length, uniformly over events. This weaker guarantee suffices for the **entire** fitting procedure on all blocks. For each fixed $k$ at least one trial attains (4) and (6), simultaneously for all blocks large enough and every class. All parameters are fixed before seeing the words.

For any rational threshold $`\theta\in(1/2,1)`$ and each fixed $k$, (6) transfers whether any ordinary length has at least $`\lceil k\theta\rceil`$ successes to within $`o(1)`$ for this good trial. For independent words (1) implies that the block limsup of this probability tends to zero as $k$ grows, by the [finite expected deviation bound](https://github.com/amcnamara/research-complexity/blob/b1885c6b0eb4dd1769ac086ed0ee4090ce35f2ab/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-traces/entropy.md#independent-samples) and Markov's inequality. We take the block limit first at each fixed $k$. No convergence rate has been assumed. With a fixed cap at least the number of exceptions, for all sufficiently large fixed $k$ a good trial thus has overflow at most $`1/4`$ eventually.

Apply [the interval fit](event.md#uniform-implementation) with these trials included. All lengths on a tuple use the same $4N$-bit seed at external length $`m'=8N+t`$, $`0\le t\lt N`$. Verify each selected threshold by a fixed number of distinct positions and positive paths through the inclusive $32N$ ticks on the original prefixes. For rank subtraction the second side requires **the identical qualified tuple** with one additional distinct passing length. Overflow uses the cap plus one. Count each external word once regardless of witness multiplicity. No ordinary set, expansion certificate, comparison class or good trial is supplied. The [paid linear grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) applies separately to every compiled test and grid with its effective linear coefficient. Use the same [uniform caps](https://github.com/amcnamara/research-complexity/blob/154f91afabab042daaec4f257fbf2975220bcb7b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-classes/classes.md#uniform-cost), including $N$ outer steps per list, $`m'+1`$ steps per grid compilation and explicit parameter and production bounds. Cap expanded route lists, ports, matrix entries and clock descriptions in the outer construction as well. Every fixed trial and grid eventually fits, and intermediate timeouts cannot introduce a new variable test into a fixed calibration.

The [sliding grids](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#from-sparse-bit-errors-to-mean-error-for-a-fraction) still query only lengths below $27N$. Thus sparse scalar errors give vanishing row mean error and normalized inversion gives uniform interval accuracy at each fixed test. At truth every fixed interval loss vanishes, with summable weights controlling the rest. A discrepancy in positive excess at a minimizer would put a fixed threshold between two separated fractions on a subsequence. For large fixed $k$ the binomial response differs by at least $`7/8`$, incompatible with the same good interval of width at most $`1/4+o(1)`$. Comparing to $`7/12`$ recovers the promised bits. The calls, production, fitting and readout together take $`2^{O(r+1)}`$ time with one exponent, including on inputs where (1) fails. The accuracy claim is only on the qualifying blocks.
