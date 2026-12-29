# Two possible requests and free answers across groups

This is the rectangle estimate for the promised comparison. A cell has three bits. We ask for the common bit and **one** of the other two, with the choice fixed separately for each grid. A witness may use two extra bits of joint row-column information per grid. It may also accept a completely wrong answer if both groups contain errors. Nevertheless the witness count must be large when the possible joint tests come from a small collection fixed before the choices.

I use the separation and rounding argument of [the earlier filter lemma](../bit-two-copies/filter.md) at `5ec85498ff1129683dca7d371d44de50a50c6653`. I give the argument here including how the requests and the promise change it. The earlier cover theorem by itself does not give this result.

## 1. Cover problem

Write $`[q]=\{0,\ldots,q-1\}`$ and take $`t,q\to\infty`$ with $`\log t=o(q^{31/16})`$. All logarithms are base two. Fix $t$ domains $`D_i\subseteq[q]^2`$ with $`|D_i|\ge q^{31/16}`$ and injections $`\phi_i:D_i\to V`$ into the same finite set. Images for different $i$ can overlap. For a table $`T:V\to\{0,1\}^3`$, let $`c_i=T\circ\phi_i`$. Define two requests, indexed by a role $`r\in\{0,1\}`$, by

```math
\pi_0(b,u,v)=(b,u),\qquad \pi_1(b,u,v)=(b,v).
```

A filter tuple consists of functions $`h_i:D_i\to[4]`$. The functions may depend arbitrarily on both coordinates of a cell. A collection of tuples is available. Fix a role vector $`\sigma\in\{0,1\}^t`$. For a point $x$ of $`\prod_i D_i`$ the true demands are $`d_i=\pi_{\sigma_i}(c_i(x_i))`$.

Each witness specifies a demand vector of pairs and one tuple from the collection. It fixes at most $t/8192$ cells by index and value (pins). On the remaining cells it specifies a rectangle $`X\times Y`$ on the row and column **vectors**, and a value $`a_i`$ for each remaining filter. It accepts those points with matching pins, vectors in the rectangle and $`h_i(x_i)=a_i`$ on the remaining cells. The rectangle can couple all rows to each other, and all columns to each other.

A **hit** is acceptance with every demand correct. Require every point to have a hit. For each witness forbid acceptance if the set of incorrect coordinates is nonempty and all have the same role. When errors involve **both** roles there is no condition at all.

**Claim.** There exists a table $T$ such that for every collection of size $`2^{o(t)}`$ there exists a fixed $`\sigma`$ for which any such cover has $`2^{\Omega(t\log q)}`$ witnesses. The collection may depend on $T$. The witnesses and their choice of tuple may depend on $`\sigma`$. Its order relative to the **collection** matters. With the collection chosen after $`\sigma`$, one tuple $`h_i=\pi_{\sigma_i}\circ c_i`$ would suffice using all $`4^t`$ demands and their exact filter values on full rectangles.

## 2. Each filter has a difficult request

Fix a grid and drop $i$ in the notation. For every $`h:D\to[4]`$ we seek a role $r$, value $a$, pair $d$ and a real $q$ by $q$ matrix $W$. Write $`Z=\{x\in D:h(x)=a\}`$ and $`P=\{x\in Z:\pi_r(c(x))=d\}`$. Require

```math
\|W\|\le q^{3/4},\qquad W=0\ \text{off } Z,\qquad
0\le W_x\le 1\ \text{on }P,\qquad
\sum_{x\in P} W_x\ge |D|/256. \qquad (1)
```

The norm is the Euclidean operator norm. On $`Z\setminus P`$ the entries can have either sign. At least $`|D|/512`$ cells of $P$ then have weight at least $1/512$. Call these marked for this choice. All share the chosen pair and filter value.

### Making a list without access to the filter

Suppose (1) fails for **every** $(a,r,d)$. There are still just $`4\cdot2\cdot4=32`$ cases, though the two requests have different positive sets. For each case there is a matrix $`A_{a,r,d}`$ satisfying, with $`b=|D|/256`$,

