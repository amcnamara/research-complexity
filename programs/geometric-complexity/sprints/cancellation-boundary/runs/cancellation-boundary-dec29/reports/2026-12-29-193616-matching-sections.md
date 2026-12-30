# Matching constraints on the positive side of a support difference

[Geometry · Cancellation boundary] · cancellation-boundary-dec29 · 29 December 2026 UTC

**Supervisor candidate for third interactions.** Allow one fixed positive formulation to intersect many matching constraints, their duals and ordinary linear inequalities in arbitrary shared variables. Even approximate agreement on integer scores forces a large formulation or a deep negative network. Coupled sections can have fractional vertices. The proof uses a single decomposition of each block of each column, including columns whose decompositions cannot be made simultaneously feasible term by term.

This strengthens the [finite-box argument](2026-12-29-192116-depth.md) at 720ed8d2bb853df6ec8e6e18545bbf2205740073 in two ways. The positive formulation can use whole perfect matching cones as primitives. The final score scale for absolute error is polynomial in the dimension and largest matching order. The [FACE comparison](../tickets/face-transfer/consequences.md) at ba12fc3c5 treats projections of faces and sums on real inputs. Its sharper bit count for a single projected mixed face uses intact subfamilies of generators. Here even the intersections of different blocks may be arbitrary affine sections.

## A quantitative statement

