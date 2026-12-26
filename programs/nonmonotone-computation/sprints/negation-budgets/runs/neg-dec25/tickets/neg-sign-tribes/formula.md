# A one-NOT formula with an exponential positive formula cost

**Unconditional candidate theorem.** For infinitely many $N$ there is a total increasing function on $N$ independent bits with a polynomial-size formula containing a single NOT directly above a disjoint OR of ANDs of two-bit ORs. Both row count and row width grow. Every exact positive formula needs at least $`2^{\Omega(N^{1/40})}`$ leaves. Every positive binary circuit needs depth $`\Omega(N^{1/40})`$, regardless of size.

The new restriction here is on the source. The target formula can be designed for this specific function, with unrestricted repetition of inputs. This is a separation from positive formulas and a depth bound, leaving the **size of an unrestricted positive DAG** open. We count inputs separately from gates and use binary AND and OR with free constants throughout.

## Rows, cliques and colors

Let $q$ grow through powers of two, $`k=q+1`$, and $`M=k^{16}`$. There are $k$ vertex parts of $M$ vertices each. Include directed data bits $`x_{ia,jb}`$ for all distinct parts $`i,j`$ and positions $`a,b\in[M]`$. The colors are $q$ symbols. A table $y$ specifies one color for each vertex.

There are $k$ disjoint rows of ports. Each row has $M$ groups, each group made of many distinct two-port columns. All groups have the same length. A group is ready when each column has at least one port present. A row is full when all its groups are ready. The guard $G$ is the presence of a full row. A full row with exactly one present port per column is an orientation, a binary string. We specify below a decoder of one such string into an entire color table.

Define a positive lower branch $B$ by requiring for each data coordinate

```math
\text{group }(i,a)\text{ ready}\quad\lor\quad
\text{group }(j,b)\text{ ready}\quad\lor\quad x_{ia,jb}.
```

Here group $`(i,a)`$ is group $a$ of row $i$. Define the positive upper branch $A$ by requiring some full row with either a double column or a present data edge whose endpoints have the same color according to that row. Implement the color test on the two port signs as positive and negative literals of an ordinary decoder formula, pushing internal NOTs to the literals. On a full row with a double the explicit double test already accepts, so only exact orientations require the specified decoder behavior. Use

```math
F=A\lor(B\land\neg G). \qquad (1)
```

The ordered upper and lower frozen answers are $A$ and $`A\lor B`$. Expression (1) needs only one copy of $A$.

**Total monotonicity.** On a low word with $`B=1`$, choose one unready group in each row. The corresponding vertices have every required edge, a directed $k$-clique. At a larger word making a row full, either that row has a double or its $q$ colors assign the same color to two clique vertices. Thus $A$ accepts. All other increasing comparisons follow from positivity. This argument applies even when different full rows decode differently and with arbitrary independent port settings. [Selectors.lean](Selectors.lean) proves this implication and the boundary conditions below under the elementary collision hypothesis on the colors.

## Two families of words

Let $`p\in[M]^k`$ select one vertex per part. Write $W$ for a tuple of exact row orientations, and $`\pi_p W`$ for all groups except group $`p_i`$ in each row $i$.

* Alice has $`(p,\pi_p W)`$. Her word has precisely the edges of the selected clique. Give the visible groups their single ports and leave every omitted group empty. This word is low and accepted.
* Bob has $`(y,W)`$ with every row decoding to $y$. His word has all the single ports specified by $W$ and exactly the edges between different parts with different colors. It is high and rejected.

Compare them using the same $W$. Every port present for Alice is present for Bob. A coordinate present only for Alice must be an edge between parts $`i,j`$ with

```math
z_i=z_j,\qquad z_i=y_{i,p_i}. \qquad (2)
```

Alice sees other groups of Bob's orientations. This is extra information compared with the usual index problem. We choose a decoder that limits how two such views can correlate with the table.

## An elementary two-view estimate

