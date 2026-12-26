# Number of terms and the ordering comparison

[Matching response](width.md) · [Exact controls](support.py) · [Ordering conversion](../ge-primal-degree/transfer.md)

## A separate restriction for support

Fix $`C\ge2`$ and $`m=2n`$. Consider the full identity of (1) with degree at most $Cn$ on all terms labeled by empty rows. Let $J$ count these distinct nonzero terms after merging. Then, for $`L=\lceil4C\rceil`$ and $`n\ge4L+4`$,

```math
J\ge \exp\left(\frac{n}{16\cdot 8^{2L}}\right). \qquad (10)
```

This allows arbitrary real coefficients. The weighted bound (2) separately gives $`J\max_W|c_W|\ge n!/(C-1)^n`$. One cannot remove the peak coefficient from this last inequality by counting occurrences of a real vector as if they had unit signs.

Fix $`r=\lceil n/2\rceil`$ live holes. Choose a uniform set of $`h=n-r`$ rows to delete. Match these rows bijectively to the other holes in any fixed order. Set these marks to one and all other cells meeting a deleted row or a nonlive hole to zero. Leave the rectangle of remaining rows and live holes entirely free.

An empty-row source either dies or becomes an empty row on that rectangle. A collision or within-row source meeting a fixed cell dies because every fixed one is isolated in its row and hole. Other such sources stay of the same type. Thus (4)–(5) on the smaller board force **some** original empty term to survive with its off-source literals containing a matching of all $r$ live holes to undeleted rows. This is necessary for each deleted set, even if terms cancel after restriction.

For each original empty term, form the graph between all rows and the live holes from the off-source fixed cells, ignoring signs. Ignore also any additional reasons the term might die. Write $Y$ for $r$ minus the maximum matching size after deletion. At least $`r/2`$ holes have at most $L$ neighbors since there are at most $Cn$ edges. A hole of degree $`a\le L`$ loses all its neighbors with probability

```math
\frac{(h)_{\underline a}}{(2n)_{\underline a}}\ge8^{-a},
\qquad
\mathbb E Y\ge (n/4)8^{-L}.
```

Indeed $`h-L+1\ge n/4`$. Each isolated hole adds at least one to the deficiency. Shared neighbors can make these events very dependent.

Exchanging one deleted row with one undeleted row changes the maximum matching size by at most one. Simply discard the edge using the newly deleted row and apply the argument in reverse. Expose the $h$ deletions in random order. For any two possible next rows, exchanging their names couples the remaining draws, and the final sets are equal or differ by one exchange. Thus each increment in the conditional expectation of $Y$ lies in $`[-1,1]`$ with conditional mean zero. For such an increment $Z$ and $`t\gt0`$, convexity between the endpoints bounds the conditional mean of $`e^{-tZ}`$ by $`\cosh t\le e^{t^2/2}`$, the last inequality by series comparison. Iterating, applying Markov's inequality and taking $`t=\mathbb E Y/h`$ gives

```math
\Pr[Y=0]\le\exp\left(-\frac{(\mathbb E Y)^2}{2h}\right)
 \le\exp\left(-\frac{n}{16\cdot 8^{2L}}\right).
```

A union bound over the $J$ terms proves (10). No randomness is available to the proof. The deletions test the same list simultaneously. This does not establish the factorial scale for unrestricted-coefficient support, or apply (10) without the linear cap.

## First failed step of the proposed transfer

Compare [ordering (10)–(16)](../ge-primal-degree/transfer.md) at `9318f471a171c8acfdc23f81676d5007264b76a6`. On the full tournament cube two different outgoing winner stars cannot occur together. More generally, if $`s_i`$ are pairwise disjoint source indicators, then $`1-\sum_i s_i`$ is a common multiplier equal to zero on their union and one elsewhere. It kills all their refinements for both signs. Its ordinary literal price, allowing the constant, is at most one plus the number of sources. Multiplying the remaining terms preserves each surviving violation, at most multiplying mass by this price. This suffices for the normalization in ordering (12).

The later ordering steps use a common restriction to leaders above a transitive tail, a linear transformation with averaging and a lift preserving the degree cap. The claimed conversion to degree $N$ on $N$ labels has overhead $`2^{O(\log N\,\log\log N)}`$ in real mass. That overhead alone would allow a superpolynomial factor. Its rational implementation need not preserve support or integrality.

On our full board the first multiplier would have to be

```math
F=\prod_{i=1}^m(1-E_i). \qquad (11)
```

Indeed the multiplier must kill every empty-row event and preserve the target one whenever none occurs. Already two empty rows give $`1-\sum_i E_i=-1`$ when all others are active. Formula (11) has multilinear degree $mn$ because the top monomial has coefficient of absolute value one. Hence any ordinary literal expansion has some term of full degree.

Its unrestricted ordinary real mass is **exactly** $`2^m`$ for $`n\ge2`$. Expanding the product gives the upper bound. In one row put weight $`-1`$ on empty, $`2/n`$ on each singleton and zero otherwise. With negatives only, a mask allowing $a$ singleton choices has weight $`-1+2a/n`$. A positive literal gives weight at most $`2/n`$ and two distinct positives give zero. Thus all literal masks have absolute weight at most one. Take the product over rows. The weight of $F$ is $`2^m`$, giving the lower bound. Even access to ordinary terms without a required violation cannot lower this cost. This obstruction concerns a common pointwise multiplier. Equation (2) independently rules out **any** conversion from the polynomial unrestricted benchmark to linear degree at that ordering overhead.

## Controls

* Promise at most one empty row. Then $`1-\sum_i E_i`$ is the required common multiplier, of degree at most $n$ and ordinary price at most $`m+1`$. This restores the first step alone.
* Promise instead that every hole is occupied, still permitting arbitrary multiple or empty rows. Count every mark after the first in its hole by specifying the first and later marks and excluding all positions before the first. Do the same in each row. With $z$ empty holes, the hole count plus the number of empty rows minus the row count equals $`n+z`$ when $`m=2n`$, by [the full-board count](../ge-surplus-cube/price.md). At $`z=0`$ dividing by $n$ is an **exact** linear-degree real proof on this promised domain. It uses the same sources, has degree at most $`2n`$ and price $`O(n^2)`$. Varying $z$ prevents that division from being a single constant on the cube. The test in (3) uses partial matchings of different sizes. On any fixed size $p$ alone it is enough to use $`\sum_i E_i/(m-p)`$.
* Retain the whole cube and drop the degree cap. The [functional benchmark](../ge-surplus-cube/price.md) at `1f8e9beb7eb49563fc90a5f8b2ceae552a44a402` gives polynomial real price by a single reciprocal expansion. Its empty-hole masks can fix every cell. This supplies the opposite outcome for the precise resource under test.
