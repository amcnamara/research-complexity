# Exponential real mass for alternating rectangles

**Candidate theorem for independent review.** On $n$ by $n$ Boolean matrices take $`n^2`$ independent cell bits. For any exact signed identity equal to one on the entire cube use only indicators of subcubes requiring at least one of the following patterns, with arbitrary additional literals of either polarity.

* A row of ones.
* A column of zeros.
* Either alternating pattern on two rows and two columns.

Count the sum of the absolute values of the real coefficients $`c_W`$ after merging equal consistent terms. Allow arbitrary precision, support and degree. Write $`\mathcal R`$ for the terms fixing at least one all-one row. For $`1\le m\le n/5`$ we have
```math
\boxed{\displaystyle
\sum_{W\in\mathcal R}|c_W|\ge
  \left(\frac{n}{80m}\right)^m,\qquad
\#\{W\in\mathcal R:c_W\ne0\}\ge
  \left(\frac{n}{5m}\right)^m .}
\qquad (12)
```
One row term has degree at least $2n-1$. The same conclusions hold separately for terms fixing a zero column. In particular $`m=\lfloor n/160\rfloor`$ for $`n\ge160`$ gives real mass at least $`2^{\lfloor n/160\rfloor}`$. This proof uses equality only on matrices **without** an alternating rectangle.

