# Every large restriction can have full rank from a zero contribution

**Author adverse case.** The [joint dimension in (27)](restriction.md) at `6ae91686a1221730f8b46d28746d3b407768ed4a` can already be maximal on **every relevant restriction**, even with a growing polynomial degree discarded, without changing a single answer. In particular this can happen on the two [simultaneous controls (6)–(14)](joint.md) at `307afd5961d4ff1be34e3b8517345954865b6fa0`. For the second sample, even the **actual nonzero sides** of the signed readings can pass all the weighted rank tests while this happens. The wrong answer on the displayed two-cell change outside the enlarged cosets remains zero.

## Uniform statement

Use the signature consisting of all sampled bits and total parity, and let $a$ be its binary rank. We have

```math
               a=\Theta((N/L)\ln L).
```

The upper bound is immediate. All differences of positive weight at most $N/L$ have nonzero signature. Thus signatures distinguish all words of weight $`\lfloor N/(2L)\rfloor`$, giving the lower bound by the binomial estimate. Here $`N=m^2`$ and $`L=\Theta(\log m)`$.

Take any endpoint $B$, release **any** set $S$ of $`s\ge3a`$ cells and write $`C_S`$ for its signature fiber with the other cells fixed as before. In the initial joint controls the raw positions at all but $O(N/L)$ cells have identically zero signed data. On just these unused raw cells add contributions summing to zero on **all** ordered pairs. The new joint dimension $`\rho(S)`$ is $N$, simultaneously at both sides and every choice of $B,S$, even when the exceptional spaces are computed modulo **all** functions of degree at most $`\lfloor s/32\rfloor`$ on $`C_S`$. This implies the joint rank requirement used in (27) at every size where its right side is positive. The inequality (27) itself requires only affine functions.

The ordinary coefficient values and any nonzero masks discussed below are supplementary to the positive payments. The latter, the ties, the zero residual and every prescribed odd answer are unchanged. All choices are fixed before any pair. The construction needs no bound on precision.

## Two orders in each group

Use $`f=\lfloor L/4\rfloor`$ layers and $`h=\lceil1024N/L\rceil`$ buckets per layer. In each layer assign each unused raw cell to one bucket and order its cells. A bucket in a particular layer is given one matrix $`vv^\top`$. Take the vectors $v$ from one family of real Vandermonde columns of length $N$ on distinct rational points, so any $N$ are independent. Additional distinct columns can be reserved for the paired control below.

In each bucket take the sum in its fixed order and subtract the sum in reverse order. In one order cell $i$ contributes, for $`E=A\oplus B`$,

```math
       [E_i=1]\,(-1)^{\sum_{j\ \mathrm{before}\ i} E_j}
                 \,\phi(A)\phi(B)\, vv^\top .                       \qquad (29)
```

