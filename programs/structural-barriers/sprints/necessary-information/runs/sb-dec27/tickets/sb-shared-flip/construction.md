# Selecting blocks using just one parity per pair

Use [the notation and experiments of (1)–(5)](scale.md). Here a **unit** is a pair of ladders for the shared model, or one ladder for the independent control. There are $`q=n/d`$ units, with $`d=2`$ or $`d=1`$ respectively. The early observation used per unit is the XOR of its true top displacements plus an independent flip of probability

```math
e=0\ \text{for a pair},\qquad e=\tfrac12\eta^{w}\ \text{for a single ladder}. \qquad (6)
```

All exact observations after selection can be discarded.

## First list and local fit

Take

```math
r=\lceil L\rceil,\qquad
t=\left\lceil\frac{aL+100\log_3 L}{2}\right\rceil,\qquad
g=\lceil4L/c\rceil . \qquad (7)
```

Partition the $N$ crossings of each ladder in order into $`b=\lfloor N/r\rfloor`$ blocks of length $r$ with the remainder appended to the last. Each block has length at most $`2r`$. Neighboring blocks share one boundary column. A strong vote means a majority of $g$ fresh copies, breaking ties deterministically.

The first list takes strong votes on every ladder's upper left bit and its $`b+1`$ boundary rungs. Take $t$ copies on every horizontal edge, and no other reads. For each block fit its horizontal bits by minimizing total disagreements with these copies subject to just one constraint,

```math
\bigoplus_{\rm top} a_i\ \oplus\ \bigoplus_{\rm bottom} b_i
=\widehat r_{\rm left}\oplus\widehat r_{\rm right}. \qquad (8)
```

Here $`a_i,b_i`$ are the horizontal bits and the right side uses the two boundary decisions. This is sufficient for feasibility because the intermediate rungs are determined successively from the left rung and the two horizontal rows. Use a fixed rule to break ties in each block. The fitted **displacement** is the fitted XOR on top. Define $`G_i`$ for block $i$ as the increase in minimum disagreement cost when its displacement is required to change. Flipping any two edges in different rows is a feasible way to change it. If the two boundary decisions are true, a correct displacement on top also gives the correct one on the bottom.

## Second list before caps

Within each unit compare the XOR of **all** fitted top displacements with (6).

1. If the two differ or some $`G_i\le wL`$, request the whole unit.
2. Otherwise request each block with $`G_i\le xL`$.

The second list takes strong fresh votes on all horizontal edges in the requested blocks, counting every block of a whole unit. Replace both rows of a bought block together. Integrate the two rows from the left using the estimated anchor and left rung. The reader gets only the compressed estimate described below.

## A two-edge test

Presample all strong votes, including any that will not be used. For the analysis replace their decisions by truth. Per unit the probability of any discrepancy is $`O(B\eta^4)=o(\eta)`$ by the Chernoff bound $`3^{-cg}`$ for a strong vote. At a fixed word in this ideal experiment, different blocks use independent first noise and their fits are independent of the hint flip.

Write $`W_i`$ for an originally wrong displacement on block $i$. For any two distinct horizontal edges in this block let $S$ be the sum of the correctness signs over their $`2t`$ first replies. Toggling both edges relative to the truth raises disagreement cost by $S$.

* If a fit errs, its set of errors is nonempty and even by (8). Undoing any two errors is feasible. Optimality implies their $`S\le0`$.
* On $`W_i`$ both rows have an odd number of errors. Undo one from each. This changes the displacement, so the two edges have $`S\le-G_i`$.
* On $`G_i\le u`$, $`u\ge0`$, some pair has $`S\le u`$. An erroneous fit already supplies such a pair. For a correct fit, partition the differences with an optimal opposite fit into pairs. The pair costs are all nonnegative by optimality and sum to $`G_i`$.

There are $`O(L^2)`$ pairs per block. For a fixed pair the lower tail at $v$ is at most $`3^{-F(2t,v)}`$ for $`-2t\lt v\lt t`$, by the binary Chernoff bound. By (3), for $`0\le u\le x`$ and $`k\ge aL`$ the derivative $`F_k(k,\pm uL)\gt1/10`$. Homogeneity and (7) therefore supply a factor at most $`L^{-10}`$ beyond the exponential at $`aL`$. Thus for $`u=w,x`$,

```math
\begin{aligned}
\Pr(G_i\le uL)&\lesssim L^{-8}\eta^{F(a,u)},\\[0pt]
\Pr(W_i,\ G_i\gt uL)&\lesssim L^{-8}\eta^{F(a,u)+u},\\[0pt]
\Pr(\text{any first fit error in block }i)&\lesssim L^{-8}\eta^{ac}.
\end{aligned}
\qquad (9)
```

The two-edge test avoids any conditioning on the fitted configuration. It uses the single parity constraint in (8), so it needs no information about internal rungs.

## The cost of hidden simultaneous mistakes

There are $`O(B)`$ blocks per unit, a deliberately loose bound. A disagreement needs a flip or at least one $`W_i`$. The probability a whole unit is requested, including the small-gap rule, is bounded by

