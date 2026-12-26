# The best history even after redesign

Take the [even prefix test](one.md#the-one-output-test) $`f_j`$ at $`1\le j\le J`$, on the raw inputs of [the recursive construction](rank.md#recursion-and-chains). Now allow a designer to **replace the entire positive observation DAG**. The cost distinction survives. These are exact optima at sufficiently large lengths on both scales. All observation ports and binary positive gates together cost at most a fixed polynomial in $`nN`$. The lower bounds apply against every such fixed polynomial, and the upper bounds use some fixed polynomial.

| What the new vector $G$ must accomplish | Least strict changes on a longest chain | Least number of ports | Least width with cheap positive cuts |
|---|---|---|---|
| Make $`f_j`$ increasing on each fiber of $G$ | $j$ | $`2^{j-1}`$ | $`2^{j-1}`$ |
| Determine $`f_j`$ on every input | $`j+1`$ | $`2^j`$ | $`2^j`$ |

The first column of costs uses exactly [the local message requirement](history.md#model-and-necessary-answers). In the second row arbitrary decoding of $G$ alone is allowed. Even the weaker requirement of separating every **comparable** pair with unequal answers has the second row's lower bounds. The last column minimizes width over all choices of vector and rank separating its comparable changes. Equivalently, use an increasing integer record separating the required falls or changes directly, with polynomial-size positive cuts.

## Why changing the history cannot evade the costs

First consider changes along a chain. At depth one a chain with answers $`1,0,1`$ forces at least one strict change for the first requirement and two for the second. Assume a lower bound $c$ at the child. Use the same section $`e(X)`$ between the two child cubes as in [width doubling](rank.md#width-doubling-for-every-cheap-rank). The parent test restricts to the child test in either cube. Restrict the proposed vector as well. Prove the lower bound with a fixed numerical cap $B$ on each output circuit throughout the induction, with $B$ as in that proof.

Suppose the parent vector changes at most $c$ times along every chain.

* For each permutation $X$ some chain below $`e(X)`$ has at least $c$ changes by the lower embedding. Adjoin the section point and the global top. Thus $`G(e(X))=G(\mathbf 1)`$.
* For each specified Hall negative $X$ some chain above $`e(X)`$ has at least $c$ changes by the upper embedding. Prepend the global bottom and the section point. Thus $`G(e(X))=G(\mathbf 0)`$.

The vector is nonconstant since it must separate a fall. Any coordinate differing between the two corners now separates the two Hall layers when restricted to the section. This is impossible at cost $B$. Hence the parent needs at least $`c+1`$ changes. This argument never evaluates a longest-chain rank.

For the width column use the same two embeddings, replacing change counts by spans of a rank with positive cuts of cost at most $B$. At depth one the two base values are again one and two. If both inherited spans are at least $c$, a width smaller than $`2c`$ gives a positive cut at $c$ separating the two layers, after normalization. Thus the width bound doubles, as in [the one-output proof](one.md#the-one-output-test). Finally the sum of the output bits of $G$ rises on every comparable vector change. If there are $q$ ports this gives width at most $q$ with polynomial-size positive threshold tables. Their size including the DAG is eventually below $B$. This proves the port bounds.

For the second row the original $`F_j`$ attains all three optima simultaneously. For the first row retain only the coordinates in odd positions, starting at one. Their sum is $`\lceil t_j/2\rceil`$. Every fall crosses one of these thresholds, and the thresholds themselves are the rank cuts. At depth one this one bit changes once. At higher levels the two halves each retain their own odd positions because the child length is even. As in [the original chain argument](rank.md#recursion-and-chains), at most one half is exposed and the other changes at most once. This gives at most $j$ changes. Thus even the best vector making the test increasing on each history has an exponential gap between chain changes and cheap width.

## An adaptive comparison

Allow a binary decision tree whose node queries are increasing functions on the original inputs given by polynomial-size positive circuits. Each leaf is labeled by an answer bit. The exact least worst-case depth for $`f_j`$ is $`j+1`$ and the minimum number of leaves is $`2^j+1`$. Indeed order the leaves from left to right with zero going left. The zero-based reached index is increasing by first divergence. It strictly separates every comparable answer change. Its cut at any given leaf is positive. Follow the target path backwards from a one for equality. At a left edge OR the suffix test with the node query. At a right edge AND them. Only queries on that path are used. Fewer than $`2^j+1`$ leaves would give polynomial path length and hence cuts of cost at most $B$, contradicting the second row. Conversely balanced search on the prefix length attains both bounds. The nonadaptive minimum is the port count $`2^j`$.

Without a size restriction the maximum alternation two gives adaptive and nonadaptive minima two, in accord with [Amireddy, Jayasurya and Sarma, Theorems 4.2 and 5.1](https://arxiv.org/pdf/2301.00136#page=16). Here one can simply query the two upward closures in [the one-fall proof](one.md#the-one-output-test). The size restriction applies to the **positive implementations** of the queries. The decision tree and the given history model remain separate. In particular, a history with relatively few changes can still present many output ports at once.
