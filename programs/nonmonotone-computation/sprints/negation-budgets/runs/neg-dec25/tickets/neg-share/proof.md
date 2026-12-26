# What survives a total selector?

**SHARE · reuse · candidate.** A total selector can preserve the full joint lower bound, as the [row-mask construction](forest.md) does for returning a perfect matching. Totality alone guarantees much less. Even when **every address names one output**, converting a size-$`s`$ circuit with $k$ NOTs into $t$ simultaneous outputs can require exactly

```math
\left\lceil\log_2\big(1+t(2^k-1)\big)\right\rceil
\qquad (1)
```

NOTs. This bound is sufficient at polynomial cost. Here $t\ge1$. The sharp examples use every code once for powers of two and assign surplus codes to the first output otherwise.

There is a size obstruction even for **monotone** targets. On the same data, reporting all bottleneck matching thresholds requires nearly logarithmically many NOTs at polynomial size. Every single-output query given by a polynomial-size AND/OR circuit on these answers, including arbitrary subset OR and an ordinary binary-address reader, needs at most doubly logarithmically many. The argument also bounds queries with a specified extra NOT allowance. No lower bound on unrestricted circuit size follows.

## Model and two ways to share

Use deterministic exact nonuniform Boolean DAGs, fan-in two AND and OR, unary NOT charged even at inputs, free constants, inputs, wires and fan-out. Count every gate once. All logarithms are binary. Data $x$ have $n$ bits. A total selector $S(x,a)$ for the vector $V(x)$ has designated constant addresses $`a_i`$ with $`S(x,a_i)=V_i(x)`$ for every $x$. Its value is specified everywhere. A binary reader always returns one entry. A mask query can combine entries away from the designated addresses. Our impossibility result includes the first case.

**Direct copying.** Make $t$ restricted copies at size at most $ts$. Constant NOTs disappear. In a common topological order, any two occurrences with the same Boolean output function on all data may share the first representative, including across different gate positions. Redirect only later uses to that earlier wire. This introduces no cycles and preserves all downstream functions by induction. In particular if $c$ of the $k$ positions are independent of the address on the designated restrictions, at most $c+t(k-c)$ NOTs suffice. Different output functions cannot be identified by literal substitution preserving both wire values. Dead uses and redesign can save more. Semantic equality need not be efficiently recognizable.

**Sharing comparisons instead.** The following details give the polynomial bound and a finer sufficient condition. They use Fathi's Lemma 7 and the shared inversion principle. In a circuit with $R$ different attained words of inputs to its NOTs in topological order, call the words records and let $r$ be the zero-based lexicographic rank of that word. Then every cut

```math
[2r+f\ge j]
```

of any one output $f$ has monotone size at most the original size $s$. For an attained word $v$ freeze the NOT outputs to the complements of its bits. Sweep backwards through the frozen wires that fed the NOTs, starting at the frozen answer for an odd cut or at one for an even cut. Combine by OR at a zero of $v$ and AND at a one. At the first disagreement the true comparison decides, and earlier equalities propagate it. Without a disagreement this returns the starting value. Each sweep uses the freed gates. In particular $r$ is nondecreasing and $R\le 2^k$. The proof also works with all numerical words in place of attained words.

For the fixed addresses use ranks $`r_i`$ and counts $`R_i`$. Let $U$ count the **distinct nonconstant Boolean predicates** among all the even cuts $`[r_i\ge j]`$. Then

```math
U\le\sum_i(R_i-1)\le t(2^k-1).
```

Build each needed cut once. Invert the $U$ predicates jointly with $`\lceil\log(U+1)\rceil`$ NOTs. Sort descending by AND/OR comparators and bisect the count of ones. At each depth OR the midpoint tests gated by the active interval flags, invert that one wire and split the flags with the two results. Carry finished flags forward. The count determines the transcript and the complements of the sorted word by prefix ORs of final flags. At a comparator with inputs $a,b$ and high and low outputs $u,v$, recover $`\bar a=\bar u\lor(b\land\bar v)`$ and symmetrically for $b$. Reverse all comparators. This costs $O(U^2+1)$ gates and at most $U+1$ records, including the case $U=0$. Now output

```math
V_i=\bigvee_{j=0}^{R_i-1}
\left([2r_i+V_i\ge 2j+1]\land\neg[r_i\ge j+1]\right).
```

