# Matching the opening price without unsafe outputs

Here is a control for [the rectangle bound](trade.md), for the same supplied count-first protocol. Take $`l=N/2`$, so the total target is the bit at coordinate 0. All answers must be genuine for the original pair, even at nodes that the pair would never reach. Only the intermediate words at marked openings may have up to $b$ spurious forward positions on pairs off the route. The simpler [zero-set simulation](restart.md) works for arbitrary sources with no spurious positions.

## A family of rectangles

First suppose $`X=x\cap R\subseteq Y=y\cap R`$ and $`|Y|-|X|=d\le r`$. Write $`s_d=\min(\lfloor b/2\rfloor,\lfloor d/2\rfloor)`$. The following construction gives a list of names. Each names one product of two locally testable conditions with locally specified sets of edits. For every such nested pair at least one name gives exactly the $d$ genuine edits.

Fix a field of prime order $`N\lt p\lt 2N`$ by Bertrand's postulate. Use distinct field labels for the pool coordinates. Write $`v(i)=(i,i^2,\ldots,i^{s_d})`$. Sums of $v$ over sets of exactly $`s_d`$ indices uniquely specify the sets. Newton's identities give the elementary symmetric functions successively from these sums, since $`1,\ldots,s_d`$ are invertible. The resulting monic polynomial determines the root set. Local decoding can also use an arbitrary fixed finite lookup. For $`s_d=0`$ use the empty vector and empty set.

Take a public family of two-colorings of $R$ such that each $`2s_d`$-set is split equally by some coloring. A random coloring balances any fixed set with probability at least $`1/(2s_d+1)`$ by the central binomial coefficient. A union bound gives $`O((2s_d+1)^2\log(2N))`$ colorings, or one when the set is empty. Fix the family.

A name consists of $d$, a public cleared set $C$ of size $`d-2s_d`$, a coloring with signs $`+,-`$, and a vector $`\sigma\in\mathbb F_p^{s_d}`$. For these choices let $`F(S)`$ be the sum of the signed vectors over $`S\setminus C`$. The following tests are local.

* Alice checks that $X$ avoids $C$ and decodes $`\sigma-F(X)`$ as a sum of unsigned vectors of a set $A$ of $`s_d`$ positive-color positions outside $`X\cup C`$.
* Bob checks $`C\subseteq Y`$ and decodes $`\sigma-F(Y)`$ as a sum of unsigned vectors of a set $B$ of $`s_d`$ negative-color positions inside $`Y\setminus C`$.

On this rectangle Alice sets $A$ and Bob clears $`C\cup B`$. Public edits are genuine. The other edits can create at most $`2s_d\le b`$ spurious forward positions on **any** pair passing the tests.

To cover the nested pair, choose $`C\subseteq Y\setminus X`$ of the required size, balance the remaining differences, and let $A,B$ be the two color classes there. Use

```math
\sigma=F(X)+\sum_{i\in A}v(i)=F(Y)+\sum_{i\in B}v(i).
```

The signs in $F$ give the equality. This produces the exact partition of the differences. In particular the vector lets each party reconstruct a different set of names from its own input. It need not reveal the other party's set.

Summing over $`0\le d\le r`$, the list length is at most

```math
O((r+1)^3\log(2N))\,2^r N^{r-\lfloor b/2\rfloor}. \qquad (10)
```

Indeed the public set and vector together contribute at most $`N^{d-2s_d}(2N)^{s_d}`$ and $`d-s_d`$ is nondecreasing. This proves the upper count in (8) at the level of rectangles.

## A DAG control for all pairs

A cover alone does not select a name at low local cost. We give an implementation specifically for this test source. Its guard is the genuine forward difference at 0, available here on the entire original domain. This guard makes it possible to have a safe completion even from arbitrarily entered late trials. The successful routes use 0 only when authorized by the restart rule. Before the scan exchange both weight offsets at the root. If Alice starts heavier, use identity views for the opening and return 0 immediately. This also handles the initially crossed case in step 4.

1. Scan the coordinates other than 0 and return any forward index found. These are permitted direct exits. Each node tests one pair of bits. On reaching the end from the root, the words outside 0 are nested. Hence $`X\subseteq Y`$ and $`d=|Y|-|X|\le r`$, by the total weights. Send the two counts to select a list for $d$. Out-of-range counts at this node can go directly to 0, since this case is unreachable from the root after the scan.
2. Try the names for this $d$ in a fixed order. Check the two local tests and the count difference at each trial start. Check the private slots for genuine reverse differences one by one, using a fixed ordering inside each decoded set. The owner sends the index and the other party confirms the missing bit condition. Move to the next trial on failure. This costs $`O(\log N)`$ bits per node. These are tests before committing to a replay. A successful trial on the actual route has named exactly $`Y\setminus X`$, since there are $d$ distinct confirmed edits. Some trial succeeds on every nested pair by the covering argument.
3. For a successful trial, run the supplied protocol repeatedly, starting on the original words. Store a subset of the $d$ slots already edited. Each party reconstructs its own current word from the name, that subset and its input. While slots remain, on an actual route the supplied weight comparison in $R$ returns one of the remaining reverse positions. Identify its slot by asking the owner, check the direction, and apply that edit on its assigned side. Use the supplied comparison by successive block counts, keeping the current block as part of the node. Once all slots are edited, the pool counts tie and the supplied protocol gives 0. If the total weights have crossed, use the marked opening described next. In the absence of a crossing, use the pool tie. There is no earlier crossing during this replay, since the initial excess of Bob's total weight is at least $d-1$ on a nested pair.
4. At the marked opening take the two full local words from the name. Require both local decoding tests and $`|x|+d\gt |y|`$. The two weight offsets in the band cost only $`O(\log(r+1))`$ bits. The tests ensure that the virtual Alice word is strictly heavier than the virtual Bob word even on an off-route pair. Select 0, a verified forward position in both the original and the virtual words. On actual routes this is also the only forward position after crossing. Each opening thus uses only $`(r+1)^{O(1)}`$ transcript rectangles. Identity views at an already ordered initial pair are free of spurious positions and require just the original weight offsets.

For specificity the following conventions implement all-pairs closure. Non-opening internal nodes can all be consistent exactly on the guard at 0. They recheck the necessary local decoding tests before using any slot. On a malformed replay, an unavailable slot, or an exhausted list they may return 0. Inside the comparison descend only on a verified strict count inequality, checking it afresh at the current block. Recheck the opening guard at its immediate predecessor and go there only on success. The opening itself is inconsistent outside that guard. Every answer other than 0 checks the actual forward direction. Thus every node on every original pair either reports inconsistency, has a valid answer or reaches a consistent successor, with no inference of consistency from previous tests. The unrestricted default to 0 is never needed on a route from the root. It certifies closure on pairs that bypassed earlier checks. In particular the same scan with an unverified default would be unjustified for an arbitrary target.

The graph is acyclic in the scan order, then the trial order, then slot-check order and replay progress, descending the binary block tree between edits. For each name there are $`2^{O(r)}N^{O(1)}`$ nodes including all slot subsets, comparison nodes and guards. Each non-opening tree uses $`O(\log N)`$ bits, independent of the number of earlier answers. The outer path can be as long as the scan and the list of trials times a polynomial per trial. Conversion (1) therefore costs a polynomial factor over (10) at triple iterated log width. The opening count has only the smaller factor in step 4.

The construction is deliberately a control for this presentation. It shows that erasing the all-pairs guarantee on the intermediate words can really save names, while the final-output and local-closure requirements still hold. Using the easy target's monotone circuit directly would have no opening cost at all.
