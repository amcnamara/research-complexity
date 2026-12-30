# Routing across scales without another mixed layer

**Improved upper bound for [the intact-row product (1)](tiles.md).** At $`p=m=n`$ there is a deterministic signed graph of $`O(n^{2.6251})`$ physical maxima with arbitrary flag preprocessing, two parallel layers in succession allowed to see both inputs, and affine outputs. The bound holds on the full entrywise unit box of real tables. It uses a rectangular matrix multiplication exponent as specified in §4. With just the square exponent the same construction gives $`O(n^{2.686})`$. No fast algorithm for fractional multiplication is assumed.

The [first construction](tiles.md) repaired each affected square by direct reads, using a different subset to isolate each possible conflict. Here one fixed sparse graph is used repeatedly on the flags. It supplies simultaneous assignments to subsets even as conflicts develop and dissolve. Two changes matter for the count. We send only a bounded portion of each table value to each subset, with **no overlap of different owners at a positive portion**. We also split only the inner index into narrower intervals. Every part of this splitting can be executed at the same mixed depth.

## 1. A continuous assignment to shared sums

Let $`b\ge2`$ and suppose $L$ candidates have real scores $`x_i\in[0,1/2]`$ with at most $`2b`$ positive. We will have $`O(b\log(2L)\log(2b))`$ possible destinations, each candidate connected to $`O(\log(2L)\log(2b))`$ of them. Along each incidence compute a capacity $c$ and a control $d$, both in $`[0,1]`$, continuously from the scores alone. We require the following.

1. Each candidate with $`x_i\gt1/8`$ has at least one capacity equal to one.
2. At any destination at most one incoming control is positive. A positive capacity implies control one for that candidate and zero for all its peers there.

**Fixed graph.** Use a left-regular bipartite graph of degree $`D_0=4\lceil\log_2(2L)\rceil`$ on $L$ left vertices with $`K=1024bD_0`$ right vertices. Require more than $`3D_0 r/4`$ distinct neighbors for every left set of size $`1\le r\le2b`$. Here is the elementary existence argument. For each vertex independently choose a uniform subset of $`D_0`$ neighbors. The probability that a specified set of size $r$ fails is at most

```math
 \binom K{s_0}(s_0/K)^{D_0r}
 \ \le\ (e^3s_0/K)^{D_0r/4}
 \ \le\ 2^{-D_0r},\qquad s_0=3D_0r/4 .
```

Indeed $`s_0/K\le3/2048`$. Summing over at most $`L^r`$ choices for each $r$ gives a total strictly below one. Fix any successful graph as part of the wiring. For such a set more than $`D_0r/2`$ incident edges have a unique endpoint on the right among these edges, by counting the edges at vertices of degree at least two. More than half the left set therefore has a private neighbor in this restriction.

**Simultaneous updates.** Initialize $`x_i^0=x_i`$. For integers $`t=0,\ldots,R-1`$, with $`R=1+\lceil\log_2(2b)\rceil`$, and each edge $`i\sim h`$, compute

```math
 M_{ih}^t=\max(\{x_j^t:j\sim h,\ j\ne i\}\cup\{0\}),\qquad
 x_i^{t+1}=\min\left(x_i^t,\ \min_{h\sim i}M_{ih}^t\right).
```

Every positive vertex with a private neighbor among the current positives drops to zero and a zero stays zero. Hence the positive count more than halves whenever nonzero, giving $`x^R=0`$. There is no test for positivity in the graph. The recurrence uses ordinary maxima and minima.

With $`s(u)=\min(1,[u]_+)`$, create a destination $`(t,h)`$ and set

```math
 v_{ih}^t=16R(x_i^t-M_{ih}^t),\qquad
 c_{ih}^t=s(v_{ih}^t-1),\qquad d_{ih}^t=s(v_{ih}^t). \qquad (7)
```

If $`x_i\gt1/8`$, some decrease exceeds $`1/(8R)`$. The peer maximum attaining that update gives capacity one. A positive control requires a strict lead over all peers, so it is unique at the destination, and a positive capacity forces that control to be one. At a tie for the lead, all corresponding capacities and controls are zero. Both requirements follow. Prefix and suffix maxima on each right neighbor list cost linear size per round, giving $`O(LD_0R)`$ physical maxima for all scores and assignments.

