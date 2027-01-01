# Counting mixture zero sets and maximal binary configurations

CHECK · [slack](../../../../../../OBLIGATIONS.md) · `om-dual` at `49a04c91a242d20902e9cbf1258785eabf828664`. I verified all 31 pinned digests. These verdicts concern [the counting note](https://github.com/amcnamara/research-complexity/blob/49a04c91a242d20902e9cbf1258785eabf828664/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual/levels.md) and the [order construction](https://github.com/amcnamara/research-complexity/blob/49a04c91a242d20902e9cbf1258785eabf828664/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual/prefix.md#encoding-orders-without-changing-the-family).

| Assigned statement | Verdict |
| --- | --- |
| Target zero sets on all words | **Confirmed.** The base-two logarithm of their number is $`\Theta(D\log D)`$. |
| Target zeros paired with maximizing vertices of one fixed body | **Confirmed.** At most $`(2D+1)^D\,2^a`$ products, also for unbounded fibers. |
| Maximal spanning configurations | **Confirmed.** $`\log_2 N_h=\Theta(h^2\log h)`$. The lower order already holds with ternary rows and binary columns. |
| Maximal real-rank binary matrices | **Confirmed, known correspondence.** Independent row and column permutations suffice. Transposition is not part of the equivalence. |

**Independence and scope.** I froze the adverse test and exposure before reading the evidence for this assignment, then pinned the supplied revision. I had reviewed mixed cuts, prices, signed rank, patterns, binary arrays, simultaneous ranks, regional redesign, local rank, coefficients, inherited bases, winner lists and triple edge subdivisions. Those checks exposed the common-zero formulas, parity trades, support counts and rectangle methods. Earlier snippets may overlap. This is a review of the stated structural counts only.

## Upper bounds for the two zero counts

Use $`r=\lfloor n/12\rfloor\ge1`$, $`k=3r`$ and $`D=n(n+1)/2`$. For each mask $A$ let $`j_A`$ count its active word labels. If $`p(x)`$ records singles and distinct pair products, direct substitution gives

```math
-u_A(p(x))=t(1-s)+(s-t)j_A+\binom{j_A}2
          =\frac{(j_A+s-t)(j_A+s-t-1)}{2}.
```

This is nonnegative for every integer hit count and all four modes. The zero word attains zero. Consequently for every real probability law $`\lambda`$ the zero set $`Z_\lambda`$ of the averaged loss is exactly the intersection of the pure zero sets on its support. Unused bits are arbitrary.

The parent's basis argument works. A basis selected from the supported prices still tests simultaneous vanishing on each $`p(x)`$. The sum of the basis prices has no cancellation there, since all evaluations are nonpositive. Its coordinates are integers from $`-D`$ to $D$. No rationality of the weights is needed.

As a second check, apply the [binary face count, section 4](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) to the convex hull of all $`p(x)`$. Each zero set is determined by an exposed face. Choose affinely spanning vertices of that face and repeat one until there are $`D+1`$ terms. Their sum lies in $`\{0,\ldots,D+1\}^D`$. Equal sums put both averages on both faces, so each vertex of either list attains both supporting equalities. Affine spanning gives equality of the faces. Thus even $`(D+2)^D\le(2D+1)^D`$ suffices.

Now fix one nonempty polytope $Q$ with a lift having $a$ inequalities and free equations. For a price pull its maximizing face back to the lift. The preimage is nonempty and is determined by the indices tight everywhere on it. Indeed take an average of points witnessing strictness for each remaining inequality, using any face point if there are none. If an inferior feasible point satisfied all the everywhere-tight equalities, moving a little from the average **away** from that point would preserve feasibility and improve the objective. This contradicts maximality. The argument needs no boundedness of the lift or existence of lift vertices. The projection recovers the face, hence its vertex set $`E_\lambda`$. Multiplication by at most $`2^a`$ proves the product bound, with no independence assumption on the two sets.

## One independent lower construction for both counts

The pinned construction interleaves two permutations in each mode. Its $`r-2`$ mode labels and the same number of fillers leave room for two banks of $`\lfloor(r+4)/2\rfloor`$ labels. The hit count minus one on a displayed word equals a comparison bit plus the difference of two membership bits. Every adjacent pair is compared, so the unique prefix of each length recovers the order.

I tested whether the count survives **ties** by replacing the two permutations with one fixed reference order and independently chosen thresholds. Let $p$ be the number of modes, $l$ the number of free labels, and $m$ the number of references, all positive. Choose an arbitrary array

```math
\alpha\in\{0,\ldots,m\}^{p\times l},\qquad
d_{ij,u}=\mathbf 1_{\{j\le\alpha_{ui}\}}\quad(1\le j\le m).
```

In coordinates $`(z,x,y)`$ for the modes, free labels and references, include all unit rows and for each pair $`i,j`$ the row $`(d_{ij},e_i,-e_j)`$. Call the set of all real columns pairing to zero or one with these rows $B$. Unit rows make every column binary.

Test $`z=e_u`$ and $`y_j=\mathbf 1_{\{j\le q\}}`$ for a reference prefix of length $q$. At the free coordinate $i$ the allowed values obey

```math
\begin{aligned}
x_i=0\text{ is allowed}&\iff q\le\alpha_{ui},\\[0pt]
x_i=1\text{ is allowed}&\iff q\ge\alpha_{ui}.
\end{aligned}
```

Indeed $`d_{ij,u}+x_i-y_j`$ must be zero or one at every reference. If the first inequality fails, reference $`j=q`$ gives minus one at zero. If the second fails, $`j=\alpha_{ui}`$ gives two at one. The converse follows by inclusion of the two prefixes. Choices of other free bits are independent and always exist. Hence both values occur at exactly one length, recovering that threshold even when many thresholds agree. The $`(m+1)^{pl}`$ arrays yield distinct labeled column sets.

### Realization by the required mixtures

Take $`p=r-2`$, $`l=m=\lfloor r/2\rfloor`$ for $`r\ge3`$. Add $p$ fillers. This uses at most $`3r`$ labels. For each $`i,j`$ take its free and reference labels, all modes where $`d_{ij,u}=1`$, and enough fillers to reach $r$. Give all these masks positive weights summing to one. On words with $`(s,t)=(0,1)`$ store $`z,x,1-y`$ on the three groups and turn off the fillers and remaining bits. The hit count minus one is

```math
d_{ij}^{\top}z+x_i-y_j .
```

The loss is zero exactly when this expression is zero or one. Thus the zeros on these words recover $B$, even allowing several mode bits on. The base-two logarithm of the count is at least $`pl\log_2(m+1)=\Omega(D\log D)`$ as $n$ grows. The upper bound already applies at $`r=1,2`$.

### Completion in the specified alphabets

In dimension $`h=p+l+m`$ take $A$ to be all real rows pairing to zero or one on $B$. The initial rows remain, so no new column is allowed. To check spanning and the alphabet after completion, every unit vector is a difference of columns in $B$.

* Empty prefixes with all free bits zero give each mode unit, and the zero column belongs to $B$.
* At $`q=\alpha_{ui}`$ toggle just the free bit $i$.
* At lengths $`j-1`$ and $j$, use the **same** free bits $`x_i=\mathbf 1_{\{\alpha_{ui}\lt j\}}`$. Only reference $j$ changes.

Therefore the columns span, and every compatible row coordinate is a difference of bits. The pair is maximal on both sides with $`A\subseteq\{-1,0,1\}^h`$ and $`B\subseteq\{0,1\}^h`$. This reasoning does not presume that an arbitrary completion preserves ternary entries.

Fix a representative and an ordered basis in its column set. In any displayed member of its equivalence class, the images of those vectors are binary and determine the entire linear change. Thus at most $`2^{h^2}`$ displayed pairs lie in one class. For instance take $`m=\lfloor h/3\rfloor`$, $`l=m`$, $`p=h-2m`$ for large $h$. Even after the quotient,

```math
\log_2 N_h\ge pl\log_2(m+1)-h^2=\Omega(h^2\log h).
```

## Upper bound for all real configurations

Normalize by a basis from $A$ so the unit rows belong to it and $B$ is binary. Maximality means either complete set uniquely determines the other. Choose $`S\subseteq B`$ so the outer products $`bb^\top`$ for $`b\in S`$ form a basis of the span of all such products from $B$. With $`H=h(h+1)/2`$, store the symmetric matrix

```math
L=\sum_{b\in S}bb^\top.
```

Its $H$ upper triangular entries are integers between zero and $H$. At a real candidate row $x$ use the linear functional on symmetric matrices

```math
\Phi_x(U)=x^\top Ux-x^\top\mathrm{diag}(U),\qquad
\Phi_x(bb^\top)=(x^\top b)(x^\top b-1).
```

Here $`\mathrm{diag}(U)`$ is the diagonal vector. The second equality uses that $b$ is binary. The pinned proof also stores a maximal subset of $B$ with distinct subset sums. Every member of $B$ is a difference of two such sums by maximality, so binary readings on this subset make all the penalties nonnegative. Its size $c$ obeys $`2^c\le(c+1)^h`$ and $`c\le2^h`$. Substitution first gives $`c\le h(h+1)`$, then $`c=O(h\log(h+1))`$.

**Separate check with fewer requirements.** It suffices to exclude readings strictly between zero and one on $S$ alone. Take a longest list $`b_1,\ldots,b_c`$ from $S$ such that for each $i$ there exists a real row binary on all earlier entries with reading strictly between zero and one at $`b_i`$. Repetitions are impossible, so a longest list exists. Store only the listed binary columns, omitting the witnessing rows. Two different subset sums cannot coincide. At the last index where membership differs, its witness reads the difference as an integer plus or minus a number strictly between zero and one. Therefore

```math
2^c\le(c+1)^h\le(H+1)^h.
```

A candidate row binary on the list cannot read any member of $S$ strictly between zero and one, or the list could be extended. All individual penalties on $S$ are now nonnegative. Thus $`\Phi_x(L)=0`$ forces each to vanish. Linearity on the span gives vanishing at every $`bb^\top`$ from $B$, so all readings are binary. Conversely every member of $A$ passes both tests. The list and $L$ determine $A$, hence $B$, without recording $S$ separately. Their total encoding length, including the list length, is $`O(h^2\log(h+1))`$ bits. This proves the unrestricted upper bound.

**Why spanning alone fails.** In dimension four take $B$ to be the full binary cube. Use for $S$ the six weight-two vectors, the first three units and $`e_1+e_2+e_4`$. Their ten outer products span. The missing fourth diagonal is recovered by summing the outer products of the three weight-two vectors on indices $`1,2,4`$ and subtracting those of the first two units and the triple. Subtracting both unit products from each weight-two outer product gives all the off-diagonal directions. At $`x=(1/2,1/2,1/2,1/2)`$ every weight-two vector reads one. These six vectors span the original space. Yet the three penalties $`-1/4`$ cancel the last penalty $`3/4`$, so this row would pass both the spanning pair tests and the single sum. It fails the actual condition. This also checks the distinction between the two spans.

## Matrix correspondence

The matrix of pairings of spanning sets has real rank $h$ and no duplicates since the opposite set separates vectors. Conversely factor a binary matrix of rank $h$ as $`XY`$ through dimension $h$, with both factors of full rank. The rows of $X$ and columns of $Y$ give spanning sets. The columns of $X$ form a basis of the column space of the matrix, so all full factorizations differ by $`X\mapsto XM^{-1}`$, $`Y\mapsto MY`$. For column-vector notation on both sets this gives exactly $`(A,B)\mapsto(M^{-\top}A,MB)`$. Permuting the sets independently changes only the indexing.

For an enlargement of the same rank, restrict its factorization to the old indices. Both restricted factors still have rank $h$ because the old block does. Align that block by a change of basis. A new row agreeing with an old row on all old columns must be the same vector, so it agrees on the new columns too. The same holds with rows and columns reversed. Simultaneous additions therefore cannot hide a new corner behind old duplicates. Any proper duplicate-free enlargement adds a compatible vector on at least one side. Conversely a missing compatible vector adds a distinct row or column while preserving rank. This proves both maximality directions and the claimed bijection for ordered pairs.

## Exact and formal checks

Run these from the repository root with the pinned Lean 4.19.0 toolchain and adjacent Mathlib build.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-count
p=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
rev=49a04c91a242d20902e9cbf1258785eabf828664
python3 -B "$d/check.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Count.lean")
git show "$rev:$p/levels.py" | python3 -B -
git show "$rev:$p/prefix.py" | sed '/^if __name__/,$d' | python3 -B -c 'import sys; exec(sys.stdin.read()); print("prefix arrays and entries",check_orders())'
git show "$rev:$p/Levels.lean" | (cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
node graph/github_math.cjs "$d/review.md"
```

[Independent exact checks](check.py) used integers and rational minors.

* At mask sizes one and two, all 7 and 32,767 nonempty supports respectively gave distinct zero sets. At size three, take the two parity laws on three disjoint pairs, their union and two separate extensions of the even support by an odd atom. All five give the same 312 zeros on 2,048 words modulo unused bits. The same fixed segment, priced by the difference of two pair frequencies, exposes opposite endpoints or the full segment. Its lift includes a free line and a repeated inequality. This checks why the face set cannot simply be recovered from the target zeros.
* The four threshold tests produced 4, 125, 81 and 729 labeled column sets. The four sets in the first test merge into three classes. Every word in the tested slices agreed with the two-level comparisons, including several active modes. Every coordinate unit was a difference of compatible columns.
* Normalizing the row basis to the units, I exhausted column subsets of the binary cube containing zero through dimension three. Of 1, 4 and 93 spanning sets, respectively 1, 4 and 72 were closed. One three-dimensional closure had a fractional row in those coordinates. Canonicalizing by ordered column bases and independently by matrix permutations gave the **same partitions**, with 1, 2 and 6 classes. Changing only the new corner after repeating old restrictions produced a nonzero enlarged minor in all 2,272 cases. On the four-dimensional grid of 2,401 half-integral rows the spanning pair test with the quadratic sum gave three false positives. The extra test using the first three units and the triple eliminated them.
* [Independent Lean evidence](Count.lean) verifies both bit conditions, threshold recovery, distinct subset sums from fractional witnesses, the cardinality bound for binary vectors, propagation of the zero sum on a linear span and separation by old columns. All seven `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`. The mask embedding, geometric face argument, choice of a longest list, identification of the outer-product functional, basis quotient, full factorization argument and asymptotic counts are hand proofs.
* Replaying [the pinned configuration checks](https://github.com/amcnamara/research-complexity/blob/49a04c91a242d20902e9cbf1258785eabf828664/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual/levels.py) gave 64 and 36 labeled closures and 562,432 subset and point checks. The [prefix subset](https://github.com/amcnamara/research-complexity/blob/49a04c91a242d20902e9cbf1258785eabf828664/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual/prefix.py) gave 116 arrays and 5,888 entries. All five [pinned Lean lemmas](https://github.com/amcnamara/research-complexity/blob/49a04c91a242d20902e9cbf1258785eabf828664/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual/Levels.lean) passed with the same axiom ceiling. Those are replays of the author's evidence.

## Comparisons and limits

The [earlier prefix review](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) counted faces for other prices. Within this mixture family [OUTER](https://github.com/amcnamara/research-complexity/blob/f3effb935e7cd1b30d4b230afdbd4c7a2c67639f/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-outer/orders.md), [SWITCH](https://github.com/amcnamara/research-complexity/blob/abe47e4e2c8e31489bbe56b7d865fbd8af47e959/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch/orders.md) and [SPLIT](https://github.com/amcnamara/research-complexity/blob/cf47aff1990803018b363831c81ca6c15104c773/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-split/orders.md) also realize independent orders. The first two keep singleton frequencies fixed. The threshold construction here needs no such condition.

Fiorini, Macchia and Pashkovich already give the model and identification in [arXiv v1, section 2, Remark 3 and Lemma 6](https://arxiv.org/pdf/1806.06011v1#page=3). Their [Corollary 16](https://arxiv.org/pdf/1806.06011v1#page=7) gives a lower exponent of order at least $`h^2`$. [Theorem 18](https://arxiv.org/pdf/1806.06011v1#page=8) gives the $`O(h^2\log h)`$ upper exponent for binary and integral representatives, applicable to the restricted count by transposing. [Theorem 19](https://arxiv.org/pdf/1806.06011v1#page=9) gives $`O(h^2\log^3 h)`$ for general maximal matrices. Its quadratic count uses a longer coordinate list. Recording the extra tests separately keeps the quadratic in dimension $h$. The distinct-subset-sum observation in the parent is in [Lev and Yuster, v1, p. 1](https://arxiv.org/pdf/1005.0155v1#page=1) ([journal](https://doi.org/10.37236/604)).

**Locator correction.** For Kupavskii and Tsarev, [v1, p. 2, Theorems 3–4](https://arxiv.org/pdf/2404.17933v1#page=2) concern products of vector family sizes. Theorems 1–2 on page 1 concern vertices and facets of polytopes. The comparison in the pinned note should point to page 2. Neither product bound counts equivalence classes, so this correction leaves the proofs intact.

I searched program and historical records, semantic matches, the academic graph and current public sources for prefix counts, maximal binary matrices, two-level configurations, dissociated sets, binary scalar products and corrections. The historical index flagged staleness. Snapshots were S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 with metadata through 2026-12-29 and July 2026 Crossref links plus selected updates. Under both the preprint and journal identifiers for the main comparison, S2AG reported three citing items and no references, Crossref one reference and no citations. The dissociated-bases record yielded four S2AG citing items and no references. The stability preprint and [journal record](https://doi.org/10.1016/j.ejc.2026.104376) returned different reference counts. I used the primary preprints for numbering and checked the [configuration journal abstract](https://doi.org/10.1007/s00454-020-00181-4). Full journal versions and citation coverage remain unreconciled. Priority is open.

**Decision.** Counting the distinct zero products alone has logarithmic size at most $`O(D\log D+a)`$. With $`a=O(D\log D)`$ it cannot certify a larger order by counting supports alone. The missing step is a charge for incidences between zero sets or actual losses under a shared redesign. This review neither bounds that redesign from above nor counts realizable two-level polytopes or cones. It leaves the parent's separate signed-witness and repair claims unevaluated.
