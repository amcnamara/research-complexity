# One maximum gives full coordinate rank on actual correlation faces

**Failure of a proposed size charge.** In the [parity model](../../../../SPRINT.md) put $`D=n(n+1)/2`$. Take a price as a row, a set of $k$ of the original $D$ coordinates as a column, and normalized volume modulo two of the projected winning face as the entry. For every $`k=2^j\lt n`$ a single physical maximum in a graph of size $`O(n^3)`$ introduces a matrix of rank $`\binom Dk`$ over $`\mathbb F_2`$. On these rows the entire faces, hence all projections including the zeros, are exactly right. Even at **one** common price a different split of the probes gives an exponential identity matrix. The graph misses heavier words. The unrestricted lower bound is **open**.

## What survives the even summand

A test fixes a direction $u$ and an integral linear map $`L:\mathbb R^D\to\mathbb R^k`$ before reading the face. Write $`F_u(X)`$ for all maximizers, including ties. Use volume $`V_k=k!\,\mathrm{vol}_k`$ in the fixed output lattice, zero in dimension below $k$. No re-normalization in the affine lattice of the image. The price can be real. Every nonempty face of a lattice polytope has an integral exposing price, and a common refinement of finitely many such fans has the same property.

Take as premise the [lattice form](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically) $`P=C_n+2Q`$ for arbitrary nonempty lattice $Q$, with no charge or complexity hypothesis on $Q$. Put $`A=L F_u(C_n)`$, $`B=L F_u(Q)`$. Maximization distributes over Minkowski sums, so the actual projected face is $`A+2B`$. In *every* positive dimension,

```math
 V_k(A+2B)=\sum_{t=0}^k \binom kt 2^t
   M_k(A[k-t],B[t])\equiv V_k(A)\pmod 2 .
```

Here $`M_k`$ is the symmetric mixed volume normalized to $`V_k`$ on the diagonal. Brackets denote repetition. Integrality holds for all lattice arguments, including points and lower-dimensional images. Thus all terms with $`t\ge1`$ vanish modulo two. In particular rank loss in $A$ gives an even result even if the sum recovers all $k$ dimensions. For complementary standard simplices of dimensions $p$ and $`q=k-p\gt0`$ the product has volume $`\binom kp 2^q`$. It can be positive when the two pure terms both vanish.

For $`k=2^j`$, $`(1+z)^k=1+z^k`$ in characteristic two. The intermediate binomial coefficients are even, so on each fixed probe an ordinary sum gate takes the XOR of the child bits. At a strict maximum the winner passes through. At a tie the face is the hull of the two exposed faces. Its projected volume can be odd when both inputs have zero volume. The graph uses integer values throughout. These bit identities concern observations only.