Write $`L=kM\log_2 q`$ for the table bit length, $`t=\lceil4k\log_2 M\rceil`$. For each row and each table bit give group $a$ a fresh vector $`u_a\in\{0,1\}^t`$ of orientation bits and one extra bit. Use the extra bit $r$ of group one and ignore the other extra bits in this decoding. Decode the bit as

```math
r\ \oplus\ \bigoplus_{1\le a\lt b\le M}\langle u_a,u_b\rangle
\quad\text{over the two-element field}. \qquad (3)
```

The blocks for different row and table-bit combinations are independent under uniform orientations. Each decoded bit is fair because of $r$. Use a uniform random table $y$, then sample $W$ independently block by block conditional on the decoded bits in each row being exactly those of $y$. This law just tests a deterministic formula.

For arbitrary functions $`f_p(\pi_p W)\in[0,1]`$ and any two selections $`p,p'`$, let $`a_{p,p'}`$ be the mean of their product on fully uniform orientations, with no conditioning. Uniformly in $y$,

```math
\left|\mathbb E[f_p f_{p'}\mid y]-a_{p,p'}\right|
\le kL\,2^{-t/2}. \qquad (4)
```

Replace one unconditioned block at a time by its conditioned version. Fix all other blocks. Since the decoded bit was fair, the change is, up to sign, the unconditioned expectation of the product multiplied by the sign of (3), meaning $+1$ for zero and $-1$ for one. In row $i$, leave free the vectors in groups $`p_i,p'_i`$ if distinct, or that common group and any other group if equal. Fix all remaining coordinates in this block, including $r$. The sign is $`(-1)^{\langle u,v\rangle}`$ times a sign in $u$ and a sign in $v$. The product of the two functions also splits between these vectors since each view omits its own group. When the groups agree, both functions ignore the same vector. For any two factors bounded by one in absolute value,

```math
\left|\mathbb E_{u,v} a(u)b(v)(-1)^{\langle u,v\rangle}\right|\le 2^{-t/2}.
```

Indeed Cauchy–Schwarz over $u$ after averaging over $v$ leaves in the square only two equal copies of $v$, by orthogonality. The fixing of other coordinates is for the **signed unconditioned expectation**, so the two free vectors are uniform. Sum over the $`kL`$ replacements. In particular (4) does not require conditioning a whole message transcript to preserve its probability exactly.

## A signed distribution on the selected colors

For every proper subset $`S\subsetneq[k]`$ let $`\nu_S`$ be the law assigning distinct colors uniformly on $S$ and independent uniform colors outside. Define a signed measure and its density relative to uniform colors by

```math
\lambda=\sum_{S\subsetneq[k]}(-1)^{k-1-|S|}\nu_S,
\qquad D(z)=q^k\lambda(\{z\}). \qquad (5)
```

Deleting any one coordinate pairs off the terms with and without that coordinate, except the term indexed by all other coordinates. Thus every proper marginal of $`\lambda`$ is uniform injective. In particular the total mass is one, and $`|D|\le(2q)^k`$ pointwise.

Fix two distinct parts $`i,j`$ and let $`H(z)=D(z)[z_i=z_j]`$. Under independent uniform colors the conditional expectation of $H$ given **any** at most $`k-3`$ coordinates is zero. Indeed their union with $`\{i,j\}`$ has a proper marginal in (5), with no collision. For two selector tuples $`p,p'`$ agreeing on at most $`k-3`$ parts, their table lookups $`z(p),z(p')`$ use independent colors outside the common coordinates, so

```math
\mathbb E_y[H(z(p))H(z(p'))]=0. \qquad (6)
```

## Rectangles and leaves

A rectangle tests an arbitrary Alice predicate $`f_p(\pi_p W)`$ and an arbitrary Bob predicate $`g(y,W)`$. Give each compatible pair the signed density $`D(z(p))`$ relative to the above sampling with $p$ uniform and independent. All pairs together have signed mass one. If the rectangle can only contain compatible pairs with the collision (2), its signed mass equals

```math
\mathbb E_{y,W}\left[g(y,W)\,\mathbb E_p f_p(\pi_p W)H(z(p))\right].
```

