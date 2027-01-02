# Shared products that can see every column

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** The [bounded signed reach](reach.md) still holds when every reading can depend arbitrarily on a shared library of additional local products that may each see **all** control columns. This is a statement about one set of products reused by all the real sums. Separate unrestricted libraries per reading would cost their combined size in this argument.

## Timing and count

Use the [collision regime](../cc-reflect-features/collision.md#operations-covered), including the permitted adaptive tests. Put $`a=\lceil r^{1/4}\rceil`$, $`b=\lfloor r^{1/2}\rfloor`$ and $`3\le h\le(\log_2 r)/32`$. Conditioned on the earlier answers, specify at most

```math
                         p=\left\lfloor b/(4h)\right\rfloor
```

shared elementary products $T$ as defined there. These may have overlapping nonlinear factors, different interaction sets and arbitrary star functions. They are specified before the layout. They do not choose earlier queries. Allow the common readings to be arbitrary real signed sums of functions of the previous answers, **all** the product values, and at most $`h-1`$ stars per summand. The stars and summands can depend on those answers and product values. Impose nonnegativity only of the sums on actual required words. The number of summands and coefficient bits are unrestricted.

For sufficiently large $r$ and $`s,\kappa\le\exp(r^{1/8})`$, conclusion (12) of [the signed reach](reach.md#statement-on-the-signed-grid) holds on the full grid for these readings. It holds for every qualifying designated set, even if the readings and selected set can use the entire promise. As before the obstruction concerns this specific restriction on common readings.

## Simultaneous restriction

On the fixed positive transcript include the extra products in [the matching estimate](../cc-reflect-features/collision.md#choose-labels-and-slots-simultaneously-for-all-products). The union bound there remains valid with $p$ additional products. Thus there is one placement and labeling at which each extra product has an interaction graph on the free bits with a vertex cover of fewer than $`2a`$ bits. Remove from consideration every segment meeting any such cover. This excludes at most $`2ap=O(r^{3/4}/h)`$ segments from $`\Theta(r/h)`$. Choose any $b$ remaining segments.

The exceptional fraction for a different transcript is bounded by the [same all-input estimate (13)](../cc-reflect-features/collision.md#positive-replies-on-a-whole-subcube). Multiplying it by $`2^{bh}`$ still gives less than one. Thus the bits on **all other segments** can be fixed so every completion on the chosen segments gets that transcript. This use of the union bound needs no contiguity of the chosen segments. Now every factor of each extra product depends on at most one remaining bit. Each product is a parity character times a constant sign.

Write the vector of $p$ character exponents, padding zeros, as a constant plus $`\sum_{i=1}^h A_i z_i`$ over the field of two elements. Here $`A_i`$ has $b$ columns and $`z_i`$ is the $i$-th column of controls. The next step keeps all these values fixed **without** imposing a relation on the remaining segment products.

Process $`i=1,\ldots,h`$ in order. Among indices still available, pick a set $`P_i`$ of basis columns for the restriction of $`A_i`$ to these indices. Reserve them and remove them from the available set. The sets $`P_i`$ are disjoint and each has at most $p$ elements. Call the remaining set $J$, with $`|J|\ge b-hp\ge 3b/4`$.

Keep arbitrary independent bits on $J$ in each $`z_i`$. Set $`z_i`$ to zero on every $`P_j`$ for $`j\ne i`$. On $`P_i`$ take the linear combination determined by

```math
                   A_i[:,P_i]\,z_i[P_i]=A_i[:,J]\,z_i[J] .
```

Each column of the right matrix was available when $`P_i`$ was chosen. This solves all equations even at deficient rank. In characteristic two the two contributions cancel. On every reserved segment at least one other column is identically zero, so **the product of that segment is identically zero**. Therefore the new promise has the same form on $`|J|`$ completely free segments with the old fixed offset.

A star can now be a complicated function of one remaining control column, since a pivot bit can be a dense parity. It still uses at most one column, by [the private incidence property](../cc-reflect-features/twins.md#locality-of-the-varying-entries). The same holds for raw coordinates, and distinctness follows from the visible literals on $J$. Thus every remaining summand on the fixed branch omits a column. Apply [the box and norm argument](reach.md#controlling-the-designated-norm) with $b$ there replaced by $`|J|`$. That argument uses only the alternating identity for raw coordinates, which holds for these one-column functions too. Inequality (11) still holds for the stated budgets.

## Limit and check

The extra library counts elementary products before arbitrary real combinations. The polynomial [guarded list](guard.md) uses signs that can expand into many products with different addressed fields. This proof would have to reserve pivots for the joint character spaces after placement, which may exhaust the segment budget.

[pivots.py](pivots.py) verifies 160 systems of ranks up to their indicated row counts, including deficient and overlapping maps. It checks 49,536 complete assignments in the small cases and the column identities and disjointness in all cases. The general argument and its combination with the previous two proofs are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
python3 -B "$d/pivots.py"
```
