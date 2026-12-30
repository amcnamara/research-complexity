# Which prices, which directions and which representation

RED · Counterexamples for [the aligned row test](../../reports/2026-12-30-015116-rows.md) · [Replay](controls.py)

Use [the mixed dictionary](rows.md#claim), with $q$ singles and products in total, and the [plane lemma](planes.md) with $`M=2^p`$. Here are two additions that do **not** need a rule for allocating paths. Both work for arbitrary physical layouts, for every $n$ admitted by the supervisor's label bound. The first gets all directions at bounded integral prices. The second gets all nonroot products at all prices exposing the copies. [The main construction](rows.md) gets both the singles and the products throughout each exposing cone for specified allocation rules.

## A short list for every printed price

Let $`\ell`$ be the sum of all exits and incident pairs of one fixed row, so $`\ell=1`$ on the mixed hull $P$. Choose a unit vector $`e_r`$ for one exit on that row. The vectors

```math
b_i=e_i-\ell(e_i)e_r,\quad i\ne r,
```

are a basis of $`\ker\ell`$. Fix $B=3(q+1)+1$, the bound for the supervisor's printed normals. List all vectors $`x b_i+y b_j`$ with distinct basis indices and integers of magnitude at most $2B$. Include also every raw contrast $`v=E_{ab}-Y_{a\alpha}-Y_{b\beta}`$, which lies in the same kernel. Fix a polygon $H(g,h)$ on each independent pair from this combined list. Add them all and the box of coefficients $[-(B+1),B+1]$ on the basis. Call this base $K$. Take the pyramid with apex $`e_r`$. It has [the same indecomposability proof](rows.md#an-indecomposable-addition).

For **any** integral $u$ of radius $B$ nonconstant on $P$, put $`a_i=u b_i`$. These integers have magnitude at most $2B$. Some $`a_j`$ is nonzero. The box alone scores at least $B+1$, while the apex scores at most $B$ and all polygons contain zero. Moreover

```math
a_j b_i-a_i b_j,\qquad i\ne j,r,
```

form a listed basis of $`\ker\ell\cap\ker u`$. Independence follows by inspecting coordinates outside $j,r$. Their number is $D-2$. Every pair gives an entire polygon on the exposed base. Consequently **the whole intersection** survives shallow removal, even after a readout of rank at least two on the intersection and further additions. It contains the direction space of every target face exposed by $u$. This argument does not use the number of layouts or even the number of faces.

The list length is $`O(D^2 B^2)`$, since the $`O(m^4)`$ raw contrasts also fit this bound. It costs $`O(D^4B^4(p+1))`$ inequalities and sparse wires, using the folded polygons, one box and one outer mass for the pyramid. Data take $`O(p+\log(2m))`$ bits per entry with indices. Generation is deterministic. All coordinates at vertices are integral and bounded by a polynomial in $m,M$.

**A falsifying price.** Start at any printed exposing price and put $`\lambda=h_K(u)-u e_r+1`$. At $`u+\lambda\ell`$ the target face is unchanged, while the addition exposes the apex alone. This uses only $`O(p+\log(2m))`$ bits. Thus even a change of representative of a score modulo a row equation can defeat the test. The obstruction concerns objective representatives before taking any quotient.

## The entire dense contrast test at every exposing price

Now let $`\ell`$ be the sum of the physical bit coordinates and let $e$ be the first physical bit unit. In its kernel list all raw contrasts $v$, all port product units $Z$, and every $Z+v$. As before install a polygon on each independent pair. Add the image of $`[-3,3]^D`$ by $`z\mapsto z-\ell(z)e`$ and take the pyramid with this sum as base and $e$ as apex.

Given **any** real price $u$ exposing exactly one of the copies, let $g$ be the change of record from the zero free word to a singleton. Then $u g=0$, $`\ell(g)=a`$ and the coordinates of $g$ have magnitude at most one. Thus $e-g/a$ lies in the kernel and in the open box before mapping, has price $u e$ and maps to itself. Since $u$ cannot be proportional to $`\ell`$, it varies on the kernel. The box image therefore strictly beats the apex.

For each nonroot edge, the corresponding column is $Z$ or $Z+v$ by [the switch calculation](../../reports/2026-12-30-015116-rows.md#independently-changing-the-embedding-of-every-monomial). This uses the fact that the only other nonlinear dependence on those two free bits is the external pair and its exits. All these columns have zero price and different reader coordinates. Thus the whole $`\binom n2`$-space survives simultaneously with the same removal and readout guarantees. Toggling a single nonroot switch and taking the sum of the aligned intersections recovers every raw contrast. This already passes the supervisor's dense row conclusion.

The failure on the singles is exact. Every exposed base direction belongs to the kernel, but any singleton change has nonzero bit sum. Hence the intersection with the target directions misses at least one dimension. The list has $`O(m^5)`$ entries with at most four nonzeros each. Its indecomposable pyramid costs $`O(m^{10}(p+1))`$ inequalities and sparse wires. Computing the bit sum once suffices for the box. Precision, uniformity and the integer vertex bound are as above.

Both constructions permit a signed score of $b$ bits per coordinate to be substituted with work linear in the sparse wiring using $`O(b+p+\log(2m))`$-bit intermediate coefficients. This counts no optimization procedure. At $p=m$ the supports require maximum depth $`\Omega(m/\log(2m))`$ for polynomial comparison budgets by the plane lemma. One may add the constructions together or to [the main one](rows.md) and use the relevant planes on each test. A sum of the constructions has no claim to indecomposability.

## Matching on exactly the same scores

Here are two different matching tests. Each works on every signed score in the original $D$ coordinates. Both allow all ties.

**The same exposing prices and all $q$ directions.** For each copy let $`z_0`$ and $`z_1,\ldots,z_q`$ be its zero and other spanning low-weight records from [the row construction](rows.md#only-a-few-configurations-are-needed-per-copy). Take $q$ disjoint four-cycles. A perfect matching chooses either of two pairings in each cycle, indicated by $`\xi_i=0,1`$. Read out

```math
z_0+q^{-1}\sum_{i=1}^q \xi_i(z_i-z_0).
```

The graph is fixed. The **readout depends on the copy** but is set before the score. Its image $A$ lies inside the copy because each output averages $q$ records from it. At every price exposing the copy all $`2^q`$ choices tie, and $L(A)$ is the whole space of that copy. On arbitrary prices $w$, the exact support is $`q^{-1}\sum_i\max(w z_0,w z_i)`$. Use the corresponding two values as weights on one edge of each pairing and zero on the rest. The graph has $4q$ vertices and edges, the ordinary box lift has $2q$ inequalities, and the readout uses $O(qm)$ entries since each record has $O(m)$ ones. Clearing the common denominator needs $`O(b+\log(2m))`$ bits on $b$-bit integer scores. The graph and the records follow from the stated pairings and the chosen words.

Use the same supplied $Q$ as in [the main result](rows.md), with its allowed layouts. For **every** copy the pair $A+Q,Q$ thus exhibits the simultaneous residual inclusion at the very same exposing prices. Its ordinary lifts cost the price of $Q$ plus the box for the positive term, and the price of $Q$ for the negative one. Both supports satisfy the depth obstruction, even at unit error on the indicated integer box. Nothing requires computing any target score to construct $A$.

**One fixed row matching readout.** Take $q+1$ disjoint row pairs with prescribed fallback exits, each choosing its pair or those two exits, other rows fixed at exits, bits and products zero. This also has a four-cycle per binary choice, now read directly as the row indicators. On each pair the maximizing comparison is the signed edge price against the sum of its exit prices. At $`u=-E_*`$ on the last pair, the other $q$ choices tie and provide $q$ independent raw contrasts. Both pyramids in this note contain their planes on the exposed base. Indeed the box has positive support and each apex scores zero. Even projection to the pair coordinates alone retains the directions.

For a direct integer check, order the first two contrasts $`v_1,v_2`$ in their polygon. Use prices $`6j E_1-3 E_2`$ for $`0\le j\le M`$. The respective apex again scores zero, the box scores positively and the plane gives $`3j^2`$ plus the other convex contributions. The matching contribution is $6j$. Each supplied support needs at least $1+M/2$ line pieces at unit error by [the curvature test](planes.md#support-and-cost-controls). Subtracting the whole common support leaves just the matching.

## What cancellation preserves

In either matching control, deleting the known factor from the explicit sum recovers the small box and a point. The remaining support has maximum depth one with $q$ or $q+1$ binary comparisons on all real prices. On a tie the same maximizing common point may be used in both outputs, giving every winning matching. Arbitrary unrelated choices of common maximizers need not subtract to a valid witness. This control extends [the single segment comparison](../deep-summand/depth.md) to many simultaneous directions.

Indecomposability and the line test prevent explaining away the supplied addition by exact shallow pieces. They do not prevent wholesale deletion. For a hypothetical small lift of $P+Q$ the identity after deletion has positive body $P$. There is no supplied product lift from which to discard variables, and the argument gives no bound on the price of that change.

An invertible linear change of output with the transpose on prices transports faces, exact supports and the comparison count. Its wiring and coefficients must be added when charged. A noninjective map is covered on a protected space of image rank at least two. Projection to one dimension can turn every polygon into a segment and make the support shallow. Finite integer tests also depend on the chosen coordinates. A general real change of basis need not preserve the integer grid.

## Replay

Run `python3 -B controls.py` here. The test checks 3,120 bounded prices and one change of row representative on a small complete menu of 6,096 planes. It checks the printed objective, row incidences, equal low-weight scores, the bit-box comparison, and all 6,144 matching choices across 66 example boxes with additional signed prices. It also tests the exact line contribution and deletion on eight folded sizes. These finite checks do not establish any universal lift or depth statement.
