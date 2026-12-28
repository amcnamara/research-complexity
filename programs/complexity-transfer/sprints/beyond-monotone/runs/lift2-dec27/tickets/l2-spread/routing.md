# How much must the NOT inputs reveal about the routing?

**ESCAPE · candidate implication for arbitrary producers.** Unless a binary span window has a monotone decision at the price below, the same separator must induce exponentially many different functions of the switch ports when we change the wiring outside them. There is no hypothesis on what a gate computes, no supplied decoder and no need to keep a particular decision on gap inputs. This is an alternative to listing answers at a single score. A function here means the entire table of actual NOT inputs as the switches vary. The distinction between a table and its value matters.

Use exactly the host, label choices, odd singleton, gates and closures in [the comparison](spread.md#exact-scope). They remain fixed throughout. A circuit has size $s$, with $k$ NOTs and $`M=2^k`$. Use [the earlier window convention](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/pair.md#finite-comparison) with worst monotone size $`H(n,d)`$. All logs are binary.

## Random placement on a fixed bank

Let $f$ be one nonconstant binary span test on $`n\ge2`$ columns, with a specified interval of at most $d$ consecutive weights. Take $`R\ge1`$ copies. There are $`N\ge c_0v`$ interchangeable input positions and another $R$ fixed positions for flags, all single physical ports. Here and below constants in the placement depend on the fixed host. We can take $`Rn\le N/2`$ whenever
```math
R\left(\frac{n^2}{\log_2(2n)}+n\log_2(2Rn)\right)\le \frac{c v}{\log_2^2 v}
\qquad (1)
```
for sufficiently small $`c\gt0`$ and sufficiently large $v$. Sample an ordered injection $A$ from the $`Rn`$ data positions to the $N$ switches uniformly without replacement. Write $`A_i`$ for the $i$-th ordered block, starting at one. Vary the constants on the **other** host ports to realize
```math
\bigwedge_{i=1}^R\big(f(x_{A_i})\lor z_i\big).
\qquad (2)
```
Here $x$ is the vector of all $N$ switches, every $`z_i`$ is a flag, and every other switch is dummy. Unlike the [pooled experiment](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#prepare-copies-with-a-common-score), the last block also gets a flag. Every word on this face is promised. A flag alone enables the target in its own direct summand.

**Details of the placement.** Use [the reserved owners and attachment points](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/observations.md#choose-the-input-positions-last) with no extra tests to mark. The [reviewed projection](https://github.com/amcnamara/research-complexity/blob/b96fe35c6e4d544b263dc0b70a2b43945e494a63/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-observations/projection.md#freeze-the-tests-before-choosing-the-active-inputs) leaves a linear number of independent permissions before the data are routed. Reserve $R$ and use a fixed linear number of the rest. Use one [subcubic representation](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md#from-columns-to-a-graph-of-local-affine-relations) per block with its target column. Use the elementary routing price. There is a detail about the order of the columns. The integral flow matches a chosen set of terminals to the leaves, but can return the wrong permutation. Include the [rearrangeable network](https://github.com/amcnamara/research-complexity/blob/cdd48ee6723f60ac854f974a6426327e2eb73b8d/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-common-cut/scores.md#choose-permission-sites-after-routing) on $`R(n+1)`$ lines rounded up to a power of two, between the leaves and the separate block presentations. Pin extra inputs and leave extra outputs unused.

In brief, a two-by-two switch is a four-cycle with alternating input and output vertices. Copy the two bits along one of the perfect matchings and pin other edges zero. Pair inputs and outputs at the two ends, recurse on two half-size networks, and alternate edge colors on the cycles of the bipartite graph between pairs induced by the desired permutation. Each pair then sends one line to each half. The cost is $`O(Rn\log_2(2Rn))`$ with a fixed subcubic graph, including relays. Subdivide and route this graph before setting the local switch relations to correct the flow permutation. This justifies (1) and allows **every** injection, keeping all switch positions fixed. The paired linear networks and projection to the two closures are unchanged. Choose any one valid programming per injection. Nothing in the counting argument requires a simple rule for choosing it.

## The counting bound

For injection $A$ write $`p_A(x,z)`$ for the table of actual NOT **inputs** of this one circuit on the face, in topological order, interpreted as a binary integer with the first bit most significant. An arbitrary choice of behavior off a smaller slice is unnecessary. All settings of the switch bank occur. Let $`D\ge2`$ be an integer and put
```math
\delta=1/D,\qquad T=2n(4D^2-2),\qquad
\rho=\frac{(M-1)\big((d-1)/(N-Rn+1)+\delta\big)}{1-\delta}.
```

If the monotone size of $f$ on this interval exceeds $`Ts+T(T+1)`$, then for **every fixed table** $p$,
```math
\Pr_A[p_A=p]\ \le\ \min(1,\rho)^R .
\qquad (3)
```
One can compare a smaller object. It suffices to keep the $R$ functions of $x$ with exactly one flag low. Even a strategy predicting a separate table for trial $i$ after learning all locations of **earlier** trials has the same bound on complete success.

Consequently any fixed list of $L$ tables has probability at most $`L\rho^R`$ when $`\rho\lt1`$. For exact coverage one needs at least $`R\log_2(1/\rho)`$ bits in the logarithm of the number of possible tables. This is also a min-entropy bound on a uniformly random placement. The table may be expensive to describe and a candidate list need have no computational efficiency whatsoever.

## Proof by tests with a common threshold

If one side of the interval is empty there is nothing to prove. Under the price hypothesis the [integer weight argument](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#convert-the-gap-into-a-deterministic-decision) supplies laws $`\mu,\nu`$ on true and false words of $f$ in the interval such that **every** monotone circuit of size at most $s$ has acceptance gap strictly less than $`\delta`$ from $`\mu`$ to $`\nu`$. Indeed if there were a test with gap at least $`\delta`$ against every pair of current laws, with the test allowed to depend on the pair, $T$ updates followed by one monotone threshold would suffice. The hard laws are fixed before the injection.

Fix a possible table $p$ and a physical realization by the supplied circuit with some one setting of its program. A table never attained has probability zero. The first differing producer sees identical previous NOT outputs, so $p$ is increasing in the switch inputs in integer order. For each threshold $a$ the predicate $`[p\ge a]`$ has a monotone circuit of size at most $s$. Set NOT outputs to the complements of the digits of $a$, start a wire at one, then scan producers backwards using AND at a prescribed one and OR at a prescribed zero. The first differing bit overrides the suffix. When starting instead with the cut output of the circuit, one computes $`[(p,\mathrm{answer})\ge_{\mathrm{lex}}(a,1)]`$. Each scan replaces the $k$ NOTs with at most $k$ binary gates, retaining at most $`s-k`$ old binary gates. This is [the fixed comparison](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#open-an-arbitrary-circuit).

At trial $i$ fix $`z_i=0`$ and every other flag high. Fix all locations already used by earlier blocks low. There remain $`N_i=N-(i-1)n`$ positions. Choose the injection of block $i$ uniformly among them. Conditional on this choice, set a uniform number from zero through $`N_i-n`$ of the other remaining bits high in a uniformly random order. This supplies the padding law. It is legitimate even on positions not yet assigned to later blocks, because their flags are high. It is identical for evaluating $`\mu`$ and $`\nu`$. Each actual test fixes its padding and has just the $n$ variable wires, in the same order on both sides.

Write $`\Delta_i`$ for the mean of $p$ on negatives minus its mean on positives, including this padding average but **at the chosen injection of the block**. It depends only on $p$, the revealed locations through $i$ and the laws. There are two bounds on it.

* Whatever the injection, the $`M-1`$ positive thresholds of $p$ are cheap tests after substitution. Summing the weak inequalities gives $`\Delta_i\ge-(M-1)\delta`$. The realization of the candidate table may have been programmed for an entirely different injection. Only its thresholds are being tested here.
* If the actual table at the completed injection equals $p$, the answer at trial $i$ must be exactly $f$ on this block for every padding. Use the wired circuit for **this** injection. Sum the $M$ comparisons including the answer on equality, for $`a=0,\ldots,M-1`$. Their pointwise sum is $`p+\mathrm{answer}`$. The mean advantage is therefore $`1-\Delta_i`$, giving $`\Delta_i\ge1-M\delta`$. This event must occur at every trial, even though it is defined by a different circuit realization in the proof. The separator itself is always the same.

Finally average over the placement of block $i$, conditional only on earlier placements. For a fixed input of weight $j$ and padding weight $t$, the enabled subset of the remaining $`N_i`$ positions is uniform of size $`j+t`$, by permutation invariance. Let $`g(a)`$ be the mean of $p$ over the uniform layer of size $a$ there. Then $g$ is nondecreasing by a common random permutation and lies between zero and $`M-1`$. The mean at weight $j$ after padding is
```math
\frac{\sum_{t=0}^{N_i-n}g(j+t)}{N_i-n+1}.
```
Increasing $j$ by one changes this by at most $`(M-1)/(N_i-n+1)`$ by cancellation. The two input laws can differ arbitrarily inside their interval. Thus
```math
\mathbb E[\Delta_i\mid A_1,\ldots,A_{i-1}]
\le\frac{(M-1)(d-1)}{N_i-n+1}.
```
Add $`(M-1)\delta`$ to make the variable nonnegative. A successful match requires the shifted value at least $`1-\delta`$. The conditional chance of this necessary event is at most $`\rho`$ by averaging. Each event is already determined by the prefix of placements up to that trial. Multiplying the conditional bounds proves (3), with no independence assumption about successful matches. For a one-low-flag table the two comparisons only use that restriction.

## Price at the eighth power and beyond

Assume $`M=o(v)`$ and take $`D=4M`$. Whenever $`(M-1)(d-1)\le(N-Rn+1)/8`$ we have $`\rho\le1/2`$. Thus **fewer than $`2^R`$ different routing tables** for a question suffice for the monotone bound, even if the table that survives uses every switch position and has a different value on every sample examined by a smaller test. The statement concerns the number of functions across programs. It allows up to $M$ values on each individual observation.

For example suppose for all large orders the logarithm of the number of possible tables on the above experiment is $`O(v^{1-\epsilon})`$ for fixed $`0\lt\epsilon\le1`$, uniformly over the questions to be tested. A sufficient condition is that the dependence of the NOT inputs on the final wiring factors through that many Boolean bits. They may be arbitrary functions of the completed program. No assumption about the dependence on the switches given those bits is needed.

Take $`R=\lceil C v^{1-\epsilon}\rceil`$ for a sufficiently large fixed $C$ and
```math
v=\left\lceil C'(n^2\log_2(2n))^{1/\epsilon}\right\rceil
```
for sufficiently large fixed $`C'`$. The second term on the left in (1) is then lower order. Choose $d$ the minimum of $`n+1`$ and $`1+\lfloor(N-Rn+1)/(8M)\rfloor`$, using a uniform lower bound for $N$. This tends to infinity, so all large orders at $`s\le P^8`$ give
```math
H(n,d)\le O(nv^{10})=O\left(n^{1+20/\epsilon}\log_2^{10/\epsilon}(2n)\right).
```
Indeed $`T=O(nM^2)`$ and $`T^2=O(Tv^8)`$. At fixed $`P^a`$ the bound is $`O(nv^{a+2}+n^2v^4)`$ for $`a\gt0`$. For a host subsequence only, take $n$ a small multiple of $`\sqrt{v^\epsilon/\log_2 v}`$ rounded down, with consequences only at those input orders. The [rank-only reverse](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/host.md#reverse-at-a-fixed-exponent) uses one fixed exponent if monotone windows have a common polynomial. To impose the table hypothesis on the reverse, keep the same number of group possibilities across programs. For example the singleton-rank reverse depends on the program just through the baseline rank, an integer in $`[0,4v]`$. This gives $`O(\log_2 v)`$ bits, hence the hypothesis for any fixed $`\epsilon\lt1`$.

A growing saving under **arbitrary** wiring may give more tables. In particular, the assignment to each of $`Rn`$ slots can be encoded in $`O(Rn\log_2 v)`$ bits. This exceeds what (3) rules out at polynomially growing $n$. No unrestricted consequence at a fixed exponent has been proved. The three checked lower premises remain as in [the host comparison](spread.md#other-choices-and-the-remaining-gap). This argument uses the projection and the upper budget directly.

## Sequential predictions and checks

The proof of (3) works if at each prefix the predictor names a fresh candidate table for the next trial. If no completion could realize it, that branch has already failed. Otherwise use one realization consistent with the prefix to obtain its monotone threshold tests. The necessary event still depends only on the next placement and the observed prefix. For example, advice chosen with knowledge of the whole wiring, with fewer than $R$ bits in a fixed-length string, cannot let such a predictor succeed everywhere at $`\rho\le1/2`$. The union bound applies to the fixed strategies indexed by the advice. The same proof works for randomized strategies with coins independent of the placement. This comparison allows all earlier layout information, even when it could not be recovered cheaply from a word.

[Routing.lean](Routing.lean) checks the telescoping tie count, one-step cancellation, the interval bound, the finite fraction estimate and multiplication of successive bounds. For rational means one can scale the sums to integers. The paper-and-pencil inequalities above apply directly to arbitrary laws. For the final induction count full injections whose first $i$ necessary events hold. Every prefix at a given depth has equally many completions. Stop with zero counts past the final depth. All five `#print axioms` outputs used only subsets of `propext`, `Classical.choice` and `Quot.sound` in the [same Lean build](spread.md#checks). Selecting a hard law, the face construction, conversion to monotone tests and size accounting are hand steps.

[The finite replay](routing.py) checked 1,022 ties, 3,654 pairs of padding averages on layers, and 28 auxiliary subset averages. In a two-trial example the true pairs are the first two or last two of four bits and the false pairs use one bit from each half. The candidate table at each trial is an AND of three specified bank bits. Both negative and positive drifts of magnitude $`1/4`$ occur. Exactly 10,368 of 1,814,400 injections pass both necessary events at $`\delta=2/5`$. This example tests the conditional count, allowing a non-reciprocal gap in the counting argument. The laws are easy and do not supply the monotone price hypothesis.