```math
\|A_{a,r,d}\|_*\le b/q^{3/4}, \quad
A_{a,r,d}=0\ \text{on }Z\setminus P, \quad
|\{x\in P:(A_{a,r,d})_x\le 1\}|\lt b.
```

Here $`\|\cdot\|_*`$ is the sum of singular values. To see this, take zero if $`|P|\lt b`$. Otherwise strictly separate the closed convex set of matrices satisfying the entry and mass constraints from the compact operator-norm ball in (1). A separator $M$ can be taken in the direction between closest points, oriented so its pairing on the closed set is strictly larger than $`q^{3/4}\|M\|_*`$. This is the supremum on the ball by singular value decomposition. Freedom on $`Z\setminus P`$ forces the separator there to be zero. If at least $b$ entries in $P$ were at most $`q^{3/4}\|M\|_*/b`$, placing mass $b$ on them with weights at most one and zero elsewhere would contradict separation. Rescale $M$ by $`b/(q^{3/4}\|M\|_*)`$.

Truncate each predictor at $`R=\lceil q^{3/4}\rceil`$ singular values. The squared Frobenius loss is at most $`\|A_{a,r,d}\|_*^2/R\le q^{7/4}`$ by bounding each omitted singular value by $`\|A_{a,r,d}\|_*/R`$. Round each retained singular value and each coordinate of its two unit vectors to multiples of $`q^{-6}`$. The entrywise rounding error is $`O(Rq^{5/4}q^{-6})=o(1)`$ since each singular value is at most $`q^{5/4}`$. Thus outside $`O(q^{7/4})=o(|D|)`$ cells all 32 errors are below $1/4$. There are $`2^{O(q^{7/4}\log q)}`$ possible sets of rounded matrices, since each of $O(qR)$ numbers costs $`O(\log q)`$ bits.

For each cell use **only** the rounded matrices. For each possible $a$ list the triple $c$ for which, for both roles $r$, exactly the test with $`d=\pi_r(c)`$ exceeds $1/2$. Skip that $a$ if there is no such triple. There is at most one triple for each $a$ since the two requests together determine it. The list therefore has at most four entries. Outside the exceptional cells from truncation and at most $32b$ other cells, the choice $a=h(x)$ puts the true triple on the list. Indeed, both requested pairs have their true predictor above threshold, and all competing pair predictors for that $a$ are below threshold. The list succeeds on over three quarters of $D$.

Choose $T$ by independent uniform triples on $V$. Within a grid the cells have independent triples by injectivity. Any fixed lists of size at most four have hit probabilities at most $1/2$, so the chance of three quarters hits is at most $`\exp(-|D|/8)`$ by Hoeffding's inequality. Union over the rounded descriptions and the $t$ grids succeeds since $`\log t+O(q^{7/4}\log q)=o(q^{31/16})`$. Fix a table for which no such lists succeed. This proves (1) against **all** filters on each grid, without counting them or requiring independence between grids.

## 3. Choosing the roles once

Now take any allowed collection. For each tuple and grid choose a solution of (1), in particular a difficult role. With independent fair $`\sigma_i`$, for a fixed tuple at least $t/4$ positions have the difficult role except with probability $`\exp(-\Omega(t))`$. A union bound over the collection gives a single role vector working for all tuples. Fix it.

Sample the $`x_i`$ independently and uniformly in their respective $`D_i`$. For a tuple with $`n\ge t/4`$ role matches, at least $n/1024$ matched coordinates are marked except with probability $`\exp(-\Omega(t))`$, by (1) and the independent tail bound. Again use a union bound. With probability $1-o(1)$ the point meets this estimate simultaneously for every tuple.

For a witness hitting such a point, remove the pins. At least $t/8192$ matched marked positions remain for its tuple. One role holds at least half of these. Take any subset $J$ of $`j=\lfloor t/16384\rfloor`$ of them in that role.

## 4. The signed estimate only on a single role

Fix a witness and a candidate $J$ of unpinned role matches all in one role. Bound the probability that this witness **hits** the sample and that every cell on $J$ is marked. If a selected filter value or demand on $J$ differs from the corresponding choice in (1), the event is empty. Otherwise condition on the sample outside $J$.

