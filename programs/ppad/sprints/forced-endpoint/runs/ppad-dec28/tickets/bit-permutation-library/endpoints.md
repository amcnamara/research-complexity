# A necessary condition for arbitrary predicates, and its sharp limit

**WIDTH · sharing · candidate.** This test applies to **any** proposed library of $`s=k^{O(1)}`$ predicates with lists of length $`p=O(k/\log k)`$. There is no bound on how many lists may be offered, and the predicates can impose arbitrary joint restrictions on a permutation. The conclusion concerns what one can deduce about individual edges from a successful list.

## The relaxation being measured

Fix in advance any local decoders, even different arbitrary ones for different row-column pairs. A row decoder for $`(i,j)`$ takes a binary message at $i$, and a column decoder takes a binary message at $j$. Each returns one bit. The graph contains a pair if both accept it. The messages can be different at every vertex. They can be chosen with knowledge of the entire successful list and the data, with unlimited computation. The decoders get no other information specific to the current input.

For a successful list $L$ let $`B_L`$ be the set of *all* permutations satisfying it. A relaxation must contain **every edge of every permutation in $`B_L`$**, and every perfect matching of the graph must send $X$ to $Z$. Thus the messages describe consequences of the common witness. The data and the list suffice to decide if such messages exist. The trivial description sends all of $Z$ and the row's bit to each row, and lets every column pass. It works for every sound list. The question is how short the messages can be when both ends help.

