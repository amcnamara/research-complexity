# What can be charged to neighboring pairs?

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Take the [registered cut](../../../../MODEL.md#the-registered-test) on canonical arrays, with $n$ here denoting just the number of observed bits, or use **all** signed words with $n=N$. The arguments hold for any two disjoint sets of binary words, so they still apply after choosing one representative for every distinct loss polynomial on a section. Fix the entire pair of lists and **any** $`0\lt e\le1`$. Write $M=H-e$ for their shifted Hamming table.

**Result.** Total mass tests that price each dominated product separately have a linear ceiling, even at the largest decrease. A second ceiling concerns exact joint tests. Orient an arbitrary graph of tested cells between the two lists with at most $b$ outgoing edges per word. Add **every** odd-distance cell and $a$ arbitrary real linear measurements of the entire table. Then for $`0\lt t\le1`$ one nonnegative product list of width

```math
        O\left((a+1)(n+1)^4(b+1)^2/t^2\right)                         \qquad (1)
```

gives **exactly** the prescribed entries and measurements and has additive error at most $te$ everywhere else. It uses one left vector per word across all right vectors and conversely. Even a deterministic adaptive test seeing just such entries and measurements on the true table has the same transcript on one such list, by fixing the realized queries. This says nothing about a test seeing the factors themselves.

Without the $a$ measurements there are also lists of this order sandwiching the table, both exact on all the tested cells, with pointwise gap at most $teH$. In particular the lower list spends at most the available mass on **every** cell. These are limitations on proposed lower bounds. The untested cells of a full separator must still be paid exactly.

## A single random partition

For $`u\in\{0,1\}^n`$, split the coordinates by $u$ into two classes. Call their Hamming counts $p,q$ and write $[j]$ for the parity in $`\{0,1\}`$. Use

```math
             T_u=(1-e)H+e(p-[p]+q-[q]).
```

To pay the last sum, scan the coordinates in order. Charge two at a mismatch if the earlier mismatches of its own class have odd parity. This counts twice every second mismatch within each class. Each position costs four products. In fact choose the row bit and its row prefix parity, requiring the two complementary values from the column. The prefix here counts bits in that class. The first term uses two products per position. This proves width at most $6n$ for each partition, including $e=1$. All odd distances give $M$. On an even distance the two parities agree and the error is $`e(-1)^{u\cdot(x\oplus y)}`$. For a uniform partition, flipping one differing bit of $u$ pairs opposite errors. Thus $`\mathbb E T_u=M`$ exactly.

Consider the [self-scaled rank bound](https://arxiv.org/pdf/1404.3240v1#page=6) of Fawzi and Parrilo, Definition 2 and Theorem 1. In a weighted exact decomposition use only nonnegative products individually bounded by $M$. Each oriented bit product scaled by $1-e$ already qualifies. Each of the four prefix products, before the factor two, is an indicator supported where $`H\ge2`$. Multiply by $2-e$ to get a dominated product. Averaging gives total weight at most

```math
                       2n+4n\frac{2e}{2-e}\le 10n .
```

Consequently **any** real linear functional evaluating to at most one on each such product evaluates to at most $10n$ on $M$. This allows cancellation in the test, arbitrary scale, simultaneous averaging of actual lifted columns and arbitrary weights on ties or strict defects. The same proof covers any subadditive positively homogeneous charge with that per-product cap. A nonnegative left and right matrix multiplication preserves the domination and product property. Neither support counting nor the need to choose a common signed functional strengthens this test. The argument does not control a lower bound that couples different factors of the same short exact decomposition.

## Preserving all local tests

Use binary linear forms. Put $`h=\lceil\log_2(2(b+1))\rceil`$. There is a library of $n+1$ maps into $h$ bits from which each word can choose one that distinguishes it from all its outgoing neighbors. Indeed, for a fixed word a random map fails with probability at most $`b2^{-h}\le1/2`$. Independent maps and a union bound over at most $`2^n`$ words suffice. Use a library for the given graph. No algorithm to generate a promised-neighbor list is assumed.

Group rows and columns by their chosen indices $i,j$. In the corresponding block let $C$ be the event that the words agree under **both** maps and have even distance. The event depends on the block. For a fixed $u$ replace $T_u$ there by its average under all translations of $u$ by linear combinations of the $2h$ rows of these two maps. Use every coefficient string once, including repetitions of the same form. This costs at most $`6n\,2^{2h}`$ products per block. The block restriction multiplies factors by endpoint indicators. Concatenating gives one common list.

On odd distances every entry is unchanged. On even distances the translated signs cancel unless both maps agree on the two words, by toggling one coefficient. Thus the new table $B_u$ satisfies

```math
 B_u=M+e\,\mathbf1_C(-1)^{u\cdot(x\oplus y)}.                       \qquad (2)
```

No tested cell is in $C$. All original words and mixtures can occur in the same construction. The mean is still exactly $M$.

Choose a multiset of $`s=O((n+1)/t^2)`$ masks whose average sign has magnitude at most $t$ at every nonzero binary difference. For a fixed such difference independent masks give independent fair signs. Their exponential moment for one sign is $`\cosh v\le\exp(v^2/2)`$ by comparing power series. Markov at $v=t$ gives a two-sided tail at most $`2\exp(-st^2/2)`$. Sum over fewer than $`2^n`$ differences. Translate the whole multiset by a common uniform mask and average (2) over its members. Every translate is accurate to $te$ and exact off $C$. These translated averages still have mean $M$.

Map them to the $a$ measurements. Their mean has a convex representation with at most $a+1$ members, by eliminating affine dependencies while keeping the coefficients nonnegative. Concatenate those weighted lists. This proves (1). There is no charge per observed cell. Measurements can include any prescribed linear combinations of rows, columns and their averages, with repetitions. In particular the one exact list can preserve total mass as well as every designated entry.

For the separate sandwich take one accurate average $A$. Leave it alone off $C$. On $C$ take the two mixtures

```math
       (1-t)A+t(1-e)H,\qquad (1-t)A+tH .
```

Here $`H\ge2`$, so these bracket $M$ and differ by $teH$. For the width write both tables globally as $`(1-t)A+tD`$. Off $C$, $D=M$. On $C$ choose $D=(1-e)H$ or $D=H$. In each block use the concatenated map $L$ with the total parity appended, taking at most $`Q=2^{2h+1}`$ values. On equal images take one rectangle per value. For unequal images, use the first differing image bit, its common prefix and orientation. This gives fewer than $2Q$ disjoint rectangles. On each, for the mask $u$ of that differing form, $p$ is odd, but $q$ may have either parity. Therefore use $`(1-e)H+e(p-[p]+q)`$, which equals $M$ there and has width at most $6n$ by the same scan. This proves the stated width by one fixed factor list.

## On the actual distinct losses

Take the [three arrays](../cc-adversary/repairs.md#three-neighboring-arrays) at `e2fb753a16d674711b5401492d15a6cb9fa3ff22`. On the tight cut their homogeneous losses are $0,+1,-1$. All are canonical here. From the tie, adding one to a cross edge instead gives loss $`(2-r)/(r(r-1))`$ by the formula for $F$. That is a one-bit violation at the stated powers of two. Both types remain different even after retaining only the loss on that cut. The signed words in the [canonical squares](../../reports/2027-01-02-canonical.md) at `d0926c5c4ef42eeb1013500c97093287f53984a5` have a different role. They can produce distinct arrays with the *same* designated readings. The estimates here use neither such multiplicity nor separate budgets per section. One may first perform the identification in the [single-section comparison](../cc-parabola-overlap/section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c`, then apply the result to the retained binary strings.

Allow **all** pairs differing on at most $j$ bits. Take $`b\le(n+1)^j`$ by recording a padded list. Allow also all pairs where at most $j$ decoded entries change by signed powers of two, with unrestricted carry lengths. On canonical arrays $`b\le(2n+1)^j`$ for these. Thus fixed $j$ costs polynomial width and polylogarithmic $j$ costs quasipolynomial width at inverse polynomial $t$ with polynomially many further measurements. This includes the changes between the two required arrays and the two forbidden arrays above for a fixed $j$. For the full signed version use the theorem directly on every raw word. A decoder with many names need not preserve a degree bound on the graph obtained by lifting all pairs of names.

No acceptance rule on the free gap is imposed. Zero, cancellations, negative entries, genuine mixtures and all strict and tied cases remain as specified. For a **full exact** canonical payment, the [digit lift](../cc-adversary-sharing/common.md) at `c1afc8ac9f3e5190e7d5e57cfb29adb4f4e9d793` gives full signed width at most the supplied width plus $5N+1$ at decrease $`e/(w+1)`$. The approximate tables here do not supply its premise. At fixed width on a finite table one cannot take the accuracy to zero using (1) without paying for it.

## Provenance and checks

[Hrubeš, Section 3](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=4) gives the oriented Hamming cost and the unit decrease, and [Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) uses a decrease optimized over positive values. Random binary equality tests are classical, see [Roughgarden, Lecture 3, Theorem 1.1](https://theory.stanford.edu/~tim/w15/l/l3.pdf#page=2). The [previous tensor argument](../../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/result.md) at `3516a3d71372766857934260c1f84ed37e85be6d` groups many copies, whereas (1) concerns one copy with exact selected constraints. The new calculations here are the two parity charges, the linear upper bound on the exact self-scaled test and the simultaneous preservation statement. The bound on the self-scaled test does not bound exact nonnegative rank.

I checked those primary statements, searched the program and cumulative semantic indexes for positive decreases, Hamming rank, parity, domination and signed payments, and searched the offline academic graph. I followed references and citations for `1404.3240`, `1509.06257`, their publication identifiers, the [2020 Hrubeš article](https://doi.org/10.1007/s00037-020-00196-6) and `2611.01055`. The local historical index warned of staleness. S2AG CS v2 of 10 November 2026 is filtered to citing years since 2020 and abstracts since 2018. The arXiv 316 snapshot includes selected updates through 29 December and Crossref links date from July 2026. Some reference lists were empty. A recent Hamming matrix metadata lead (`10.5281/zenodo.24580370`) lacked resolved citation links. This leaves priority open.

[Parity.lean](Parity.lean) checks the two-class telescope on lists of mismatch colors, odd exactness, a toggle average and the two mixture inequalities. [parity.py](parity.py) checks 126,976 evaluations of product lists at five bits, 2,976 sandwiches and 64 checks with canonical arrays through 4,096-bit scales. The map library, width count, averaging and asymptotic arguments are by hand. No uniformity claim is made. In particular the chosen map indices can vary arbitrarily by word and the convex weights matching the real measurements are charged as real factors with unrestricted precision.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary-canonical
python3 -B "$d/parity.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Parity.lean")
```