```math
e+O(BL^{-8}(\eta^{ac}+\eta^{F(a,w)}))=o(1/L),
```

where the first term is the chance of a hint flip. Individual block requests have expected total $`O(mL^{-8}R)`$ by (9) at $x$.

Suppose a wrong displacement survives the ideal uncapped repairs. Its block $i$ has $`G_i\gt xL`$, the parity check passed, and every gap in the unit exceeds $`wL`$. If the hint has not flipped, the number of original wrong displacements is even. Therefore some **distinct** block $j$ had $`W_j`$ and $`G_j\gt wL`$. This block can be on the other ladder and can have been repaired. Counting just partners that still err after the second list would be invalid.

These are implications for original fits. Drop the remaining selection conditions before multiplying probabilities. Independence in the ideal experiment and a union bound over ordered pairs give, per unit,

```math
\begin{aligned}
\Pr(\text{a wrong displacement survives})
&\lesssim B L^{-8}\eta^{1/2+x}
\left(e+B L^{-8}\eta^{F(a,w)+w}\right)\\[0pt]
&=O(L^{-8}\eta)=o(\eta),
\end{aligned}
\qquad (10)
```

since $`B\asymp1/\eta`$, $`F(a,w)\ge1`$ and $`x+w=3/2`$. For a pair only the product term is needed. The [formal check](verification.md) isolates the deterministic witness and the probability bound from the block estimates.

## Counts, menu and maximum path

Cap whole units at $`J=\lfloor q/L\rfloor`$ and individual blocks at $`H=\lfloor mR/(16L)\rfloor`$. On overflow stop with an empty second list and a fixed report. For large $L$ and then sufficiently large $n$, $`H\le nb/2`$. The number of lists including the empty one is at most $`2^q\sum_{i=0}^{H}\binom{nb}{i}`$. Its logarithm to base two is at most

```math
q+H\log_2(\mathrm e\,nb/H)\le\lfloor mR\rfloor .
```

Indeed $`q=o(mR)`$, $`nb\le m`$, and $`\log_2(\mathrm e\,m/H)\le2L`$ eventually. The sum estimate follows by weighting its terms by $`(H/(nb))^i`$ and using the binomial expansion. There is one fixed first list. Every path has cost per site at most

```math
\frac{n(2Nt+g(b+2))+g(2NdJ+4rH)}{m}
\le t+O(1)=\tfrac12 aL+O(\log L). \qquad (11)
```

The boundary term is bounded because $`b=O(B/L)`$. Whole requests cost $`O(g/L)`$ per site and individual ones cost $`O(grR/L)`$.

In the actual experiment a strong failure in a unit can alter its whole request and at most $`db`$ individual requests. The extra expected counts are at most $`O(qB\eta^4)`$ and $`O(mB\eta^4)`$, respectively. Hence the mean counts are below half of each cap for all sufficiently large $L$ and then large $n$. Before applying the caps they are sums of independent bounded quantities over units for each fixed word. For fixed slack the bounds on individual summands are independent of $n$. Chebyshev gives overflow probability at most $`\eta/32`$ for sufficiently large $n$, uniformly in the word.

For a fixed site and no overflow, outside the strong failure and displacement events for its unit, each preceding block gives the correct starting bits for the next. A site internal to its own block might still be wrong, at cost at most the last bound in (9). Thus the probability of a wrong estimate and no overflow is $`o(\eta)`$ uniformly, at most $`\eta/32`$ eventually.

## The late report

Let $`p=1/3-\eta/4`$ and $`j=\lfloor mp\rfloor`$. There exists a Hamming cover of radius $j$ with at most $`\lceil(m+1)2^m/\binom mj\rceil`$ centers. Sample that many uniformly and independently. Each word has miss probability at most $`\exp(-m-1)`$, so the union bound is less than one. A padded index uses $`m(1-H_2(p))+O(\log m)`$ bits by Stirling. The entropy derivative is at most two from $p$ to $`1/3`$, so for large $n$ it fits the required floor.

Use fresh public randomness independent of acquisition. Cyclically shift the estimate by a uniform offset and XOR with a uniform mask. Send only the index of a covering center, using a deterministic choice. Invert these operations at the requested position. Conditional on the estimate and no overflow, the shifted site is uniform independently of the masked vector. The additional error probability is at most $`j/m`$ for every fixed word and site. No list or abort indicator is sent. The total error is at most $`p+2\eta/32\lt1/3`$.

## Why the inner limit exists

For every fixed allowed slack sufficiently large even sizes are feasible. One can repeat an anchor and spanning tree to make acquisition error at each site at most $`\eta/16`$, then use the cover above. At even sizes concatenate protocols on disjoint collections of pairs, ordering pairs by their known labels. Join their first lists, choose a tuple of second lists, and concatenate fixed reports. The product menu and summed report lengths fit since floors are superadditive. Pointwise error persists, and worst costs add as an upper bound. Tile by any feasible even size leaving a bounded even remainder above the feasibility threshold. The inner limit equals the infimum cost per site over feasible even sizes. This argument applies to all experiments in the [comparison](scale.md).
