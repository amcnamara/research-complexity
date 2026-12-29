# Which parts of the binary argument survive?

**Companion to [the ternary depth bound](proof.md).** One dense probe can retain every diagonal word yet leave the binary mask-rank argument with only a constant lower bound. The largest square of reached equality entries can also lose half its exponent. At the opposite extreme, when pairs along a path never reuse a record, polynomial bond requires linear depth in the number of data sites. These tests concern exact answers.

## One dense form

Fix a matching and activate all $k$ masks, where $k$ is a positive multiple of six. The cut separates its matched endpoints, giving Boolean words $x,y$. Let $a$ alternate $`+1,-1`$ and let $J$ have every entry one. Over $`\mathbb F_3`$ take

```math
B=\mathop{\mathrm{diag}}(a)(I+J),\qquad q(x,y)=x^\top B y .
```

Every entry of $B$ is nonzero, and $B$ is nonsingular since $`J^2=kJ=0`$. The pure bilinear probe uses $`k^2`$ summands. Also test the shifted probe $`q'(x,y)=q(x,y)-q(x,x)`$. This is one trit with at most $`2k^2`$ summands. Linear terms can use a second record whose value is ignored. Both probes use existing data records on the fixed wiring. The path at zero remains zero when all masks are activated. Neither probe depends on the masks.

Every diagonal entry survives the shifted probe. Yet for **either** probe, any nonempty rectangle $`U\times V`$ of any one response satisfies $`|U||V|\le2^k`$. Subtract opposite row and column differences. The within-side terms vanish and

```math
(x-x')^\top B(y-y')=0
```

for all rows and columns in the rectangle. The ternary spans of the two sets of differences have dimensions summing to at most $k$. An affine space of dimension $d$ contains at most $`2^d`$ Boolean words by projection on pivot coordinates. Thus any fully reached identity of equality has order at most $`2^{k/2}`$. This is attained on the zero path by letting both sides independently choose words with each adjacent pair of bits identical. Both $`a^\top x`$ and $`\sum_i a_i x_i y_i`$ vanish there. This is a limitation of extracting an entire square, with no upper bound on the rank of an arbitrary completed leaf.

### The same indicator in two fields