Only the actual rank can contribute. Within one restriction, consecutive attained ranks give distinct nonconstant even cuts between them. Thus $R_i\le U+1$ and total size is $O(t(U+1)(s+1)+U^2)$. Identical cuts suffice for sharing even when the original gate implementations differ. For a direct uniform construction of (1), skip deduplication and use all numerical words if $t(2^k-1)\le n$. Otherwise invert all $n$ data bits jointly, then implement both signs of each restricted circuit with positive gates as in De Morgan's laws. This costs $O(n^2+t(s+1))$ gates and also meets (1). The refined bound in terms of attained words and semantic equality is existential.

Conversely, if $V$ has a circuit with $R$ records, any positive postprocessing of $V$, raw data and address adds its own binary size but no NOTs. The restricted ranks then coincide and $U\le R-1$. For an ordinary binary address one may compute all address complements separately first, spending $`\lceil\log(\ell+1)\rceil`$ NOTs for $\ell$ bits and $O(\ell^2+t(\ell+1))$ extra gates including decoding. The address-only prefix is constant on each restriction, so its presence does not enlarge $U$. Thus for these selectors, polynomial-size realizations with $U\le B$ and joint realizations with at most $B+1$ records imply each other up to polynomial size overhead for polynomial parameters. This is a minimization over realizations. A large $U$ for a supplied circuit alone cannot prove a lower bound.

## A vector with expensive simultaneous answers

Fix an endpoint-preserving bit $h$ on $m$ bits, so $h(0)=0$ and $h(1)=1$. Give $t$ rows $`X_i`$ of $m$ raw bits each. We will compute $`V_i=h(Y_i)`$ for rows $`Y_i`$ obtained by a positive circuit of size $P$. There are two useful choices.

1. For increasing $h$, use multiplicities. Set $`Y_{ij}=[\sum_{a=1}^t X_{aj}\ge i]`$. Sorting each column suffices, with $P=O(mt^2)$. If every argument of $h$ matters, every output depends on **every** data bit. To make a given bit pivotal at level $i$, fix exactly $i-1$ other ones in its column and set the other columns to realize a pivotal pair of $h$.
2. For arbitrary endpoint-preserving $h$, use $`Y_{ij}=(\bigvee_{a\gt i,b}X_{ab})\lor(X_{ij}\land\bigwedge_{a\lt i,b}X_{ab})`$. Shared suffix ORs and prefix ANDs give $P=O(mt)$. At any data point, all rows before the last nonzero raw row are all ones, all after it are zero, and only that row may be nonconstant. When all raw rows vanish all rows are zero.

Both maps have two properties. First, the rows are decreasing in $i$ and $h$ respects their order at each fixed input. Second, on the interval with the first $i-1$ raw rows full, row $i$ variable and all later rows empty, the answers are

```math
(1,\ldots,1,\ h(X_i),\ 0,\ldots,0).
\qquad (2)
```

These $t$ intervals meet end to end from bottom to top.

**Same-size extraction.** Given a joint circuit of size $s$ using $q$ NOTs, one obtains $h$ in size at most $s$ with at most $`\max(0,q-\lfloor\log t\rfloor)`$ NOTs. Start with $`2^{\lfloor\log t\rfloor}`$ consecutive intervals. The input to the first NOT is monotone. Evaluate it at the common boundary of the halves. A zero fixes the gate throughout the lower half and a one throughout the upper half. Keep that half, substituting constants outside its raw rows, and remove the NOT. Repeat while possible and restrict to one surviving interval. This adapts Jukna's halving to ordered restrictions, even when output supports coincide.

**Record accounting.** Write $w=w_s(h)$ for the least integer such that some rank in $[0,w]$ has all cuts of $2r+h$ monotone of size at most $s$ **per cut**, using infinity if none exists. This is Fathi's width. In a size-$`s`$ vector circuit take the same transcript rank for every output. On each interval in (2) subtract its bottom rank. This shifts the cut indices by an even constant, preserves their size bound, and gives a representation of $h$ of width at most the interval's endpoint rank difference. Summing, a joint circuit must have at least $1+tw$ records. In particular $w\ge1$ whenever the monotone size of $h$ exceeds $s$.

Conversely given cuts witnessing finite $w$, substitute $`Y_i`$ and jointly invert all $tw$ even cuts, using the same reconstruction as above. The size is $O(P+t(w+1)(s+1)+(tw)^2)$, with at most $1+tw$ records and $`\lceil\log(1+tw)\rceil`$ NOTs. Resynthesis may exceed the lower bound's size $s$.

