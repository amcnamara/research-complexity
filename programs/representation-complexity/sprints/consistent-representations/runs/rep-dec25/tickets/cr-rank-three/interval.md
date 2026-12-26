# Integer grids beyond disk messages

TIMING · `rep-dec25/cr-rank-three` · 26 December 2026 UTC · [simulation](../../../../../../OBLIGATIONS.md) · sufficient table condition

The [alternating rows](gap.md) at `c809177849a5323a5af82f02323441a53622e187` preclude small semialgebraic domains in bounded dimension. For this type of example one can use the discrete grid directly. This gives a positive result for **all** quadratics nonnegative on the specified integer interval. It also works at each fixed higher degree.

## Statement

Partition $n$ bits into disjoint blocks of at most $w$ bits each. Let $A,B$ be unsigned $`s`$-bit words. Each digit is a Boolean function of **one** block. The choice of block and function may depend on the word and position, with arbitrary repetitions and with both words allowed to use the same bits. Put $`D=A-B`$. A fixed offset in $D$ can instead be included in the polynomial. Let $`a=\min D`$, $`b=\max D`$. For a real polynomial $q$ of degree at most $d$ assume

```math
q(i)\ge0\quad\text{at every integer }a\le i\le b . \qquad (1)
```

Then $`q(D)`$ is a nonnegative weighted sum of at most $`(n+s+2)^{O(d+1)}`$ products of nonnegative block functions. Consequently one common tree gives an exact list of compatible real squares with at most

```math
4^w(n+s+2)^{O(d+1)}
```

total explicit edges. In particular this is polynomial for fixed degree, polynomial bit length $s$ and logarithmic block size. If the polynomial coefficients are polynomial-bit rationals in this regime, a polynomial-size monotone source with polynomial-bit parameters follows as well. The squares may use real coefficients. There is no required monotone conversion step in the proof.

