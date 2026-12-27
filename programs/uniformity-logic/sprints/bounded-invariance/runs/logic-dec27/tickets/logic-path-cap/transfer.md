# Both inspector implications

The two decisions below ask for existence through a unary horizon. They reject zero. In each case the target is **one deterministic computable algorithm on the pair** with total time polynomial in the horizon for each fixed description. Its time exponent need not be computable from the description. All preprocessing, construction, input reading and writing are charged.

* Given an ordinary two-variable first-order sentence $\theta$ with equality, adjacency and one first-point singleton $F$, and $`1^U`$, is there a simple undirected labelled graph at some $`1\le n\le U`$ with maximum degree at most $`\lfloor\sqrt n\rfloor`$ and at least $`L(n)=\lceil\log_2(n+1)\rceil`$ starts of each sign? Evaluate on **one graph** as $F$ ranges over its singletons. Labels are invisible.
* Given a least fixed-point sentence $\chi$ over a finite relational vocabulary with auxiliary linear order, and $`1^J`$, is there a structure of some size $`1\le j\le J`$ and two linear orders on that same structure giving different answers? Complementation yields full bounded order invariance. Invariance is vacuous at zero.

## From a graph inspector to full bounded inspection

Assume the first inspector. Before using the horizon, turn $\chi$ into a nondeterministic one-sided blank-tape machine $`\mathcal A`$. It chooses a positive integer $j$ by writing unary marks and choosing when to stop. A branch that never stops writing cannot accept. It guesses one Boolean table of length $`j^{\mathrm{arity}(R)}`$ for each symbol $R$ other than the order, then two permutation matrices on $`[j]`$. Validate all rows and columns and use those permutations to read the two orders. Evaluate $\chi$ on the common tables under both orders. Accept just for disagreement. Equip the accepting state with stationary loops. This machine accepts at some finite time exactly when some finite disagreement exists.

Compute an increasing integer polynomial $`P_\chi(j)\ge1`$ bounding decision time on all branches completing their size guess at $j$. This is a clock for the explicit evaluator. Charge guessing and validation by complete scans. Quantifiers can cost a factor $j$ each and lookups can scan entire tables. At a positive fixed point of arity $s$ there are at most $`j^s`$ strict increases and one last test for equality. Charge each iteration for recomputing the body at all $`j^s`$ tuples and comparing tables. Recurse through the syntax, multiplying for nesting. Counters and table scans have polynomial overhead at fixed arities. Encoding finitely many tape tracks and head marks and sweeping the used interval for every simulated step costs at most quadratic overhead with effective constants. This gives the polynomial without invoking either inspector.

Build the tile alphabet, layout and [ordinary graph sentence](checks.md) for $`\mathcal A`$ once per input description, independently of $J$. Even writing the full expanded syntax is a computable cost for fixed $\chi$. Let $d$ be the resulting layout parameter. For $`J\ge1`$ take the least $`a\ge1`$ with $`2^a\ge P_\chi(J)+1`$, by repeated doubling. Query the graph inspector through the **lower** endpoint

```math
 N=(2^{d+2a}-1)^2
   \lt 2^{2d+4}(P_\chi(J)+1)^4 . \qquad (1)
```

Indeed $`2^{a-1}\lt P_\chi(J)+1`$. This squares the previous active-graph bound. Arithmetic and unary writing even at $`O(\log(N+2))`$ work per output symbol take polynomial time in $J$ for fixed $\chi$. The graph inspector receives a single fixed sentence at this polynomially bounded horizon.

By [the interval characterization](bands.md), the answer is yes exactly when $`\mathcal A`$ accepts by time $`2^a-1`$. Such an acceptance realizes size $N$. In the other direction a witness of size at most $N$ must use an index at most $a$ since the lower endpoints increase strictly. Therefore a disagreement by $J$ forces a positive query, and a positive query implies a disagreement somewhere.

* Reject on a negative query.
* On a positive query, enumerate structures and pairs of orders in increasing size from one through $J$, stopping and accepting at the first disagreement. Reject if the scan ends without one. A computation on some larger size may fit the rounded clock.

This scan is deterministic. If $\chi$ is globally invariant the scan never starts. Otherwise let $`j_*`$ be its first failure size. The scan cannot go beyond $`\min(J,j_*)`$. Apart from polynomial horizon handling, its work is bounded by the fixed finite number

```math
 \sum_{j=1}^{j_*} 2^{\sum_R j^{\mathrm{arity}(R)}} (j!)^2 p_\chi(j),
```

where $`p_\chi`$ pays for enumerating and testing one choice, with $R$ ranging over the common tables. Neither $`j_*`$ nor any bound on it is supplied, computed in advance or embedded in the algorithm. This proves the required uniform implication. It does not claim a many-one reduction at exactly the requested disagreement horizon.

