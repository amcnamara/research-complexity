# Two affine bits cannot hide a sparse collision

**Candidate, exact decision.** Put $`N=2^n`$, $`s=n^2`$ and $`B=2^m=\Theta(n^4\log n)`$. Let $Y$ be the tables on $n$ address bits representable by at most $s$ binary AND, binary OR, unary NOT and constant gates, with free input references, fan-out and output designation. Partition by prefixes of length $`h=n-m`$ and call a prefix $p$ typical if $`\min(|p|,h-|p|)\ge h/4`$. All logarithms in this proof have base two. Write $`t=\lfloor n^2/16\rfloor`$.

On a typical block let $x$ be the local pattern and $y$ the remaining table. Assume a message $`M(x,z(y))`$ is sufficient in every fixed complement, meaning

```math
 M(x,z(y))=M(x',z(y))\quad\Longrightarrow\quad \mathbf{1}_Y(x,y)=\mathbf{1}_Y(x',y).
 \qquad (6)
```

For **two arbitrary affine bits** $`z(y)`$ over $`\mathbb F_2`$, every attainable setting $u$ has $`M(\cdot,u)`$ injective on the Hamming ball of radius $t$ for all sufficiently large $n$. This includes dependent and constant bits. It holds simultaneously for every choice of these functions, block and setting. No gate, wire or size assumption about the implementation of the message is needed.

In fact the same conclusion on a particular branch holds whenever $`z^{-1}(u)`$ **contains** a nonempty affine subspace of codimension $`r\le\lfloor n^{1/5}\rfloor`$. We use only (6) on that subspace. This gives the result for up to that many affine bits. The proof uses the [cheap table distribution](law.md), including its external polynomial independence theorem.

## Copies with a common exterior

Suppose two distinct patterns $`a,b`$ of weight at most $t$ collide on the chosen branch. Specify the contained affine subspace by $r$ independent equations on the exterior. Choose $r$ outside positions whose columns form a basis. For each such position reserve one coordinate on which its prefix differs from $p$. At most $r$ prefix coordinates are reserved.

Among the other coordinates pair as many zero positions of $p$ with one positions as possible. We may use $`\ell=\lfloor n/5\rfloor`$ disjoint pairs for large $n$, since $`h/4-r\ge \ell`$. Independently swapping the coordinates in each pair gives $`d=2^\ell`$ distinct copies of the block. A prefix is in this family precisely if every unpaired coordinate agrees with $p$ and each pair has opposite bits. The entire family is invariant under these swaps. All the chosen column positions lie off the family and so do their images under any of these swaps. Each swap permutation preserves $Y$ by relabeling the address inputs.

Take a vector $`X\in\{0,1\}^N`$. Off the family use its bits verbatim. In each family block $i$ use its bit at suffix zero, denoted $`X_i^*`$, to choose pattern $a$ for zero and $b$ for one. Denote the resulting table by $`T(X)`$. Each table position is an affine function of $X$ since the two patterns are fixed.

At copy $i$ permute the address coordinates back to $p$ and test the exterior equations there. Call this event $`E_i(X)`$. It has three properties.

1. It consists of $r$ affine equations in $X$, independent of $`X_i^*`$. The transported basis columns are still free off the family. Thus under uniform $X$ its probability is $`2^{-r}`$.
2. If it holds, toggling $`X_i^*`$ preserves membership of $`T(X)`$ in $Y$. This follows from (6) on the transported complement and the equality of the two messages. The test at copy $i$ is unchanged by that toggle.
3. Other tests can change. A step at a new copy must pass its test on the **current** table.

## Count walks before changing the starting distribution

Make a graph on all $`2^N`$ vectors $X$ with an edge labeled $i$ to the vector toggling $`X_i^*`$ precisely when $`E_i(X)`$ holds. The graph is undirected by property 2, has maximum degree at most $d$ and has average degree $`d\alpha`$ for $`\alpha=2^{-r}`$.

Let $`k=\lceil64n\log n\rceil`$. Delete vertices of current degree less than $`d\alpha/4`$ until none remain. At most $`2^N d\alpha/4`$ edges disappear out of $`2^N d\alpha/2`$. The remaining vertices comprise at least an $`\alpha/2`$ fraction by the maximum degree bound. From each such start, take $k$ successive edges without reusing a label. At each step there are at least $`d\alpha/4-k\ge d\alpha/8`$ choices for large $n$. Write $`W(X)`$ for the number of legal ordered sequences of $k$ distinct labels starting at $X$ in the original graph. Therefore