The [earlier upper construction](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333` has integer mass $`O(n^4 2^n)`$ at degree at most $`n^2`$. Hence the four minima of real and integer mass and support are all $`2^{\Theta(n)}`$. Even allowing both polarities in refinements, no quasipolynomial balancing construction exists. There is no rounding premise.

The argument below is self-contained. It improves [the square-root exponent in (6)](bounds.md) at `0bbf622d34a4266156360d669c6c280c395a7553` by a different signed functional. The ordered-word argument motivated the test of perfect matching, but is unnecessary for (12). The key is to control all differences of the matching indicator with **arbitrary edges fixed present and arbitrary other edges fixed absent**.

## A functional on all cell products

For a block of side $m$ let $P$ be a set of cells, regarded as edges between the row and column vertices. Let $H(P)$ be one if this edge set contains a perfect matching and zero otherwise. On the positive multilinear basis of all functions of the block put
```math
T(x_P)=H(P),\qquad x_P=\prod_{e\in P}x_e .
\qquad (13)
```
This specifies a single signed functional by linearity. For a subcube with positive set $P$ and negative set $N$ disjoint, the response is
```math
D(P,N)=\sum_{B\subseteq N}(-1)^{|B|}H(P\cup B).
\qquad (14)
```
In particular it vanishes unless $`P\cup N`$ contains a perfect matching.

**Support.** Suppose two positive diagonal entries of a rectangle belong to $P$, and its two other entries $e,g$ belong to $N$. Fix any choice of other optional edges and call the resulting positive set $A$. If $H(A)=1$, the two-edge difference vanishes. Otherwise a perfect matching in $A+e+g$ cannot use both new edges, since they could be exchanged for the two old diagonals. Nor can $A+e$ and $A+g$ both have perfect matchings. Indeed take a row subset $U$ with fewer than $`|U|`$ neighbors in $A$. Each successful new edge must go from $U$ to a column outside those neighbors. If both did, the old diagonals would cross the same cut, a contradiction. Thus
```math
H(A)-H(A+e)-H(A+g)+H(A+e+g)=0.
```
The deficient set used here follows by starting alternating paths at the unmatched rows of a maximum matching. Every reachable column is matched, and its partner is reachable, while the unmatched starting rows are extra. All neighbors of the reachable rows are reachable columns. This also gives the matching criterion used below.

Consequently (14) vanishes on every alternating rectangle refinement. Applying this to matrix atoms shows that $T$ is supported on matrices free of alternating rectangles. These are precisely the ordered inputs. Indeed the row neighborhoods of ones are nested by inclusion, since an incomparable pair would give an alternating rectangle. Order columns so these neighborhoods are prefixes, and insert each row after its prefix. The later vertex wins each comparison. Conversely, an order gives nested prefixes.

**Normalization.** Write $f$ for the indicator of at least one all-one row. In the inclusion-exclusion expansion of $f$ only the intersection of **all** $m$ rows has positive edge set containing a perfect matching. Thus
```math
T(f)=(-1)^{m+1}.
\qquad (15)
```
In particular $T$ itself has total mass zero. For a mass-one test use $`g\mapsto(-1)^{m+1}T(fg)`$. On row terms the factor $f$ can be dropped. It makes every zero-column term vanish. The support argument accounts for the remaining violations.

On a full square take $m=n$. In the identity some row term must have nonzero response, hence a perfect matching of fixed cells. Besides its full row that term touches the other $n-1$ rows. This proves the degree assertion.

## The mixed coefficient lemma

For **all** disjoint positive and negative edge sets,
```math
|D(P,N)|\le 16^m.
\qquad (16)
```
The argument counts relatively open cells of a polyhedral partition. It does not expand all $`2^{|N|}`$ subsets individually.

Let $`a_{ij}`$ be the nonnegative vector in $2m$ coordinates with ones at row $i$ and column $j$ and zeros elsewhere. Let $b$ be the all-ones vector and $`C_P`$ the closed cone of nonnegative linear combinations of $`a_e`$ for $`e\in P`$, including zero. For $`B\subseteq N`$ consider
```math
Q_B=\left\{z\in\mathbb R_{\ge0}^{N}:
 z_e=0\ (e\notin B),\quad
 b-\sum_{e\in N} z_e a_e\in C_P\right\}.
```
It is a bounded polytope, possibly empty, since each coefficient is at most one. It is nonempty precisely when $`H(P\cup B)=1`$. A matching gives a feasible vector. Conversely such a vector, with a residual representation using $P$, gives fractional nonnegative edge weights with unit sums at all vertices. Summing at a subset of rows forces at least as many neighboring columns. The alternating-path criterion above applies.

### Counting the regions of the cone

Partition $`C_P`$ into relatively open simplicial cones, including the origin as one part. If $P$ is empty use just the origin. Otherwise slice by requiring the sum on the row side to be one. The slice is the convex hull of the $`a_e`$ for $`e\in P`$, of dimension $`d\le 2m-2`$. Triangulate this polytope using its own vertices and take cones over the relative interiors of all nonempty simplices in the triangulation. A vertex triangulation can be obtained recursively by choosing the first vertex in a fixed order and coning to triangulations of the facets missing it. Using the same order on every face gives agreement on intersections by induction. The cones are simplicial because the slice is away from zero.

Choose $d$ coordinate projections giving an injective map on the affine span, by taking independent coordinate functionals on its direction space. If $r$ coordinates are rows and $s=d-r$ are columns, the projected polytope lies in the product of the two unit simplices given by nonnegative coordinates summing to at most one on each side. Its volume is at most $1/(r!s!)$. Each projected maximal simplex has integral vertices and nonzero determinant, hence volume at least $1/d!$. There are at most $`\binom dr\le 2^d`$ maximal simplices. Counting all faces of each, including the empty face for the origin, gives at most $`2^{2d+1}\le16^m`$ parts. This also works in dimension zero with the point of volume one.

### Alternating sums without a topological assumption

For a finite partition into bounded relatively open polyhedral cells count each nonempty cell of dimension $j$ with sign $`(-1)^j`$. A cut by an affine hyperplane preserves this count. A split replaces one open cell by two of its dimension and one of dimension one less, and every other cell is unchanged. Taking common refinements by the finitely many defining hyperplanes gives the same count for any such partition of the same set.

A nonempty closed bounded polytope counts as one. Choose a relative interior point. Use the point itself, each relatively open proper nonempty face, and the open segments from the point to that face. Each face cancels with its cone of open segments, one dimension higher. These parts are relatively open polytopes and partition the original polytope. For a point only the point contributes. An empty set counts as zero.

Now partition $`Q_N`$ by the exact support $J$ of $z$ and the part $F$ of the cone containing its residual. Each nonempty part $Q(J,F)$ is a **single** bounded relatively open cell. It is cut out by affine equalities and strict inequalities, including positivity on $J$ and the open conditions in the span of $F$. The cells with $`J\subseteq B`$ partition $`Q_B`$. Their signed count equals $`H(P\cup B)`$, so
```math
\begin{aligned}
D(P,N)
&=\sum_{J,F:\ Q(J,F)\ne\emptyset}
  (-1)^{\dim Q(J,F)}\sum_{J\subseteq B\subseteq N}(-1)^{|B|} \\[0pt]
&=(-1)^{|N|}\sum_{F:\ Q(N,F)\ne\emptyset}
  (-1)^{\dim Q(N,F)} .
\end{aligned}
\qquad (17)
```
All optional coordinates must survive. Each cone part contributes at most one in absolute value, proving (16).

## Random placement and accounting

Choose independent uniform $m$-subsets of rows and columns as a block. Within it use the signed mass-one test following (15). Put every block label later than the other labels and give the latter a uniform relative order. This describes one signed measure on the square, by averaging over placements, independent of the tested proof and terms. A last row of the block wins against all the columns of the square. All sampled inputs with nonzero weight have such a row and have no alternating rectangle. Thus only row terms contribute.

For a fixed $`W\in\mathcal R`$ take a maximal matching of $q$ fixed cells. Its endpoints cover all fixed cells. Suppose $a$ of these $2q$ endpoints lie in the block. A nonzero response requires that all fixed cells touching the outside are satisfied. Internally $W$ still contains a full row, since any row winning all comparisons has to be in the block. The internal prescribed edges need a perfect matching by (14), so $`a\ge m`$.

Put $p=m/n$. Any specified choice of $a$ endpoints enters with probability at most $`p^a`$ by sampling without replacement separately on the two sides. Conditional on the exact intersection, at least $q-a$ disjoint matching edges are entirely outside. Their directions cost at most $`2^{a-q}`$ by the uniform order. For $`a\gt q`$ this bound remains valid. Thus the probability that the placement yields nonzero response is at most
```math
2^{-q}\sum_{a=m}^{2q}\binom{2q}a (2p)^a
\le (5p)^m\,2^{-q}(1+2/5)^{2q}
\le (5p)^m .
\qquad (18)
```
The first inequality uses $`5p\le1`$. This is the matching estimate of [the earlier restriction calculation (5)](../../reports/2026-12-26-053558-truncated-mass.md#two-estimates-on-the-same-restriction) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431` with a new threshold.

Each placement must retain some contributing row term by evaluating the identity. A union bound gives the support estimate in (12). For mass, each response has magnitude at most $`16^m`$ by (16), so each term has expected absolute response at most $`(80p)^m`$. The triangle inequality proves the mass estimate in (12). Complementing and transposing the whole problem gives the column result. For unequal dimensions take $n$ to be the smaller side in (12). Both inclusion probabilities are at most $m/n$. The smaller side cannot be replaced by the larger, since on one row the first zero or the full row partitions the cube into just one more term than the number of columns.

## Published comparisons

* In [Beniamini and Nisan, *Bipartite Perfect Matching as a Real Polynomial*, Theorem 1](https://arxiv.org/pdf/2001.07642#page=2), the matching-covered formula gives the unrestricted polynomial coefficients. This corresponds to $`P=\emptyset`$ in (14), up to sign.
* [Beniamini, CCC 2022, Theorem 2 and Lemma 25](https://doi.org/10.4230/LIPIcs.CCC.2022.1) gives a block formula for the dual function. For nonempty $N$ the dual coefficient indexed by $N$ agrees with (14) up to sign when $P$ is the entire complement of $N$. Here edges outside $`P\cup N`$ must stay absent, even with arbitrary fixed present edges. The proof of (16) bounds this more general coefficient directly. It makes no claim of an exact formula of the same type or of priority.
* The [tournament upper bound](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` relies on having all comparisons and only one possible winner per block. A matrix has independent cells and can have many winning rows. The impossibility in (12) applies to any expanded literal representation of the stated kind, even one obtained by a completely different procedure.