Use $`C_n`$, the correlation hull with singles and pair products, and the signed network and envelope convention of the [integer-box statement](2026-12-29-192116-depth.md#statement). Test

```math
\left|h_{C_n}(w)-G(w)+f(w)\right|\le\delta
\quad\text{for all integral }w,\quad \|w\|_\infty\le W .
```

The negative term $f$ allows signed real affine gates, arbitrary biases and reuse, and maxima. Count at most $d$ maximum gates along any path and at most $B\ge1$ comparisons in total, charging $`\binom{s}{2}`$ to a physical maximum with $s$ slots. No convexity of $f$ is needed. For the positive term take

```math
G(w)=\max_{z\in Z}\left(c(z)+v(z)\cdot w\right)
```

with affine maps $c,v$ and finite attained values on the tests. Take any nonempty $Z$ defined by free equations, $b$ extra linear inequalities and a finite list of block constraints. The variables in different constraints may coincide. One block requires an arbitrary affine expression in $z$ to belong to $K(P)$ or $`K(P)^*`$, where

```math
K(P)=\mathrm{cone}\{(1,p):p\in P\},
\qquad K^*=\{y:y\cdot x\ge0\ \forall x\in K\}.
```

Use the following nonempty polytopes $P$. The budgets below count one block, primal or dual.

| Block | Cost $A$ | Factor $D$ |
|---|---|---|
| Perfect matching polytope of a loopless multigraph with $v$ vertices and $e$ labeled edges | $`1+e+\binom e2`$ | $`\max(1,v/4)`$ |
| [Mixed hull](../tickets/face-transfer/boundary.md) on $a$ labels, $4\mid a$, $a\ge4$, with $t$ third interactions | $`2^t(1+e+\binom e2+8a)`$ | $5a$ |

In the second row set $s=9a/2$ and $`e=2(\binom s2+sa+3a)+s+a`$. Define

```math
\begin{aligned}
U&=2+b+\sum_i A_i,\qquad D=\max(\{1\}\cup\{D_i\}_i),\\[0pt]
K&=4B+1,\qquad m=n-d\lceil\log_2(4nB+1)\rceil,\\[0pt]
J&=1+16(n+1)^2(nK)^2,\qquad E=2+4n+2n^2,\qquad W=3TJ^d .
\end{aligned}
```

Here $K$ without an argument is a grid size. For $m\ge1$ the following hold.

* For exact tests $`\delta=0`$, take $T=1$. Then $`U\ge(3/2)^m`$.
* For unit absolute error $`\delta=1`$, take the integer $`T=\lceil8DE\rceil`$. Write $`q=\lfloor(m+1)/4\rfloor`$. For $q\ge1$,

```math
DU\ \ge\ \frac5{18}\,2^{q/(64\ln 2)-O(\log(q+1))}.
```

Consequently polynomial block count, orders, edge counts, extra inequalities and $B$ imply **either** some individual mixed block uses $`\Omega(n)`$ third interactions **or** the negative depth is $`\Omega(n/\log n)`$, in the combined sense $`n=O(1+\max_i t_i+d\log n)`$ for sufficiently large $n$ (take zero when no mixed block is present). More precisely the inequality has an additional $`O(\log n)`$ term before absorption. This counts the maximum active third budget even when there are many mixed blocks. With fixed depth and polynomial graph resources the unit-error box has polynomial radius. For $`d=O(n/\log n)`$ it uses $O(n)$ bits per score coordinate.

The blocks are charged once each regardless of coefficient precision, affine wiring, ambient dimension or reuse across the output. The theorem is nonuniform and grants those data for free. It does not provide any method to optimize a mixed block. A complete accounting of a supplied formulation would also list the ambient dimensions, maps, equations, graph labels, signs and coefficient bits.

## Why the factors persist under coupling

For arbitrary finite lists of dual and primal cone points consider the matrix $S$ of their pairings. We bound this matrix by a nonnegative sum $H$ of at most $A$ nonnegative rank-one matrices with

```math
S\le H\le D S\qquad\text{entrywise}.
```

It suffices to check dual points against $(1,p)$ for generating vertices $p$. Nonnegative column combinations preserve the inequalities and the number of terms. For dual blocks transpose the pairing, using the bipolar identity for these closed polyhedral cones. In particular the surrogates do not need to be bilinear functions of the block vectors.

### Odd cuts and joint incidences

Use the [perfect matching description of Edmonds](https://www.math.u-szeged.hu/~hajnal/courses/MSc_Optimalizalas/Edmonds.pdf) with edge nonnegativities, degree equations and odd cuts with at least one crossing. Parallel labels are permitted by aggregating each bundle and splitting its selected edge in the specified proportions. Each dual point restricts to an affine nonnegative slack on the perfect matching polytope. By the affine Farkas lemma this is a nonnegative constant plus a nonnegative combination of edge coordinates and odd-cut slacks, modulo equations.

On a perfect matching an odd cut has an odd crossing count $k\ge1$. Replace $k-1$ by $`\binom k2`$. At one crossing both vanish. Otherwise $`3\le k\le v/2`$ gives

```math
k-1\le\binom k2\le (v/4)(k-1).
```

The replacement uses one term per unordered pair of distinct edges. The column factor indicates that the matching contains both edges. The row factor sums dual multipliers of the odd cuts crossed by both. Include the constant and one term per edge. This gives the first row of the table. The quadratic overcount is classical, explicitly pointed out by [Rothvoß, Section 2](https://arxiv.org/pdf/1311.2369#page=6) in discussing why this is not an exact nonnegative factorization. We retain and charge it.

For fractional points **joint** incidences must be averaged in one chosen decomposition. On six vertices, take the equal mixture of the matchings $`(03,12,45)`$ and $`(02,14,35)`$. Each crosses the cut of $`\{0,1,2\}`$ once. The product of the marginals of $03$ and $14$ is $1/4$ although the slack is zero. The joint incidence is zero. No uniqueness of the decomposition is required.

### Mixed blocks

First take two interactions. Decompose each nonnegative affine row into a constant and the slack to the support for that direction. Use the [fixed representative and exact gap identity](../tickets/face-transfer/boundary.md#two-ports) at 38ff5874254494cd0a739357a3977209bd4ef07c. It gives one matching support slack plus a sum of nonnegative local losses. The graph has $20a$ vertices and $e$ edges as specified. A single matching represents a given column for every row, even when a second difference changes sign. The loss for bit $i$ depends on the row and the column's triple of two flags and that bit. Its nonnegative factorization uses eight triple indicators. The constant can join the matching constant. This yields $`1+e+\binom e2+8a`$ terms with factor $5a$.

For $t$ third interactions group the original generators by the bits at those labels. On one group each third product is zero or its flag. Its hull identifies by deletion and restoration with the face of the two-port hull fixing those bits. Pull back the affine row to this face. Add a sufficiently large positive multiple of the sum of the bit discrepancies to make it nonnegative on the entire two-port hull. Indeed there are finitely many generators and the discrepancy is at least one off the face. This preserves the slack exactly on the chosen group. Use separate copies of the two-port terms, padding columns outside the group by zero. This costs the factor $`2^t`$. Only now take nonnegative combinations of columns. This is a count of terms in a slack comparison, with no use of a hard optimization routine.

### Arbitrary sections and both polarities

For any matrix of valid affine slacks on $Z$ evaluated at feasible points, expand each row by the affine Farkas lemma. For the proof one can write out all inequalities describing each polyhedral cone. Group their nonnegative multipliers within each block into one dual vector. Equation terms vanish on every column. Each entry is a nonnegative constant for the row, a nonnegative combination of the $b$ ordinary slacks and a sum of the block pairings. Apply the preceding comparison to each pairing matrix separately and sum. We obtain the entrywise bounds with $D$ and at most $`1+b+\sum_i A_i`$ terms.

This is the polyhedral case of the lift and factorization idea in [Gouveia, Parrilo and Thomas, Theorem 2.4](https://arxiv.org/pdf/1111.3164). Working directly with Farkas certificates here allows arbitrary affine coupling, free equations, unbounded auxiliary variables and no interiority hypothesis. We never replace a feasible column by a joint generator satisfying all affine couplings. Such a generator may not exist.

## Terminal slacks with a polynomial score scale

Apply the [integer restriction](2026-12-29-192116-depth.md#removing-a-layer-with-spare-bits) to the maximum layers of $f$. This only substitutes integer affine score maps in $G$, keeping $Z$ fixed. Briefly, each restriction exposes a weighted binary sum on the spare bits. Every retained assignment has a zero-penalty completion. For each affine comparison visible on the retained coordinates, its evaluation at that normal has a quadratic leading part. The line estimate excludes at most $`4K^{j-1}`$ bad weights in a grid of $`K^j`$ choices when $j$ bits remain. A good choice makes all first comparisons constant in sign throughout the next box and leaves invisible ties identical there. Each **longest** path loses at least one maximum. A shorter path can skip a layer, as in [CHECK's height lemma](../tickets/check-depth/Heights.lean). The required radius increases by at most $J$ per step. Absorb the final affine term into the envelope.

The [terminal probe calculation](2026-12-29-192116-depth.md#from-integer-values-to-positive-rectangles) is valid for every integer $T\ge1$. For each binary column $x$ of length $m$ take one optimizer at the singles $`2T(2x_i-1)`$ with zero pairs. Testing both signs of a change of $T$ in one coordinate bounds slope error by $`2\delta/T`$ per coordinate and intercept error by $`(1+4m)\delta`$. Test the rows with singles one on a nonempty set $A$ and pairs $-2$ inside it, multiplied by $T$. After division by $T$ these are valid slacks evaluated at the chosen columns. With an extra all-ones empty row their matrix satisfies

```math
\left|S_{A,x}-(1-|A\cap\mathrm{supp}(x)|)^2\right|\le E\delta/T .
```

Replace this matrix by $H$ as above and give the extra row its own term. This is the budget $U$. For zero error the supports agree exactly. The $U$ rectangles of the nonnegative terms cover all disjoint pairs and avoid all singleton intersections, giving the exact bound by [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3).

For unit error retain $4q-1$ coordinates and set all other bits of the rows and columns to zero. Use only subsets of size $q$ on both sides. Let $`\mathbb E_0,\mathbb E_1`$ be uniform averages on disjoint and singly intersecting pairs respectively. By $`E/T\le 1/(8D)`$ one has

```math
\tfrac12\mathbb E_0 H-\mathbb E_1 H
\ \ge\ \tfrac12(1-1/(8D))-1/8\ \ge\ 5/16 .
```

Each nonnegative rank-one term of $H$ is at most $9D/8$ on the union of those two classes. Apply [Braun, Fiorini, Pokutta and Steurer, Lemma 4](https://arxiv.org/pdf/1204.0957#page=10) to each term with parameter $1/2$ and sum. The functions on the two sides can be extended by zero off the chosen cardinality. The same left side is at most

```math
U\,(9D/8)\,2^{-q/(64\ln 2)+O(\log(q+1))}.
```

This proves the claimed bound. The corruption inequality needs the entry bound only on those two classes. We use no uniform shift of the slack matrix, and the errors can vary by entry.

## Decision and checks

* **Third ports.** Subject to [the direct face](../tickets/face-transfer/paths.md), the same restriction applies to the mixed target with $`r=n(n-3)`$ active thirds. The outer integer score radius is at most $`3(2n^2W+1)+W`$, as in the supervisor box proof. A small collection of polynomial-size factors each using $`o(\sqrt r)`$ thirds cannot carry the positive side against a negative term of depth $`o(\sqrt r/\log r)`$ at polynomial comparison budget. Here a small collection means polynomially many factors. This permits mixing many differently designed matching descriptions through arbitrary auxiliary equations.
* **Controls and common additions.** A single matching or two-port target is itself one permitted positive block at polynomial cost, with $f=0$. Adding a common $Z'$ is allowed whenever its support can be included within the negative budget. The positive side may then be redesigned completely. In particular this works for polynomially many added segments. The [cheap deep polygon](../tickets/deep-summand/depth.md) at bb5e533ce shows why a small LP description alone does not give shallow depth on the supplied scores. No implication for arbitrary pairs follows.
* **Representation changes.** Invertible affine output changes preserve the all-real comparison by pullback. On a grid the transformed probes, their bit costs, scale and error must be carried along. This argument does not depend on a particular label decoder or lift of an optimum. It does depend on one positive feasible set for all scores. An objective-dependent section would break the common slack matrix.

Give BRIDGE the test of restricted negative depth and give COVER the joint-incidence comparison before paying for individual positive LP inequalities. A counterexample to the restriction or a scalable deep summand surviving every relevant face could change that allocation. The odd-cut overcount and communication bound are prior results. The combination with arbitrary primal and dual coupling, fixed mixed blocks and finite scores is a candidate without an independent verdict or a claim of priority. It assumes the supervisor restriction, not the conclusion of the exact-input review.

[MatchingSlack.lean](MatchingSlack.lean) checks the odd-cut scalar inequality, preservation by weighted sums and the finite feature identity when mixing on both sides. The polyhedral reduction, layer argument and external lower bounds remain outside these lemmas. In Lean 4.19 with sibling Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b the declarations use propext, Classical.choice and Quot.sound. [Finite checks](matching_slack.py) test 497,784 matching and odd-cut pairs on 4 through 10 vertices, 72 fractional and dual mixtures, the false marginal product above and 6,698 terminal scales.

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports
python3 -B "$d/matching_slack.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MatchingSlack.lean"
)
```
