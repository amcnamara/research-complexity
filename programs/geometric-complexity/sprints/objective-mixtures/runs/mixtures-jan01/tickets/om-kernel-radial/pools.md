# The disjoint-pair rate suffices for the exact hit table

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author bound, 1 January 2027.** In the [centered price comparison](radial.md#equality-of-orders) on the original mixtures, the same physical $L$ admits a single positive dilation with

```math
             D\le J\le (9/4)^r\exp(O(\log^2(r+2))).                   \qquad (39)
```

As in [the transfer (31)](thresholds.md), this uses V4 only for the supplied zero-function comparison geometry. No joint table is assumed. It pays every word, tie and true losing deficit. The argument below sharpens the estimate of the **auxiliary** rank required there. With $`g(j)=(j-1)(j-2)/2`$ write

```math
             R_m=\mathrm{rank}_+\,[g(|A\cap W|)]_{A,W\subseteq[m]} .
```

Without any comparison premise we have

```math
               (3/2)^m\ \le\ R_m\ \le\ (3/2)^m\exp(O(\log^2(m+2))).    \qquad (40)
```

The new step in the upper bound is to assign each word of size $q$ to a pool of at most $2q$ labels **before** applying [the supervisor's colouring argument](../../reports/2027-01-01-colours.md) at `53178ddbd07edbe012f32e643edf872675ee3cc9`. Rows are restricted to the pool, without any condition on their original size. The earlier rate from the colouring argument was $`(1+\sqrt5)/2`$ per position. The pool restriction attains the lower exponential rate.

## A bounded partial table with polynomial overhead

Require an auxiliary real table to be one at zero hits, zero at one and two hits, and in $`[0,1]`$ everywhere. Let $`K_m`$ be the least nonnegative rank allowing this. We show

```math
              (3/2)^m\le K_m\le O((m+1)^5)(3/2)^m .                 \qquad (41)
```

The [Kaibel–Weltge rectangle bound, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) gives both lower estimates. Each nonnegative product has zero at every one-hit entry, so its support covers at most $`2^m`$ of the $`3^m`$ disjoint pairs.

**Cover the columns.** At $`q=|W|\le m/2`$ fix a family of at most

```math
             \left\lceil (m+1)\binom mq\big/\binom{2q}q\right\rceil
```

pools of size $2q$ covering all $q$-sets. Indeed a uniform such pool contains a fixed $W$ with probability $`\binom{2q}q/\binom mq`$ by double counting. Independent draws in the displayed number leave expected uncovered count at most $`2^m\exp(-m-1)\lt1`$. At $`q\gt m/2`$ just use the whole set. Assign each column to exactly one covering pool. Distinct assignments need no agreement on the unspecified cells.

**Pay a pool.** For pool $S$ of size $`u=\min(2q,m)`$, use all $`2^u`$ row traces $`A\cap S`$ and the columns assigned here. Their hits are exact since $`W\subseteq S`$. The list of traces having at most two hits with a fixed column has size

```math
                         B=(1+q+\tbinom q2)2^{u-q} .
```

On this part the [incidence lemma](../../reports/2027-01-01-colours.md#a-general-incidence-calculation) gives a table of nonnegative rank at most $`16(2m+2)B`$. To recall why the bound includes total overlap, take $`2T`$ independent uniform colourings of the traces with $8B$ colours, $`T=2m+2`$. A trace collides with some **other** member of a given column's list with probability at most $`1/8`$ per colouring. Even traces outside the list are included. For a given entry the probability of at least $T$ such rounds is at most $`2^{2T}8^{-T}=2^{-T}`$. There are at most $`4^m`$ entries. Thus fix colourings with fewer than $T$ collisions at every entry. For each disjoint trace in a column mark its colours in any $T$ collision-free rounds for that entry. Use row indicators of round and colour with column payment $`1/T`$ when marked. On a listed trace no other trace can contribute, so disjoint entries get exactly one and the other listed entries zero. Outside the list every contribution requires a collision, giving total below one.

**Sum the costs.** Copy the row for each trace and extend by zero on other columns. For $`2q\le m`$ the central binomial estimate gives

```math
       \frac{\binom mq}{\binom{2q}q}\,2^q
           \le (2q+1)\binom mq 2^{-q},\qquad
       \sum_{q=0}^m\binom mq 2^{-q}=(3/2)^m .
```

This uses $`4^q\le(2q+1)\binom{2q}q`$ by the largest summand. Pool counts add a factor at most $m+2$ beyond the ratio. Per-pool colouring adds $`O((m+1)^3)`$ beyond $`2^q`$. For larger $q$ each single-pool cost is at most $`O((m+1)^3)2^{m-q}`$ with $`2^{m-q}\le(3/2)^m`$. These estimates give (41) including the empty column.

## From the partial payment to every entry

Split the positions into blocks of sizes $`a=\lfloor m/2\rfloor`$, $`b=m-a`$, with respective hits $j,s$. For the actual first-block entry $h$ of a partial table as above, [identity (4)](../../reports/2027-01-01-colours.md) gives

```math
       g(j+s)=h\,g(s)+(g(j)-h)+(j-1+h)s+(1-h)\binom s2 .
```

All coefficients are nonnegative, even if different first-block pairs of the same hit count give different $h$. The first term costs $`K_a R_b`$ and each remaining first-block coefficient uses at most $`2^a`$ row indicators. Hence

```math
             R_m\le K_a R_b+2^a(1+b+\tbinom b2).
```

Now $`2^a\le(3/2)^m`$. Dividing by $`(3/2)^m`$ and iterating at most $`\lceil\log_2 m\rceil`$ halvings costs at most $`\exp(O(\log^2(m+2)))`$, proving (40). The [centered transfer](thresholds.md#one-dictionary-and-one-scale) gives (39) by taking $`m=2r`$. The proof concerns only the original prices. The auxiliary entries serve as coefficients for their mask traces.

## What is determined

The [singleton-winner comparison (1)](../../reports/2027-01-01-thresholds.md) at `18c5ee4c42549440eb9ad71603465ca2408e01bf` now pins the exponential rate of that **restricted** price to $`(9/4)^{r+o(r)}`$ independently of V4. The lower estimate in (40) does not apply through the upper transfer (31). Neither polynomial width on the centered addition nor a superpolynomial floor for it or for $B$ follows here.

[Sergeev, v1, Theorems 1 and 2 and Lemma 2](https://arxiv.org/pdf/2607.27014v1#page=3) gives separate partition and support-cover estimates for the partially specified unique-disjointness table, including the same exponential base for the latter. The uniform covering estimate is elementary and also follows from that lemma. In (41) all disjoint entries are paid **exactly**, the two-hit class vanishes as well, and all other entries have total at most one. These are fractional nonnegative payments. No rectangle partition estimate is inferred from them. Equation (40) concerns the fully specified quadratic losses.

[Pools.lean](Pools.lean) checks the central binomial estimate, the small-pool layer inequality, the binomial sum and the large-pool bound on Lean 4.19.0 at trust zero with warnings as errors. Only `propext`, `Classical.choice` and `Quot.sound` occur. [pools.py](pools.py) checks 5,323 memberships, 1,022 column assignments and every trace on 349,524 entries through size nine, then 33,152 layers through size 256. The incidence and block inputs have [separate controls](../../reports/2027-01-01-colours.md#3-related-results-and-verification). The covering existence proof, rank assembly and recurrence estimate are by hand.

I checked the program and paper semantic indexes, lexical hits on unique disjointness, and the local academic graph for arXiv 2607.27014 and DOI 10.48550/arXiv.2607.27014 including references and citing records. Local arXiv metadata run through 29 December 2026, S2AG CS through 10 November with citing years from 2020 and Crossref links through July. There were nine local S2AG references and no indexed citations for that preprint. I also checked the primary preprint and a public title and topic search. The [earlier coverage](radial.md) includes the rectangle argument. These checks have incomplete edition and citation coverage. Independent review and priority are open.
