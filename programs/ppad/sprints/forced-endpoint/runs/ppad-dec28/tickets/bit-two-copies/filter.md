# Rectangles with two extra bits per coordinate

**Intermediate result for lift.** A witness can specify a rectangle in a product of grids and test two arbitrary extra bits of each row-column pair. The extra tests come from a small collection of tuples fixed before seeing the sample. If each pair must have a prescribed three-bit colour, a suitable common colouring forces the logarithm of the number of witnesses to grow as the number of coordinates times the log of the side length. This remains true for sparse grids and allows some coordinates to be pinned by the witness.

The point of the two extra bits is that they may depend jointly on the row and column, even after all ordinary rectangle constraints have been fixed. The proof first obtains a signed matrix *inside* a fibre of those bits. Its signs permit multiplication across coordinates without any loss from cancellation on a correct witness.

## Statement

Write $`[q]=\{0,\ldots,q-1\}`$. Consider $t$ square grids, each of side $q$, with $`t,q\to\infty`$ and $`\log t=o(q^{31/16})`$. For each $i$ fix a subset $`D_i\subseteq[q]^2`$ of size at least $`q^{31/16}`$ and an injection $`\phi_i:D_i\to V`$ into one finite set. Injections for different $i$ may overlap arbitrarily. There is a table $`T:V\to[8]`$ with the following property. Set $`c_i=T\circ\phi_i`$.

Allow a collection of at most $`2^{o(t)}`$ tuples of functions $`(h_1,\ldots,h_t)`$ with $`h_i:D_i\to[4]`$. Call each function a filter. The collection may depend on the table. A witness specifies

* one filter tuple from the collection, a demand $`d_i\in[8]`$ for every $i$ and a filter value $`a_i\in[4]`$ for each unpinned coordinate,
* exact cells for at most $t/4096$ pinned coordinates,
* one rectangle $`X\times Y`$ on the remaining row and column vectors, respectively.

Inside the product of the $`D_i`$, the witness accepts when the pins match, the remaining vectors are in its rectangle and $`h_i=a_i`$ on all remaining cells. **Soundness** means that every accepted point satisfies $`c_i=d_i`$ everywhere. A cover accepts every point by some sound witness. The demand is part of the witness, so it can vary across the cover. The rectangle may couple all the rows to each other and all the columns to each other.

**Claim.** Any such cover requires $`2^{\Omega(t\log q)}`$ witnesses. Logarithms are base two. The asymptotic bound holds for every family of the indicated sizes, uniformly in the filter collection. With eight filter values the single tuple $`h_i=c_i`$ and $`8^t`$ choices of demands and fibre values would suffice. Thus a restriction on the number of values matters even with a single tuple.

## 1. A hard fibre for every filter

Use the Euclidean operator norm $`\|W\|`$ and the nuclear norm $`\|A\|_*`$ (the sum of singular values). For one grid suppress the subscript $i$. For every $`h:D\to[4]`$ we will find $a,d$ and a real $q$ by $q$ matrix $W$ with the following properties. Define $`Z=\{x\in D:h(x)=a\}`$ and $`P=\{x\in Z:c(x)=d\}`$. Then

```math
\begin{aligned}
&\|W\|\le q^{3/4},\quad W=0\ \text{off }Z,\quad
0\le W_x\le1\ \text{on }P,\\[0pt]
&\sum_{x\in P} W_x\ge |D|/256 .
\end{aligned}
```

Entries on competing colours in $`Z\setminus P`$ are unrestricted apart from the norm bound. In particular at least $`|D|/512`$ cells are in $P$ with weight at least $1/512$. Call these marked cells for the chosen filter. No uniform choice of the pair $a,d$ across filters is required.

### If all pairs fail, four predictions suffice

Put $`b=|D|/256`$ and $`B=q^{3/4}`$. Suppose the displayed constraints are infeasible for a pair $a,d$. Then there is a predictor matrix $`A=A_{a,d}`$ satisfying

```math
\|A\|_*\le b/B,\qquad A=0\ \text{on } Z\setminus P,\qquad
|\{x\in P:A_x\le 1\}|\lt b. \qquad (1)
```

Indeed, if $`|P|\lt b`$ take zero. Otherwise the constraints apart from the norm define a nonempty closed convex set disjoint from the compact operator-norm ball. Strict separation gives a nonzero matrix $M$ with

```math
\inf_W \langle M,W\rangle > B\|M\|_*,
```

where $W$ ranges over that closed set and the pairing sums products of corresponding entries. For instance the vector between a closest pair gives a strict separator. The supremum on the ball follows by singular value decomposition, with equality at $B$ times the product of the left and transposed right orthogonal factors of $M$. Freedom on the competing colours forces $M$ to vanish there. If at least $b$ entries on $P$ were at most $`B\|M\|_*/b`$, distributing mass $b$ on them with individual weights at most one and putting zero elsewhere would contradict the strict inequality. Scale $M$ by $`b/(B\|M\|_*)`$ to get (1).

Suppose all 32 pairs fail. Each predictor has nuclear norm at most $`q^{5/4}`$. Truncate its singular value decomposition at $`r=\lceil q^{3/4}\rceil`$ terms. The squared Frobenius loss is at most

```math
\sum_{j>r}\sigma_j^2\le \|A\|_*^2/r\le q^{7/4}.
```

For a fixed net, round each coordinate of the first $r$ left and right singular vectors and each retained singular value to the nearest multiple of $`q^{-6}`$. All numbers have magnitude at most $`q^{5/4}+1`$. This gives $`2^{O(q^{7/4}\log q)}`$ possible approximations even for all 32 predictors together. The additional entrywise error is $`O(rq^{5/4}q^{-6})=o(1)`$ by expanding each rank-one product. Outside $`O(q^{7/4})=o(|D|)`$ cells all 32 approximations have errors less than $1/4$ by the squared loss estimate.