## From full bounded inspection to the graph inspector

Assume the bounded disagreement inspector. Given $\theta$, form an order-independent formula $`T(z)`$ by replacing all atoms $`F(u)`$ with $`u=z`$ after choosing a fresh variable $z$. All other graph relations are unchanged. Guard nonemptiness, symmetry and irreflexivity of $E$. The following tests use the auxiliary order in the unrestricted least fixed-point sentence.

**Comparing two definable lists.** Order each set of fixed-length tuples lexicographically. First, last and immediate successor are first-order definable on each set. Take a positive least fixed point of pairs of entries. Seed with the two first entries if both exist. Advance from any reached pair by the immediate successor on each side simultaneously. Exactly equal indices present in both lists are reached, by induction on the index and on the derivation of a pair. Require that every left entry is reached, equivalently that the left list is empty or its last entry is reached. This says that its length is at most the right length.

**Degree.** For each vertex $v$, compare the list of all $`(x,y)`$ with $`E(v,x)\land E(v,y)`$ to the whole vertex list. Include both orders and the diagonal. The left list has length $`\deg(v)^2`$ and can be empty. All comparisons hold exactly when $`\Delta^2\le n`$, where $\Delta$ is maximum degree. For example at size eight a degree-three vertex fails, but dropping the diagonal would compare only six entries to eight.

**The two signs.** Number positions from zero. Define truncated addition by a positive least fixed point of triples, starting with $`(x,0,x)`$ and advancing the last two coordinates together by the order successor. Thus $`(x,y,z)`$ occurs exactly when their ranks satisfy $`x+y=z\lt n`$. In a new unary least fixed point mark the least vertex and, from a marked rank $x$, mark the successor of $`x+x`$ if both operations fit. Induction gives exactly the ranks $`2^i-1\lt n`$ for integers $`i\ge0`$. The number of marks is $`L(n)`$ since $`2^{L(n)-1}\le n\lt 2^{L(n)}`$. Compare the marks once to the vertices satisfying $T$ and once to those satisfying $`\neg T`$. No relation depends negatively on its own fixed-point variable.

Conjoin the graph guard, the degree test, both sign tests and $T$ at the least vertex. Only this last truth value can depend on the order. If a graph qualifies, $`L(n)\ge1`$ gives both signs. Place a vertex of each sign first in two orders of that graph. Conversely disagreement forces all order-independent tests to hold on the underlying graph. This preserves every positive size. Compile and write this fixed sentence and give the full inspector the unchanged unary bound $U$. Time is polynomial in $U$ per fixed $\theta$, with no supplied exponent.

## Verification

[Transfer.lean](Transfer.lean) proves the membership, absence of duplicates for distinct input lists, and length comparison for ordered pairs using simultaneous list traversal. It also proves the inclusive query at a lower square assuming the stated spectrum, nonempty intervals and persistence of acceptance. Its printed dependencies use only `propext` and `Quot.sound`. [Cap.lean](Cap.lean) checks the cost after squaring given the active bound. [Horizon.lean](../logic-path-radix/Horizon.lean) supplies `roundUp`, `unaryCost`, `exactScan` and `cap`. Its old exact-size `atGrid` is replaced here by `atLower`. [Ranks.lean](../logic-path-polylog/Ranks.lean) checks the mark closure, index alignment and sign comparisons. For the binary threshold use base two and tuple length one. The order formulas, graph semantics, clock and machine translations remain hand proofs.

[bounds.py](bounds.py) exercised the degree comparison for every simple graph and order of sizes one through five, 1,099 graphs and 124,469 ordered tests, plus empty, looped and asymmetric cases. It checked 50,362 order and sign-set combinations through size six and 322 joint probes on paths and stars with padding, including sizes seven, eight and nine. The sign sets are supplied directly for these checks.

The same script checked 256 groups of rounded boundaries and all subsets of possible disagreement sizes one through ten at horizons zero through ten. The model uses $`d=7`$ and delay $`(j+2)^2`$ for the latter tests. Among 11,264 queries the final scan corrected 182 overshoots. For example a first hit at seven takes 81 steps and can already fit the 127-step clock chosen at horizon six. Lowering (1) by one vertex would lose 1,023 queries at their first hit. These tests assume the spectrum and use integers for large unary lengths.

```sh
set -e
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-cap
python3 -B "$p/bounds.py"
for file in Cap Transfer ../logic-path-polylog/Ranks ../logic-path-radix/Levels ../logic-path-radix/Carry ../logic-path-radix/Horizon
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$p/$file.lean")
done
```
