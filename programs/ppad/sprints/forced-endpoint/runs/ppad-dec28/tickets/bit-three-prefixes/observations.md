# Sharp support count and why the schedule matters

This is the observation lower bound for [the comparison](three.md). It concerns how much a decoder can learn from **supports alone**. It allows arbitrary computation of the next test from previous replies. The gate upper bounds in that file charge for implementing such tests on printed graphs.

## Model and realization

The hidden set consists of three distinct $n$-bit words, $n=m-1\ge2$. A probe of $d$ distinct coordinates gives the full set of patterns that occur, with no multiplicities. It is the joint reply for red prefixes at physical length $1+d$ under a permutation of the payload. The decoder must hit one true word. It may try up to $L\ge1$ words, adaptively receiving success or failure on each, including the final word in this count. It may interleave proposals and probes. All costs are worst case, exact and deterministic. Free computation here includes choosing any permutation from the transcript. No other input bits, vertex queries, circuit interiors or correlations between off-slice completions are exposed. This decoder can be used with arbitrary completions on blue rows by testing every proposed red vertex.

**Every triple occurs already at locality one.** Prepend one to each word. Call two of the resulting vertices $u,v$ with $u_j=0$ and $v_j=1$ for a position $j$ where they differ, and call the third $z$. Take $S(x)=u$ for $x_1=0$ and $S(x)=v$ otherwise. Take $P(x)=s$ for $x_j=0$ and $P(x)=z$ otherwise. Each output has arity at most one. Then $P(s)=s$ and $P(S(x))$ is $s$ or $z$ according to $x_1$. The only edges are $s\to u$ and $z\to v$. This gives the source conditions and exactly those three answers. It is a realization for the adversary. In the upper bounds the given graph can be arbitrary within the promise.

## The number of adaptive probes

With unary marginals available for free, set $r=\lfloor\log_2 L\rfloor$. For $2\le d\le n$ the exact minimum is

```math
q^*(n,d,L)=\max\left(0,\left\lceil\frac{n-1-r}{d-1}\right\rceil\right).
```

Without free unary marginals, replace the zero in the maximum by one, except that no probe is needed when $L\ge 2^n-2$. That exception is exact because without any observations a set hitting every triple must leave at most two words out.

**Adversary.** Reply with both values on each unary probe and exactly the two constant patterns on every $d$-set. Answer each proposed word negatively. Starting with $n$ isolated coordinates, join up the coordinates of each probe into one connected component, merging at most $d-1$ components per probe. After $q$ probes there are $c\ge n-q(d-1)$ components. Any triple of component labels in $`\{0,1\}^c`$ varying in every column, expanded by repeating a label throughout each component, realizes all the support replies.

If $q$ is strictly below the displayed bound, $c\ge r+2$. Fewer than $2^{c-1}$ proposals leave one complementary pair of labels untouched, since each proposal can hit at most one pair. At least one further label is untouched because $c\ge2$. The pair and that third label realize the transcript, including the negative answers. This argument applies at every prefix of the adverse transcript up to the alleged budgets, so adaptivity does not impair it. Choosing the hidden triple at the end is sound because the rules are deterministic and the resulting transcript is the same on that fixed triple.

