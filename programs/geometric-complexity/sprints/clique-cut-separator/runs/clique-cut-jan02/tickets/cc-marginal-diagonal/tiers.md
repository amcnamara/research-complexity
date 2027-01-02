# A genuine two-product example with many unavoidable scales

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · stress test for [the bin theorem](bands.md) at `816fcc04bc5ffeac936b2e12d58f6c9ba3289599`. The bin restriction is real even at rank two. The example also explains why many ties or many different diagonals do not give a price lower bound.

## Masks and masses

Take $`r=2m\ge10`$ and $k=3r$. There are $m$ pairs of endpoints, one marker and $f=2r-1$ fillers. Index the pairs from one. Write

```math
 x_i=(4r)^{m-i},\qquad T_i=\sum_{j\gt i}x_j,\qquad
 X=\sum_i x_i,\quad q=x_1,\quad e=1/(r-1).
```

Each row below specifies exactly the nonfillers in a mask. Complete uniformly to size $r$ from the fillers. Use the stated mass **for each** choice indicated.

| Nonfillers | Mass |
|---|---|
| Both endpoints of $i$ and one endpoint of $j$ for $`i\lt j`$ | $`x_i x_j`$ |
| Both endpoints of $i$ | $`(1-e)x_i^2-x_i T_i`$ |
| Both endpoints of $i$ and the marker | $`e x_i^2-x_i T_i`$ |
| One endpoint of $i$ and the marker | $`q x_i-e x_i^2+x_i T_i`$ |
| The marker alone | $`D=1024X^2`$ |

These masses are positive since $`T_i\lt e x_i`$. Every cut selecting the marker and exactly one endpoint of each pair, with no filler, meets each mask in one or two places. There are at least $`2^m`$ exact ties.

## A rank-two completion

For endpoints of $i$ and $j$ the distinct pair reading is $`x_i x_j`$, allowing $i=j$ for the two endpoints of the same pair. Indeed the first row contributes $`2x_i T_i`$ within pair $i$ and the next two rows supply the balance. The marker reading of an endpoint of $i$ is $`q x_i`$. Its singleton is

```math
        p_i=x_i^2+x_i\sum_{j\lt i}x_j+qx_i-e x_i^2+x_i T_i
                  =x_i(X+q)-e x_i^2 .
```

Hence its reading with each filler is $`c x_i`$, since summing all incident pairs gives $`(r-1)p_i`$ and

```math
                         c=\frac{(r-3)X+(r-2)q}{f}.
```

Subtract the outer product with factors $`x_i,q,c`$ respectively on endpoints, marker and fillers. The only remaining distinct entries are a constant $u$ on marker-filler edges and a constant $v$ on filler-filler edges. Both are strictly positive. The last stratum alone supplies $`D(r-1)/f`$ and $`D(r-1)(r-2)/(f(f-1))`$, respectively, exceeding $qc$ and $`c^2`$ as $`c\lt 2X`$. The second product has zero endpoint factors, filler factor $`\sqrt v`$ and marker factor $`u/\sqrt v`$. Both products are nonnegative.