There is a constant $`\gamma\gt0`$ depending only on the library and list size bounds with the following property. On a random positive from [the entropy test](entropy.md#local-descriptions), except with probability at most $`2^{-k/32}`$, **every** such relaxation of **every** successful list needs at least $`k/16`$ vertices with messages of length greater than $`\gamma\sqrt k`$. The conclusion counts the two sides together. It applies equally to fixed ways of decoding arbitrary local sublists of the witness. A list of $r$ names from a polynomial library takes $`O((r+1)\log k)`$ bits, so the corresponding bound on the number of names is $`\Omega(\sqrt k/\log k)`$ at each of that many vertices. A name used at many vertices is still only one test on the original list. No summation of these costs is justified.

### Proof with discarded vertices

Let $G$ be the event that there exists a successful list and a relaxation with all but at most $`k/16`$ messages of length at most $m$. Suppose its probability $`\eta`$ is at least $`2^{-k/32}`$. Condition on $G$. For each such draw choose a qualifying list, and choose a canonical vector of qualifying messages for the list and datum, for instance shortest total length first, then lexicographically. This is possible even with no bound on the exceptional messages. The graph and all its [component ranks](entropy.md#why-ranks-suffice-even-for-global-implications) are now determined by a description consisting just of the data and the list. By the assumed orders there are at most $`2^{Ck}`$ such descriptions for a fixed $C$.

Compute the ranks first. At the exceptional vertices replace the decoder by an always-reject label, keeping the original ranks. Other labels contain their message and rank. The no-inversion property still holds. Both mean entropies are at most $`m+O(\log k)`$, since the ranks are at most $`2k+1`$. Do the [column sampling and threshold calculation](entropy.md#revealing-a-few-column-labels) under this conditional law with the same choices of $`\epsilon,\alpha,t`$. The reasoning to (3) there is unchanged.

For any small graph in the subsequent union bound the probability of too many matched edges rises by at most $`1/\eta`$ under conditioning. The graphs for a fixed public draw still number at most $`2^{Ck}`$, even though the thresholds were computed from the conditional law. At most $`k/16`$ matched pairs touch a discarded vertex. Thus the mean error fraction in predicting the input bits is at most

```math
 1/16+1/8+1/32+2^{-k}/\eta\lt 1/4 .
```

Finally $`H(X\mid\pi,G)`$, here denoting entropy under the conditional law, is at least $`\log_2\binom{k}{k/2}+\log_2\eta`$. Indeed the original positive pairs $`(\pi,X)`$ were uniform, so conditioning loses exactly $`-\log_2\eta`$ of their joint entropy, and the entropy of $`\pi`$ is still at most $`\log_2(k!)`$. The same error-vector calculation gives $`tv\ge k/10`$ for large $k$. This implies $`(1+m+O(\log k))^2\ge k\,2^{-32C-64}`$. Choose $`m=\lfloor\gamma\sqrt k\rfloor`$ with $`\gamma`$ smaller than half the square root of the constant. This proves the claim. With separate thresholds the same argument lower-bounds the product of the two thresholds after adding $`O(\log k)`$ to each.

## Sharpness for the description problem

There is a fixed collection of decoders and at most $`2^{O(k)}`$ global descriptions such that **every positive** has a graph described with $`O(\sqrt k)`$ bits per vertex, even if every allowed edge must itself have equal colours. The graph need only contain the actual permutation and be sound. The global description can itself be taken to define the entire family of perfect matchings of that graph. No realization of these families by short intersections from a polynomial library is assumed.

Use two tables of cells, each an $m$ by $m$ array, $`m=\lceil 2\sqrt{k}\rceil`$. For each $`a=1,2`$ choose independent uniform functions $`r_a,c_a:[k]\to[m]`$ for the rows and columns. Connect the two cells

```math
 (r_1(i),c_1(\pi(i)))\quad\text{and}\quad
 (r_2(i),c_2(\pi(i)))
```

by an edge for every $i$. For **fixed** $`\pi`$ these are $k$ independent uniform edges of a bipartite multigraph on two banks of $`m^2`$ vertices. The factorization into row and column indices preserves independence because every row and every column occurs once.

With probability at least $`14/15`$ the graph is a forest, counting parallel edges as a cycle of length two. Indeed a cycle of length $`2l`$ can be witnessed by an ordered list of distinct edge indices. Consecutive edge pairs in alternating banks must meet. Within each bank these equalities involve disjoint pairs of independent endpoints. Their joint probability over both banks is $`(m^2)^{-2l}`$. Union bounding over at most $`k^{2l}`$ lists and $`l\ge1`$ gives at most $`\sum_{l\ge1}4^{-2l}=1/15`$. Consequently $`O(k\log k)`$ independent choices of the four functions suffice for a fixed collection that works for all $`k!`$ permutations, by a second union bound. The selected index has $`O(\log k)`$ bits.

In a forest assign bits to the cells so the XOR of the endpoints of edge $i$ is $`1_{i\in X}`$. Choose a root bit in each component and propagate. This is the familiar forest assignment used in [perfect hashing](https://staff.itee.uq.edu.au/havas/1992chm.pdf), here with separate row and column hash functions. For any pair $`(i,j)`$ let $`H(i,j)`$ be the XOR at its two cells. Give row $i$ its bit of $X$, the function index and the two whole table rows $`r_a(i)`$. Give column $j$ its bit of $Z$, the same index and the two table columns $`c_a(j)`$. Each can compute $`H(i,j)`$ and allow the edge precisely when it equals its own bit. All actual edges pass, and every allowed edge has matching colours. The two tables, the data and the index use $`O(k)`$ bits globally.

One can vary the table shape. With $a$ rows and $b$ columns where $`4k\le ab=O(k)`$, the respective costs are $`O(b+\log k)`$ and $`O(a+\log k)`$. This matches the product scale when both dimensions are at least logarithmic.

## Where the construction stops

Splitting the tables into chunks of $`\Theta(\log k)`$ bits would give only $`O(k/\log k)`$ chunks. But testing whether a particular matched edge passes needs the cell values *and* a data bit. Their positions depend on the matched pair. In the construction a single endpoint can use a whole row or column, and the tables are shared consistently across all those uses. The model in the ticket permits a predicate to see only the permutation and its own fixed name. Counting chunks as tests would give them free access to other chunks. The construction settles the description tradeoff and rules out strengthening it by a growing factor using only the two local tests and global entropy. It leaves the library decision open.

### A failed direct verification

Consider a proposed verification that must accept **every** consistent choice of the tables. A word consists of $X$, $Z$ and the two tables $`T_1,T_2`$. It may first be checked arbitrarily without the permutation. Each remaining test sees the permutation, the function index and any one of the following projections of the word. It sees both tables, or one whole table and one of the two data words. The decision of which tests to impose within a projection must itself depend only on that projection and the index. Even with no restriction on the number of tests this fails.

Use $`k=4`$, $`m=4`$ and both pairs of index functions equal to the identity. Every permutation then induces disjoint edges between the cell banks. Let $`X=Z=\{1,2\}`$, set $`T_1(i,j)=1_{i\in X}`$ and take $`T_2`$ identically zero. The word is valid for the identity, so passes every permutation-independent check. Change the permutation to the transposition of $1$ and $3$. The two tables taken together still occur in a valid word for that permutation, by changing $Z$ to the true image. For a projection fixing just one table and one data word, choose the other data word by the permutation, then fill in the other table on the four distinct matched cells. This always extends the projection to a valid word for the transposition. Thus every individual test passes although the image is wrong.

This control also rules out using just chunks of those projections under the same completeness rule. A verifier could require a special encoding, or use a test chosen from information spread across the entire word. The problem allows both freedoms.