**Upper bound.** Keep $t=\max(1,n-r)$ coordinates. On one coordinate a unary observation suffices. Otherwise take up to $d$ retained coordinates first, then up to $d-1$ new ones at a time together with a varying pivot or a fixed earlier placeholder. Pad the last query with arbitrary distinct other coordinates if necessary, ignoring those extra bits. A support can be restricted to any subset of its positions. In the first group with variation choose a varying coordinate as pivot and extract its pair supports against all others in that group. Earlier coordinates were constant and later ones are observed with the pivot. The [singleton-side proof](three.md#an-adaptive-star) supplies one actual projection even if some words coincide after restriction. Exhaust all $2^{n-t}\le L$ completions. This costs the displayed count, using one padded query when unary information is needed and unavailable. In particular $d=2,L=1$ gives $n-1=m-2$.

At fixed $d$, these are counts of copies of the optimal **joint** depth circuit. With several proposals, use $q$ copies, $O_{K,d}(qN+mw)$ gates for routing and decoding, and $LB$ for the list, including verification and OR. Here one may fill each of the constant number of target slots by successively swapping in the selected coordinate, updating pending addresses under earlier swaps and fixing colour. Choose retained coordinates and padding in advance except for the pivot and avoiding that pivot in the padding. For free-unary counts that use a unary observation alone, it must separately be priced or taken from one padded copy. For $d$ growing with $m$ the formula is solely a statement about observations.

## Shorter or incomplete observations

With only unary supports the same adversary with $c=n$ forces $2^{n-1}$ proposals, and fixing one observed bit and exhausting the others attains this. At $n=3$, for example, the disjoint payload triples

```math
\{000,111,001\},\qquad\{010,101,011\}
```

have identical unary supports. Appending copies of the first coordinate extends this example. At $n=2$ all four possible triples have full unary support with empty common intersection. Thus two coordinates after the colour are the least fixed depth allowing polynomially many proposals, even with arbitrary repetition of the shorter observations.

One scalar prefix per call corresponds to seeing a single entry of a support, so the full-support lower bound still holds. Together with the $101$ construction it proves linear order for mixed probes and polynomial proposal budgets. It does not identify the optimal leading constant for a single-output gate library.

**Homogeneous probes alone can fail.** For $111$ alone, index three rows by $1,2,3$. In each column put a zero on exactly one row, independently chosen, and ones on the other two. Demand that every row gets at least one zero. All ordered pairs support $11$, and all marginals are full, yet the three words are distinct. There are at least $3^n-3\cdot 2^n$ assignments of the zero positions. A particular proposed word can be one specified row in at most $2^n$ assignments, hence hits at most $3\cdot 2^n$. Even testing all ordered pairs therefore requires exponentially many word proposals in this family. Complementing payload bits gives the same failure for $100$ alone. These statements concern the indicated entries, allowing coordinate permutations. Complementing coordinates of the graph is outside this observation model.

## If every queried pair must be fixed in advance

Let $q$ be the number of fixed pair supports, with all unary marginals free. The queries form the edges of a graph on $n$ positions. For an independent set of size $\alpha\ge2$, place variable columns there and constants zero elsewhere. The full unary responses on the independent set determine every queried pair. The complementary-pair argument now forces $L\ge2^{\alpha-1}$. Thus $\alpha\le1+\lfloor\log_2 L\rfloor$ for a maximum independent set, also true for $\alpha=1$. In a random order, vertices earlier than all their neighbors form an independent set. Its expected size is the sum of the reciprocals of one plus degree, at least $n^2/(n+2q)$ by Cauchy–Schwarz. The order is a counting proof only. Therefore

```math
q\ge \frac12\left(\frac{n^2}{1+\lfloor\log_2 L\rfloor}-n\right).
```

For one proposal **every pair** is needed. For an upper bound split into $b=\min(n,1+\lfloor\log_3 L\rfloor)$ balanced blocks and observe every within-block pair. Reconstruct the set of projections in each block as follows.

* If all positions are constant, there is one projection. If there is variation but no pair realizes three patterns, all coordinates are functions of one varying bit. Indeed any varying coordinate paired with it has both margins full and at most two patterns. This gives both projected words.
* Otherwise choose a pair realizing three patterns. It labels the three projected words uniquely. Among three corners of the square two can be singled out by fixing one of the two bits to a particular value. Read all their bits from conditional supports as in the star proof. The remaining corner shares a coordinate value with one of those known corners in a group of exactly two. For each bit, within that group take the known value if it is the only value present and its opposite otherwise. This recovers the last projection. For the two indexing coordinates just use the known pattern.

Pin one projection in the first block and take every combination of projections in the rest. At least one corresponds to an actual word and there are at most $3^{b-1}\le L$ combinations. For one proposal this proves exactness of the all-pairs count. For allowance $L=\lfloor n^a\rfloor$ at any fixed $`a>0`$ the sharp order is $\Theta_a(n^2/\log n)$, even without free unary probes since then every block eventually has size at least two.

For a gate comparison with fixed pairs, $q$ copies of $A$ and even $O_K(qN)$ extra gates suffice for all renamings. The local decoding can use $O(n^2)$ gates. Within a block select a first suitable pivot or first three-pattern pair by priority flags over the pair table. OR the indicators of the selected pair along each axis to get one-hot indices. Select the two incident stars by masking and OR at each target coordinate. The subsequent per-bit logic takes constant size. Pad shorter projection lists by repeats and use a fixed first choice in block one. Charge $LB$ for assembly and verification. For singleton blocks include one incident probe for each if unary information is unavailable. Only the univariate and pair replies enter this decoding, and all outcomes on blue rows are checked as before.

**Boundary of the result.** None of these adverse replies forces a circuit on real printouts to hide what it reads. Even the red realizations above expose a true answer directly at $S(s)$. Gate sharing across copies, different completions, or direct access to table and name bits might fully avoid the observation cost in the colour circuit. No lower bound on $F$ follows.