By Cauchy–Schwarz its absolute square is at most the second moment of the inner average. Expand with independent uniform $`p,p'`$. Conditional on $y$, replace $`\mathbb E[f_p f_{p'}\mid y]`$ by $`a_{p,p'}`$ at the cost in (4) times the square of the density bound. Now (6) cancels all terms except tuples agreeing in at least $`k-2`$ places. This latter event has probability at most $`\binom k2 M^{-(k-2)}`$ by choosing $`k-2`$ positions. The absolute mass is consequently at most

```math
\Delta=(2q)^k\left(\binom k2 M^{-(k-2)}+kL\,2^{-t/2}\right)^{1/2}
\le M^{-k/4} \qquad (7)
```

for sufficiently large $k$. To see the slack, $`2^{-t/2}\le M^{-2k}`$, $`kL`$ is polynomial in $k$, and $`(2q)^k\le M^{k/8}`$ for $`k\ge2`$.

Any positive formula separating the two families partitions their pairs into at most its leaf count many rectangles. At an OR let Alice choose a true child by a fixed rule. At an AND let Bob choose a false child. Along each path the current gate is true for Alice and false for Bob. The decisions along that path constrain each party separately, so the resulting leaves give rectangles even before restricting attention to compatible pairs. A constant cannot finish a path. On compatible pairs a port cannot finish it either. A data leaf forces a particular collision, hence has absolute mass at most (7). Summing over the disjoint partition proves at least $`1/\Delta`$ leaves. More generally, for any real linear combination of rectangle indicators summing to one on compatible pairs, with one valid edge label on each rectangle, the sum of absolute coefficients must be at least $`1/\Delta`$. This follows just by pairing the identity with the signed density and using the triangle inequality.

**DAG boundary.** Unfolding a circuit of depth $h$ gives at most $`2^h`$ leaves. Thus $`h\ge(k/4)\log_2 M`$ for large $k$. A DAG may merge many paths at a shared gate. More explicitly, if at most $a$ gates of fan-out greater than one lie on any input-to-output path in a positive DAG with $s$ binary gates, each input has at most $`(2s)^a`$ such paths when input fan-out is one. With arbitrary input fan-out, multiply by another $`2s`$. Choose one outgoing edge at each branching vertex in forward order, counting parallel edges separately. Hence for $`s\ge1`$ the leaf bound implies

```math
(N+2)(2s)^{a+1}\ge 1/\Delta .
```

There are at most $N$ input labels and two constants. In particular every polynomial-size positive circuit would have a path through $`\Omega(k)`$ shared gates. This does not exclude such circuits.

## Source cost

Each of the $k$ rows contains $`ML(t+1)`$ columns. The input count including directed edge bits is

```math
N=k(k-1)M^2+2kML(t+1)=O(k^{35}\log^2 k).
```

Each ordinary bit computation (3) has a balanced XOR of $`O(M^2t)`$ elementary terms. Using $`(a\land\neg b)\lor(\neg a\land b)`$ and padding to a power of two, this expands into $`O((M^2t)^2)`$ formula gates, by the four copies per level. De Morgan expansion to the two literal rails does not increase the binary gate count. Color equality takes $`O(\log q)`$ bit comparisons. Recompute them separately for every row and edge and recompute every group test wherever needed. One conservative bound for (1), including all ORs, ANDs and the one NOT, is

```math
O\left(N+k^2 M^2 L(t+1)+k^3 M^2(\log q)(M^2t)^2\right).
```

Thus even the formula charge is polynomial in $N$. All displayed high fan-in operations can be balanced, giving source depth $`O(\log N)`$. The guard uses each port once inside it and no data bits. All ports remain available to the positive branches. The input estimate and (7) imply the claimed bounds. Only totality, branch order under increasing input, and the input witnesses have Lean coverage. The two-view estimate, signed measure argument, formula and depth costs are hand proofs.

The comparison with lifting and the exact unresolved DAG step appear in [the evidence notes](checks.md).
