# A squared logarithm of starts still gives full bounded inspection

**Candidate for the symmetry obligation and the full endpoint.** Yes. The equivalence holds for the square and for **every fixed positive integer power** of the rounded binary logarithm. The same argument works for each fixed integer base $`r\ge2`$.

Fix an integer $`k\ge1`$. Compare the existence of algorithms for the following two decisions.

* **Graph existence.** Given an ordinary two-variable first-order sentence $\theta$ with equality, adjacency and a first-vertex singleton $F$, and a unary horizon $`1^U`$, is there a **single** labelled simple undirected graph on $`1\le n\le U`$ vertices satisfying
  $`\min(b,n-b)\ge\lceil\log_r(n+1)\rceil^k`$?
  Here $b$ is the number of distinct vertices $v$ giving true with $`F=\{v\}`$. The graph stays fixed across all evaluations.
* **Bounded order disagreement.** Given a least fixed-point sentence $\chi$ over a finite relational vocabulary with an auxiliary order, and $`1^J`$, is there a single structure of some positive size through $J$ and two linear orders on it giving different answers? Complementing this decision gives full bounded order invariance.

Both existential decisions reject a zero horizon. In each case require **one deterministic computable algorithm** on description and unary input, with total time polynomial in the horizon for each fixed description. No computable degree bound is assumed. The constructions are effective in $`r,k`$ as well, with their costs charged when these are part of the fixed description. Whether such algorithms exist remains open.

## Why the powers match

The [support and population proof](votes.md) adapts the [radix graph](../logic-path-radix/result.md) at `cfad8bd783934af14f5aa207414ef4dde196b6a7`. A graph encoding a blank one-sided nondeterministic machine $`\mathcal A`$ already contains copies of every prefix. Keep the local and grid tests at each selector. A voting word has only zero and one digits. Its ones identify the **set** of selectors in an ordered $k$-tuple. The copy role specifies order, repetitions and which of $d$ constants occur. A singleton test excludes duplicates, and tests on each member of the support certify all its levels. The marker condition picks just the level of the largest member. Fixed fillers cover the all-constant tuples. The change requires no extra vertices beyond the chosen layout.

With $m$ selectors passing all tests, $e$ failed selectors and a successful parse, we have

```math
 r^{d+m}+e\le n+1,\qquad b\le(d+m)^k .
```

