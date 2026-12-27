# Independent check of the grid threshold on two promises

**Confirmed as stated.** For the square grid with $`r\ge2`$, $`d=r^2`$, $`Q=q+2`$ and $`d\le(\log_2 q)^{1/3}`$, the exact one-hot lower bound for $`0\le h\le d/512`$ follows from the assigned varying-cut hypothesis over $`\mathbb F_2`$. The at-most-one upper bound needs no hypothesis. Subject to the lower-bound hypothesis, polynomial size in the number $N$ of variables is possible on either promise exactly for $`h=\Omega(d)`$ as $`r\to\infty`$.

The lower bound counts $s$ binary gates in a division-free arithmetic DAG with free affine inputs, constants and reuse. The cap applies to the formal output after cancellation. The upper bound includes the work to form all linear inputs.

This checks only [threshold.md](https://github.com/amcnamara/research-complexity/blob/5b7f53320c7dd8c530994dafef3f2588453e819a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/threshold.md) and [Region.lean](https://github.com/amcnamara/research-complexity/blob/5b7f53320c7dd8c530994dafef3f2588453e819a/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-grid/Region.lean) from `bt-grid`. Both SHA-256 digests match the [review record](../../results/bt-review-three.json). Before disclosure I recorded my earlier context and depth reviews, familiarity with the sprint, grid and degree-cap leads, and the title about local restriction ranks. My frozen tests targeted aliases on the exact promise, cancellation in shared circuits, concentrated repetitions, seam consistency and varying excess. I had not read this argument. Later revisions are outside this verdict.

## Can an alias erase the coefficient?

Yes, before padding. Write $x_v$ for one chosen entry at vertex $v$ and take a vertex $u$. Adding

```math
\left(1+\sum_\beta X_{u,\beta}\right)\prod_{v\ne u}x_v
```

changes the selected coefficient at degree $d$ while vanishing on every exact input. Instead take the mixed difference in which each vertex chooses its selected ordinary tuple or its checkerboard dummy. The black vertices use the constant tuple of label $q+1$ and the white vertices use label $q+2$. Ordinary tuples use only labels in $`[q]`$. Every nonempty dummy set forces disagreement along some edge incident to it, even when all vertices use dummies. The sum of all $`2^d`$ output values is therefore the required array entry.

Equivalently substitute the affine line between these two choices independently at each vertex. In the resulting polynomial in $d$ scalar parameters, the difference sums the coefficients of **all** monomials using all parameters. Each smaller support cancels in pairs. [Difference.lean](Difference.lean) proves the padding and support identity for a fixed choice of ordinary tuples from the expansion on these inputs. Its incident-edge hypothesis holds at every grid vertex. This is the specialization of (3) to the selected entries. In each affine leaf the coefficient of a parameter is the sum of its ordinary and dummy coefficients at that vertex, so it sees just one tuple. The substitution preserves the output degree bound. We use $d+h$ only after formal cancellation. Squaring can preserve Boolean values while moving a term out of degree $d$, so extracting only that degree would fail.

## Does sharing obstruct the cut?

Index the reachable nodes, including inputs, in topological order. Their number $B$ is at most $3s+1$ by counting the two input wires per binary gate and allowing a lone input. Write the vector of positive parts as $F$. A direct path calculation gives

```math
F=D F+Y+H,\qquad F=(I+D+\cdots+D^{B-1})(Y+H).
```

Here $Y$ holds the homogeneous linear input parts. At a product of nodes $j,k$ put $`F_jF_k`$ in $H$ and the linear contribution $`c_jF_k+c_kF_j`$ in $DF$, using the formal constants $`c_j,c_k`$. A sum or difference contributes only to $DF$. These constants are the values at the all-dummy point, independent of the tuple choices. The unused entries of $Y,H$ are zero. The matrix $D$ is strictly lower triangular. This recovers (4) even when the two wires coincide.

Each ordered product expansion with $t$ linear leaves is homogeneous of degree $t$. Hence trees above the cap sum to zero degree by degree, regardless of intermediate degrees. To survive the difference, a map from leaves to vertices must be onto. Ordered occurrences retain multiplicity, including both orders of cross terms in a square. The constant term vanishes in the mixed difference. There are fewer than $`M=(4d)^{2d+1}`$ pairs of shapes and maps, by summing $`4^{t-1}d^t`$ over $`d\le t\le d+h\le2d`$.

**Choose the cut before summing the edge indices.** It depends only on this pair, independently of the tuple values. For $`1\le k\le d/4`$, pack from the bottom up at $k$ residual leaves. Count even the edge to a virtual parent for a completed root piece. If $u$ pieces close, each has between $k$ and $2k$ leaves, fewer than $k$ remain, and $`u\ge d/(4k)`$. Each closing creates one edge charged at most twice. Mark every occurrence of a repeated vertex. The total number of marks is at most $`2(t-d)\le2h`$.

For an independent selection check, let $p,m$ count boundary edges and marks of a piece. If $`h\gt0`$, minimize $`4khp+dm`$. Its average is at most $`8kh+2dh/u\le16kh`$, so the same piece has $`p\le4`$ and $`m\le z=\lfloor16kh/d\rfloor`$. For $h=0$ minimize $p$ alone. This allows pieces with subtrees removed. For example a left comb with $d=4096$, $h=8$ and eight doubled vertices in the first sixteen leaves defeats a search restricted to whole rooted subtrees at $k=32$. Every such subtree with at least $k$ leaves contains all sixteen marks, while $z=1$.

Let $C$ be the unmarked vertices of the piece. Since $`h\le d/512`$, we have $`k/2\le |C|\le 2k\le d/2`$. Each occurs exactly once. Rows of the flattening specify $C$, columns specify its complement. Each tree edge carries one node index. Assignments split bijectively into those on the boundary, those internal to the piece, and those external to it. Node weights see only incident labels and, at a leaf, its own tuple. Equal gate names impose no further identification of expansion choices. Thus after fixing the boundary labels and the tuples of distinct marked vertices inside, the two internal sums separate. A column indicator enforces the specified marked tuples even for a repeated vertex whose occurrences are all inside.

[GroupRank.lean](GroupRank.lean) verifies this last matrix argument. It gives a single factorization for **all terms with the same cut**. The middle index lists a term, a boundary assignment and a marked-tuple specification. There are at most $`B^4`$ boundary assignments per term and at most $`q^{4z}`$ specifications since the grid has maximum degree four. Thus the rank per group is at most $`R=M B^4q^{4z}`$. The potentially much larger count of internal assignments does not enter this bound. Grouping leaves at most $`2^d`$ arrays, as required.

## Crossing count and uniform exponent

Without a full row or column every occupied line contributes a crossing, giving at least $`2\sqrt{|C|}`$ by multiplying the numbers of occupied rows and columns. With a full row, an empty row forces each column to cross. Otherwise at least $r/2$ rows are mixed, since at most half can be full. Transpose for a full column. All cases give at least $`b=\lceil\sqrt{k}/2\rceil`$ crossings. In particular $`1\le b\le 2r(r-1)`$.

Apply the assigned bound to the grouped sum. Use $`B\le3(s+1)`$, $`4z\le64kh/d`$ and $`w=\log_2 q`$. Then

```math
4\log_q(s+1)\ \ge\ \frac{k^{1/4}}{2\sqrt 2}-\frac{64kh}{d} -\frac{(2d+1)\log_2(4d)+4\log_2 3}{w}.
```

The last fraction tends to zero uniformly for $`d\le w^{1/3}`$. Set $`A=\min\{d/4,(d/(512h))^{4/3}\}`$, omitting the second term when $h=0$. Then $`A\ge1`$, $`k=\lfloor A\rfloor\ge A/2`$ and $`64kh/d\le k^{1/4}/8`$. Once the fraction is at most $1/16$, we get

```math
\log_q(s+1)\ge k^{1/4}/32 \ge \frac{1}{512}\min\{\sqrt r,(d/h)^{1/3}\},
```

with the same omission. This checks rounding down to $k=1$ and the endpoint $h=0$.

## Strip costs and the threshold

Use $`a=\lceil(r-1)/L\rceil`$ intervals of vertical steps, each of length at most $L$, including both endpoint rows. Assign each horizontal edge to one covering strip. Summing a table over omitted coordinates uses at most $`Q^4`$ additions per vertex occurrence. An empty table remains zero. A nonempty table on the promise gives a unique projected tuple in every covering strip. Thus a strip returns one exactly when all its vertices are present and all assigned edges agree. Both projections at a seam come from the same unique tuple. Every edge is checked.

There are $`d+r(a-1)\le d+d/L`$ vertex occurrences, strictly fewer than $2d$. Each contributes at most one degree to the strip product. For each column, sum over incoming and outgoing labels and its vertical labels, at most $`2(L+1)+L`$ labels altogether. Each summand costs at most the column height in multiplications for the previous value and the marginals, and one addition to accumulate. Summing column heights counts vertex occurrences, so even with the final product the cost is $`O(dQ^4+dQ^{3L+2})`$. This works at $L=1$, when $`L\ge r-1`$, and with a short last strip.

Since $`Q\le N\le dQ^4\le q^6`$ for large $q$, polynomial size in $N$ implies bounded $`\log_q(s+1)`$. If $h/d$ has liminf zero, take a subsequence tending to zero. The lower bound eventually applies and diverges on it. For instance, alternating $h=0$ and $h=d$ rules out a common polynomial bound despite the easy subsequence. Conversely, for $`h\ge cd`$ eventually with fixed $`c\gt0`$, choose a fixed positive integer $`L\ge1/c`$. The construction then fits the cap and costs polynomial size in $N$. The first missing step towards an unrestricted Boolean lower bound is a degree guarantee for arbitrary realizations.

## Checks and scope

Run from the repository root with the Lean 4.19.0 toolchain. The two independent Lean checks use the built mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` and its dependencies.

```sh
rev=5b7f53320c7dd8c530994dafef3f2588453e819a
tickets=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
git show "$rev:$tickets/bt-grid/Region.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
export LEAN_PATH="$(python3 -c 'from pathlib import Path; print(":".join(str(d.resolve()) for d in Path("../math/.lake/packages").glob("*/.lake/build/lib/lean") if d.is_dir()))')"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$tickets/bt-review-three/Difference.lean"
(cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$tickets/bt-review-three/GroupRank.lean"
python3 -B "$tickets/bt-review-three/adverse.py"
```

* `GridExcess.lightRegion` passed with `propext` and `Quot.sound`. Its `Cut` tracks a common coloring for both parent colors. The count with an unselected parent includes any extra crossing above the root, so deleting that edge is safe. The theorem supplies the required leaf, mark and boundary counts without requiring connectivity.
* `GridReview.recoverEntry` passed with `propext`, `Classical.choice` and `Quot.sound`. Its inputs include a correct sum of supported terms at each mask. Deriving this expansion from the circuit is a hand step.
* `GridReview.groupRank` passed with `propext`, `Classical.choice` and `Quot.sound`. Its expansion, assignment bijection, locality and two cardinality bounds are premises verified by hand above. None of the Lean files proves the entire transfer or the external hypothesis.
* [adverse.py](adverse.py) checked two aliases with a shared degree-64 cancellation on a two-by-two grid, each on 256 tuple choices and 16 masks. The second alias adds $`(x_u+x_u^2)\prod_{v\ne u}x_v`$. One common dummy gives the wrong parity on every choice. It also checked 239,760 small marked-tree cases, 360 larger cases including combs, 39,467 grid cuts and 11,708 strip cases including empty tables and single-endpoint errors. The numeric examples test identities, sometimes outside the asymptotic range. The strip test evaluates the unique possible nonzero transition on the promise.

## Comparison

The hypothesis matches the actual-sum specialization of [One cut per summand](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/cuts.tex#L113-L151) with [base-two logs](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/build/models.tex). An actual sum belongs to its closure and ranks are unchanged by field extension. I have taken this quantitative hypothesis as given.

[Goldman](https://zenodo.org/records/24754647), Theorems 4.2 and 5.1, Corollary 7.1 and Theorem 8.1, treats at-most-one agreement, a loss per extra degree, a conditional grid range through a constant times $`\sqrt r`$, and an upper bound at excess $`|E(G)|`$. The pinned proof charges repetitions inside a selected region and varies strip height. [Tickman](https://zenodo.org/records/24810625), Theorem A and Proposition B, illustrates the risks of relying on balanced flattenings or low-degree coefficients alone. Both PDF hashes matched the [search record](../../../../../../../2026-12-27-search.md).

Priority remains open. The local index flagged stale history. Public semantic searches and title checks were supplemented by the primary statements. The citation index did not resolve either deposit under its DOI. One broad text lookup exhausted its temporary storage budget and was retried as a title lookup. The snapshots cover arXiv changes through 25 December 2026, partial computer science citations dated 10 November and a July Crossref mapping. These checks do not establish novelty.