## 2. What a destination receives

Work within one group of $b$ output rows. Each candidate $i$ has a strip $`Z_i`$ of the table of width $w$ in the inner index, hence shape $w$ by the number of output columns. There are two flag-dependent heights $`0\le l_i\le u_i\le1`$. For a scalar $z$ write

```math
 C(z,H)=[z+H]_+-[z-H]_+-H.
```

It suffices to send the increment $`C(Z_i,u_i)-C(Z_i,l_i)`$ entrywise. Assume that $`u_i\gt l_i`$ implies $`x_i\gt1/8`$. List all destinations incident to $i$ in any fixed order. Starting at $`l_i`$, use the heights

```math
 H_{i,0}=l_i,\qquad
 H_{i,k}=\min\left(u_i,l_i+\sum_{s=1}^k c_{i,s}\right).
```

Here $`c_{i,s}`$ denotes the capacity at the listed destination, with the same convention for $`d_{i,s}`$. The final height is $`u_i`$, including the case of zero increment. Prepare these heights from flags only. At the **first mixed layer**, form the clips for each incident height, sharing consecutive endpoints. Along incidence $k$ send the affine difference

```math
 C(Z_i,H_{i,k})-C(Z_i,H_{i,k-1}). \qquad (8)
```

This is zero unless the capacity is positive. A destination receives the sum of these pieces, so at most one piece can be nonzero. That piece has entries in $`[-1,1]`$ because clipping a fixed entry to nested symmetric intervals preserves its sign and increases its magnitude by at most one.

Let $`Q_i`$ be the $`b\times w`$ block of recoded flags from [formula (2)](tiles.md). For each destination also prepare the entrywise sum over its incidences of $`\min(d_{i,k},Q_i)`$, with the scalar control broadcast. This preparation costs one pure maximum per incidence and flag entry. Whenever the received table is nonzero, the prepared operand is exactly the owner's $`Q_i`$. If the received table is zero, it can be arbitrary. Multiplying these two operands at each destination and adding over destinations gives the required products with the increments, by telescoping (8). This holds on any output row where the multiplication at each destination is exact. The masks and heights do not use the table.

## 3. Which intervals are routed

Pad the matrix order with zeros to $`b^2`$ for $b$ of order $`\sqrt n`$, a power of two for now. Apply (2) of [the first construction](tiles.md) before padding. There are $b$ groups of $b$ output rows. Keep each group fixed through every level. In each group start with $b$ inner intervals of length $b$ and halve the intervals repeatedly to singletons. For **every** interval $I$ set

```math
 x(I)=\max_{j\ \mathrm{in\ group},\ a\in I}\min(U_{ja},1-U_{ja}),\qquad
 h(I)=1-s(8x(I)-1).
```

At each level at most $b$ intervals have positive score since each row has at most one fractional $U$. A child has at least its parent's height. Whenever $`h(I)\gt0`$, the entire left block $`Q_I`$ is binary.

* At the top, use one separate destination per interval and clip its strip at $`h(I)`$.
* At every lower level with width $w$, use §2 on all intervals at this level. Set $`l_I=h(\text{parent})`$, $`u_I=h(I)`$ and use the **parent score** $`x(\text{parent})`$ for each child in §1. There are at most $`2b`$ positive scores. If $`u_I\gt l_I`$, the parent height is below one, so its score exceeds $`1/8`$. A nonzero piece can only come from a child with binary left block.
* At the singletons use one additional routing with $`l_I=h(I)`$ and $`u_I=1`$, using the singleton's own score. There are at most $b$ positives. Again an increase implies score above $`1/8`$. Here the owner may have fractional rows. Every intact row still has a binary flag.

All heights and capacities for **all** levels are computed from $B$ alone. At any one entry the clips across these levels telescope from height zero to height one. In particular no routed table is ever used as the input to the clipping at a subsequent level.

Each top or internal destination needs only a binary by real product, with a possible arbitrary left operand when the right operand is zero. Use the count-digit method of [§3](tiles.md) on each padded product, with all digit controls in pure preprocessing and all table reads in the **second mixed layer**. The extra singleton destinations use the one-bit read separately on each output row with real payload $v$ and prepared flag $f$,