**Prior input.** [Averkov, Hojny and Merkert, ICLR 2025, Theorem 5 and (1), pp. 4–5](https://proceedings.iclr.cc/paper_files/paper/2025/file/a961dea42c23c3c0d01b79918701fb6e-Paper-Conference.pdf#page=5) state the normalized mixed-volume facts. Their [Proposition 11](https://proceedings.iclr.cc/paper_files/paper/2025/file/a961dea42c23c3c0d01b79918701fb6e-Paper-Conference.pdf#page=7) already gives additivity modulo a prime in prime-power dimension. The displayed expansion applies that background directly.

## Which faces force the responses?

Let $`n\ge4`$. Use one facet for each label $i$. For a binary word $x$ at Hamming distance $d$ from the singleton word $`\{i\}`$, give it score

```math
 -\frac{(d-1)(d-2)}2
 =-x_i+\sum_{a\ne i} x_i x_a
     -\sum_{a\lt b,\ a,b\ne i} x_a x_b .
```

The facet $`H_i`$ consists of the hull of zero and the following $`D-1`$ nonzero correlation vertices, written by their support sets.

* $`\{a\}`$ for $`a\ne i`$.
* $`\{i,a\}`$ for $`a\ne i`$.
* $`\{i,a,b\}`$ for distinct $a,b$ different from $i$.

Deleting single coordinate $i$ makes the matrix of these columns unit triangular in the order above, using the nonincident pair $`ab`$ for the last pivot. This proves the facet and simplex assertions and saturation in its lattice. For any $`1\le k\le D-1`$ select zero and any $k$ of the nonzero vertices. They form an exposed $k$-simplex. Indeed assign zero to the chosen vertices and $-1$ to the other nonzero facet vertices by integral interpolation in that triangular matrix. Add a sufficiently large positive integer multiple of the displayed score to exclude all outsiders. Use **all** prices exposing precisely these selections, over all $i$.

## Cost and location in the graph

The test object is the subpolytope $`B_3`$ on words of weight at most three. It uses at most six coordinates per nonzero vertex. With $`m=\sum_{t=1}^3\binom nt`$ such vertices, a hull description by the allowed gates costs at most $`5m`$ additions and $m$ binary maxima. Reserve its last maximum for the origin versus the hull of all nonzero vertices. This is one fixed graph across every price and projection. Whenever the target face lies in $`B_3`$ it agrees exactly, by containment in $`C_n`$. This includes the whole relative interior of each specified cone and all small perturbations leaving outsiders strictly below the winners.

On every selected row the last maximum ties. The nonzero side exposes only $k$ points, so its dimension is $`k-1`$. Any reached subgate of its hull tree sees a subset of those winners. The sums building individual atoms have point faces. Thus **all earlier reached gates have zero response in dimension $k$**, for every projection. The last maximum alone accounts for the row. At the price one on just four singleton coordinates and zero elsewhere the true value is $4$ and the test object gives $3$.

## Exact rank

Write $`R_{n,k}`$ for the matrix on these selected rows and the $`\binom Dk`$ coordinate projections, ignoring duplicate rows. Then

```math
 \mathrm{rank}_{\mathbb F_2} R_{n,k}
 = \binom Dk-\binom{D-n}{k-n},
```

where a negative lower index gives zero. This identity for the test object and $`C_n`$ holds even without the power-of-two condition.

Indeed the response of each selected simplex is precisely the list of maximal minors of its nonzero columns modulo two. Absolute values do not affect parity. They are the coordinates of the exterior product of those $k$ vectors. For fixed $i$ they span the $k$th exterior power of the hyperplane with equation $`z_i+\sum_{a\lt b}z_{ab}=0`$, since the columns are a basis there even modulo two. Use **one common basis** consisting of the $n$ single axes and

```math
 b_{ab}=e_{ab}+\sum_{\ell=1}^n e_\ell
 \qquad (a\lt b).
```

This hyperplane is exactly the span of that basis with single axis $i$ missing. Across all $i$ the resulting wedge basis elements are exactly those omitting at least one single axis. Counting gives the formula. Equivalently, every alternating form vanishing on the actual rows vanishes on all tuples of basis vectors missing such an axis, by expansion in that facet's rays. A repeated ray contributes zero. For # One maximum gives full coordinate rank on actual correlation faces

**Failure of a proposed size charge.** In the [parity model](../../../../SPRINT.md) put $`D=n(n+1)/2`$. Take a price as a row, a set of $k$ of the original $D$ coordinates as a column, and normalized volume modulo two of the projected winning face as the entry. For every $`k=2^j\lt n`$ a single physical maximum in a graph of size $`O(n^3)`$ introduces a matrix of rank $`\binom Dk`$ over $`\mathbb F_2`$. On these rows the entire faces, hence all projections including the zeros, are exactly right. Even at **one** common price a different split of the probes gives an exponential identity matrix. The graph misses heavier words. The unrestricted lower bound is **open**.

## What survives the even summand

A test fixes a direction $u$ and an integral linear map $`L:\mathbb R^D\to\mathbb R^k`$ before reading the face. Write $`F_u(X)`$ for all maximizers, including ties. Use volume $`V_k=k!\,\mathrm{vol}_k`$ in the fixed output lattice, zero in dimension below $k$. No re-normalization in the affine lattice of the image. The price can be real. Every nonempty face of a lattice polytope has an integral exposing price, and a common refinement of finitely many such fans has the same property.

Take as premise the [lattice form](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically) $`P=C_n+2Q`$ for arbitrary nonempty lattice $Q$, with no charge or complexity hypothesis on $Q$. Put $`A=L F_u(C_n)`$, $`B=L F_u(Q)`$. Maximization distributes over Minkowski sums, so the actual projected face is $`A+2B`$. In *every* positive dimension,

```math
 V_k(A+2B)=\sum_{t=0}^k \binom kt 2^t
   M_k(A[k-t],B[t])\equiv V_k(A)\pmod 2 .
```

Here $`M_k`$ is the symmetric mixed volume normalized to $`V_k`$ on the diagonal. Brackets denote repetition. Integrality holds for all lattice arguments, including points and lower-dimensional images. Thus all terms with $`t\ge1`$ vanish modulo two. In particular rank loss in $A$ gives an even result even if the sum recovers all $k$ dimensions. For complementary standard simplices of dimensions $p$ and $`q=k-p\gt0`$ the product has volume $`\binom kp 2^q`$. It can be positive when the two pure terms both vanish.

For $`k=2^j`$, $`(1+z)^k=1+z^k`$ in characteristic two. The intermediate binomial coefficients are even, so on each fixed probe an ordinary sum gate takes the XOR of the child bits. At a strict maximum the winner passes through. At a tie the face is the hull of the two exposed faces. Its projected volume can be odd when both inputs have zero volume. The graph uses integer values throughout. These bit identities concern observations only.

**Prior input.** [Averkov, Hojny and Merkert, ICLR 2025, Theorem 5 and (1), pp. 4–5](https://proceedings.iclr.cc/paper_files/paper/2025/file/a961dea42c23c3c0d01b79918701fb6e-Paper-Conference.pdf#page=5) state the normalized mixed-volume facts. Their [Proposition 11](https://proceedings.iclr.cc/paper_files/paper/2025/file/a961dea42c23c3c0d01b79918701fb6e-Paper-Conference.pdf#page=7) already gives additivity modulo a prime in prime-power dimension. The displayed expansion applies that background directly.

## Which faces force the responses?

Let $`n\ge4`$. Use one facet for each label $i$. For a binary word $x$ at Hamming distance $d$ from the singleton word $`\{i\}`$, give it score

```math
 -\frac{(d-1)(d-2)}2
 =-x_i+\sum_{a\ne i} x_i x_a
     -\sum_{a\lt b,\ a,b\ne i} x_a x_b .
```

The facet $`H_i`$ consists of the hull of zero and the following $`D-1`$ nonzero correlation vertices, written by their support sets.

* $`\{a\}`$ for $`a\ne i`$.
* $`\{i,a\}`$ for $`a\ne i`$.
* $`\{i,a,b\}`$ for distinct $a,b$ different from $i$.

Deleting single coordinate $i$ makes the matrix of these columns unit triangular in the order above, using the nonincident pair $`ab`$ for the last pivot. This proves the facet and simplex assertions and saturation in its lattice. For any $`1\le k\le D-1`$ select zero and any $k$ of the nonzero vertices. They form an exposed $k$-simplex. Indeed assign zero to the chosen vertices and $-1$ to the other nonzero facet vertices by integral interpolation in that triangular matrix. Add a sufficiently large positive integer multiple of the displayed score to exclude all outsiders. Use **all** prices exposing precisely these selections, over all $i$.

## Cost and location in the graph

The test object is the subpolytope $`B_3`$ on words of weight at most three. It uses at most six coordinates per nonzero vertex. With $`m=\sum_{t=1}^3\binom nt`$ such vertices, a hull description by the allowed gates costs at most $`5m`$ additions and $m$ binary maxima. Reserve its last maximum for the origin versus the hull of all nonzero vertices. This is one fixed graph across every price and projection. Whenever the target face lies in $`B_3`$ it agrees exactly, by containment in $`C_n`$. This includes the whole relative interior of each specified cone and all small perturbations leaving outsiders strictly below the winners.

On every selected row the last maximum ties. The nonzero side exposes only $k$ points, so its dimension is $`k-1`$. Any reached subgate of its hull tree sees a subset of those winners. The sums building individual atoms have point faces. Thus **all earlier reached gates have zero response in dimension $k$**, for every projection. The last maximum alone accounts for the row. At the price one on just four singleton coordinates and zero elsewhere the true value is $4$ and the test object gives $3$.

## Exact rank

Write $`R_{n,k}`$ for the matrix on these selected rows and the $`\binom Dk`$ coordinate projections, ignoring duplicate rows. Then

```math
 \mathrm{rank}_{\mathbb F_2} R_{n,k}
 = \binom Dk-\binom{D-n}{k-n},
```

where a negative lower index gives zero. This identity for the test object and $`C_n`$ holds even without the power-of-two condition.

Indeed the response of each selected simplex is precisely the list of maximal minors of its nonzero columns modulo two. Absolute values do not affect parity. They are the coordinates of the exterior product of those $k$ vectors. For fixed $i$ they span the $k$th exterior power of the hyperplane with equation $`z_i+\sum_{a\lt b}z_{ab}=0`$, since the columns are a basis there even modulo two. Use **one common basis** consisting of the $n$ single axes and

```math
 b_{ab}=e_{ab}+\sum_{\ell=1}^n e_\ell
 \qquad (a\lt b).
```

This hyperplane is exactly the span of that basis with single axis $i$ missing. Across all $i$ the resulting wedge basis elements are exactly those omitting at least one single axis. Counting gives the formula. Equivalently, every alternating form vanishing on the actual rows vanishes on all tuples of basis vectors missing such an axis, by expansion in that facet's rays. A repeated ray contributes zero. k\lt n`$ this forces the form to vanish identically.

Taking the largest power of two strictly below $n$ gives at least $`(D/k)^k=2^{\Omega(n\log n)}`$ independent rows. At powers of two between $`D/4`$ and $`D/2`$, the missing fraction is at most $`(k/D)^n\le2^{-n}`$, by sampling $n$ distinct axes without replacement. Thus for these larger $k$ the rank is $`2^{\Omega(D)}`$.

**No addition across prices is needed for a second failure.** For even $`k\lt n`$ choose a set $T$ of $k$ labels other than $i$ and the simplex with zero and all $`\{i,t\}`$ for $`t\in T`$. Keep one exposing price fixed. For any two subsets $`A,B\subset T`$ of size $`k/2`$ project to the single coordinates in $A$ and the pair coordinates $`it`$ for $`t\in T\setminus B`$. These are $k$ distinct coordinates. On these vertices each axis reads one unit row. The projected volume is one exactly when $`A=B`$, zero otherwise. This matrix indexed by the two blocks of a projection has rank $`\binom{k}{k/2}`$ at the same single root and the same price. This is a different matrix from the price-by-projection matrix.

## First unpaid implication beyond depth

[Haase, Hertrich and Loho, ICLR 2023, Propositions 12 and 14 and Theorem 16](https://arxiv.org/pdf/2302.12553v1#page=9) give the integral depth obstruction. At maximum depth $h$, starting with lattice points, every face of dimension at least $`2^h`$ has even normalized volume in its lattice. Sums preserve that class and a binary hull increases the depth allowance by one. One can first expose at any fixed price and then project. Strict choices can be deleted, ties remain hulls, sums remain sums, and the leaves remain integral. Thus an odd response forces $`k\lt 2^h`$ without a width restriction. Applying the even-summand calculation at $`k=D-1`$ to the entire projected $`H_i`$ gives $`h\ge\lceil\log_2 D\rceil`$. The test object itself permits $`1+\lceil\log_2 m\rceil`$ layers of maxima by balancing the nonzero side.

A proposed next step would assign each row with nonzero profile to its first reached nonzero gate in a topological order. Follow both sum inputs and all winning maximum inputs. By additivity and inheritance such a gate must be a tied maximum. A bound of $`2^{(\log_2(s+2))^{O(1)}}`$ on the rank assigned per gate in a graph of size $s$ would suffice by subadditivity of rank over row partitions. **Retire this step.** The same cheap root takes every selected row. Even with global validity imposed, given any valid output, add two separately parenthesized copies of $`B_3`$ by sums. This adds $`O(n^3)`$ cost and an even support. Order the first copy before the old graph. Its root is first reached with nonzero response on all these rows, and has a single path to the output. Its contributions can cancel with the second copy. Thus a bound for this rule on globally valid graphs would already bound the size of the original graph, while measuring a dispensable gate. This is a conditional padding argument. It does not exhibit a cheap valid graph.

A successful replacement must use what the same graph does **outside** those cones or charge surviving contributions after cancellations. For example, a bound on the rank of an uncancelled decomposition using only **more** rows with the same coordinate columns cannot distinguish the raw ranks at $`k\lt n`$, since the column dimension is already exhausted. This does not preclude exploiting the dependence of each individual response on the price.

## Controls and attribution

* The [brief](../../../../SPRINT.md) adds $`\sum_a\max(0,w_a,2w_a)`$. Its polytope is twice the coordinate box. Even on tied faces it changes no volume parity. It defeats term pruning without supplying new indispensable responses.
* For $`\max(w_1,\sum_{a=2}^D\max(0,w_a))`$, vary the strict signs on the right and set $`w_1`$ to that sum. The root's segment vector modulo two is $`e_1+\sum_{a:w_a\gt0,\ a\ge2}e_a`$. These give $`2^{D-1}`$ distinct rows of rank only $D$. The translated simplex example retains the location requirement and gives exponentially large **rank**.
* For perfect matching on $`K_{m,m}`$, [Hertrich and Stargalla, v2, 19 October 2026, Theorem 1.1](https://arxiv.org/pdf/2607.11540v2#page=16) concern exact positive support. [Kolman, Koreček and Tiwary, v1, 13 December 2026, Corollary 1.3](https://arxiv.org/pdf/2612.21167v1#page=4) give polynomial signed circuit size for the same support. Subject to this external preprint and the [given pair conversion](../../../../TRANSFER.md#1-the-two-algorithmic-implications), all its parity responses coexist at polynomial cost. Neither external claim is needed in the rank proof.
* The weight-one/two simplex and its comparison tree are already in [scalar-records, “A sharp test on a face”](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md#a-sharp-test-on-a-face-of-the-same-family) at `c691460ccd4b460f8770211cf61912e67aab2ca0`, path `programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md`. Here the $n$ bit flips give overlapping simplices through a common apex. The rank formula, one-price block and padding argument are author deductions. **Priority open.** No independent check is claimed.

## Verification

[Exact replay](replay.py) checks the normal identities at all binary points in the indicated small cases, unimodularity, mixed-volume examples, all the indicated maximal-minor ranks and the one-price identity. At $`n=3,4,5`$, in increasing powers of two through $`\min(8,D-1)`$, the ranks are respectively $`(6,15,12)`$, $`(10,45,209,30)`$ and $`(15,105,1365,6315)`$. The first is a small boundary check where the subpolytope is the whole target. The one-price matrices have orders $`2,6,70`$.

[Lean](Responses.lean) checks the even tail once the integral coefficients are supplied and the dual multilinear implication from vanishing on distinct rays to vanishing on every missing-axis tuple, hence every alternating form for $`k\lt n`$. The basis and local expansions are inputs. The geometry, mixed-volume theorem, exterior-coordinate identification, enumeration and gate accounting are on paper. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` report only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Responses.lean")
node graph/github_math.cjs "$d/volume.md"
```
