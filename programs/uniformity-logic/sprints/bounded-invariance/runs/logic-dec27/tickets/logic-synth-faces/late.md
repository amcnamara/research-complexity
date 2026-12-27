# A computable eventual answer with no computable onset

We construct a fixed positive polynomial-time unary threshold $f$ with $`f(n)=o(n)`$ for which no total computable function of the sentence gives a valid onset of constancy on even orders. This concerns the last exception. Inclusive inspection can still find the first success or report emptiness effectively.

## Sentences with arbitrarily sparse true starts

For each $`k\ge8`$ we construct a sentence $`\theta_k`$ with two properties.

* On every graph of the class with $n$ vertices the true count $b$ satisfies $`kb\le3n`$.
* A true start and a false start each occur with arbitrarily large surroundings. In particular both are available in the [ball comparison](faces.md).

Use directed edges only in the proof. A directed edge $`e=(p,z)`$ is a pair of named adjacent vertices. Write $`\bar e=(z,p)`$. Given the two singleton sets, compute this deterministic partial function $G$ on directed edges. Here $N$ denotes open neighborhood of a set.

```math
 A=N(\{z\})\setminus\{p\},\quad
 T=N(A)\setminus\{z\},\quad
 U=N(T)\setminus A .
```

Require a unique $`w\in U`$ with a neighbor outside $T$, and require $`N(\{w\})\setminus T`$ to be a singleton $`\{z'\}`$. Return $`(w,z')`$. Otherwise leave $G$ undefined. Retain a step $`e\mapsto e'=G(e)`$ only when $`G(\bar e')=\bar e`$. This is a partial injection since its output determines its input by the reverse rule. It is unnecessary to recognize a genuine cube on an arbitrary input.

For first vertex $z$ compute its exact distance layers up to four by neighborhoods and differences. Call a vertex of layer three stopped if it has no neighbor in layer four. Require a unique neighbor $p$ of $z$ **without** a path through layers two and three to a stopped vertex. Begin at $`e_0=(p,z)`$, require $`G(\bar e_0)`$ undefined and require $`k-1`$ successive retained steps from $`e_0`$. These tests define $`\theta_k`$. Each unary set operation is a two-variable formula. For example take a neighborhood by existentially quantifying the other name and use two names to require uniqueness in a unary set. Substituting named sets into later operations may enlarge the formula, but only the two variable names recur. Require all singleton tests for a successful step. Undefinedness is negation of the combined definedness test. All expansions are effective and independent of graph size.

Each starting edge has no retained incoming step. Two paths from such sources cannot meet at unequal indices, because canceling the shorter prefix backwards would put an incoming step at one of the sources. Equal indices at a meeting force equal starting edges and hence equal first vertices. This also excludes repetition on one path. Thus distinct true starts use disjoint sets of $k$ directed edges in a set of size $`3n`$. This argument allows all malformed local patterns.

## Realization

Use a ring of $j$ cubes with one edge removed from each, followed by a single prism over a six-cycle missing one vertical edge. Here $`j\ge k`$ can grow arbitrarily. In each block call the two freed endpoints entry and exit. Join each exit to the next entry, including the last to the first. These endpoints are opposite colors and cofacial after the deletion. Give all entries one color, draw the blocks in disks around a circle and join consecutive endpoints. This yields a connected simple planar bipartite cubic graph.

In a cube let the missing edge have ends $000,001$ in binary coordinates, with the first as entry. Starting from the previous exit and this entry, the sets are

```math
 A=\{010,100\},\quad T=\{110,011,101\},\quad U=\{111,001\}.
```

Only $001$ has a neighbor outside $T$, so the next directed edge goes to the next entry. The reverse check succeeds by symmetry of the cube. For the prism write the vertices as $`(i,b)`$ with $i$ modulo six and side $`b\in\{0,1\}`$. From the freed endpoint $`(0,0)`$ with the outside predecessor excluded, $T$ consists of $`(\pm2,0),(\pm1,1)`$. Both $`(\pm2,1)`$ belong to $U$ and have a neighbor $`(3,1)`$ outside $T$. Thus $G$ is undefined, also at the other endpoint by symmetry.

Take $z$ at the first cube entry after the prism. Its two neighbors in the cube lead to $111$ in layer three, stopped because every neighbor is in $T$ of the cube. The preceding prism exit only leads forward in layer three to the prism's $T$. Every one of those vertices has an onward neighbor in layer four. No path of length at most four through the rest of the ring shortens these distances. Thus the predecessor is selected uniquely, the reverse step there is undefined and there are enough consecutive cubes. This is a true start. The count bound supplies a false one. The size $`8j+12`$ is unbounded, so one may take it beyond the ball bound for this fixed sentence.

## Exact criterion for the onset

In fact, for fixed $f$, a computable onset on even orders for all sentences exists **if and only if** the sublinear estimate on even orders has a computable modulus. Use a modulus that on input $`a\ge1`$ gives a bound beyond which $`a f(n)\lt n`$ on even $n$.

Given an onset, compute the sentence with $`k=4(a+1)`$. It eventually succeeds on even orders by the two available signs and the [packing bound](result.md). From the computed onset onward, success and $`kb\le3n`$ give $`a f(n)\le3an/k\lt n`$. Conversely use the modulus at $`a=32B`$, with $B$ the ball bound of the sentence. Above that bound and order 24 the packing test applies on every even order. No condition on odd-order convergence is needed for this equivalence.

## Encoding late exceptions

Enumerate deterministic machines on blank input by a binary description indexed by a nonnegative integer $e$, treating malformed descriptions as looping. Use an enumeration admitting polynomial-time simulation for a bounded number of steps in that number and the code length, for example by scanning a table and the used tape at each step.

For each even positive order decompose it uniquely as $`n=2^{e+1}(2s+1)`$. If machine $e$ first halts after exactly $s$ transitions set

```math
 f(n)=\lceil n/(e+2)\rceil .
```

Set $`f(n)=1`$ in every other case, including odd orders. Count the unary marks, extract the power of two and simulate at most $`s\le n`$ steps, checking time zero as well. This is polynomial in the unary input, including division and writing the result. Each $e$ causes at most one exception to the default. For any fixed $E$, past the finitely many exceptional orders from $`e\lt E`$, the ratio is bounded by $`1/(E+2)+1/n`$. Hence $`f(n)=o(n)`$ even though no modulus was used.

Given $e$, take $`k=4(e+2)`$. On its exceptional order, if any, $`b\le3n/k\lt n/(e+2)`$, so the exact answer is negative. But its eventual answer is positive by the realization and [the construction](faces.md). A computable onset from $`\theta_k`$ would bound the exceptional order, hence the first halting time if finite. Simulating through that bound would decide blank halting. This proves the claimed impossibility for one fixed $f$. The same example works if the onset algorithm is supplied the eventual bit as well.

The sparse family also gives a separation on the very same graph class. Each of these sentences eventually passes every fixed positive sublinear requirement at even orders, yet cannot have half true starts at **any** order. This distinguishes the two witness conditions. It does not separate their algorithmic complexity classes.