Since $D$ is a sum of independent block functions, ordinary ranks across splits keeping blocks intact are at most $`d+1`$ by expansion in the partial sum. If $D$ is affine in the original bits, this holds on **every** split. Thus the quadratic case includes rank-three instances on which no small disk or bounded-dimensional polyhedral quotient works. For [the paired example](gap.md#a-hard-cut-at-every-scale), use one core and its private bits as a block and shift both words left to include the scale $L$. The proof uses the binary representation of the words. A low bound on ordinary ranks alone is not a way to find them.

## Nonnegative polynomials on the grid

Write $`D=\sum_j D_j`$ by collecting contributions of each block. The quantities $a,b$ are sums of the individual minima and maxima. In particular $`D-a`$ and $`b-D`$ are sums of nonnegative block functions. When $`b-a\lt d`$, at most $d$ of the block functions are nonconstant, since each such integer function adds at least one to the range length. Expand on their possible **values** by a chain of partial sums, or directly use their ranges. The number of value tuples is at most $`\prod_j(1+\max D_j-\min D_j)\le2^{b-a}`$. This gives a positive product expansion. A constant polynomial is immediate.

Suppose $`b-a\ge d\ge1`$. Ignore the identically zero polynomial. Normalize by the sum of the values on the grid. This slice is a bounded polytope since $`d+1`$ values determine the coefficients and all values are in the unit interval. Each vertex must vanish at $d$ distinct points of the grid. Otherwise the vanishing conditions and the normalization admit a nonzero perturbation in both directions preserving all inequalities locally. Thus up to a scalar the vertex polynomial is the product of $d$ distinct linear root factors.

Each interior run of consecutive roots has even length, since the values at the two adjacent nonroots are positive. Pair adjacent roots within each run, leaving only the extreme endpoint of an odd run at a boundary. The factors, up to a positive constant, can therefore be taken from

```math
D-a,\qquad b-D,\qquad (D-p)(D-p-1)\quad(a\le p\lt b).
```

For $`d=2`$ this is the adjacent-root list plus the product of the two endpoint factors. This is the elementary moment-curve facet rule. See [Bogomolov et al., Gale evenness and Lemma 1](https://arxiv.org/pdf/1401.8138#page=3) for Gale evenness, the slack entries and the small extension of the consecutive parabola polygon. Here a vertex decomposition with at most $`d+1`$ vertices suffices by affine dependence in a slice of dimension $d$. In the rational fixed-degree case choose a linearly independent sublist of the unnormalized products. Solving the constant-size system in coefficient space gives polynomial-bit nonnegative weights by determinant ratios. This argument is about existence even if the interval is exponentially long.

## Shifted pairs and carries

For $p$ in the stated range use two opposite-parity words

```math
X=2A+2\max(-p,0),\qquad Y=2B+2\max(p,0)+1.
```

Then $`4(D-p)(D-p-1)=(X-Y)^2-1`$. The [opposite-parity folds](gap.md#opposite-parity-supplies-the-upper-bounds) expand this adjacent factor as $`O((s+2)^3)`$ positive weighted tests of at most three digits of each shifted word. Indeed the two sign bits and at most one tail bit on each side suffice in a term. Use $`s+3`$ bits to include the fixed additions.

A test of one shifted bit is a disjoint sum of $`O(s+2)`$ partial assignments to original digits. For the bit at position $i$ of $`x+c`$, the carry is one exactly when

```math
x\bmod 2^i\ge2^i-(c\bmod 2^i).
```

If the threshold is $`2^i`$, the carry is always zero. Otherwise split the comparison by the first differing position from the high end of these $i$ digits, or equality. Each case fixes a prefix and determines the carry. Fix bit $i$ as required by the prescribed output, the carry and bit $i$ of $c$. Constants from padding and the doubling shift simply accept or discard the case. Intersect at most six such disjoint lists, discarding contradictions. This gives $`O((s+2)^9)`$ positive terms per adjacent pair.

Each term is now a conjunction of digit conditions. Collect **all** conditions on a block into one Boolean table by evaluating them on that block. Arbitrary repetitions and contradictions are thereby allowed. Each term is one product over the original blocks. Multiply these product lists and the endpoint lists over the at most $d$ factors and sum over the selected vertices. Entries from the same block multiply by pointwise tabulation, so the operations need no extra tree or overlapping product gates.

On a common tree with each block a subtree, make a real amplitude per weighted product by taking square roots of its weight and of its block tables. Implement a block table by summing over at most $`2^w`$ assignments with literal products on the fixed subtree. This gives at most $`O(n 2^w)`$ edges per amplitude and $`O(n^2 4^w)`$ edges per explicit self-product by pairing gates and edges. All terms include every variable and all square outputs use the same splits. Including the sum gives the claimed bound even without sharing. Using the unsigned block products directly gives the monotone source.

## A coefficient test for affine forms

Consider an affine integer form in the bits. If, after deleting at most $k$ exceptional coefficients, at most two of the remaining **absolute** coefficients have a one in any one binary column, the construction works with singleton blocks and a factor $`2^k`$ in size. Thus logarithmically many exceptions are allowed.

Fix the exceptional bits. Convert negative terms into a constant plus the absolute coefficient times the complemented bit. In each column use its first literal as the digit of $A$, or zero if absent. If there is a second literal use its complement as the digit of $B$ and add that column's weight to the constant. Otherwise use zero there. This represents the restricted affine form exactly as an offset plus $`A-B`$. The interval of restricted values lies inside the original interval, so (1) remains sufficient after translating the polynomial. Include the fixed-bit literals in the full-scope products and concatenate all choices. With singleton blocks every term is a weighted full product on **any** tree and can be squared in linear size.

This does not require each bit to occur only once or twice across all positions. Conversely the positivity premise cannot simply be inferred from the source promise. For $`D=2x+3y`$, $`q(z)=1+2z(z-2)`$ is positive at all four attainable values, yet $`q(1)=-1`$. There is a trivial two-bit monotone source. No nonnegative combination of the stated interval factors agrees with this quadratic as a polynomial. This control only rejects the interval argument.

[Python](interval.py) builds the actual shifted partial assignments, testing 20,595 positive pairs of assignments over 7,680 input and offset cases, plus 352 cases with repeated signed literals. It enumerates the quadratic vertices for 28 interval lengths and verifies 1,289 extreme polynomials through degree six by root pairing. It also checks the missing integer control. [Gap.lean](Gap.lean) verifies the basic odd shift identity at the cited revision. The cone, carry and size arguments here are hand proofs. Priority and independent verification are open.

```sh
python3 -B "$T/interval.py"
node graph/github_math.cjs "$T/interval.md"
```
