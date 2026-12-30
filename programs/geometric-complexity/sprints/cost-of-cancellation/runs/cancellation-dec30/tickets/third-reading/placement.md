# One selector face with adjustable height in every kernel

[Transfer theorem](transfer.md) · TENSOR · independent construction for the three-reading question

Let $`C_n`$ be the convex hull of the singles and unordered pair products of $n$ bits, $`D=n(n+1)/2`$. Fix $`0\lt\delta\le1`$. For $`2\le r\le n^{1/16}`$ arbitrary linear readings each of rank at most $`(1-\delta)D`$, the exact and error models of [the transfer](transfer.md#model) both require

```math
                G=\Omega_\delta\left(\frac{D\log D}{r^2\log^2(2r)}\right).   \qquad (5)
```

In particular **every fixed number** including three costs order $`D\log D`$ as a lower bound, even with the two exceptional lists. The exponent $`1/16`$ is just a convenient range for the elementary estimates. The [concurrent packing](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/pairs.md) gives a much stronger range, as detailed below. This proof of (5) does not require that packing.

## Why include one more price?

In the [two-reading argument](https://github.com/amcnamara/research-complexity/blob/8105de776fbdeb0ca268e95da2e03e6bb97df0aa/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/rank-cuts/sketches.md), the fixed price pays for the square of the payload size. Moving just the cell prices to the origin while leaving that reward fixed destroys the ties. The translated derivative test in (1)–(3) needs **arbitrarily small** prices exposing the different faces. We include a variable height price in the image of each kernel by encoding the size on separate labels.

In what follows $`P_i`$ is the orthogonal projection onto $`\ker L_i`$, with trace at least $`\delta D`$. Use disjoint groups of $b$ labels, $t$ groups of selectors and $m$ groups of payloads, where

```math
 b=\left\lceil 8\delta^{-1}\ln(8r)\right\rceil,\qquad
 t=\left\lfloor\frac{\delta n}{64b}\right\rfloor,\qquad
 m=\left\lfloor\frac{\delta t}{128r}\right\rfloor .
```

The labels of these groups will be called ordinary. The other labels form the reserve. All estimates hold for sufficiently large $n$ at fixed $`\delta`$, uniformly in the stated range. The random choices prove existence only.

## Choosing ordinary groups

Place the ordinary labels uniformly without replacement. For cell $`(a,j)`$ form $`v_{aj}`$ by summing the $`b^2`$ unit pair vectors between selector group $a$ and payload group $j$, then dividing by $b$. These vectors are orthonormal. Some placement has

```math
                 W=\sum_{a,j}\min_i\|P_i v_{aj}\|^2\ \ge\ \delta tm/32 .       \qquad (6)
```

For a single cell split its complete bipartite graph into $b$ perfect matchings by cyclic shifts. Fix one matching and one $`P_i`$. Reveal the $b$ disjoint pairs in sequence. Each diagonal entry $X$ at a revealed pair belongs to $`[0,1]`$ and has conditional mean at least $`\delta/2`$. Removing singles and all entries meeting already revealed labels loses at most $`n+2bn=o(D)`$ trace. The next pair is uniform on the remaining labels.

Since $`e^{-X}\le1-(1-e^{-1})X`$, the conditional expectation is at most $`e^{-\delta/4}`$ for this exponential. Multiplication by successive conditioning bounds the probability that the sum of diagonal entries in the matching is below $`\delta b/8`$ by $`e^{-\delta b/8}`$. The expected fraction of bad matchings satisfies the same bound. By Markov and a union bound, except with probability at most $`2r e^{-\delta b/8}\le1/4`$, at least half the matchings are good for every projection separately. On this event all the normalized diagonal sums are at least $`\delta/16`$.

For any distinct pair positions $`e,f`$ in the cell, conditional on the first unordered edge the second has atom size at most $`1/(n-2)`$ for large $n$. They share an endpoint or are disjoint. For any orthogonal projection $P$, $`\sum_f P_{ef}^2=P_{ee}\le1`$. Thus $`\mathbb E|P_{ef}|\le1/\sqrt{n-2}`$. The expected sum of the absolute normalized off-diagonal contributions over all projections is at most $`rb^2/\sqrt{n-2}=o(1)`$. Consequently the expected minimum per cell is at least $`3\delta/64-o(1)\ge\delta/32`$. Sum and fix one placement.

## Separate prices for the count

Set $`\ell=\lceil\log_2(m+1)\rceil`$. We will use $`\ell`$ further groups of reserve labels, with a common bit per group. Let $E$ consist of prices supported on pairs of distinct reserve labels. The removal of all other coordinates costs at most $`n+b(t+m)n\le\delta D/2`$ dimensions. For each $i$ let $`Q_i`$ project onto $`E\cap\ker L_i`$. Its trace is at least $`\delta D/2`$. In particular at least $`\delta D/4`$ reserve pairs have diagonal at least $`\delta/4`$ for $`Q_i`$, since every entry is at most one.

For each $i$ and each unordered pair of count groups, **including a group paired with itself**, sample one witness edge uniformly from that projection's high-diagonal list, independently. Put one endpoint in each indicated group, both in the group for a self pair. There are $`M=2r\binom{\ell+1}2`$ endpoint slots. Give each sampled edge a random orientation.

With positive probability the labels are all distinct and, simultaneously for the $`Q_i`$, the sum of the absolute off-diagonal entries restricted to all the pairs on these labels is less than $`\delta/8`$. Here are the estimates.

* Each endpoint has mass $`O_\delta(1/n)`$ per label, so the collision probability is $`O_\delta(M^2/n)=o(1)`$.
* For two different unordered pairs of slots, restrict attention to their three or four distinct slots. Their joint law, **on assignments to distinct labels**, is bounded by a constant depending on $`\delta`$ times uniform sampling without replacement. Indeed a complete sampled edge has mass $`O_\delta(n^{-2})`$ per orientation, one endpoint has mass $`O_\delta(n^{-1})`$, and different sampled edges are independent. Thus the expected absolute entry multiplied by the indicator of no global collision is $`O_\delta(1/\sqrt n)`$ by the same projection-row estimate as above. The total expectation with that indicator over all projections and ordered distinct pair positions is $`O_\delta(r M^4/\sqrt n)=o(1)`$. Markov gives the assertion.

Fix such count groups. For each unordered group pair $`\mu`$ let $`w_\mu`$ sum the unit vectors on **all** corresponding reserve pairs, taking distinct internal labels for a self pair. The vectors have disjoint supports. For any coefficients with $`\max_\mu|\alpha_\mu|=1`$, put $`v=\sum_\mu\alpha_\mu w_\mu`$. Each $`v^\top Q_i v`$ has a diagonal contribution at least $`\delta/4`$ from the witness of a maximizing coefficient and loses less than $`\delta/8`$ off the diagonal. Thus the $`Q_i w_\mu`$ are independent for each $i$.

It follows that prices from $`E\cap\ker L_i`$ attain arbitrary coefficients on the count bits and their pair products. Indeed the self pair reads the bit itself under identification. The pairing map with the $`w_\mu`$ has full row rank by the preceding independence. In particular, writing $`c=\sum_{k=0}^{\ell-1}2^k c_k`$ for the encoded count, a price in each kernel can pay $`c^2`$ with no score on any ordinary or mixed coordinate. Reserve labels outside the count groups will be zero.

## Retaining cells without disturbing the count

For every group take the sum of its singles and its internal pairs. For two different groups take the sum of all pairs between them. Let $Z$ be spanned by all the first vectors, and the second vectors for payload-payload, count-count, payload-count and selector-count pairs. Then

```math
              d_0=\dim Z\le t+m+\ell+\binom{m+\ell}{2}+t\ell
                       \ \le\ \frac{\delta tm}{64r}.
```

For the last bound $`m^2/2\le\delta tm/(256r)`$ and the remaining terms are $`O(t\log n)=o(tm/r)`$ in this range.

Choose an inclusion-maximal set $I$ of cells with the $`P_i v_{aj}`$ independent modulo $`P_i Z`$ for **every** $i$. Assign each rejected cell to an index that would fail independence, and each accepted cell arbitrarily to an index. For each index the assigned projected vectors span at most $`|I|+d_0`$ dimensions. Their total squared norm is at most that dimension. Expand in an orthonormal basis of their span, move the projection to the basis vector where it acts as identity, and use Bessel's inequality on the original cells. As in the [two-map estimate (8)](https://github.com/amcnamara/research-complexity/blob/8105de776fbdeb0ca268e95da2e03e6bb97df0aa/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/rank-cuts/sketches.md#accounting-for-the-other-coordinates), now

```math
              W\le r(|I|+d_0),\qquad |I|\ge\delta tm/(64r).                  \qquad (7)
```

For each $i$, prices in $`\ker L_i\cap Z^\perp`$ realize arbitrary cell prices on $I$ by pairing with $`b v_{aj}`$. Otherwise some nontrivial combination of these projected vectors lies in $`P_i Z`$, by duality inside the kernel. These prices kill every nuisance term in $Z$, including the count. Together with the previous section this realizes the full $`(|I|+1)`$-dimensional price vector separately in every kernel. Choose linear right inverses $`A_i`$ for these actions. Their images need not be independent across $i$.

## The tied face and the count

Expose one face with the following constraints. Identify the bits within each group, pin unused labels to zero, require exactly one selector, require $c$ equal to the sum of the payload bits, and forbid selector-payload products outside $I$. Each equality is an affine equation in bits and its squared violation is a nonnegative quadratic. A forbidden product is already nonnegative. Negate the total penalty, reduce squares of bits to singles and drop the constant to obtain $u$. Every allowed word attains the common maximum and every invalid one loses strictly. In particular empty payloads are allowed.

Let $`J_a`$ be the allowed columns in row $a$. In cell and height coordinates put

```math
 P=\mathop{\mathrm{conv}}\left\{
       \left(\sum_{j\in S}e_{aj},\, |S|^2\right)
          : 1\le a\le t,\ S\subseteq J_a
       \right\}.
```

The price $`A_i(q,H)`$ scores each valid generator by $`\sum_{j\in S}q_{aj}+H|S|^2`$. The empty set scores zero in every row. Since the excluded words are finite, they still lose throughout a small product neighborhood of the origin in (1). This proves (1) **with a variable height**. No numerical radius independent of the readings is asserted.

Give height price one. Order each row independently and give position $k$ cell price $`-(2k-1)`$. Among sets of size $s$ the first $s$ positions uniquely minimize the sum of the positive weights at $`s^2`$. Hence every prefix ties at zero and all nonprefixes lose. The faces recover all orders from the nonempty prefix vectors by size in each row. A missing vector cannot be hidden by convex combination since its cell coordinates are binary. Thus using natural logarithms,

```math
 \ln N(P)\ge\sum_a\ln(|J_a|!)\ge |I|\big(\ln(|I|/t)-1\big).
```

The last inequality is integral comparison and convexity with the zero convention. By (7), $`|I|/t=\Omega_\delta(n/(br^2))`$ grows at least as a positive power of $n$. Equation (2) proves (5). This entire argument uses a single set of physical joint labels. The rank of a table over the first two readings alone would not suffice.

## A growing list at the original scale

For a sharper deduction use the author results [BRIDGE, paired modes](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/pairs.md#price-independence-and-the-common-face) and [overlapping orders](https://github.com/amcnamara/research-complexity/blob/4912abeb9d7a7895ca7728534c7d49556113ffff/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/blocks.md). This deduction depends on those hand proofs. Here is exactly which part transfers.

Write $`L=\ln n`$, $`D_s=s(s+1)/2`$ and take $`L^4\le s\le n/L^{10}`$. Under the same rank deficit and $`r+1\le\exp(n/(sL^6))`$, the paired construction gives a common exposed face with $`j=\lfloor(\delta-2/L)D/D_s\rfloor`$ modes. Its data-pair prices realize arbitrary tuples of correlation prices on $s$ bits, separately on each kernel intersected with the data-pair price space. Controls receive no price there. The score on a valid word of mode $k$ is precisely the pairing with tuple component $k$. Thus (1) holds by linear right inverses with $P$ the convex hull of the $j$ copies of $`C_s`$ in disjoint blocks. This is the needed simultaneous surjectivity step for a diverging number of readings. No intersection of all kernels is required.

Each copy has at least $`2^{D_s\log_2 s-O(s^2)}`$ distinct faces exposed at strictly positive value by the cited order construction. Normalize those prices to value one in each block, exposing all chosen faces together. Intersection with a block recovers its chosen face since other selected blocks have positive price on their own coordinates. Hence (2) gives

```math
              G\ge \frac{\delta-o(1)}{\log_2 3}\,D\log_2 s .                 \qquad (8)
```

With all lists regular as in (4) one can omit the denominator. Indeed $`d=jD_s`$, and unless $`G\gt 2d\log_2 s`$, the logarithm of the binomial sum there is $`O(d\log\log s)`$ by the binomial theorem with parameter $d/G$ for $`G\ge d`$, or by $`2^G`$ otherwise.

For any fixed $`0\le\alpha\lt1`$, taking $`s=\lfloor n^{1-\alpha}/L^{10}\rfloor`$ permits $`r\le\exp(n^\alpha)`$ and replaces $`\log_2 s`$ in (8) by $`(1-\alpha-o(1))\log_2 n`$. In the finite-network case BRIDGE already gives the stronger constant by the direct slope argument. Neither estimate multiplies a comparison's charge by the number of readings.
