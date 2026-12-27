# A limit on pricing many spatial cuts at once

ONLINE · [One-bit problem](rank.md) · [Movement charge](movement.md) · Candidate hand proof

The [two-color test](rank.md#two-colors-on-many-parts) can give linear rank on small parts. Does optimizing the spatial subdivision and the number of cuts improve the order of the movement bound? Here is a ceiling for **one specific numerical test**. It applies even with an optimal monochromatic product estimate in place of the rank lemma.

## The test

Use dyadic $`n=2^p`$. A geometric trace is a walk on work cells with unit moves or stays and $n$ input advances in order, owned by the cells just before their steps. It specifies no symbols, computation, verdict or transition rules. For this test one can choose the following evidence after seeing the trace.

1. Cut the occupied span at any $b$ different cell boundaries. At every selected boundary include at least the crossings over an interval containing $`n/4`$ advances. One may use all crossings. Let $C$ be the total number of logged crossings, counting a move at just its own boundary.
2. A spatial region may be marked, at price at least its width in cells within the span. Write $W$ for the sum of these widths. Even arbitrary time subdivisions inside marked regions are then allowed. Also allow $e$ explicit pairs, at price two bits each.
3. Partition the input positions arbitrarily subject to one constraint. In each unmarked region, apart from the explicit pairs, all advances in that region must belong to the same part. Combining several regions into a single part is allowed. Thus the test includes any coloring of the regions with two colors, all independent donors on full regions, and all splits of regions after paying whole snapshots. For a temporal cut as in [the narrow case](movement.md#narrow-middle), mark the strip and pay for its exterior prefix pairs.

The record budget in bits in this comparison is at least

```math
A_0=2+C+\log_2\binom{n/4+C}{C}+W+2e .
\qquad (13)
```

This is a deliberately specified **price used in an upper count of possible records**. It allows one joint nondecreasing cursor list even across many boundaries, with just a quarter of the word as range, one bit per crossing, and a constant allowance. Full logs such as [equation (9)](movement.md#cutting-a-completed-path) use at least this crossing price with the verdict and initial region fields. This is no lower bound on the entropy of actual records. For example, if a layout is known and fixed in advance, some cursor lists may cost nothing.

For a chosen partition $`\Pi`$, use just constancy on an arbitrary product of allowed patterns on its parts. With $`\mu`$ the uniform law, the corresponding exact and signed parameters are

```math
\begin{aligned}
m(\Pi)&=\max_{Q\text{ monochromatic product}}\mu(Q),\\[0pt]
d(\Pi)&=\max_{Q\text{ nonempty product}}
  \frac{|\mathbb E{\bf1}_Q(-1)^F|^2}{\mu(Q)}\ge m(\Pi).
\end{aligned}
```

The elementary count multiplies a per-record mass bound by the number of records. For signed predictions it uses Cauchy–Schwarz as in [equation (12)](movement.md#fresh-coins-and-exact-fast-classes) with $`d(\Pi)`$ in place of the rank estimate. A useful uniform comparison at price $`A_0`$ requires the corresponding parameter to be smaller than $`2^{-A_0}`$.

**Ceiling.** There are traces with

```math
O\!\left(\frac{n^2}{\sqrt p\,\log_2 p}\right)
\qquad (14)
```

moves for which **every** choice above gives $`m(\Pi)\ge 2^{-A_0}`$. In fact each individual input belongs to a monochromatic product of at least this mass. This obstructs a stronger order by these numerical comparisons on arbitrary traces. It makes no assertion about realizability by a correct machine or compatibility of different products with any program.

## One order for all subdivisions

The following construction concerns just the graph of lags between positions. A single majority cut on change indicators occurred in [the earlier example](../tape-online-claims/cuts.md#why-a-uniform-linear-rank-bound-fails) at `68205afc64fa6a75b56c0a4ce0c1a516bd089234`. Here use a hierarchy to bound the **union** of the vertices exposed by any number of cuts. For comparison, [Gregor, lecture 13, §2](https://ktiml.mff.cuni.cz/`gregor/hypercube/hypercubes_lec13.pdf#page=3) treats linear layouts of the ordinary cube. Lag addition here may carry through many digits.

For sufficiently large $p$ take $`J=\lceil2\log_2 p\rceil`$ consecutive disjoint blocks of the high digits of each index, beginning at the most significant end. Use for block $j$ the largest odd integer $`d_j\le p/(8j^2)`$, starting at $`j=1`$. Thus $`d_j=\Theta(p/j^2)`$ uniformly and $`D=\sum_j d_j\lt p/4`$. In each block prepend zero and count adjacent changes. The indicators of those changes determine the block bijectively. The weights are independent binomial variables with parameters $`d_j,1/2`$ on a uniform index. Use as a key the $J$ majority bits, one per block, and order positions lexicographically by key, breaking ties by natural index.

Each parent at level $j$ with fixed first $`j-1`$ majority bits occupies a consecutive interval of exactly $`n/2^{j-1}`$ points. A cut through the interior of this interval makes it active. At most $`\min(b,2^{j-1})`$ parents are active at that level. At each active parent include in a set $V$ all points with block weight between $`(d_j-1)/2-1`$ and $`(d_j-1)/2+2`$ inclusive. Include all points of every final leaf cut in its interior. Empty spatial gaps introduce no extra points.

On adding a power of two the flipped digits form a contiguous interval. Its intersection with any block is also an interval. The change count with the prepended zero varies by at most two, including when a carry enters or leaves the block. If a lag edge has endpoints in different regions, consider their first differing majority bit. Its parent was active and both endpoints are in the indicated four layers. If there is no differing bit, the leaf was cut. Consequently **both endpoints of every inter-region edge** are in $V$.

The largest binomial layer has relative size $`O(1/\sqrt{d_j})`$, also conditional on the earlier bits of the key. Hence for $`1\le b\le p`$,

```math
\begin{aligned}
|V|&\le \frac{K n}{\sqrt p}\sum_{j=1}^J j\min(1,b/2^{j-1}) +nb/2^J\\[0pt]
&\le \frac{K' n}{\sqrt p}\,(1+\log_2 b)^2.
\end{aligned}
\qquad (15)
```

Here $`K,K'`$ are absolute constants. Up to $`1+\lceil\log_2 b\rceil`$ sum the integers, then use the geometric tail with its linear factor. The leaf term is at most $`n/p`$. For $`b=0`$ use $`V=\varnothing`$.

## A walk with this order

Place the advance at position of spatial rank $a$ at cell $`8a`$, with ranks starting at zero. Consecutive indices with the same high $D$ digits are consecutive in this order. Thus a walk starting at zero and linking the prescribed advances in **input order**, with a stay for each advance, costs at most $`O(n+n2^D)`$ moves. For a large absolute constant $H$ put

```math
l=\left\lfloor\frac{\sqrt p\log_2 p}{H}\right\rfloor .
```

After every $l$ advances include a walk to both ends of the span and back to the current point with no intervening advances. The resulting geometric trace has order (14). Every interval containing $`n/4`$ advances contains at least $`n/(4l)-2`$ complete such excursions. Thus for sufficiently large $n$,

```math
C\ge \frac{Hbn}{8\sqrt p\log_2 p}.
\qquad (16)
```

This is a witness about the relation between movement and the **charged** record count. In particular these extra crossings need not express any information. No computation is described by the walk.

## A large product through every point

Fix any input. Freeze its pairs in $V$, all marked regions and the explicit list. At most $`W/8+b+1`$ positions lie in the marked regions by spacing. Now every term of (1) is constant or uses free variables from just one part. There are at most $`b+1`$ parts with free variables. In each such part require its local polynomial of degree at most two to have the value at the fixed input. Every nonempty level has density at least $`1/4`$. For a genuine quadratic fix all but the two variables in a surviving quadratic monomial. The XOR on that square is one, so both values occur. Affine and constant cases are immediate.

This gives a product through the input, constant in answer, with negative log mass bounded by

```math
2|V|+W/4+2e+4(b+1).
\qquad (17)
```

For $`b=0`$ the unmarked case needs at most two bits besides the explicit pairs, and marking the whole span costs at least $`2n`$ for $`n\ge2`$. For $`b\ge1`$ compare (17) with (13).

* If $`b\le p^{1/4}`$, monotonicity in $C$ and $`\binom{m+C}{C}\ge (1+m/C)^C`$ give a cursor price at least $`Hbn/(64\sqrt p)`$ for large $p$. Indeed at the ceiling of the minimum in (16) with $`m=n/4`$ the logarithm of $`1+m/C`$ is at least $`(\log_2 p)/8`$. Since $`(1+\log_2 b)^2/b`$ is bounded, choose $H$ large enough for (15) and $`4(b+1)`$.
* If $`p^{1/4}\lt b\lt p`$, the term $C$ alone dominates $`2|V|+4(b+1)`$ by (15) and (16), since $`p^{1/4}/(\log_2 p)^3`$ tends to infinity.
* If $`b\ge p`$, then $`C\ge2n`$ eventually and even a singleton suffices.

The comparison is uniform over the cuts and subdivisions. In particular the obstacle persists with incompatible proposed colorings of one subdivision. A more economical code for actual cursor lists, time-dependent cuts charged only over shorter intervals, a joint restriction across distinct subdivisions, or a requirement on how state is produced could evade it. The ceiling does not rule out a quadratic lower bound by other methods.

## Finite check

[The separator check](bands.py) tests a carry entering or leaving a digit block in 917,506 cases through fifteen bits. It checks every single gap in six small hierarchies on 16 through 4,096 positions, including levels with nontrivial middle layers. For 910,332 choices of gap sets it compares the vertices incident to separated lag edges with the active layers and the sum of their cardinalities. It uses exact layer counts and small odd block lengths in place of the asymptotic choice. Run `python3 -B bands.py` in this directory. The price comparison and the product argument are hand proofs.
