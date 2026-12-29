# A linear number of coded positions

**WINDOW · circuit · component of the stronger bound.** For each group of $s$ base bits we need $p$ fixed binary linear forms with two **positive** flags per output bit. A fault can supply any flags, even both high. On all the other positions impose either of two requirements, relative to the encoding of one fixed message.

* If only true flags may appear, with arbitrarily many missing flags, the decoder can only assert true message flags.
* If all true flags and no false ones appear, the output is exact.

Here is a choice with $`p=\Theta(s)`$ a power of two, tolerating up to $s$ faulty positions. It replaces the tensor code in [the scalar construction](lookup.md) for the stronger bound. This is an application of classical expander decoding, specifically [Sipser and Spielman, section V-B, Theorem 11 and Proposition 12](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf#page=6). On ordinary words the following rule is the parallel majority flip rule for odd degree. We give the flag argument since the reliable inputs of an incorrect count guess can supply no bits at all.

## A suitable graph and encoding

On $p$ variables choose independently for each variable 129 distinct neighbors from $`p/2`$ checks. Require any $k$ variables, $`1\le k\le\delta p`$, to have at least $`125k`$ neighbors. Fix a positive constant $\delta$ so small that $`250\delta\lt1`$ and $`e^{126}250^4\delta^3\le1/4`$, where $e$ is Euler's number. The probability of failure at size $k$ is at most
```math
 \binom pk\binom{p/2}{125k}(250k/p)^{129k}
 \le\big[e^{126}250^4(k/p)^3\big]^k\le4^{-k}.
```
This uses containment in a set of $`125k`$ checks and sampling without replacement within one variable's neighborhood. Summing gives existence. Take $p$ to be the least power of two at least $`\max(16,2/\delta)s`$ for all large $s$. Thus $`2s\le\delta p`$.

Impose even parity at each check. The code dimension is at least $`p/2`$, so it has $s$ coordinate functionals independent on the code. Fix those as message coordinates and choose any linear right inverse from their values into the code by lifting a basis. This is the requested fixed encoder. No online choice of graph, basis or inverse is used. All the stored symbols, including those of incoming columns, are fixed linear observations of the same vector of base coordinates.

## Two-flag parallel recovery

At each check and each incident variable estimate that variable by summing all **other** incident bits modulo two. Compute the two possible sum flags by positive pairwise products and ORs, with zero the empty sum. For each variable and each value assert it on the next round when at least 65 of the 129 estimates assert it. This tests each flag separately. No decision about an absent or conflicting bit is made.

Call a coordinate defective when it fails the currently required condition, either containment or exactness. Suppose there are $k$ such positions in $S$ with $`1\le k\le s`$. A variable that will be defective must have at least 65 checks containing another member of $S$ distinct from that variable. Indeed the other checks give estimates respecting the condition. For containment this follows because all summands, when present, have their true values. For exactness every such check supplies its true bit.

If at least $`\lceil k/2\rceil`$ variables would be defective after the update, choose that many of them as $T$. Put $`U=S\cup T`$. It has size at most $`2k`$. Count incidences from $U$ at checks seeing at least two variables from $U$. The estimates at $T$ require at least $`65|T|`$ such incidences. On the other hand a check seeing $`j\ge2`$ of them contributes $`j\le2(j-1)`$, so the total is at most
```math
          2(129|U|-|\Gamma(U)|)\le 8|U|\le16k\lt65|T|.
```
This contradiction proves contraction. With no defects the appropriate invariant is preserved. After $`1+\lceil\log_2 s\rceil`$ parallel rounds all positions satisfy the condition. Read the $s$ systematic bits.

Compute all extrinsic sums for one check by prefix and suffix sums in linear size in its degree. The total number of edges is $`129p`$. The two fixed-size positive thresholds per variable therefore give $`O(p\log_2(s+1))`$ gates in all. The chosen constants serve only the growing-size expansion and contraction inequalities. No numerical regime is inferred from them.
