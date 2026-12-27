# A common charged oracle separates the two recoding statements

CLOCK · [recoding](literal.md) · candidate barrier

**There is one recursive membership oracle $O$ with**

```math
 \mathrm E^O=\mathrm{NE}^O,\qquad
 \mathrm{Tally}(\mathrm E^O)\subseteq\mathcal S^O,\qquad
 \mathrm E^O\not\subseteq\mathcal S^O .
```

Thus [the block recoding](tally.md) gives the full effective $`R^O`$, while [the literal comparison](literal.md) rules out $`R_{\rm pol}^O`$. In fact the tally inclusion here uses deterministic simultaneous machines. A binary language in $`\mathrm E^O`$ differs at **every sufficiently large input length** from every fixed quadratic-space nondeterministic decider, without any time condition on the latter. This blocks an implication that works unchanged with the following common charged access. The result leaves the ordinary implication open.

## Interface

Use the [common query convention](../logic-oracle-joint/joint.md#access-sources-and-the-combination-problem). Append one bit per transition to an initially empty question. A separate reply transition gives its membership bit and clears the question. The pending word is otherwise unreadable. Count every write, the origin, any advance after a write and the destinations of terminal moves. A bound on visited cells also bounds the pending question length. Ordinary machines, the unary programs and the verifier use the same oracle. The compiler can be ordinary effective code.

For the verifier, add just this append and reply interface to the two ordinary heads. On every input of length $m$ require both the original gap bound and at most $`L(m)^2`$ visited question cells, including the origin. No access to the length of the pending word is provided. Here is why the clock comparisons continue to apply.

* Store the pending word as well as the head interval in the binary simulation. Between replies the finite state and two head positions determine the next instruction on a fixed word. Repetition before another reply or halt would loop, since pending contents are unreadable and no overflow signal is available. Immediately after a reply the pending word is empty, so repeated post-reply configurations also loop. For $`D=|Q|(m+2)^2`$ a cutoff $`(D+1)^2`$ thus suffices. Check both budgets at every step. Simulated questions can be rebuilt at polynomial time cost.
* In the literal timer the simulator can make one oracle action per tick and the timer itself asks nothing. Allow slack for the pending origin and the head after a final append. The blank machine can be made eligible at multiplier one, including this tape.
* In the forward history rows reserve one extra mark for the next pending position among the $`j^2`$ columns, initially at zero. A normal step copies it. An append shifts it one right, forbidding exit. A reply resets it to the first column. The row label supplies the operation, bit and claimed reply. All these changes are checked by the same finite adjacent scan. Only **after** validating that pair including the mark does the verifier append, or ask and compare the reply before any further pair. A claimed reply may determine the new state provisionally. On mismatch reject in place. Pending contents need no annotations. The verifier has transmitted the bits itself in order. On every prefix through history level $j$ the paid bound already covers $`j^2`$ cells. A bad pair cannot force an extra write. The deterministic fill requires no further query. Increase the fixed block code width as usual. This maintains both promises on malformed inputs too.

In particular this is also a separation at the level of binary simultaneous predicates, before realization by heads. An ordinary two-head automaton has **no** such oracle interface.

## Layout and the long summaries

There are two free arrays of bits and one determined table. All scales and query lengths below count written bits. Malformed addresses return zero.

1. For each binary $x$ of length $n$, put an independent bit $`H_x`$ at the address $`00\,1^n0\,x`$ padded on the right with zeros to $`2^{n+4}`$. The language of the one-bits is in $`\mathrm E^O`$ by a direct query.
2. For each power of two $`k\ge1`$ use $`2^{16k}`$ rows $`Y_{k,r}`$ of $k$ free bits each. Bit $i$, $`1\le i\le k`$, is at $`01\,1^k0\,r\,[i-1]_k`$, with $r$ of length $`16k`$ and brackets denoting fixed-width binary. The address has length $`18k+3`$.
3. For **every** integer $`j\ge1`$, every binary machine code $e$ and binary input $x$ of lengths at most $j$, let $`T(j,e,x)`$ assert existence of an accepting path through $`2^j`$ transitions. Use an explicit nondeterministic oracle multitape model with unit writes as above. Invalid programs give zero. Use prefix $`10\,1^j0\,1^{|e|}0e\,1^{|x|}0x`$ and pad on the right with zeros to length $`2^{2j+6}`$.

For any fixing of the free arrays, induction on address length uniquely determines $T$. A path tested at level $j$ can only ask questions of length at most $`2^j`$. Any table entry it queries has strictly smaller level. A finite requested part can be computed by exhaustive finite simulation from finitely many free bits. Deterministic exponential time can query the summary with $`j=c(n+1)`$ for a fixed sufficiently large $c$ for any given nondeterministic single exponential computation. Thus $`\mathrm E^O=\mathrm{NE}^O`$ for **every** fixing.

## Short summaries and the circularity problem

Use a computable coding by positive integers $a$ of deterministic programs $e$ with constants $`c\ge |e|+1`$ such that $`2^a\ge c`$. For example use a leading one and explicit delimited fields for the binary numeral of $a$ as in [the census code](tally.md). Reject invalid codes. Every given program can be assigned a sufficiently large exponent. At $`i=2^a(2m+1)`$ put $`d_i=T(c(m+1),e,1^m)`$, taking zero on invalid indices. This table level is at most $i$. Require, at every dyadic $k$,

```math
 \bigoplus_r Y_{k,r} = (d_1,\ldots,d_k). \qquad (1)
```

If these conditions hold, any fixed deterministic tally computation in the stated time can be read at $i$ proportional to $`m+1`$ by choosing the next dyadic $`k\ge i`$ and taking parity in column $i$. Iterating over rows uses $`O(k)`$ cells including the question tape and $`2^{O(k)}`$ time. This also allows an arbitrary finite change in the running-time majorant of that computation.

A short bit cannot simply be set equal to the answer it describes. The simulated machine could read it. Even the right sides of earlier equations can inspect later arrays. The following construction imposes all equations together and bounds the information they convey.

## Changing one row

Start with independent uniform free bits. All calculations at any finite stage concern finite sets of these bits. Let $`E_k`$ denote equation (1) at $k$, $`E_{\le k}`$ its conjunction through $k$, and $`E_{\lt k}`$ the preceding conjunction. The following estimate also holds conditional on **arbitrary** values for all $H$ and all arrays at scales below $k$.

Choose a random row of scale $k$ and XOR it with an independent uniform $k$-bit mask. Call the old and new free arrays $w,w'$. Each has the original law, and the row index is independent of either array separately. Recompute the two long tables by the length rule. The chance that **any** entry through level $k$ differs is at most

```math
 \epsilon_k=2^{4-13k}.
```

To see this, at each endpoint select one accepting path for each true table entry through $k$, by a fixed order depending only on that endpoint. At most

```math
 \sum_{j=1}^k 2^{2j+2}2^j \lt 2^{3k+3}
```

question occurrences are involved per endpoint. If an answer changes take the least changed level and a changed entry there. The selected path at the true endpoint must query the changed row directly. All its queries to the long table have lower level and every other raw bit is unchanged. Otherwise replay that very path at the false endpoint, including adaptive replies, a contradiction. At either endpoint the chance that a selected question hits the chosen row is bounded by the displayed count divided by $`2^{16k}`$. Adding the two bounds proves the estimate. This argument uses a witness on the true side and covers changes in both directions.

If the table is unchanged, $`E_{\le k}(w')`$ equals the test of $`E_{\lt k}(w)`$ followed by matching the **old** target vector with the **new** parity. The earlier left sides are untouched. For any fixed old array and row index exactly one mask gives that match. This last count holds before imposing any stability event. The two tests disagree with probability at most $`\epsilon_k`$. Therefore for any event $C$ depending only on the hidden bits and strictly earlier arrays,

```math
 \left|\Pr(C\cap E_{\le k})-2^{-k}\Pr(C\cap E_{\lt k})\right|
 \le \epsilon_k\Pr(C). \qquad (2)
```

In particular (2) does **not** assume row independence conditional on the earlier equations. They are inside the events being compared.

## Keeping binary information out of short queries

For dyadic $K$ put

```math
 s(K)=\sum_{k\le K,\ k\ {\rm dyadic}}k=2K-1,\qquad
 W_K(C)=2^{s(K)}\Pr(C\cap E_{\le K}).
```

Take $`s(0)=0`$, $`W_0(C)=\Pr(C)`$. For a cylinder event $C$ depending on finitely many free bits, every step at a scale $k$ above its last array changes this weight by at most $`2^{4-11k}\Pr(C)`$ by (2). The sum even over all positive integers is $`16/(2^{11}-1)\lt1/100`$. Consequently the limit $`W(C)`$ exists with a computable error bound, is nonnegative and finitely additive, and

```math
 W(\Omega)\gt 99/100,\qquad
 W(C)\le (2^{2b}+1)\Pr(C)
```

if $C$ depends on no array above $b$. Indeed through the last such scale use the trivial bound $`2^{s(K)}\Pr(C)`$, then sum the tail. Any violation of an individual equation is a cylinder of weight zero. The estimates allow arbitrary dependence on finitely many hidden bits.

For $`n\ge6`$ let $`A_n`$ be the event that **some** machine of code length at most $n$ gets the entire row $`(H_x)_{|x|=n}`$ right. In this test take existence of a nondeterministic accepting path respecting $`2^n`$ cells per tape, including the question tape. Input and all head motions are bounded as well. This finite configuration reachability test has no time cutoff. Its truth vector for each fixed code depends only on answers through length $`2^n`$, hence only on free bits up to that length by the long table rule. In particular it does not read the tested hidden row even indirectly. The event itself also uses that row. Thus under the **initial** distribution

```math
 \Pr(A_n)\le2^{n+1-2^n},\qquad
 W(A_n)\le (2^{2b}+1)2^{n+1-2^n}\lt2^{-2n},\qquad
 b=\lfloor 2^n/18\rfloor .
```

Indeed each short array in this test has $`18k+3\le2^n`$. The last inequality follows from $`3n+2\lt (8/9)2^n`$ for $`n\ge6`$. This charges the entire effect of imposing the equations, including later ones.

## Obtaining a recursive choice

Enumerate the free bits effectively. For each cylinder $C$ specified by a finite prefix use the residual weight

```math
 D(C)=\lim_{u\to\infty}W\left(C\setminus\bigcup_{6\le n\le u}A_n\right).
```

Each finite event can be evaluated to any desired precision by finite enumeration and (2). A bound on its last array scale is computable from the query limits. The omitted tail is at most $`\sum_{n\gt u}2^{-2n}`$, so $D$ is uniformly computable as a real on these prefixes. Finite additivity gives $`D(C)=D(C0)+D(C1)`$, using the two extensions of the prefix. The starting weight is positive. At each step approximate both children to increasing precision until one has a certified positive lower bound, breaking ties effectively. This produces recursive free bits. A violation of any equation or occurrence of any $`A_n`$ would be decided by some finite prefix, forcing its residual weight to be zero. Thus every equation holds and all tested coincidences fail. Computing the long table by its decreasing query lengths makes the full oracle recursive.

Every fixed $`\mathcal S^O`$ decider eventually fits the code and space cutoff on all inputs and branches. Its acceptance agrees there with the finite reachability semantics. It therefore cannot compute the hidden row language. This proves all three properties for the **same** oracle. In this example a compiler may spend space on its unary caller that cannot be eliminated even though all the target verifiers obey their charged bounds. The oracle is a structural counterexample to the relativized implication, with no lower bound on ordinary heads.

## Checks and limits

[Resample.lean](Resample.lean) proves a finite integer version of (2). For fixed earlier arrays and hidden bits, enumerate the finite free worlds, the row indices and the masks. The hypothesis `bij` is preservation of this list of worlds up to permutation for each row and mask, here by the self-inverse XOR operation. The list of masks contains the required difference exactly once. The function `touch` indicates membership in the union of the selected paths' row queries, with at most $b$ rows per world. The premise `stable` is the first-difference replay argument when neither endpoint touches the row. With $N$ rows, $D$ masks and $U$ worlds, the two totals compared by `perturb` are $`ND`$ times the number of worlds satisfying the new conjunction and $N$ times the number satisfying the old conjunction. Their difference in either direction is at most $`2UDb`$. Division by $`UND`$ gives the error $`2b/N`$. The proof sums over triples and uses the permutation at the second endpoint. From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` with the path prefixed by `../`. On Lean 4.19.0 the printed axioms are subsets of `propext`, `Quot.sound` and `Classical.choice`.

Run `python3 -B resample.py` here. The [finite example](resample.py) uses four two-bit rows. One older parity equation depends on these rows through a true branch selection and a later entry queries adaptively. In 32,768 coupled trials there were 9,856 changed truth vectors. In 4,144 of them **only the new endpoint** had a selected branch touching the changed row. The earlier equation changed 5,184 times. The comparison to the frozen test differed 2,496 times and the largest absolute normalized difference of the two counts over the eight fixed backgrounds was $`33/1024`$. The checks also cover the level and binary inequalities through 1,024, the shorter [first-hit construction](first.md) at dyadic exponents 20 through 81, and 16,896 finite cutoff comparisons plus 42 scale transitions.

The selected-path replay, implementation of the oracle interface, infinite recursive choice and class implications remain hand proofs. The finite example tests the resampling reasoning with smaller rows. It does not construct the infinite oracle, exhaust the verifier or establish any class separation by experiment.