```math
 [v+2f-1]_+-[2f-1]_+ .
```

This is exact for every intact row even with arbitrary other flags. It vanishes on $`v=0`$ even if the flag is fractional. All output recombinations are affine. Each intact row receives precisely its sum of the original signed table entries selected by its original bits. This verifies (1) simultaneously, also when several capacity changes and input ties occur at once.

## 4. Total count

Use a fixed base for multiplying $`b_0\times b_0`$ by $`b_0\times b_0^2`$ of real bilinear rank $`r_0`$ with $`\rho=\log_{b_0}r_0\lt3.2502`$. This follows from [Alman et al., v2 §1 Table 1, row 2.00 and §3](https://arxiv.org/pdf/2404.16349v2#page=3) giving $`\omega(1,2,1)\le3.250035`$, cyclic permutation of the matrix multiplication tensor and the asymptotic rank characterization. It is enough to take a sufficiently large fixed base. Alternatively, a square base of exponent below $`2.372`$ and $`b_0`$ column groups gives $`\rho\lt3.372`$. With no advanced exponent one may use $`\rho=1+\log_2 7`$.

To use an arbitrary base, take $b$ the least power of two at least $`\sqrt n`$. For the product at each destination pad again to the least power of $`b_0`$ at least $b$, with output column bound its square. This changes sizes by fixed factors. Tensoring the base and grouping left coefficients by multiplicities works just as for square products. There are at most $`b^2`$ unpadded left entries per product. Accounting for the digit preparation and signed reads gives $`\widetilde O(b^\rho)`$ comparisons per fast destination. Here the tilde suppresses fixed powers of $`\log(2n)`$ only.

| Computation | Physical maxima over all groups, up to these factors |
|---|---|
| Recoding, interval scores, capacities, prefixes and flag operands | $`O(b^4)`$ |
| First-layer clips for all heights | $`O(b^5)`$ |
| Second-layer fast products, including digit preparation | $`O(b^{2+\rho})`$ |
| Extra singleton reads including their flag controls | $`O(b^5)`$ |

Indeed at each width $w$ there are $`b^2/w`$ intervals per group. Each has polylogarithmically many incidences. Each incidence needs at most order $`bw`$ flag entries and $`wb^2`$ real clips. Multiply by $b$ groups and sum across logarithmically many widths. There are only $`\widetilde O(b^2)`$ destinations over all groups and widths. Each extra singleton readout requires $`b\cdot b^2`$ scalar reads. These are counts of actual gates. A first-layer clip is used by many second-layer gates through unrestricted affine wiring and is charged once.

The exponent in $n$ is thus at most $`(2+\rho)/2`$ before the polylogarithms. The strict base bounds leave room for the stated exponents. At $`p=m`$ the [two-copy convex completion](../mf-convex/completion.md) uses two full copies plus quadratic overhead. Thus the improved count also holds for the intermediate convex majorant in the projection. The completion works globally as an upper bound, and locally as equality. It still has no implication of exact support everywhere.

## 5. Verification

[Routing.lean](Routing.lean) verifies the unique-control and full-capacity inequalities, telescoping of the clipped increments, restoration and the magnitude bound. With Lean 4.19, trust zero and warnings fatal the five printed lists each contain only `propext`, `Classical.choice` and `Quot.sound`. Expansion, the global assignment, fast multiplication and total cost are hand proofs.

[routing.py](routing.py) tests a small degree-five graph with a central candidate sharing all neighbors. The set of initial positives can cover every central port, with equal scores, so that this candidate receives no capacity on the first round. The program checks expansion on all 39,472 eligible nonempty sets at lengths 4, 8 and 16. At order 16 it tests multiple levels, signs, partial steps and ties by exact rational arithmetic. It found 261 immediate and 8 delayed positive height increments, including 8 partial and 100 terminal steps, and verified 768 intact output entries. For these routing checks the already isolated binary products use direct scalar reads. The [separate fast-product checks](tiles.py) use the seven-product recursion at base order two. Run `python3 -B routing.py` here.