The first bound uses extensions across arbitrary intervening failures. The second counts only tuples over good selectors and constants. For the square this gives $`d^2+(2d+1)m+2\binom{m}{2}`$. A failed parse everywhere gives no votes. For $`L=\lceil\log_r(n+1)\rceil`$, qualification forces $`L^k\le(d+m)^k`$, hence $`n+1\le r^{d+m}`$. Both bounds are tight and $`e=0`$. Even one extra vertex would require more votes. The [allocation](votes.md#allocating-all-voters) leaves at least as many false starts as true starts on a constructed witness.

With every selector good the [grid tests](../logic-path-radix/grid.md) apply. Position and time alternate, using $a$ digits each. Every top address occurs once per copy, successor uses carries, and overlapping local triples record the same head instruction across each row. The blank initial row, vertical updates and accepting final row give an accepting history. Conversely pad an accepting branch by stationary loops. In $`r^a-1`$ steps it cannot visit a cell beyond the side of length $`r^a`$. This supplies the grid and all the intended votes. We have effectively compiled a sentence $`\theta_{\mathcal A}`$ with the following **exact spectrum** for positive $n$.

```math
 \begin{aligned}
 &\text{A qualifying graph exists at size } n\\[0pt]
 &\quad\iff \exists a\ge1\quad
 n=r^{d+2a}-1\ \land\ \mathcal A\text{ accepts by time }r^a-1 .
 \end{aligned}
```

Here $a$ is an integer and $d$ is fixed before seeing the horizon. This determines existence even in the gaps between powers. No exact multiplicity of graphs is claimed.

## One graph query followed by a bounded scan

Assume the graph algorithm. Compile $\chi$ to a finite blank machine before reading $J$.

1. Guess $`j\ge1`$ by writing unary marks until choosing to stop. Guess the relation tables on $`[j]`$ and two permutations of that domain. Check the permutations and evaluate $\chi$ twice on **the same tables**. Accept exactly on disagreement. Infinite guessing never accepts.
2. Compute an increasing integer polynomial $`P_\chi(j)\ge1`$ bounding the time to the decision on every branch completing its length guess at $j$. The lengths of the tables are powers of $j$, and permutation matrices can be checked by scanning all rows and columns. For ordinary quantifiers charge all domain choices and full scans for lookups. For a positive fixed point of arity $s$ allow at most $`j^s`$ strict increases followed by an equality test. Evaluate all tuples and the body on each iteration. Multiplying these bounds through the syntax covers nesting. Tape tracks and sweeps of the used interval give a one-sided simulation with at most quadratic overhead up to effective constants. This clock bounds the evaluator only.
3. Construct the tile alphabet, search for $d$, generate the unary subformulas and expand them into the ordinary two-variable sentence. All of this, including writing every character for the detector, is a computable cost depending only on the description. The [printer and measurements](checks.md#actual-syntax-cost) make the large fixed cost explicit.

For $`J\ge1`$ find $a$ by integer multiplication until

```math
 r^{a-1}\lt P_\chi(J)+1\le r^a,\qquad
 N=r^{d+2a}-1\lt r^{d+2}(P_\chi(J)+1)^2 .
```

Ask the graph detector on $`\theta_{\mathcal A}`$ through $`1^N`$. All arithmetic, reading the input and even writing the unary output with $`O(\log(N+2))`$ work per symbol are polynomial in $J$ for the fixed description. The detector runs on a single fixed sentence at a polynomially bounded horizon.

* A disagreement by $J$ gives acceptance by $`r^a-1`$ and a graph at $N$ itself. If the query fails, reject.
* A successful query gives a disagreement at some finite size, possibly **above** $J$. Deterministically enumerate all structures and pairs of orders in increasing size from one through $J$, stopping at the first disagreement. Accept exactly if found.

If $\chi$ is globally invariant the enumeration never starts. Otherwise there is a finite first disagreement $`j_*`$. The scan visits at most the sizes through $`\min(J,j_*)`$. Apart from polynomial unary handling its work is bounded by the fixed finite sum

```math
 \sum_{j=1}^{j_*} 2^{\sum_R j^{\mathrm{arity}(R)}}(j!)^2\,p_\chi(j)
```

for a polynomial $`p_\chi`$ covering generation and deterministic evaluation of a pair. The input relations are indexed by $R$. The algorithm neither computes $`j_*`$ in advance nor receives it as advice. The preliminary query alone need not decide the bit. This is why the scan and its cost matter.

## From full inspection to the graph question

Given **any** $\theta$, form an ordered least fixed-point sentence with just one binary input relation. Require a nonempty domain and symmetric irreflexive adjacency. Replace $`F(v)`$ in $\theta$ by $`v=z`$ with a fresh free variable $z$, avoiding capture. Call the resulting order-independent unary predicate $`T(z)`$. The larger logic allows the additional variable names below.

**Enumerate the rounded logarithm.** On zero-based ranks in the auxiliary order, compute truncated addition by the positive fixed point seeded by $`(v,0,v)`$ for every $v$ and closed under simultaneous successor of the last two coordinates. At a rank $w$ start an accumulator at $w$. Repeat $`r-1`$ times the operation of adding $w$ and taking one successor. This defines $`w\mapsto r(w+1)-1`$ exactly when the final rank is below $n$, since the intermediate ranks are nondecreasing. Close the least rank under this partial map by another positive fixed point. The resulting set is

```math
 D=\{r^i-1: i\ge0,\ r^i\le n\}.
```

Its cardinality is $L$ since $`r^{L-1}\le n\lt r^L`$. In particular a jump from $`n=r^t-1`$ to $`n=r^t`$ adds a rank.

**Count the power after rounding.** For each $`X=T`$ and $`X=\neg T`$, compare the lexicographic list of **all ordered tuples with repetitions** in $`D^k`$ to the ordered list of $X$-points. The two lists have first, last and immediate-next tests by excluding earlier, later or intervening eligible elements. All tuple lengths are fixed. The rank set and $X$ are already defined. Make a positive fixed point of arity $`k+1`$ by pairing the first entries if both exist and closing under simultaneous immediate next. Require that the last tuple occur in some reached pair.

A pair occurs exactly at matching indices present in both lists. The test thus says $`L^k\le |X|`$, even if $`L^k\gt n`$ or $X$ is empty. Using tuples avoids storing a potentially unrepresentable count as one rank. The two tests depend only on the two cardinalities, so their conjunction is independent of the order.

Conjoin the guard, both tests and $T$ at the least vertex. If the graph qualifies, each sign is present and can head an order, giving disagreement. If any order pair disagrees, the guard and the two order-independent comparisons must hold on that graph. This preserves each positive size. Compile the sentence once and copy the identical unary bound $U$. All renaming, fixed repetitions, formula expansion and writing are charged, and the full inspector's time is polynomial in $U$ for the fixed translation. This completes the two implications.

## Verification and next decision

The [source comparison](sources.md) separates this deduction from the reviewed binary and rational-power results and the [Chen and Flum endpoint](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5). The equivalence reaches the existence of a p-optimal proof system for tautologies. It gives no unconditional decision of that endpoint. **Independent review of this construction and priority are open.**

* [Support counts](votes.md#checks-and-attribution) include direct enumeration of 791,112 ordered words. [Graph controls](checks.md#malformed-and-boundary-cases) checked all 1,023 starts of a binary square instance. On a permanent rejector, removing certification or removing uniqueness each gives an inclusive false positive. The two-variable controls evaluate shared nodes of the compiled syntax. They do not write out the full ordinary sentences or enumerate all possible graphs.
* [Bounds](bounds.py) tested 1,391,269 sign-count cases, 53,515 explicit tuple comparisons on pairs of sign counts, 1,359,774 order evaluations and 640 grid boundaries. In the binary square the first numerically feasible graph size is 98. The split with 49 true starts can meet the counts at 127 but misses at 128. In 450,560 synthetic queries with hit cost $`j^3+2j+1`$, the final scan corrected 7,275 overshoots. Decreasing the rounded query by a single vertex would miss 40,920 first-failure cases. These are tests of the arithmetic and scan implications with simulated hits.
* [Supports.lean](Supports.lean) checks key membership, uniqueness of the list, counts, saturation given the injection and population bound, and availability of false starts. [Ranks.lean](Ranks.lean) checks the rank closure, its distinct enumeration under the two rounding inequalities, alignment of list indices and both sign comparisons given the tuple length. [The radix horizon lemmas](../logic-path-radix/Horizon.lean) apply unchanged to the new spectrum. Lean 4.19.0 reports only `propext`, `Quot.sound` and, in some declarations, `Classical.choice`. The graph interpretations, actual voter injection, machine simulation, syntax and complexity arguments remain hand proofs.

Replay from the repository root with the pinned sibling files present. The graph controls take several minutes.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-polylog
for file in counts compiler bounds cases
do
  python3 -B "$p/$file.py"
done
for file in Supports Ranks ../logic-path-radix/Levels ../logic-path-radix/Carry ../logic-path-radix/Horizon
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$file.lean")
done
node graph/github_math.cjs "$p"/*.md
```

For review, try to obtain two votes from the same support and pattern by changing markers or by substituting a different parse inside the second selector test. Separately check the last tuple at the first size above a power boundary. A distinct successor is $`\lceil L^{3/2}\rceil`$. Fixed allowances depending only on the support size up to a fixed maximum give a polynomial in $m$ by (2) of the [support proof](votes.md). Such a polynomial cannot track growth of degree $`3/2`$ even along the even values of $m$. The present counting rule would need to change.