For each cell and each of four possible values $a$, list the unique $d$ whose approximated entry exceeds $1/2$, if unique. The list has size at most four, and is a function of the rounded matrices **alone**. In particular listing does not require $h$. By (1), outside at most $`32b+o(|D|)`$ cells, the correct filter value gives a list entry equal to the colour. The lists are thus right on more than three quarters of $D$ for large $q$.

### Choosing the table once

Choose the colours on $V$ independently and uniformly. Within each grid the cells of $D$ have independent colours by injectivity. For any fixed net lists, each hit has probability at most $1/2$, so the chance of at least three quarters hits is at most $`\exp(-|D|/8)`$ by the bounded independent variables tail bound. A union bound over all net lists and all $t$ grids succeeds since

```math
\log t+O(q^{7/4}\log q)=o(q^{31/16}).
```

Take a table for which no such lists succeed. This proves the signed matrix property simultaneously against **every** filter on every grid. There was no union bound over filters in this step and no independence assumption between grids.

## 2. Many marked coordinates at once

Draw one uniform cell of $`D_i`$ independently for each $i$. For a fixed filter tuple, choose one matrix and pair per coordinate from Section 1. Every coordinate has probability at least $1/512$ of being marked. With probability at least $`1-\exp(-\Omega(t))`$, at least $t/1024$ are marked. This follows again from the independent tail bound. Union over the $`2^{o(t)}`$ tuples. With probability tending to one the sample meets this threshold for **all** tuples, even the one chosen later by a covering witness.

Fix a sound witness and a set $J$ of $`j=\lfloor t/2048\rfloor`$ unpinned coordinates. Bound the probability that the sample is accepted by this witness and marked on $J$ for its tuple. If the witness values $`a_i,d_i`$ on $J$ disagree with the selected pairs, this probability is zero. Otherwise condition on every sampled cell outside $J$. The residual rectangle on $J$ is still a rectangle, possibly empty. If any outside fibre test or pin fails, the event is empty.

On the residual rectangle consider the tensor product $`W_J=\bigotimes_{i\in J}W_i`$. Outside the indicated fibres, including outside the domains, its entry is zero. Inside all fibres, soundness forces all the demanded colours. Thus every entry on this rectangle is nonnegative, even though a competing colour can have an arbitrary signed weight in an individual factor. Each accepted point marked throughout $J$ contributes at least $`512^{-j}`$. Sum the matrix over the rectangle by pairing with its two indicator vectors. Each vector has Euclidean norm at most $`q^{j/2}`$, and operator norms multiply under tensor product by singular value decomposition. The sum is at most $`q^{7j/4}`$. Therefore the conditional probability, and hence also the unconditional probability, is bounded by

```math
\frac{512^j q^{7j/4}}{\prod_{i\in J}|D_i|}
\le (512q^{-3/16})^j.
```

For a sample meeting every tuple's threshold, a covering witness has at least $j$ unpinned marked positions, even after removing its pins. Sum over at most $`2^t`$ choices of $J$ and over all $M$ witnesses. This gives

```math
1-o(1)\le M\,2^t(512q^{-3/16})^{\lfloor t/2048\rfloor}.
```

It follows that $`\log M=\Omega(t\log q)`$. All randomness proved existence or measured finite sets. Witnesses have zero error.

## 3. Verification and comparison

* [Filter.lean](Filter.lean) proves `TwoCopies.rectangle` for integer weights on arbitrary finite lists of points and an arbitrary selected sublist specified by a Boolean predicate. On a sound rectangle it bounds the selected count times the product of lower thresholds by the signed sum. Instantiating the factors requires only that weights vanish outside their fibres and are nonnegative at the demanded colour. For real entries one can multiply each factor by a common positive multiple of 512 and round down, retaining these hypotheses and the scaled selected threshold. Divide the inequality by the scale to the number of factors and take limits in the finite sum. This last passage and the matrix estimates are handwritten. With Lean 4.19.0 run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-copies/Filter.lean` from `lean/`. The reported axioms are `propext` and `Quot.sound`.
* Run `python3 -B filter_check.py` here. It tests all 65,536 four-valued filters on eight distinct colours in a three-by-three grid with one omission. A separate test uses a fibre with three true cells and one signed competitor. It checks all 262,144 rectangles for a two-fold tensor, including a positive product of two wrong cells. Exactly 69,632 rectangles are sound there and the largest true intersection has four entries. These are finite support and sign checks by the author. They do not test the large-grid asymptotics.
* [Sherstov, The Pattern Matrix Method, journal version, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8) uses operator and trace norms to witness bounds for entrywise approximation. See the [SIAM publication](https://doi.org/10.1137/080733644). The spectral pairing and tensor norm facts here are standard. The proposed argument uses a separate one-sided separation in each colour fibre, then counts lists of low-rank predictions without needing to describe the filter. It targets a sound cover with a small collection of arbitrary joint filters. It makes no claim about general algorithms or priority.

On 29 December 2026 UTC I searched the program and historical indexes, the semantic collections, the academic graph and external sources for approximate rank, discrepancy, direct products and rectangle bounds. The historical index was marked stale. For the two Sherstov identifiers the local S2AG slice (10 November 2026) showed 14 and 11 citing matches respectively, possibly overlapping, and no outgoing matches. Crossref-to-arXiv is from July 2026 and the local arXiv update runs through 25 December 2026. The comparison uses the primary text. Missing editions and citations remain coverage gaps.