## Every positive scalar query collapses to one copy

Let $Q(x,a,v)$ be any positive single-output DAG of size $B$ on data, address and the $t$ answer wires. No independence of the variables it reads is required. At fixed data and address let $`Y^j`$ denote column $j$. Then

```math
Q(x,a,V)=h\big(Q(x,a,Y^1),\ldots,Q(x,a,Y^m)\big).
\qquad (3)
```

Run $m$ copies of the query in parallel and regard each wire as an $m$-bit row. Raw data and address wires give constant rows. Each AND or OR selects the smaller or larger of comparable rows, hence stays in the initial chain with the two constants added. Applying $h$ respects that choice. Induction in DAG order proves (3). The total cost given a size-$`s`$ circuit for $h$ is $P+mB+s$, with only its NOTs. No formula expansion occurs.

Comparability is necessary for (3) to hold for **all** increasing nonconstant $h$ and all positive queries at a fixed row array. If two rows cross, take $h$ to be the AND of the two crossing columns and $Q$ the OR of the two rows. The right side is one and the left zero. For one fixed $h$ there can be more identities. [Query.lean](Query.lean) checks the sufficient condition, universal converse and multiplicity instance.

Three consequences make the distinction between queries and simultaneous output explicit.

* The total subset query $`\bigvee_i(a_i\land V_i)`$ costs one copy. Even a demand that all answer patterns be possible does not suffice. Include fresh data bits $`b_i`$ and replace each output by $`b_i\land V_i`$. All patterns occur at full raw rows. Setting all $b_i$ high recovers the vector lower bound, and the extra ANDs can be put inside any positive query.
* For the original ordered vector use $\ell=\lceil\log t\rceil$ bits with unsigned value $a$. The positive query $`\bigvee_{i=1}^t([a\ge t-i]\land V_i)`$ returns precisely $`V_{\max(1,t-a)}`$. Fixed-constant comparisons are positive. Scanning from low to high bits, start at one and combine with the next bit by AND at a one of the constant, OR at a zero. Thus all codes are legal, the numbering is reversed, and no NOT is spent on address decoding. If conventional ascending labels are required, one may instead jointly invert the address bits at the additional cost given above.
* For sharpness of (1) take odd parity on $m=2^{k+1}-1$ bits with the second row map. Its rank $`\lfloor |x|/2\rfloor`$ has score $`|x|`$, so weight cuts and bisection suffice with $k$ NOTs. A full chain has $2^k-1$ falls. The binary reader has exactly this optimum by restriction and (3). The joint word has $t(2^k-1)$ falls along (2) and attains (1) by the upper bound. Even unlimited redesign cannot avoid this loss. For $k=0$ the same argument gives zero cost.

## Total monotone example

Take $t=2^d$, and use bipartite perfect matching on side $b=d^4$ as $h$, hence $m=b^2$. Multiplicities give each edge an integer capacity between zero and $t$. Output $i$ asks whether there is a perfect matching all of whose capacities are at least $i$. The vector encodes the best bottleneck in unary. All input words are legal, with $N=tm$ raw bits.

A polynomial matching circuit with all $m$ inputs jointly complemented uses at most $`\lceil\log(m+1)\rceil=O(\log d)`$ NOTs via dual rails. By (3) this bound holds for **every** polynomial-size positive query, with polynomially many extra inputs allowed. The full binary reader is itself monotone in the chosen numbering. On the other hand the monotone lower bound of Cavalar et al., Theorem 1, is $`2^{b^{1/3-o(1)}}`$, superpolynomial in $N$ since $`\log N=d+8\log d`$. Thus every fixed polynomial-size joint family needs at least $d+1=\log N-O(\log\log N)$ NOTs eventually. This is a single family at the displayed lengths, independent of the polynomial. Its vector too is monotone and in P. Feasibility at unbounded size, where zero NOTs suffice for both, is different from the size separation. This application uses the published dense matching lower bound and is independent of the sparse host premise.

See [decoder bound and verification](checks.md) for a quantitative extension beyond positive queries, the rounding control, source comparisons and replay. The obstruction concerns a universal conversion. For particular outputs with extra structure, such as [matching witnesses](forest.md), a direct product-chain test can still work.
