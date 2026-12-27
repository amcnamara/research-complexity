# Adaptive partitions and short certificates for the inputs to NOT gates

**ESCAPE · candidate for the circuit obligation.** Keep the [same family, charge, full closures and physical prices](groups.md#model-constants-and-dependencies). A direct separator could use a different partition at every stage. Here even a **word-dependent** choice among arbitrarily many partitions suffices for a reduction to the binary span window question, provided one sign of each producer has short certificates as specified below. This is a hand derivation. The fixed savings and the ceiling on a particular recursion are separate results in [groups.md](groups.md) and [returns.md](returns.md).

At the $`P^8`$ cap the ordered construction still saves eleven NOTs, six with arbitrary request matching. For bounded certificate size and group bound $`B=O(\sqrt v/\log_2^{3/2} v)`$, a diverging saving at every sufficiently large order would give monotone size $`O(n^{16}\log^{8} n)`$ on **all** binary span windows of some growing width, or $`O(n^{16})`$ using the additional minor input in [routing.md](routing.md#optional-sharper-size). The [conditional lower comparison](groups.md#model-constants-and-dependencies) for arbitrary separators keeps the three premises of HOST and CHECK, namely simultaneous induced packing, fixed-alphabet Index lifting and the connected rational degree bound. None of these estimates establishes a diverging saving.

## Model

For a partition $`\pi`$ into groups of at most $B$ vertices let $`R_\pi`$ sum the affine boundary dimensions of the locally feasible address strings, scoring an empty list as zero. Groups may be disconnected. A rank refers to the original word, with no antichain or common row-size promise. Write the actual **inputs** to the $k$ physical NOT gates in topological order as a word $b$. For a prefix $z$ of length below $k$ restrict attention to promised inputs with that prefix. At this node require one of the following conditions.

* Every input $y$ with next bit one has a list of at most $p$ partitions. For every promised input $x$ at this node with $`R_\pi(x)\ge R_\pi(y)`$ for all listed partitions, the next bit must be one.
* Every input $y$ with next bit zero has such a list forcing zero by the comparisons $`R_\pi(x)\le R_\pi(y)`$.
* For all inputs of one specified sign, **one** partition per input suffices with equality of ranks instead of inequality.

Here $`p\ge1`$. The choice of condition and sign may vary with the prefix. Partitions within a certificate may depend on the entire word, even on unobserved witnesses. No certification algorithm, common pool or charge for describing a certificate is assumed. Every actual producer and every gate implementing it is counted. Only the stated outcomes are restricted. Outside the two closures no certificates are required. All other binary gates and the final answer may distinguish any labelled inputs. In particular, the model includes choosing a new partition after each answer and allowing any dependence of the next bit on that total rank. A monotone function of $p$ ranks, a maximum over many ranks, or a minimum over many ranks also fits. In the last two examples a single witness to the appropriate sign suffices.

Let $`H(n,d)`$ denote the worst minimum number of binary monotone gates deciding membership of a fixed target in the span of enabled binary columns on any interval of at most $d$ consecutive weights. There are $n$ bits, one per column. Both columns and target vary in the worst case. No output outside the interval is prescribed. This is [SUPPORT's convention](https://github.com/amcnamara/research-complexity/blob/2e2df0cecf97652cac445709cd29de5f07ed3c5c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-parallel/windows.md#precise-quantifiers).

## Finite transfer

Let $s$ be total size on the host. For fixed positive constants $`c,\gamma`$ sufficiently small depending only on the family, at every sufficiently large order,

```math
\begin{aligned}
n^2/\log_2(2n)+nB &\le c v/\log_2^2 v,\\[0pt]
(2^k-1)(d+\log_2 p)&\lt\gamma v
\end{aligned}
\quad\Longrightarrow\quad H(n,d)\le s-k .
\qquad (1)
```

Here $`n\ge2`$, $`d\ge1`$. The first condition can instead use the number of nonzero entries plus $`nB`$ for specified matrices. The optional minor theorem replaces the first denominator $`\log_2^2 v`$ by $`\log_2 v`$. No constant grows with $B$ or $p$. When $`d=1`$, no second inequality is needed.

### The input map

Take a nonconstant predicate and the [simultaneous projection](routing.md). Constant predicates cost zero. Only the unary permission arms are lengthened by $B$. For every choice $U$ of core incidences every source input maps into the promise, with its correct sign. All lists are nonempty. For every allowed partition, at the same time,

```math
R_\pi(Z(x,U))=a_\pi+|x|+|U\cap E_\pi| .
\qquad (2)
```

There are $`m=3r'/2`$ undirected core edges. Each has two incidences. The set $`E_\pi`$ contains both incidences of at least $`\rho m`$ crossing edges for some fixed $`0\lt\rho\le1`$. This follows by summing the core expansion inequalities, since $`B=o(v)`$. The sets can be unrelated for different partitions.

For fixed $U$, all $x$ of a given weight yield the same $b$. Indeed if two such words first differ at some bit, its certified side supplies rank tests also passed by the other input. This uses the promise for **both** signs, even at equal weights and even when the predicate differs. Also, increasing the port word increases $b$ lexicographically, weakly. At the first differing producer all earlier cut outputs coincide, and the remaining computation of that bit is monotone. These two observations are independent.

Take the bottom and top weights of the requested interval, realized by nested source inputs $`x^-,x^+`$. Put $`g=|x^+|-|x^-|\le d-1`$. If their words $`b^-,b^+`$ agree at some $U$, all intervening weights have the same word by nesting and the preceding invariance. Substitute the fixed padding and replace every NOT output by the complement of its known producer bit, including at every later producer. No further gates are needed. The surviving circuit is monotone, has at most $`s-k`$ gates and agrees on the entire interval. This proves the single-weight case already.

### A chain usable in both directions

The following construction handles a zero certificate at one prefix and a one certificate at another. Set $`l=\lfloor\rho m/4\rfloor`$. Choose a canonical end of each core edge. Give an edge state zero, one or two according as neither, only its canonical end, or both ends are included in $U$. Start uniformly with $l$ zero edges and the rest in state one. At each of $l$ stages choose a uniform one edge and raise it to two, then choose a uniform zero edge and raise it to one. Observe the $`l+1`$ states at stage boundaries.

At time $j$ the counts of zeros, ones and twos are $`l-j,m-l,j`$. The state is uniform conditional on these counts by symmetry. Moreover the reversed process first lowers a uniform one edge to zero and then a uniform two edge to one. To see this, every pair of consecutive states with positive transition probability differs in exactly those two positions. Each such forward transition has probability $`1/((m-l)(l-j))`$. At the reverse start there are $`(m-l)(j+1)`$ possible predecessors, all equally likely. The chain is Markov in reverse by cancellation of the uniform marginal factors. In either direction, even after conditioning on the history to a stopping time, at least a fraction $`\rho/2`$ of the one edges cross any **then specified** partition. Indeed at most $l$ edges are outside state one.

### Charge a prefix only while its two next decisions differ

Fix a prefix $z$. Call an observed time bad for it if $`b^-,b^+`$ both start with $z$ and differ at the next position. The next bits are then zero and one respectively. These times form an interval. Each endpoint word is lexicographically nondecreasing along the chain, and the words starting with each of $`z0,z1`$ occupy consecutive ranges.

For a one certificate read time forward. At the **first** bad time fix a certificate for the top source word. For each chosen partition, $g$ additional crossing incidences suffice for the bottom rank to reach the original top rank, by (2). At that point both words cannot still be bad for this prefix. Either the bottom word has already left the prefix, or it must now have next bit one. For a zero certificate read time **backwards** instead. Use the lower input's zero certificate at the first bad time in this direction. After $g$ crossing removals per partition the upper input is forced down, or has left the prefix.

For an equality certificate the same reasoning works with just one partition. The rank hits the required value exactly, since individual incidence changes have size zero or one. If a pair of changes straddles that value, consider the intermediate promised input. Lexicographic monotonicity prevents a return to the bad interval. This is why sufficiency of equality in this argument is only asserted for one rank.

In the chosen direction let $`X_i(t)`$ count hits to the crossing edges of listed partition $i$ on the **first** change of each of the next $t$ stages. Even with dependent histories, each such hit has conditional probability at least $`\rho/2`$. Therefore

```math
\mathbb E[2^{-X_i(t)}\mid\text{history at entry}]
\le(1-\rho/4)^t .
```

Induct by conditioning on each successive state. For $t$ within the remaining horizon, persistence of the bad interval requires $`X_i(t)\lt g`$ for at least one listed $i$. Its conditional probability is thus at most $`\min(1,p\,2^g(1-\rho/4)^t)`$. Beyond the horizon persistence has probability zero. Summing this bound gives at most $`C_\rho(d+\log_2 p)`$ expected bad times, by splitting at $`\lceil(g+\log_2 p)/(-\log_2(1-\rho/4))\rceil`$ and summing the remaining geometric tail. The estimate also covers paths without an entry time.

There are at most $`2^k-1`$ prefixes. At every time of disagreement exactly the first differing position contributes. If the second inequality of (1) holds, the expected number of disagreeing times is strictly below $`l+1`$ since $`m\ge3v/4`$. Some chain therefore has a time with equality. Randomness here proves existence of one fixed choice for the entire interval and supplies no gates or error allowance. The argument never assumes independence of the witnesses from the input.

## Exponents, converse and limits

Suppose $`k\le\lceil\log_2 P\rceil-f(P)`$ with $`f(P)\to\infty`$. Take $p$ bounded, or more generally $`\log_2 p=o(2^{f(P)})`$. Then $d$ can tend to infinity, for example at order $`2^{f(P)/2}`$ capped at $n$. For $`B=O(\sqrt{v}/\log_2^{3/2} v)`$ and a separator at all sufficiently large orders, choose $v$ the next integer above $`C n^2\log_2(2n)`$ with $C$ large enough. This satisfies (1). At size $`P^a`$ the transfer gives

```math
H(n,d(n))\le O_a((n^2\log_2(2n))^a).
```

In particular this is $`O(n^{16}\log^{8} n)`$ at $`a=8`$. For the larger bound $`B=O(\sqrt v/\log_2 v)`$ take $v$ of order $`n^2\log^2(2n)`$, giving $`O_a(n^{2a}\log^{2a} n)`$. These choices pay for **all** $`nB`$ extra vertices. In the larger case using just $`n^2\log n`$ host vertices could lose a factor $`\sqrt{\log n}`$ in the arm budget. Under the optional minor input, $v$ of order $`n^2`$ gives $`O_a(n^{2a})`$ even at the larger group bound. For fixed $B$ and $`O(n)`$ nonzeros the host orders are $`O(n\log^2 n)`$ and $`O(n\log n)`$ without and with the logarithmic improvement respectively.

On only a subsequence of hosts use $`n=\lfloor c'\sqrt{v/\log_2 v}\rfloor`$ for the smaller bound on $B$, with small fixed $`c'`$. For the larger group bound use $`n=\lfloor c'\sqrt v/\log_2 v\rfloor`$. The optional minor range allows $`n=\lfloor c'\sqrt v\rfloor`$ in both cases. These give the corresponding estimates on those sequences of $n$, with no conclusion at intermediate orders.

Conversely, any bound $`H(n,d(n))\le n^b`$ with $`d(n)\to\infty`$ gives a diverging saving for this class at each fixed cap exponent $`a\gt\max(b,2)`$. Here is the [supervisor's padded-rank converse](https://github.com/amcnamara/research-complexity/blob/5269bf6978608dfbb7eab23e3fbbaf69ca6fa073/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-171842-profiles.md#from-an-interval-back-to-rank-alone) specialized to singleton groups. For each row include all enabled affine-hull points as columns with a row marker and the corresponding incidence values in shared edge coordinates. Enable none for an empty row and reject if any row is empty. The target has all markers and zero edge coordinates. Membership is equivalent to coherent affine choices, because odd sums of points belong to the affine hull and each point itself is available. This separates by the group argument. For local dimension $j$ add $`1+8j-2^j`$ enabled zero columns, none for empty. This number increases weakly on zero through four and is at most seventeen. All these tests are constant-size monotone tables. The number enabled on nonempty rows totals $`v+8R`$ at aggregate rank $R$.

Select the original rank interval of length $w$ starting at $u$ as in [the shared selector](groups.md#separate-directly-on-the-boundary). Enable a further $`8(4v-u)`$ zero columns from the selection flags. Use $`N=65v`$ columns including every bank. The new weight is in $`[33v,33v+8(w-1)]`$. With $`1\le w\le4v+1`$ and $`8(w-1)+1\le d(N)`$, one window circuit and $`O(P^2)`$ other gates suffice, with $`\lceil\log_2\lceil(4v+1)/w\rceil\rceil`$ NOTs. Actual producer bits depend only on $R$. One can take $`w\to\infty`$. Along a subsequence of $N$ choose $`v=\lfloor N/65\rfloor`$ and add inert columns. This does not transfer a larger fixed exponent back to the eighth-power cap. For $`a\le1`$ all $P$ inputs are essential, hence at least $`P-1`$ binary gates are necessary and at most one NOT fits. The reviewed lower bound then excludes such a cap eventually under its premises.

Consequently, for bounded certificate size and either stated group bound the existence question at **some fixed polynomial degree** is equivalent to the common exponent question for binary span windows. This comparison includes every singleton rank construction. It extends the total-rank direction of [the concurrent histogram comparison](https://github.com/amcnamara/research-complexity/blob/5269bf6978608dfbb7eab23e3fbbaf69ca6fa073/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-171842-profiles.md) by varying the partition, its size and the tests witnessing each sign. A general histogram need not be determined by ranks. The histogram result separately handles every pattern count on one bounded partition with boundedly many colors. [SUPPORT's sparse basis test](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md) gives another receiving question with its own overhead.

[SYNTH's conversion](https://github.com/amcnamara/research-complexity/blob/3f8769b694c08574d0b76b57fd8e7f15610b4868/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md) from unrestricted dependencies at $`k\le\lceil\log_2 P\rceil`$ allows at most $`2^k-1`$ parallel NOTs at the enlarged cap $`P^9`$ starting from $`P^8`$, or $`P^{a+1}`$ from $`P^a`$ for $`a\ge1`$. The particular shared selector can instead be opened without increasing total size. I use the direct cut of actual producer values in (1). Applying the general conversion and assuming all hypothetical producer settings satisfy the certificate hypothesis would be unjustified.

A failure of the common exponent for all orders would obstruct a growing all-orders saving for this class. This is a reduction, with the window bound open. A gate can use labelled information invisible to every rank, for example a test distinguishing different coherent singleton rows. Such a gate need not admit even one of the certificates assumed here. The explicit return count in [returns.md](returns.md) does not apply to arbitrary adaptive computations. The general growing-saving question remains open.
