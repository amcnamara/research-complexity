# When the same summand moves on singles and pairs

A count stored on $`r=\lceil\log_2(k+1)\rceil`$ bits makes a single translation work on $k$ bits for a signed permutahedron on **all** coordinates. Forcing the projected negative face to be a point in this example requires $`\Omega(\log n)`$ spare bits even with arbitrary linear projections. In contrast, coordinate cubes alone require exponentially many translations at unit raw loss, by the [RED obstruction](../ud-red/pairs.md) at `5896fd2ba19fe985688fe20abaedb658b0a14176`.

Here $`D=D_n=n(n+1)/2`$. Use [the same lift and price conventions](selection.md#1-selection-and-use) and base-two logs.

## The controls

For $`Q=\{0\}`$ the ordinary prices already have maximum one. For an axis box choose one corner with high singles and low pairs. This corner attains the support of the addition for every row, since the ordinary prices are nonnegative on singles and nonpositive on pairs.

For the [moving cube](../../../../../../CONTROL.md#why-this-cannot-settle-the-problem) take the sum of segments from zero to $`(n+1)e_i-\sum_{j=1}^n e_j`$ on singles. This costs at most $2n$ inequalities. The ordinary row for nonempty $A$ has score $`(n+1){\bf1}_{i\in A}-|A|`$ on the endpoint, so precisely the segments with $`i\in A`$ take their nonzero ends. The endpoints are independent since their matrix has eigenvalues $`1,n+1`$ for $`n\ge2`$. For $`k\le n-1`$, reserve one bit $y$ and take all columns with $y=1$. Writing $`t=\sum_{i\in A}x_i`$, use the score

```math
 yt-t(t-1).
```

It uses only pairs and is at most $`2t-t^2\le1`$ on every word, with equality at $y=t=1$. On the columns its slack is $`(1-t)^2`$. Every translation in the moving cube now works. For all three controls the translated columns retain the row optima after any simultaneous tightening on their preimages.

**A separate factor at any scale.** Suppose the positive lift is a product with an extra independent factor for a common addition. Use a single fixed feasible point of this factor in all columns. On tightening, each of its inequalities is tight there. The difference from that point to any other retained feasible point satisfies the homogeneous equations and has nonpositive inequality readings. It is a recession direction of the old factor, killed by its bounded affine image. Thus the extra image is fixed even with unbounded fibers and arbitrary output scaling. Coupling can invalidate this argument. Compare the [coupled example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/result.md) at `98948fca54c44492611951aa68aab0071368596e` and [review of repairs](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) at `35eee18e0d32c7a92fa00fa2791ce2462f291a23`.

## A joint test and the limitation of coordinate cubes

Let $`Q_*`$ be the convex hull of all signed permutations of $`3,7,\ldots,4D-1`$ on all singles and pairs. It admits $`a=O(D\log D)`$ by [Kaibel and Pashkovich, Theorem 5, v1, 16 November 2010](https://arxiv.org/pdf/1011.3597v1#page=9) ([chapter](https://doi.org/10.1007/978-3-642-38189-8_4)), using one sorted nonnegative vector. Equivalently, take a sorting lift for the ordinary permutahedron of $`1,\ldots,D`$, rescale its image to $v$ by multiplying by four and subtracting one, then impose $`-v\le q\le v`$. This is exact since the support first optimizes the signs and then the permutation. See [Goemans, Theorem 3 and the sorting network bound](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([journal](https://doi.org/10.1007/s10107-014-0757-1)). There are $`2^D D!`$ vertices, so counting tight sets in any lift gives the matching order.

By rearrangement, with the indices now running over all $D$ coordinates,

```math
 h_{Q_*}(w)=3\sum_e|w_e|+4\sum_{e\lt f}\max(|w_e|,|w_f|).             \qquad (1)
```

Thus the body is a sum of axis intervals and diamonds $`4\,\mathrm{conv}\{\pm e,\pm f\}`$ on coordinate axes. In particular it adds further summands to RED's pair-only example, including comparisons between singles and pairs. Swapping consecutive levels of two such types at a tie gives an actual edge moving both types.

Here is the unit-loss case of RED's equations (2)–(4). Give each group its own coordinate cube with $`k\ge4`$ free bits, possible complements, and arbitrary fixed values on the rest. Keep all its columns. Any prior exposure retaining these columns has zero coefficient on their internal physical pairs by four-corner differencing. In particular the diamonds comparing two internal pairs still tie. Projections can be handled by pulling prices back and lifting the translation once. For an allowed row, subtract its score at the empty word and divide by its positive scale. Its linear coefficients in logical bits must be the indicators of $A$ by the singleton scores. Its quadratic coefficients must vanish on pairs outside $`\binom A2`$ by the two prescribed levels. On pairs inside, the coefficient is at most $-1$ since the normalized score cannot exceed one. Complementing bits preserves the absolute values of the corresponding physical pair coefficients.

For distinct rows of size $`\lfloor k/2\rfloor`$, choose an internal pair exclusive to each row's clique. Decompose the common translation once. On the corresponding diamond write its component as $`4(z_e,z_f)`$ with $`|z_e|+|z_f|\le1`$. The two normalized support deficits on that component sum to at least

```math
 4(1-|z_e|)+4(1-|z_f|)\ge4 .
```

All other component deficits are nonnegative. Thus unit support loss on the original addition requires at least $`\binom{k}{\lfloor k/2\rfloor}`$ groups. This concerns raw losses. Reoptimizing on a tightened positive lift can change them.

## Store a count instead

Let $n=k+r$ with $`r\ge\lceil\log(k+1)\rceil`$. For primary bits $x$ and auxiliary bits $y$, write $`z=(x,y)`$ and set

```math
 \ell(z)=c\cdot z=\sum_{i=1}^k x_i-\sum_{j=0}^{r-1}2^j y_j,\qquad
 u\cdot p(z)=-H\ell(z)^2+\ell(z)(\beta\cdot z).                       \qquad (2)
```

Reduce bit squares to singles. Take $`H\gt\|\beta\|_1`$. Since a nonzero $`\ell(z)`$ has magnitude at least one, the maximum on all words is zero and the winning words are exactly the unique completions of all $x$. The second term is invisible on the winning face.

Fix $`H\gt0`$ and choose $`\beta`$ generically in the open ball. The $`\beta`$-linear coefficients of the singles prices are $`c_i\beta_i`$, and for each pair they are $`c_i\beta_j+c_j\beta_i`$. All $`c_i`$ are nonzero, so these linear forms have distinct nonempty supports. Avoiding finitely many proper affine hyperplanes gives **all prices nonzero with pairwise distinct absolute values**. Thus $`Q_*`$ has a unique optimizer $q$, as does the pair-only body in its own coordinates. This also works unchanged for any finite sum of signed permutahedra on arbitrary coordinate subsets with arbitrary level spacings and nonnegative sorted levels.

Let $P$ retain the primary singles and pairs. All rows $`Nu+P^\top w_A`$ for one sufficiently large $N$ preserve the price order in absolute value and the signs, hence have common optimizer $q$ on $`Q_*`$. Their score on any word of $`C_n`$ is

```math
 N u\cdot p(z)+2t-t^2\le1 .
```

A completed singleton in $A$ attains one. On every completed column the slack on the sum at $p(z)+q$ is exactly $`(1-t)^2`$. In particular any one preimage per column, shared across all rows, gives zero residual after tightening. Alternatively the common exposed image is exactly $`C_k+Pq`$, forcing $`b\ge(3/2)^k`$ by [C1](selection.md#1-selection-and-use). One may take $`k=n-\lceil\log(n+1)\rceil`$ for large $n$. The cheap addition has an expensive true sum. This improves the retained size in RED's equality-copy repair.

## The order of the loss for a projected point

Suppose a common price $u$ and an affine projection with linear part $P$ give a target face mapping onto $`C_k`$ and a negative face mapping to a point. A sequence of common exposed faces and projections has the same form for this argument. Pull back prices successively, using sufficiently small positive perturbations of earlier prices on the finite vertex sets, and compose the maps.

Every coordinate with zero price contributes a tied interval in (1), so $P$ kills its axis. The target image has dimension $`D_k`$ by the empty word, units and two-bit words. Thus $u$ has at least $`D_k-n`$ nonzero **pair** coefficients. The same inequality holds for the pair-only example because the $n$ singles can contribute at most $n$ to the rank.

Suppose $`k\ge n/2`$ and $n$ is large. Fixing any $`\lfloor n/32\rfloor`$ bits leaves a nonzero pair interaction, since this touches at most $`n^2/32`$ pairs. Changing bits to independent uniform signs preserves nonvanishing of these quadratic coefficients. By [Kwan and Sauermann, Theorem 1.1, v1, 21 December 2023](https://arxiv.org/pdf/2312.13826v1#page=3) ([journal](https://doi.org/10.1112/S0010437X25102789)), a quadratic whose value cannot be determined by fixing $m-1$ signs has every atom of mass at most $`C/\sqrt m`$ for an absolute $C$. Apply this with $`m=1+\lfloor n/32\rfloor`$ to the exposing score. There must be at least one distinct winning word for each projected vertex, so

```math
 2^k\le C\,2^n/\sqrt m,\qquad n-k\ge\tfrac12\log n-O(1).
```

For smaller $k$ the bound is immediate. Compare the [earlier sparse-fixing argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/adaptive-triples/blocker.md) at `f6fb02a8adcb16701b7f505b366956c00a5823b4`. Here the dimension of the projected target forces dense quadratic interaction. This lower bound is only for making the projected negative face a point. It leaves open more general certificates with a moving face or a tightened lift.

## Exact finite checks

Run `python3 -B checks.py` here using Python 3.10 or newer. The [script](checks.py) uses integer arithmetic and rational ranks.

* `simple_controls(5)` checks the box, moving signs and pinned whole-body scores.
* `fiber()` tests a weight-two slice on four bits with two extra banks of four pinned, repeated or complemented bits. Among all 4,096 words there are six winners, projecting onto all two-bit words. Cross-bank readings on symmetric four-by-four forms have rank ten. Mixing them as $`2S_{ij}-S_{i,j-1}+S_{i,(i+1)\bmod4}`$, dropping the middle term at $j=0$, still gives rank ten.
* `grid()` tests the [digit rule](digits.md) on two primary bits, three integer readings and three fixed spaces $`\{[I;B]S[I;B]^\top:S=S^\top\}`$ in stacked matrix notation. These spaces can use just the units digits to realize the readings. The rank test passes simultaneously on 514 of the 729 ternary weight arrays. The rows $`(0,1),(2,2),(1,0)`$ miss a direction of the second space. Changing the final zero to one passes all three tests. All 2,048 words with three bits per reading are checked for the latter array. A failed rank test alone says nothing about necessity.
* `count_prices` checks (2) with explicit integer prices, unique absolute order before and after adding each row to $5u$, the entire set of completions, and 172,432 whole-body row and word scores over $`2\le k\le7`$.

These are small instances testing the mechanisms below the large sufficient thresholds. The general proofs here are by hand, with the cited external theorems used at statement level.