```math
 \mathbb E_{\mathrm{uniform}} W(X)
 \ \ge\ \frac{\alpha}{2}\left(\frac{d\alpha}{8}\right)^k .
 \qquad (7)
```

The start need not describe an accepted table under this uniform law. We use the graph only to obtain a count.

For a **fixed ordered list** $`i_1,\ldots,i_k`$ the event of legal traversal is exactly

```math
 \bigcap_{j=1}^k
 E_{i_j}\!\left(X+\sum_{v\lt j} e_{i_v}^*\right),
 \qquad (8)
```

where $`e_i^*`$ toggles the representative bit. On a successful prefix the translation in (8) is known. On a failed prefix the intersection already fails. Thus (8) is a system of at most $`rk`$ affine equations on the start, even when the permutation that toggles a bit **conditionally** on a test is nonlinear. In particular a sequence of nonlinear permutations need not preserve small bias. We never condition the starting law on successful previous steps.

Take $`q=\max(1,rk)`$ in [equation (1)](law.md). Sum (1) over the ordered lists, including those with inconsistent tests. Linearity of expectation gives a start in the support of the cheap law with

```math
 W(X)\ \ge\ \frac{\alpha}{4}\left(\frac{d\alpha}{8}\right)^k .
 \qquad (9)
```

The maximizing start can depend on the collision and the chosen affine fiber. No joint guarantee for all event probabilities on that one start is being assumed.

## Check the exact inner budget and count endpoints

For each start in that support, the table $`T(X)`$ has a witness of size at most $`n^2`$. Membership of the address prefix in the family costs $`O(n)`$ gates by the pair description. If in the family, replace the suffix by zeros for the input of the **one** circuit for $X$ from (5). Otherwise leave the address unchanged. On family rows select the value of the appropriate suffix pattern according to the representative bit. Outside use the circuit value directly.

For the two suffix patterns split the original suffix into $`g=\lceil m/\lfloor\log n\rfloor\rceil\le6`$ chunks for sufficiently large $n$. As in the [packed radius calculation](../mag-oracle-selector/ports.md#tolerance-of-several-ports), revision `d977e7202cd80dcd9e6368906aab699fa7a29d84`, all equalities to values of a chunk cost at most $`4n`$ by sharing negated literals and successive conjunctions. Using all chunks for each marked suffix and then disjoining costs at most $g$ per marked suffix. Zero patterns use a constant. Both patterns together cost at most $`4ng+2tg+2\le24n+3n^2/4+2`$. The law circuit and the address and output selections use $`o(n^2)`$ further gates. For large $n$ all costs fit the charged threshold.

By (6) every legal sequence from the start in (9) now ends in $Y$, including sequences whose intermediate tables have no apparent short description. The final table determines the **set** of labels toggled since $`a\ne b`$ and the start is fixed. There are at most $`k!`$ orders of each set. Hence

```math
 \log |Y|\ge k(\ell-r-3-\log k)-r-2 .
 \qquad (10)
```

For large $n$ the bracket is at least $`n/6`$, whereas counting gate lists gives

```math
 \log |Y|\le (s+1)(2\lceil\log(n+s+1)\rceil+3)
 \lt 6n^2\log n.
```

Here one may pad the list to $s$ gates and include an output designation. This contradicts (10) and proves the branch assertion. The only use of typicality is to leave enough pairs after reserving the exterior coordinates. The fraction of addresses in atypical blocks is at most $`2\exp(-h/8)=o(1)`$ by the fair-coin tail bound.

## Control for a general outside bit

Use the OR of the entire complement. When zero, let the message be the decision on $`(x,0)`$ with a tag. When one, give a tagged index among the live projections at the block, with a failure word for any other pattern. This satisfies (6) exactly. On the zero branch the zero pattern and every unit pattern collide. All corresponding global tables are accepted, since an address minterm costs at most $`2n-1`$ gates. One can use these messages on every block. If any zero-branch tag appears, its decision is correct. Otherwise, failure implies rejection and the projection indices determine the whole table. Width is $`O(n^2\log n)`$ per block, with no ordinary cost bound claimed for computing the indices. The zero fiber of the OR has codimension $`N-B`$ and contains no larger affine space. Thus the affine-fiber hypothesis cannot simply be discarded.