In the first-order test of [the bin proof](bands.md#getting-a-matrix-and-the-uncertain-labels), at each named tie deletion of the selected endpoint of $i$ costs $`(1-e)x_i^2`$ and addition of the omitted endpoint costs $`e x_i^2`$. Thus both lie strictly inside the uncertainty interval for the supplied completion. All tied choices have the same projected sum in it. Even knowing the pair factors and that sum leaves exponentially many tied orientations.

Every other completion of rank at most $h$ differs on at most $h+2$ diagonal entries, by the rank of their diagonal difference. The endpoint diagonal $`x_i^2`$ occupies $m$ separate bins, even after any common rescaling. Thus at least $m-h-2$ bins survive. The observable reconstruction with a fixed pivot cap also retains a linear number, since it omits only a bounded number of labels and disagrees with the given completion at only a bounded number of other positions. In particular the positive-bin parameter cannot be bounded by rank alone.

## Splitting all observed classes

A variant keeps every tie while destroying every transposition symmetry. Number the fillers $`0,\ldots,f-1`$, put $`\beta_j=2j-f+1`$, $`B=16k^2`$. In a stratum with $l$ fillers multiply the uniform weight on a filler subset $U$ by

```math
                        1+\frac{\rho}{B}\sum_{j\in U}\beta_j ,
```

with $\rho=1$ except for singleton-endpoint strata with the second endpoint of the pair, where $\rho=2$. The factor is positive and has mean one. Write $`a=l/f`$, $`b=a(l-1)/(f-1)`$, $`d=b(l-2)/(f-2)`$. The new conditional singleton and pair probabilities on fillers are

```math
        a+(a-b)\rho\beta_i/B,\qquad
                    b+(b-d)\rho(\beta_i+\beta_j)/B .
```

This follows by summing a zero-total coefficient vector over the other labels. The correction on the whole array therefore has an off-diagonal representation $`s\beta^\top+\beta s^\top`$ for a vector $s$ constant on fillers, extending $\beta$ by zero. The rank cap is now four, and all endpoint diagonals remain unchanged.

The filler singletons are distinct and the endpoint singletons strictly ordered between pairs. Within each endpoint pair the two filler profiles now differ in the fourth row of the table. The marker is still the largest singleton, followed by all fillers. Indeed the first four rows together have mass at most $`8X^2`$. Every filler has singleton from the last row between $D/4$ and $3D/4$, by the bias bound. The marker has at least $D$, and every endpoint at most $`2X^2`$. These facts rule out all nonidentity transpositions.

Both versions give grid examples. Multiplication by $`B(r-1)f(f-1)(f-2)`$ clears all denominators in the pairs. The masses before clearing total at most $`1032X^2`$, so the scaled entries and another 31 units fit already with $`W\ge(\binom k2)^2`$.

## A polynomial escape

Use the [uniform orbit columns](../cc-marginal-exchange/span.md#one-sound-system) at `63d018f987a269c5c91eaf36670ec80cd3d303cc`. Try every singleton threshold for the fillers with the largest singleton excluded, breaking ties by index. For every candidate pool enumerate the nonfiller subsets of size at most three. Include the uniform completions and the uniform completions requiring one designated filler, for every possible choice. This covers the biased law too. Its bias is a constant plus a nonnegative sum of inclusion indicators, by replacing each $`\beta_j`$ with $`\beta_j-\min_i\beta_i`$ and adjusting the constant to $`1+l\rho\min_i\beta_i/B\gt0`$. A uniform law restricted to contain one filler is proportional to its inclusion indicator. Each column needs at most four cells.

Pool all valid columns across all guesses. Their number is $`O(k^5)`$. Match every pair with nonnegative column masses in the same lift. With $G$ forced AND gates for decoding, comparisons and generating the columns, $K$ slots and $u$ bits after scaling column coefficients by $`(k!)^2`$, the cited bound is $`2N+4G+(2+4du)K`$ for $`d=\binom k2`$ pairs. Generation and all bit lengths are polynomial. Only genuine arrays can pass. Thus the examples separate the bin cap from the unrestricted two-product premise and stress the choice of labels at ties. They are covered even after all observed transposition classes split.

[tiers.py](tiers.py) checks the exact singleton, pair, scale and ambiguity identities at $k=30,42,54$, including all 672 named cuts per variant. The three sizes have 5, 7 and 9 levels respectively. The asymptotic example and cost are hand proofs. The idea of choosing one literal of each pair and preserving all such ties is from [the earlier face construction](../cc-marginal-coupling/faces.md) at `40d790857fd93590e367000b2fee15cab73212bc`. The masses, product representation and diagonal conclusion are different.

```sh
python3 -B programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-diagonal/tiers.py
```
