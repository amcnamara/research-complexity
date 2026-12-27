# Arbitrary tests of two overlapping collections of counts

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate.** In the [square model](residues.md) suppose each of two raw partitions has at most $`C L`$ nonempty parts of size at most $B$ for fixed $C$. Refine the four-valued observations to the **exact integer weight** of each part. This treats arbitrary symmetric functions, including functions that vary with the part and input length. More generally each original part may have a bounded number of classes, returning any function of the vector of class weights. Split into those classes and increase $C$ by the constant factor. There is no bound on intersections.

There is one positive table $x$ through which the joint exact-count fiber contains an affine cube of dimension
```math
 m=\Omega\!\left(\frac{N}{n\log n}\right). \qquad (8)
```
Its generators have disjoint supports. In particular $`I_A(x)\ge m`$, since multilinear degree of a point on an $m$-cube is $m$ and affine substitution cannot increase degree. This also survives $`O(L)`$ additional bounded-order abelian sums with a constant factor loss, by [the switch calculation](hybrid.md#isolation-after-switching) and (5). In both cases exact decision with extra polynomial observations needs total degree $`\Omega(N/(n\log n))`$ by (4). This exceeds $`LH`$ by order $`n/\log n`$. The graph argument uses all $N$ raw positions, whereas [the earlier flat obstruction](../mag-oracle-simultaneous/overlap.md#a-control-for-overlapping-affine-spaces) concerns only $`O(L)`$ varying positions.

Make a bipartite multigraph on the parts with one edge per raw address. Let $v$ be the total vertex count. Then $`2L\le v\le2CL`$, and the maximum undirected degree is at most $B$. A table orients the edges from left to right at a one and from right to left at a zero. Toggling a directed cycle preserves every vertex weight since its two incident edges have opposite bits. Two oppositely directed parallel edges count as a cycle. Our goal is to pack many edge-disjoint short cycles in **one** orientation coming from a cheap inner circuit.

## Small parity biases at the paid threshold

Put $`k=\lceil 2n/\log_2 n\rceil`$. We build a distribution supported on tables of cost $`o(n^2)`$ with
```math
 \left|\mathbb E(-1)^{\sum_{e\in T}x_e}\right|\le 2^{-40n}
 \qquad(1\le |T|\le 2k). \qquad (9)
```
Here $e$ ranges over addresses. Only this range of parities matters.

For one trial use a uniform binary linear hash of the $n$ address bits into $`w=\lceil6\log_2 n\rceil`$ bits. Interpret the key in a fixed polynomial basis of $`\mathbb F_{2^w}`$. Evaluate an independent uniform polynomial of degree below $`2k`$ on that key and output one coordinate. For any fixed $T$ of the indicated size the probability of a repeated key is at most $`\binom{2k}{2}2^{-w}\le n^{-3}`$ eventually. Conditional on injective keys, interpolation makes the output bits on $T$ independent fair bits. Thus one trial has absolute bias at most $`n^{-3}`$. XOR $`a=\lceil16n/\log_2 n\rceil`$ independent trials. Bias multiplies, giving (9).

For clarity, the following prices apply to **every** fixing of the randomness.

* A fixed binary linear map on $p$ bits with $w$ outputs takes $`O(pw/\log w+w)`$ gates when $`p\ge w`$. Split into chunks of $`\lfloor\log_2 w\rfloor`$ bits, tabulate all subset parities in each chunk by adjoining one bit at a time, then combine the chosen values across chunks for each output. An XOR costs at most four gates.
* Multiplication of two field elements takes $`O(w^2/\log w)`$ gates. Multiply their binary polynomials by splitting in halves, using three half-size products and $`O(w)`$ XORs at each split. The mixed term is the product of the sums of halves plus the two diagonal products. With zero padding to the next power of two this costs $`O(w^{\log_2 3})`$. Reduction from the product coefficients to the fixed basis is a binary linear map with $`2w-1`$ input bits.
* Horner evaluation and the hashes therefore cost, including combination of trials,
```math
 O\!\left(a\left(\frac{nw}{\log w}+\frac{kw^2}{\log w}\right)\right)
 =O(n^2/\log\log n)=o(s). \qquad (10)
```
Coefficient bits are fixed in the circuit. The two constant gates may be shared. This is an existence argument, with neither free inner parity nor an uncharged lookup.

## No ordering agrees on much more than half the edges

For an orientation let $M$ be the real symmetric signed adjacency matrix, with a contribution $`+1`$ for a one and $`-1`$ for a zero at both symmetric entries for each edge. Let $D$ have diagonal $`+1`$ on the left and $`-1`$ on the right. The skew matrix $`DM`$ records forward minus reverse multiplicities and has the same Euclidean operator norm as $M$.

Expand the even trace as a sum over closed walks with **specified edge occurrences**, distinguishing parallel edges. Walks in which every edge occurs evenly have total contribution at most $`v(2k)^k B^k`$. Pair equal steps, with at most $`(2k)^k`$ pairings. Fix a starting vertex. On each first occurrence of a pair choose one of at most $B$ incident edges, and on the second traverse the prescribed edge if possible. Every other walk has expected sign of absolute value at most $`2^{-40n}`$ by (9) on its odd-multiplicity edge set. Thus some actual positive orientation satisfies
```math
 \|M\|^{2k}\le \mathop{\mathrm{tr}}(M^{2k})
 \le v\left((2kB)^k+2^{-40n}B^{2k}\right).
```
In particular $`\|M\|=o(B/n)`$. Indeed $`v^{1/(2k)}\le n^{1/4}`$ eventually, $`\sqrt{2kB}=O(n^{5/2})`$ and $`2^{-40n/(2k)}=n^{-10+o(1)}`$.

Fix this table. For disjoint sets of vertices of sizes $u$ and $w$ the absolute edge imbalance between them is at most $`\|M\|\sqrt{uw}`$ by testing $`DM`$ on their indicators. In any ordering, recursively split intervals into halves. Each edge crosses one split. At a given depth the sum of $`\sqrt{uw}`$ is at most $`v/2`$ by the arithmetic mean bound. Hence the absolute difference between forward and backward counts in **any** ordering is at most
```math
 \tfrac12 v\lceil\log_2 v\rceil\|M\|=o(N). \qquad (11)
```
In particular every ordering has at least $`N/3`$ backward edges for sufficiently large $n$.

## Extracting cycles

We give the short directed cycle step to specify the girth dependence and allow multiplicities. Fix $`\delta=1/(24C)`$ and
```math
 r=\left\lceil(4/\delta)(\ln v)\ln(8\ln v)\right\rceil .
```
In any subgraph on the same vertices with no directed cycle of length at most $`2r`$ there is an ordering with at most $`\delta B v`$ backward edges.

To prove this, recursively order an induced piece on $p$ vertices, stopping at a singleton. For $`p\ge2`$ pick a vertex. Its forward and reverse directed balls of radius $r$ meet only in that vertex, since otherwise they give a nonempty closed directed walk of length at most $`2r`$. Choose the direction whose ball is smaller, so all its ball sizes $`b_0,\ldots,b_r`$ are at most $`(p+1)/2\le 3p/4`$. There must be $`0\le j\lt r`$ with
```math
 b_{j+1}-b_j \le
 \frac{\delta}{\ln v} b_j\ln(p/b_j). \qquad (12)
```
Otherwise $`h_j=\ln(p/b_j)`$ decreases by at least $`\delta h_j/(2\ln v)`$ each step, since $`\ln(1+y)\ge y/2`$ for $`0\le y\le1`$. This gives $`h_r\le(\ln v)\exp(-r\delta/(2\ln v))\lt\ln(4/3)`$, impossible.

Split off the radius $j$ ball and put it **last** for forward balls, **first** for reverse balls. The backward crossing edges then all touch its next layer, so there are at most $`B(b_{j+1}-b_j)`$ of them. Recurse in both pieces. The sum over splits of $`b_j\ln(p/b_j)`$ is at most $`v\ln v`$. Each split term is bounded by the drop in the potential $`p\ln p`$ upon splitting into $`b_j`$ and $`p-b_j`$. This proves the asserted ordering bound by (12).

Take any maximal edge-disjoint packing of directed cycles of length at most $`2r`$. Order the remaining graph by this bound. The original graph has at least $`N/3`$ backward edges in that order and the remainder has at most $`\delta B v\le N/12`$. Consequently the cycles contain at least $`N/4`$ edges and number at least $`N/(8r)`$. Each independent choice of cycles to toggle gives a different table in the joint fiber through $x$. This proves (8).

## Scope and sources

For background compare the [small-bias spaces of Naor and Naor](https://doi.org/10.1137/0222053), [Even, Naor, Schieber and Sudan, Theorem 3 on directed girth and feedback sets](https://people.csail.mit.edu/madhu/papers/1995/fes-conf.pdf#page=6) and [Fox, Keevash and Sudakov, Theorem 1.1](https://arxiv.org/pdf/0809.4690#page=2). The latter bounds feedback arcs using the number of missing pairs, which can be quadratic in $v$ here. The directed ball argument above uses maximum degree instead. Our application requires a single inexpensive inner circuit generating the signs, a bound for the resulting ordering imbalance and disjoint supports for the weight-preserving changes. No assertion of priority is intended.

The conclusion continues to hold if the count dependence occurs on a fixed positive density subset of the positions after freezing its complement, with fixed classes on that subset. Use the induced edge set throughout the graph argument, reduce $`\delta`$ by the density factor, and use the same whole positive as the exterior when toggling cycles. For arbitrary functions of the ordered bits, exchanging a one and a zero in a part may change its answer, even if the two weights agree. That is where this argument stops.