Use equal tuple parities only, restricting each list to its own parity on both sides. Each prefix sign splits into the product of the two prefix signs at the separate endpoints. The factor $`\phi`$ is one fixed nonzero real function on tuples, chosen below. Thus each order takes one position per raw orientation on that list. The two orders and all layers use $`2f\le L`$ copies. In either order the scalar sum before the common factors is the parity of the number of differences in the bucket, by alternating signs at successive changes. The two sums cancel. This telescoping is related to the [old parity calculation](../hamming-prior/parity.md#every-parity-cut-is-available) at `1dbc1111dd0bdb8559e6d00143515d72cba8a793`. Here opposite orders, with the common multiplier retained, are applied to the signed readings on the existing raw gates.

## How many terms survive on a restriction?

Translate $`C_S`$ by $B$, obtaining a binary space $U$ of dimension at least $s-a$. The cell functionals $`\xi_i(E)=E_i`$ for $`i\in S`$ have at most $a$ independent relations on $U$. In one bucket let $`\beta`$ be its total binary parity functional on $U$. Without the common factors in (29), the forward minus reverse difference at $i$ is nonzero exactly on

```math
                  \{\xi_i=1,\ \beta=0\}.
```

Indeed on a change at $i$ the two prefix parities differ by $`1+\beta`$ modulo two. The displayed set is empty exactly when $`\xi_i=0`$ or $`\xi_i=\beta`$. Otherwise it has at least $`2^{s-a-2}`$ points. In one layer the empty cases therefore have joint label rank at most $h$, so there are at most $a+h$ such released cells. Omitting the $O(N/L)$ originally occupied cells still leaves at least $s/2$ nonzero scalar functions per layer for all sufficiently large $m$. This works for every choice of the buckets.

Choose the multiplier $`\phi`$ to make every one of the nonzero scalar functions, after multiplication by $`\phi(B\oplus E)`$, have degree greater than $`\lfloor s/32\rfloor`$ on that restriction. The space of functions of degree at most that limit has dimension at most

```math
                 \sum_{j\le s/32}\binom sj
                  \le(32\mathrm e)^{s/32}
                  \lt 2^{s-a-2}
```

for large $s$. Varying $`\phi`$ gives the entire space of functions on the nonzero support, extended by zero. Hence the choices that fail at any one test form a proper linear subspace. Avoid their finite union and the coordinate hyperplanes. Rational choices exist by density. The factor $`\phi(B)`$ does not change the result. Interchanging the two endpoints gives the same test.

## Make all these output directions independent where needed

There are assignments for which for every $S$ of size $`s\ge3a`$, in at least half the layers **every** subset of at least $s/2$ unused released cells meets more than $h/64$ buckets. To see this assign all cells independently and uniformly in each layer. At a fixed $S$, failure in one layer has probability at most

```math
                       2^{s+h}64^{-s/2}\le2^{-s}
```

by choosing both subsets and using $h=o(a)$. The probability of failure in at least half the layers is at most $`2^{f-sf/2}`$. Sum over at most $`2^N`$ release sets, using $`af/N\to\infty`$. Fix a successful assignment.

At one unused cell the layer vectors are independent. Any output quotient making the whole group polynomial of the stated degree must kill each of its surviving vectors. Indeed apply the group matrix to an input separating the corresponding vector from the other layer vectors at that cell. The scalar function isolated is outside the polynomial space. At least $`fh/128\gt N`$ distinct layer and bucket combinations survive on each release. The output quotient must therefore kill the entire space. Symmetry of the added products gives the input assertion too.

If desired, impose also the short-difference activation and variation tests in [the previous padding](restriction.md#why-large-variation-and-many-active-raw-positions-alone-can-deceive). Use the remaining copies for the same disjoint pairs with rank $f$ in place of $`\lfloor L/2\rfloor`$, taking for $W$ a sum of $f$ outer squares of reserved columns. This uses at most another $2f$ copies per orientation per list. Independence still holds locally since $`2f\le N`$. Testing on dual input vectors isolates the old tests as well, so their rank lower bounds continue with $f$. The total added contribution is still zero on every pair.

## Actual signed supports on the second sample

Take the arrangements (8)–(10) in [the joint construction](joint.md), making the following additional choices there. We check the sparse count again since it is the **used** orientations that matter here.

* For the second sample, consider just the eleven nonstar outputs of (9) per mixed batch. At least $w/18$ independent batches occur for large $m$ since $`N/(2R)\sim w/16`$. For each nonzero sparse input and batch sum $Z$ on those eleven outputs, convexity on $[0,11]$ gives $`\mathbb E4^{-Z/11}\le0.6325`$ as before. The failure probability for weight $w/8$ on these outputs alone is at most $`4^{w/88}(0.6325)^{w/18}\lt\exp(-0.009w)`$. The same sparse union bound works since $`0.009\cdot128\gt1`$.
* In the first sample, the independent fillers outside (8) already number at least $w/2$. Their failure probability for the same weight is at most $`2^{w/8}(0.755)^{w/2}\lt\exp(-0.009w)`$ by the negative exponential moment with base two. Removal of zero forms by replacement is harmless. We can therefore make these two extra choices simultaneously with the earlier guarantees.

On the second sample each of the eleven indicated mixed readings is nonzero on both allowed sides throughout its assigned parity. Indeed the row of $`D_i(A)`$ is nonempty at every nonstar label. For the corrected mixed pivot the row of $`C_{pk}-s_pE`$ has the other labels, up to signs. Disjoint nonempty rows before multiplication by $`J^{-1}`$ cannot cancel. The output scalar is a sign.

Choose the strictly upper triangular part of the star support in (24) to have at least one entry in each row except the last in each of the seventeen diagonal blocks. There are enough ones since $`K\ge m`$, and enough available cells for the full weight. Thus at most $17m$ scalar coordinates lose their nonzero row. Among the $N/2$ unmixed coordinates there are enough with nonzero rows to assign at least one to every raw cell of its label, since $`N/2-17m\ge K`$ eventually. Fill the remaining assignments arbitrarily within capacity. Outside these supports (29) already uses every raw bit on all its allowed states.

Within each family of repeated copies of an identical raw orientation on a list, make a fixed invertible change of basis on the signed inputs and the inverse change on the signed outputs. As both nonzero arrays contain a nonzero entry somewhere at each allowed tuple, one can make **every** permitted row and column nonzero simultaneously. Each undesired vanishing is a proper algebraic condition on the invertible matrix. A permutation witnesses properness for any specified copy and endpoint. There are only finitely many conditions. This transformation leaves every group matrix unchanged, including all the joint ranks.

Consequently the actual nonzero sides include a full cut list on each parity with distance at least $N$. For weight at least $N/L$ use the raw copies. Below that use the eleven-mask groups with their $R$ repetitions. The [weighted rank estimate (18)](../hamming-width/rank.md) at `2eec908ffff9ad760dd55d9fb8002fc5c41c350d` applies on both parity blocks, including repetitions and arbitrary weights chosen after the assignment. The true odd groups handle the rest. Thus the rank tests for the full target pass even using **only actual nonzero signed sides**. For a general weight matrix, restrict it to each parity block for the even part, use the actual contributions for the odd part and add ranks. No product is needed in both estimates.

For the first sample we can at least supply active positions for every sparse same-parity difference. In each filler and each list, use the $`R\ge2`$ copies on the assigned parity with a single nonzero outer product and nonzero rational coefficients adding to zero. This changes no answer. Both samples now meet the matching sensitivity necessity (21) on actual signed sides, since $`m\le N/L`$ eventually. This first-sample addition does not give the dense weighted-rank assertion.

**Limit.** A sum that is identically zero can be deleted before testing an optimized representation. The necessity of (27) remains true after any such deletion from a full solution. The adverse case excludes inferring progress merely from high ranks on all releases of one given assignment. Any lower bound exploiting those ranks needs to show that some part cannot be removed or replaced at the same cost.