Let $P$ indicate the zero response. For either probe its ternary rank is at most $`V(k+1,2)`$ by degree four and the [monomial grouping](proof.md#a-shorter-move-by-counting-nearby-pairs). In contrast,

```math
\mathop{\mathrm{rank}}_{\mathbb F_2} P\ge 2^{k-3}.
```

Choose the first $`m=k-2`$ row bits freely and use the last two to set $`a^\top x=0`$. Fix the last two column bits to zero. Since $`x_i^2=x_i`$ on Boolean inputs, $`q(x,x)=0`$ on these rows. The submatrix for either probe is the indicator that the signed sum on the intersection of two subsets of the first $m$ positions vanishes modulo three.

Write $`f(A)=[\sum_{i\in A}a_i=0\bmod 3]`$. Over $`\mathbb F_2`$ put $`c_S=\sum_{A\subseteq S} f(A)`$. The submatrix is $`Z\,\mathop{\mathrm{diag}}(c)\, Z^\top`$, where $`Z_{A,S}=[S\subseteq A]`$. Indeed summing twice over subfaces leaves just the full set in characteristic two. The inclusion matrix is triangular with unit diagonal in inclusion order, so the rank equals the number of nonzero coefficients.

For nonempty $S$, $`c_S`$ is the constant coefficient in the representative of degree less than three of the following product in $`\mathbb F_2[X]/(X^3-1)`$.

```math
\prod_{i\in S}(1+X^{a_i})=X^{-\sum_{i\in S}a_i}(X+X^2).
```

This follows by checking either sign and using $`(X+X^2)^2=X+X^2`$. Thus $`c_S=1`$ when the signed sum is nonzero, and $`c_\varnothing=1`$ separately. Pair subsets by toggling the first position. At least one in each pair has nonzero signed sum. This proves the binary bound. For the shifted test $`P\circ R=I`$ on the entire matching for any exact binary leaf matrix $R$ on this path. The direct lower bound $`2^k/\mathop{\mathrm{rank}}_{\mathbb F_2} P`$ is at most eight, whereas the reached square above forces at least $`2^{k/2}`$.

## How far the disjoint blocks can go

For $`1\le t\le k/2`$, set $`L=k/t`$. The growth rate $`\sqrt{L\log L}`$ of the number of independent Boolean blocks in [the main proof](proof.md#depth-and-bond) is tight up to constants for **that kind of square** at a specified matching cut. The actual minimum possible binary bond under arbitrary overlap remains open.

Choose $t$ independent matrices $`B_j`$ of independent uniform ternary entries. Ask $`x^\top B_j(y-x)`$ without adaptation. This costs at most $`2tk^2`$ pair occurrences and returns $t$ trits. Every diagonal input takes the zero path. Suppose that some constant-response rectangle contains two independently varying Boolean block cubes, each of dimension $h$. On the row side the directions $`d_i`$ are nonzero vectors with disjoint supports and signs $`\pm1`$ on those supports. On the column side take possibly different directions $`e_l`$ with the same conditions. The four-corner identity forces

```math
d_i^\top B_j e_l=0 \qquad (1\le i,l\le h,\ 1\le j\le t).
```

For fixed directions the probability is $`3^{-th^2}`$. The constraints involve disjoint nonempty rectangles of entries within each matrix. No union over base words or responses is needed. There are at most $`(2h+1)^{2k}`$ choices of directions since each position on each side is unused or assigned one signed block. Hence some choice of tests forbids such a rectangle as soon as $`th^2\gt2k\log_3(2h+1)`$. This holds for $`h=\lceil 3\sqrt{L\log L}\rceil`$ since $`2h+1\le9L`$ and $`2\log_3(9L)\lt9\log L`$ for $`L\ge2`$. Larger block cubes contain one of that dimension by fixing blocks.

This example only limits a method using disjoint blocks. An arbitrary set of diagonal entries can obey other dependencies. A leaf can also choose another cut, and without a specified cut a single known matching admits a width-two tree by grouping the two ends of each edge.

## Sparse probes

Return to the matching selected **after** the origin transcript in the main proof. Use its maximal mask and active dimension $`n\ge k-4t`$. A crude bound from the total number $p$ of pair occurrences along this path is $`\log D\ge k-2p`$. Pin the parameters of every touched matching site to their origin values, activate every untouched site and vary its two data bits independently. This argument does not need the maximal mask.

A finer charge uses the ternary mixed coefficient matrices $`B_j`$ on the active data. Let $`\rho_j`$ be their ternary ranks and $c$ the size of a set of individual row or column positions hitting every mixed term across the path. Then

```math
2^{k-4t}\le D\,3^\ell\min\left(3^{\sum_j\rho_j},2^c\right).
```

Indeed each probe splits into a row function, a column function and $`x^\top B_j y`$. Sending a row value and $`\rho_j`$ trits of row coefficients in a fixed basis suffices to determine its indicator as a function of the column. Thus the whole transcript indicator has at most $`3^{\ell+\sum_j\rho_j}`$ distinct rows. Alternatively fix the covering positions first. The indicator on each block now has at most $`3^\ell`$ distinct rows there, and one can extend by zero and sum the $`2^c`$ blocks. These are bounds on **binary rank** by counting rows and adding matrices. They grant no messages to the representation. On the surviving diagonals the entrywise product of the binary indicator and leaf is the identity as in [the earlier proof](../bit-paired-features/proof.md#retain-a-large-diagonal-without-a-rectangle). The binary rank of that product is at most the product of binary ranks by expanding rank-one factors.

### No record reused on a path

Under this stronger restriction there is a linear depth lower bound.

```math
\log D+6t\ge k/3\ge r/36.
```

Use a diagonal base $w$ at the chosen mask. Each active matched site has a row record and a column record. If these two are paired together in a probe, the site is isolated from every other data interaction. For each probe separately group such sites so the ternary coefficients of $`x_i y_i`$ sum to zero within each group. Take zero coefficients singly, pair opposite signs and take the remaining equal signs in triples. At most two sites per probe are discarded.

On the remaining sites that were never paired to themselves, join distinct sites when a summand uses one of their data records on each. The graph has degree at most two since a site owns only two data records. Greedily keeping a vertex and deleting it and its neighbors yields an independent set of at least a third of these sites. Use its vertices as singleton groups. The total number $g$ of groups is at least $`(n-2t)/3`$.

Within each group flip all bits relative to $w$ by one common row variable and independently one common column variable. Fix every unused position to its value at $w$. No intersite products remain on the independent part. For a self-paired site the coefficient of its two flip variables is the old mixed coefficient times $`(1-2w_i)^2=1`$, so the grouped products cancel. Thus the path equations on the two group words $u,v$ are $`A u+C v=0`$ over $`\mathbb F_3`$, with no constant by the choice of $w$.

There are at least $`2^{g-4t}`$ Boolean words satisfying $`A u=C u=0`$ by the support bound on the indicator of at most $`2t`$ linear equations. Any two such words reach the leaf and agree on all active sites exactly when identical. Their binary identity matrix gives the claim since $`g\ge (k-6t)/3`$. Disjointness only within one probe would not justify the degree-two graph or the isolated sites across the path.

On the [fixed graph subcube](proof.md#a-fixed-graph-and-an-adaptive-cut) with arbitrary tests vanishing at zero, reading each $`x_i`$ once with its own ignored partner suffices at depth $r$. The leaf then uses one unary table entry per edge, multiplying complements with bond one. This matches the order of depth on that subcube, with possibly $`2^r`$ distinct leaves storing $`O(N)`$ values each on a common tree. This small upper bound does not extend by this argument to arbitrary tables outside the template.

## Stress checks and limits

A tempting simplification of the doubling proof keeps only feasible common backgrounds for older blocks. Take $`Q(x,y)=x_1(x_2-y_2)`$. At a common second bit the first site can vary independently on both sides. With first bits both zero the second site can vary independently too. But at row 11 and column 00 the value is one. More individually, set $`x,y`$ initially to the zero word and consider simultaneous first-site flips as the new direction. A single product of a first-site bit from either side and a second-site bit from either side gives each of the four derivative conditions in turn. Dropping just that condition lets second-site bits move and makes the doubled square fail.

The [earlier graph controls](../bit-common-trees/fixed.md#failed-tests-and-scope) at `f90992fdf5beb8fc6144fab6c1637ee5170cade1` still separate mixed descriptions from promised ones, including the three-red-endpoint variant. The disjoint cycle padding preserves the colour while permitting locality four. All lower-bound entries here already have a single source path and no additional edges. Permuting raw positions while keeping records identified does not affect the cut proof. Supplying even one uncharged joint feature that computes the conjunction of the selected tests on the fixed family would defeat the bound there. This conjunction has a Boolean formula of size $`O(r+b)`$ for $b$ edges.

For the [sharing obligation](../../../../../../OBLIGATIONS.md), a sufficient missing implication would transform every unrestricted full-promise separator of size $s$ at the same length into such a representation with, for example, $`t+\log D=O(\log(s+N))`$. No such bound follows from the formula on the hard family. The results leave unrestricted circuit and time complexity open.

## Replays and attribution

The lower bounds allow arbitrary trit-valued pair tables, including Boolean tables. With unrestricted repetition a trit-valued summand can also be written as two Boolean summands on the same records, one indicating a nonzero value and one indicating the value two. This at most doubles the pair count without changing the trit depth. It does not preserve disjointness.

[Support.lean](Support.lean) proves the support and joint-indicator estimates used in [the proof](proof.md). In particular `candidates` uses twice the sum of individual degree bounds, assuming multilinear presentations on the Boolean cube. The formal proof uses consistently oriented coordinate differences. In characteristic three toggling an input and subtracting can preserve degree, even for a single variable. The new file supplements [the lifting proof](Lift.lean). The construction of the polynomial presentations, the rank grouping, numeric choices, disjoint pairing, random example and dense example remain hand arguments.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-ternary-tests
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Support.lean")
python3 -B "$ticket/audit.py"
```

Use the [same Lean and Mathlib revisions](proof.md#derivation-and-verification). Only `propext`, `Classical.choice` and `Quot.sound` appeared. [The finite replay](audit.py) uses no outside packages. It checked 40 maximal masks and 125 small systems, including all 81 pure bilinear coefficient matrices on two sites per side. The 368 ordered moves included 90 with both signs. All 420 tested lifts passed. For each of the four linear conditions the replay found a case where omitting it failed. Another 120 paths used globally disjoint pairs. At $`k=6`$ the raw and shifted dense zero indicators had binary ranks 53 and 48. The shifted ternary rank was 22. The binary ranks of the balanced minors were 11 and 683 at $`k=6,12`$ respectively. These are internal checks.

The [main comparison](proof.md#derivation-and-verification) gives the source statements and the change of hypotheses. Also compared [Alrabiah, Goodman, Mosheiff and Ribeiro, v2 of 21 April 2025, Theorem 7](https://arxiv.org/pdf/2405.10297v2#page=28). Their two sources for a low left-degree binary function need not represent the same word set, and they do not specify our transcript. Here a rectangle without matching diagonal entries could leave the equality matrix zero throughout.

Program and history probes covered ternary tests, rank, monochromatic subcubes, orthogonal sets and low-weight Chevalley–Warning, including semantic search. The history index warned of staleness. Public searches also covered local sources, Boolean cubes inside ternary spaces, subspace intersections and polynomial systems. The academic index used arXiv 316 with updates through 25 December 2026, S2AG CS of 10 November 2026 and Crossref-to-arXiv of July 2026. Citation and reference probes used arXiv `1404.0654`, `2205.13725`, `2405.10297` and the [RANDOM 2015](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.680), [ICALP 2022](https://doi.org/10.4230/LIPIcs.ICALP.2022.10) and [RANDOM 2025](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2025.38) identifiers. The conference identifiers did not resolve in this local snapshot, and reference coverage of older work was limited. The comparison uses the linked primary versions. No claim of independent review or priority.
