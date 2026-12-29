# Exact alphabet threshold at bounded depth

Fix an odd alphabet size $s$ with one extra positive and a positive odd minimum row size $k\le s$. Each reachable row, including the allowed set of a root, must have one extra positive. Use the [masked print](print.md), boundedly many whole-name role tests per proposal, a common message after full inspection and the fixed bank with $R=O(\log m)$. The constants $s,k$ and a depth bound of at least one are fixed independently of the number $r$ of slots. Arbitrary privately addressed parents earlier in the word are allowed, including repetitions.

* If $s\lt2k$, **all** such families admit an $O(r)$-bit message and one genuine survivor.
* If $s\gt2k$, **some** such family requires $\Omega(r\log r)$ bits and admits the full tradeoff (1) in [the cut argument](cuts.md). The lower bound already holds with a single parent layer and one child layer.

Equality of $s$ and $2k$ is impossible here. This is a worst-case threshold within a precise observation convention. A particular collection of rules may have cheap matching even on a larger alphabet.

For the first assertion any two rows intersect by cardinality. Apply [the bounded-depth construction](profiles.md). Its bank also works with singleton rows, since the complement of a row always has equally many positive and negative symbols.

For the second assertion write $k=2u+1$. There are at least $2u+2$ positives and $2u+1$ negatives. Choose two disjoint child sets of $u+1$ positives and $u$ negatives each. For the root set take $\max(k,3)$ symbols with one more positive. Distinguish one **particular negative symbol** in that set. Give it bit one and all the other root symbols bit zero. The child uses the disjoint set selected by that bit of its private parent. These rules meet every local signed count. For $k=1$ three symbols suffice and the children are singletons.

The key is the signed sum in each bit class. The bit-one sum is $-1$ and the bit-zero sum is $+2$. A cell of size $j$ constrained to have a common bit therefore contributes $2^j+(-1)^j$, just as in (3), even though its zero class may now include negative symbols. Every child choice of set has sum one. Every complete-word question still reduces to a single equality (2) with $X$ the positions carrying the distinguished negative and $Y$ the positions in the second child set. Thus all restriction, replay and size estimates remain valid.

For the upper bound leave one positive per child set, pairing the rest there. Clear nondefault children first. At the roots leave one positive as default and pair the others with negatives. Switch the first nondefault root. If its bit changes, update precisely the canonical children of that root. If the paired root symbols have the same bit, leave every child alone. Switching again restores the same root and suffix. In either case the only uncovered word consists of default positive roots and their canonical positive children. The subset buckets and role tests in [the production proof](production.md) apply whenever a bit changes. No query about the affected subset is needed for a switch preserving the bit.

In particular the first negative example with at least three choices in every row occurs at seven symbols. This result concerns genuinely prefix-dependent choices without an additional trace revealing the private selection. [Changing the name convention](names.md) can alter the threshold even at fixed depth.