If any outside demand is wrong, or any outside pin or required filter value fails, a hit is impossible. In the remaining case freeze those outside cells. The rectangle now gives a rectangle on the $J$ coordinates. On this slice, every accepted point has **all** demands correct. A nonempty error set could only be in the single role of $J$, which the promise forbids the witness to accept. This is the only use of soundness. Starting with an arbitrary accepted point instead of a hit would lose the outside correctness premise.

Sum $`\bigotimes_{i\in J} W_i`$ over the remaining rectangle. Entries outside the required fibres, including outside the $`D_i`$, vanish. On the fibres every factor is nonnegative by the preceding paragraph. Every counted point contributes at least $`512^{-j}`$. The indicator vectors of the two sides have Euclidean norms at most $`q^{j/2}`$ each. Singular value decomposition gives operator norm at most $`q^{3j/4}`$ for the tensor. Consequently the conditional probability is at most

```math
\frac{512^j q^{7j/4}}{\prod_{i\in J}|D_i|}\le (512 q^{-3/16})^j.
```

This holds for every outside choice. Summing over at most $`2^t`$ sets and $M$ witnesses gives

```math
1-o(1)\le M\,2^t(512 q^{-3/16})^{\lfloor t/16384\rfloor}.
```

This proves the claim. The weights, random choices and counting argument are for an exact structural obstruction. They supply no advice or random bits to a projection.

## 5. Verification and comparison

[Roles.lean](Roles.lean) proves that the two requests determine the triple, that at most one triple is listed per filter value, and that a miss implies a threshold error on the actual fibre. It proves the single-role restriction on arbitrary index sets and the arithmetic retaining one common role. From `lean/` use Lean 4.19.0 on `../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-promised-copies/Roles.lean`. The reported axioms are `propext` for `both` and `unique`, `propext`, `Classical.choice` and `Quot.sound` for `miss`, none for `restrict`, and `propext` and `Quot.sound` for `retain`. The [earlier signed sum check](../bit-two-copies/Filter.lean) applies once the slice is sound. The convex separation, estimates, existence arguments and spectral product are handwritten.

Run `python3 -B role_check.py` here. For all 65,536 filters from eight triples to four values, at most 12 of the 16 triple-role pairs can be guessed correctly using the role and the filter value. Exactly 24 filters recover the first request perfectly and 24 recover the second. This tiny list test illustrates the order of choices. It does not establish the norm bound.

The same script checks all 65,536 rectangles on three binary grids with the first two in one role. Each local signed matrix has a negative entry only at $(1,1)$, the incorrect cell. There are 764 rectangles with a hit and no forbidden acceptance. Of these 111 include free errors. On three rectangles the full signed sum is smaller than the number of hits. Restricting to the first two grids after fixing an outside hit removes all such errors. For example take row $111$ and columns $000,111$. The true point contributes one and the free point contributes minus one. The full rectangle sum vanishes. Fixing the last column bit to zero retains the hit alone. These are author checks.

[Sherstov, journal version, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8) uses operator and trace norms in approximation bounds. [Jain and Yao, Theorem 1](https://arxiv.org/pdf/1209.0263#page=2) study a two-way public-coin direct product using smooth rectangle bounds. Here the witnesses are exact and can select joint tests, with unconstrained acceptance across the two error groups. The spectral facts are standard. The proposed addition to [my previous argument](../bit-two-copies/filter.md) is the joint list for two alternative requests and the restriction to a single role after the witness has been chosen.

On 29 December 2026 UTC I checked the program and historical indexes, semantic search, the offline academic graph and external primary statements for promise projections, filtered rectangles and direct products. The historical index was marked stale. The S2AG CS slice is dated 10 November 2026, arXiv metadata runs through 25 December and Crossref-to-arXiv is from July 2026. Local S2AG showed 14 and 11 incoming matches for Sherstov's preprint and [journal DOI](https://doi.org/10.1137/080733644) and five for Jain–Yao. Crossref also showed five for Jain–Yao, with possible overlap. No outgoing matches appeared for these records. The Jain–Yao title search yielded only the preprint identifier. Priority remains open.
