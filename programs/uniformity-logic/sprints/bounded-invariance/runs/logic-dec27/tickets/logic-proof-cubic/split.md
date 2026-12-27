# A barrier to reducing the assignment at a spatial cut

The [partial converse](translation.md#a-precise-partial-converse) works by processing cells of the source proof from left to right. The producer may carry cubic work through a cut. Its **printed CNF** can pass only squared-logarithmically many independent assignment bits through a text boundary. Could more effective use of the producer's memory, including guesses, always make up the difference?

Here is a negative result for **exact** rewrites that separate the two halves of the source proof. The claim covers arbitrary local computation, auxiliary variables, and guessing a large joint record. It applies to a rewrite preserving refutability on every accepted representation, including unsound source outputs. It does not apply to arbitrary translators into unrestricted systems.

## Two distinct costs

Let $K=2^k$ for $`k\ge1`$. Alice and Bob have tables $x,y$ with $r$ entries each, from a common alphabet of size $K$. Use the [exists-equal relation](https://arxiv.org/pdf/1304.1217#page=3)

```math
 E(x,y)=1\quad\Longleftrightarrow\quad \exists i\quad x_i=y_i.
```

A rectangle is a product of a family of left tables and a family of right tables. Suppose the full domain is covered by at most $`2^c`$ rectangles. Inside **each** of these rectangles the pairs with $E=1$ must be exactly a union of at most $`2^e`$ subrectangles. Overlap is allowed at both levels. The first cover permits a jointly guessed record of $c$ bits with independent local checks. The second permits an additional existential witness of $e$ bits for a match. A first record is required for every pair, even a nonmatch.

**Bound.** If $`c\le r-2`$, then

```math
 2^e\ge \frac{K}{4r},\qquad e\ge k-\log_2 r-2.\qquad (1)
```

Choose a fixed-point-free permutation $`\sigma`$ of the alphabet, say flipping the first bit, and apply it coordinatewise. Some first rectangle contains $`(x,\sigma(x))`$ for every $x$ in a set $S$ of size at least $`K^r2^{-c}`$. It contains the entire product $`S\times\sigma(S)`$.

As long as some remaining coordinate has a value of frequency greater than $2/K$ under the uniform law on $S$, restrict $S$ to that value and mark the coordinate fixed. After $f$ restrictions,

```math
 |S|\ge K^{r-f}2^{f-c}.
```

Since the fixed coordinates leave at most $`K^{r-f}`$ tables, $`f\le c`$. The process terminates with every unfixed marginal at most $2/K$. Each fixed coordinate is unequal across the two sides by construction.

Let $U$ consist of the $`x\in S`$ with no match anywhere against **any** table in $`\sigma(S)`$. In each free coordinate the projection of $U$ is disjoint from its own image under $`\sigma`$, so has at most $K/2$ elements. Thus

```math
 |U|\le(K/2)^{r-f}\le 2^{c-r}|S|\le |S|/4.
```

In each nonempty positive subrectangle restricted to $`S\times\sigma(S)`$, choose just one right representative. Every element of its left projection matches that representative in some unfixed coordinate. The union bound gives at most $`2r|S|/K`$ such elements. The projections must together cover at least half of $S$, proving (1). [Cover.lean](Cover.lean) verifies the final two finite union bounds and cancellation under these size and coverage premises.

An empty first record and a second witness of one index and one value cost $`k+\lceil\log_2 r\rceil`$ bits at the second level. The change in regime at long first records is real. With unrestricted local tests a first cover with **no** second witness can use one rectangle per index and matching value for positive pairs, and at most

```math
 \left\lceil 4^r(2rk\ln 2+1)\right\rceil
```

additional rectangles for all nonmatches. For each trial choose a random subset of the alphabet independently at each coordinate, with independent fair inclusion for each value. Require the left value inside and the right value outside at every coordinate. No match is covered. Each fixed nonmatching pair is covered with probability $`4^{-r}`$. The expected number missed is less than one by $`1-z\le\exp(-z)`$ and at most $`2^{2rk}`$ pairs. In particular for $`\log r=o(k)`$ and $`k=o(r)`$ the first-record cost of eliminating the second witness is $`\Theta(r)`$. This is an existence bound for abstract rectangles, with no efficient generator assumed.

## Realization under the original crossing charges

Use one ordinary producer in $C$. Set $`m=2^{2d}`$, $`r=2^d`$, $`\ell=L(m)`$, $`k=\ell^3`$ for all sufficiently large integers $d$. The two halves of the proof carry the two tables in a fixed layout with zero padding. Each table occupies $rk$ bits, eventually less than $m/2$. For other lengths or failed padding use the fallback. Divide each entry into $`\ell`$ consecutive chunks of $`s=\ell^2`$ bits. Make $`\ell`$ forward passes and $`\ell-1`$ returns, at most $`2\ell-1`$ crossings at any cut.

On pass $j$ use a fresh group of low-to-high consecutive names for a $d$-bit index $`I_j`$ and $s$ data variables $`Z_{j,b}`$. For each successive entry $i$ of each half and bit $b$ of its current chunk, print a clause

```math
 (I_j\ne i)\lor[Z_{j,b}=v],
```

where $v$ is the current bit. Use identical names on the two halves. Between passes impose $`I_j=I_{j+1}`$ by two implications per bit. All occurrences are within two adjacent groups, so the squared name condition holds with a fixed multiplier. As before, negate the entire CNF. The inner predicate is exactly $E$. The index is common to **all** chunks. Allowing a new unrelated index per chunk would let different entries supply different agreements.

Pause on each needed bit to print. The work is logarithmic and the total clock polynomial. At the middle cut one can make the producer records independent of table contents. Emit also the complementary signed unit under the same guard on a separate twin data variable for each bit, using that twin consistently on both sides. This preserves satisfiability, doubles just the data slots and balances the two sign lengths. Use input-independent time per pair, clear the sign and reset temporary tracks before crossing the middle, and cross at a clause boundary. Padding checks on the displayed table domain always succeed. The proof does not require this normalization since a bounded record could already be included in $c$. The distinct live variables at the middle cut over the passes include all $`\ell^3`$ original data names.

## Applying the bound

Consider a spatial transformation that takes the checked run on each input above and emits an auxiliary negated CNF of polynomial size. It may guess records, but must have at least one successful path per pair. On **every** successful path the auxiliary inner CNF must be satisfiable exactly when the original inner CNF is. Suppose a record of $c$ bits lets successful prefix and suffix paths be checked independently and freely joined. Include the syntax state, partial tokens, counters, timing and output shape checks in the record. For instance one nondeterministic cubic-space traversal of the proof cells with the two lists of incident crossings has such a record of $`O(\ell^3)`$ bits at the middle cut.

For fixed record, the existence of two such paths gives a rectangle. To test satisfiability of their joined output, guess the assignment on the current name window and the two aggregate truth flags at the join. The parser state fixed by the record identifies the window, even across a partial literal. On each side existentially choose a local path and remaining local assignment satisfying the streaming evaluation constraints up to or from that interface. Initial unseen slots can be filled arbitrarily, and forgotten names cannot recur. These two independent tests give a subrectangle per interface. Positive coverage follows by a genuine match and an assignment, and every covered pair is a match by exactness under free joining. This allows different successful paths for one pair. It costs $`e=O(\ell^2)`$ even with polynomial padding.

But $`c\le r-2`$ eventually, and (1) requires

```math
 e\ge \ell^3-d-2.
```

So even allowing **any** polylogarithmic number of first-record bits cannot generally compress this second interface to squared size. Simply counting the cubic live set would not prove that. The two costs cannot be added and treated as a single pool.

This is a failure of a particular route from $P(Q)$ to $P(C)$. The producer used to test the rewrite has unsound outputs. Some possible reductions might need exactness only for an externally selected history, might verify extra global facts in the unrestricted target or might process the source in a different order. The rectangle hypotheses do not follow from the definition of common-target translation. No separation of those existence assertions is inferred.
