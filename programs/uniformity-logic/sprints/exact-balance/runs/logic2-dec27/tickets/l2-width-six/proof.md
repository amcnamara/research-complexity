# One bit about distance three breaks finite generation

WIDTH · `logic2-dec27/l2-width-six` · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Consider finite simple undirected graphs of maximum degree three with a fixed finite vertex alphabet. At every centre retain the closed radius-three ball with its colours and true degrees, deleting only the edges with both endpoints at distance three. The histogram counts exact rooted isomorphism types on **one graph**. Disjoint union adds histograms. Include the empty graph for the monoid.

**Negative result.** For every integer $`c\ge13`$ one can fix an alphabet and a single linear equation on such counts whose attainable sizes are precisely

```math
\{2c s^2 : s=1,2,3,\ldots\}. \qquad (1)
```

In particular one fixed choice $`c=13`$ suffices. The histogram monoid for that alphabet is neither finitely generated nor semilinear. The alphabet is finite before the size is given. The assertion concerns failure in general and makes no assertion for a singleton alphabet.

In fact the equation uses only the **coloured star** at each centre and the one additional uncoloured bit

```math
e(x)=[\,|\{y:d(x,y)=3\}|=9\,].
```

Removing the specified edges preserves distances from the centre, by shortest paths. No labels or internal edges of the last layer, or even its true degrees, are used. The bit records the number of **distinct** endpoints through an equality test. Multiple paths to a single vertex contribute just once.

## 1. Transmitting commutation through six edges

Give vertices a black or white role, a phase in $`\mathbb Z/c\mathbb Z`$ and a finite record specified below. These are fields of a vertex colour. Require a black vertex of phase $i$ to have precisely three white neighbours, one each at phases $`i+a`$ for

```math
a\in D=\{0,1,4\}.
```

At white require the reverse with phases $`i-a`$. Across the phase-preserving edge require equal records. These are star tests. All vertices have degree three. The phase-preserving edges form a perfect matching. Index each matched pair by its black member $x$ and write its vertices as $`B_x,W_x`$. For each $`a\in D`$ the edges of offset $a$ go from $`B_x`$ to $`W_{T_a x}`$ for a **permutation** $`T_a`$ of the pairs, by the two star tests. Write $`T_0=\mathrm{id},T_1=H,T_4=V`$. A crossing by $H$ increases phase by one and a crossing by $V$ increases it by four.

**Return test.** Impose $`e(B_x)=1`$ at every black vertex. Given the star tests this is equivalent to $`HV=VH`$.

Indeed a nonbacktracking walk of length three from $`B_x`$ has offsets $`a,b,d\in D`$ in that order, with $`a\ne b`$ and $`d\ne b`$. It ends at $`W_{T_d T_b^{-1} T_a x}`$ with relative phase $`a-b+d`$. The twelve walks give this table.

| Middle offset $b$ | Values with $a=d$ (one walk each) | Value with $`a\ne d`$ (two walks) |
|---:|---:|---:|
| 0 | $`2,8`$ | $5$ |
| 1 | $`-1,7`$ | $3$ |
| 4 | $`-4,-2`$ | $`-3`$ |

The nine values and the three direct offsets are distinct modulo $c$, since all lie between $`-4`$ and $8$. Every endpoint is white and outside the first layer, hence at distance exactly three. Every distance-three vertex arises. The minimum of nine is attained precisely when each of the three indicated pairs has coincident endpoints. The pair with $`b=0`$ tests $`VH x=HV x`$. Conversely commutation of $H,V$ implies equality for all three pairs, since their inverses also commute. This proves the test. In particular a different return cannot compensate for a failed equality.

The star rules by themselves exclude four-cycles, since three edges of one would end at a direct neighbour. With commutation, the two walks for $`b=0`$ make a simple six-cycle. Their interior vertices are distinct by the different phases on either branch. No later edge between third-layer vertices participates.

## 2. Exactly the prescribed number of pairs per cell

The **cells** are the phase-zero pairs, a set $Z$. Put

```math
h=H^c|_Z,\qquad v=(H^{-4}V)|_Z .
```

Both maps preserve phase zero and are commuting permutations of $Z$. For example $`H^{-4}V`$ commutes with $H$ by the return test. Every pair has a unique expression $`H^i z`$ with $`0\le i\lt c`$ and $`z\in Z`$. Its phase gives $i$ and applying $`H^{-i}`$ gives $z$. There are exactly $`2c|Z|`$ vertices. This uses neither a restriction on the periods of $h,v$ nor a connectedness assumption.

We may impose any fixed finite rule on a cell letter and the letters at its horizontal and vertical successors and predecessors. Use a record consisting of the centre letter and four predictions in those directions. Verify the rule on that record. Require equal records on every $H$ edge except those leaving phase $`c-1`$. On such a wrap edge check that the source predicts the target's letter to the right and the target predicts the source's letter to the left. On a $V$ edge leaving phase zero check the analogous forward and backward vertical predictions. All are coloured star tests, since the offset identifies the neighbour and both vertices of a pair have the same record.

Indeed the record is constant on $`z,Hz,\ldots,H^{c-1}z`$. The wrap edge ends at $`hz`$ and the vertical test from $z$ ends at $`Vz=H^4 vz`$ in the block of $`vz`$. Both predictions are therefore real on each tested edge. This also handles a neighbour which is the cell itself, or a predecessor equal to a successor.

Conversely, given a finite system $`Z,h,v`$ with commuting permutations and legal cell letters, take pairs indexed by $`(z,i)`$ at phases $`0\le i\lt c`$. Define $H$ by advancing the second coordinate one step, applying $h$ to the first exactly at wrap. Let $`U(z,i)=(vz,i)`$ and $`V=H^4 U`$. Commutation of $h,v$ gives commutation of $H,U$ also at wrap. The three offsets now yield a simple cubic bipartite graph. The three neighbours are distinct by phase, even on one cell. Copy the true record of $z$ onto both vertices of each $`(z,i)`$. This inverse construction meets all tests, with no extra vertices.

## 3. The fixed square rule

Use the [SYMMETRY sign and multiplier rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) and the [CLOCK unique-corner extraction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). Here the corner count is directly available. We give the details to specify the whole finite filter and its treatment of extra components.

Use flags $X,Y$ constant along $v,h$ respectively. A corner carries both. A horizontal comparison is cut on entering $X$ and a vertical comparison on entering $Y$. The permutations are still total and commute across all cuts.

**Signs.** Each letter has a sign. Allow exactly

```math
(-,-),\quad(-,0),\quad(0,+),\quad(+,+)
```

on uncut horizontal steps. At a first column ($X$) forbid positive, at a last (next column has $X$) forbid negative. Vertically use the same comparisons and endpoint tests with signs reversed and flag $Y$. A segment between consecutive cuts contains exactly one zero, including a singleton. A cycle without cuts has no zero.

In any joint orbit, $v$ permutes the horizontal cycles transitively and preserves $X$. Thus either every horizontal cycle has cuts or none does. The same holds vertically. Only one direction having cuts is impossible since it would require a zero and the other direction forbids all zeros.

**Exclude an orbit with no cuts.** Give each letter a digit $`D_x\in\{1,\ldots,6\}`$, a pair $`(p_x,q_x)\in\{(2,1),(1,3)\}`$ and carries $`L_x,R_x\in\{-1,0,1,2\}`$. On each uncut horizontal step keep the pair constant and pass $`R_x`$ to $`L_{hx}`$. On each uncut vertical step require

```math
p_x D_x-q_x D_{vx}=R_x-L_x .
```

If there are no cuts, sum this equation around a horizontal cycle. The carries cancel, and $v$ takes the cycle bijectively to the next one by commutation. Its positive digit sum is multiplied by two or divided by three. Returning to the same cycle after a positive number of steps would give $`2^a=3^b`$ with $`a,b\ge0`$ and $`a+b\gt0`$, which is impossible. Thus every orbit has both kinds of cuts and contains a corner, by going horizontally to $X$ and then vertically to $Y$.

**One equation.** Let $f$ count vertices failing any test imposed at them in Sections 1–3, using the bit only at black centres. At a black centre test the outgoing edge requirements by the phases. At white test the reverse star. Malformed stars fail regardless of other checks. Let $k$ count black centres of phase zero whose centre letter carries both flags. Each is a sum of histogram coordinates. Impose just

```math
2f+k=1. \qquad (2)
```

Thus all tests hold and there is exactly one corner $z$. In particular $Z$ is nonempty and is a single joint orbit.

**No shift at a seam.** Let $w,u$ be the least positive $h,v$ periods of $z$. Commutation and transitivity make the map $`(i,j)\mapsto h^i v^j z`$ from $`0\le i\lt w`$, $`0\le j\lt u`$ onto. If two images coincide, undo the horizontal displacement of the second and the vertical displacement of the first. This gives $`h^{i-i'}z=v^{j'-j}z`$. The left side has $Y$, the right side $X$, so both are $z$. Minimality of the periods gives equal coordinates. The only flagged column and row are zero, since another would intersect the opposite flag in a second corner. Counting sign zeros first by rows and then by columns gives $`w=u`$. Consequently $`|Z|=w^2`$. The entire graph is connected, since an $H$ or $V$ step can be followed by a matching step and the decoded cell permutations reach all cells.

**Every side works.** Take the modular square of side $`s\ge1`$ with flags at column and row zero and signs given by column minus row in the chosen representatives. To supply the digits start the first row with $`\alpha=1`$. Choose $`(p,q)=(2,1)`$ when $`\alpha\le3`$, otherwise $`(1,3)`$, and use $`\beta=p\alpha/q`$ for the next row. Both slopes stay in $`[1,6]`$. At column $j$ take

```math
D_j=\lfloor(j+1)\alpha\rfloor-\lfloor j\alpha\rfloor,\qquad
C_j=p\lfloor j\alpha\rfloor-q\lfloor j\beta\rfloor,\qquad
(L_j,R_j)=(C_j,C_{j+1}).
```

The floor errors give $`-p\lt C_j\lt q`$, and differences give the vertical equation. The last row can compute an unused successor. The two wraps have their comparisons cut. This supplies finite letters of the stated ranges, including when $`s=1`$. Section 2 now gives order $`2cs^2`$, proving (1).

## 4. Two obstructions to replacement

Each histogram satisfying (2) is indecomposable. Indeed every nonempty graph passing all the local tests has a corner, before the bound on their number is used. In a decomposition into two attainable nonzero histograms, nonnegativity would give zero failures on both sides, hence at least two corners in total. There are indecomposable histograms of infinitely many weights by (1). Equivalently, **every** realization of such a histogram is connected, so no bounded-component replacement can work.

Moreover, intersecting a semilinear set with (2) and summing coordinates gives a unary Presburger set and hence an ultimately periodic set of sizes. The successive gaps in (1) are $`2c(2s+1)`$, which diverge. This is a contradiction. Both arguments work even on the histogram of just coloured stars with the bit $e$, and so also on the richer histogram in the question.

The bit can change while **every** degree-labelled, coloured induced two-ball stays the same. On any sufficiently large constructed square, choose two different black phase-zero vertices with identical coloured rooted two-ball types. They exist by finiteness of the alphabet and the degree bound. Write $`\tau`$ for the transposition of the corresponding pair indices. Replace $H$ by $`H\tau`$, keeping all records, colours and other edges. The phase tests still hold and each vertex has the same coloured star, since the swapped endpoints have matching colours on each side.

In both graphs each induced two-ball is a tree by bipartiteness and absence of four-cycles. It is recovered from the centre's neighbours and their coloured stars by deleting one copy of the centre colour at each neighbour before attaching its children. At either changed edge the substituted neighbour has the same old star as the original one, by the chosen two-ball isomorphism and uniqueness of the offset-one neighbour. This proves the per-centre assertion. Yet $`\tau`$ does not commute with $V$, which sends its support to phase four. Thus $`H\tau`$ does not commute with $V$, and some black vertices lose the bit. The example exhibits the local difference. The impossibility of replacement follows from (1)–(2), independently of this switch.

## 5. Keeping the existing clocks

The square counterexample needs no machine premise. There is also an exact transfer for the [reviewed one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). For the original fixed machine take its original $`c=8(q+10)+11`$, where $q$ is the old letter alphabet size. In particular $`c\ge13`$. Do **not** recalculate $c$ from the new vertex colours. Add the original local machine tests to the record check. For the machine with legal accepting transition counts $`A_M`$ this gives exactly

```math
\{\,2c(t+1)^2 : t\in A_M\,\}. \qquad (3)
```

Here is why the transfer uses only the indicated letter predictions. In the [clock rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero) a row carries a common state and joint instruction or an accepting stop, checked on uncut horizontal steps. Each cell has symbols and head bits. At the first row require blanks and heads at the first column. Check the joint reads where heads stand, reject illegal boundary moves, and compare the next row at this column with the update from the current column and its two horizontal neighbours. Ignore sources across cuts. The last row must allow an accepting stop and has no outgoing comparison. If a flag for a last column or last row is needed in a neighbouring letter, store that flag and check it at its own centre against the next flag $X$ or $Y$. These are all five-letter checks. A side $s$ gives $`s-1`$ actual transitions by induction on the rows. Conversely a legal history of $t$ transitions fits the $`t+1`$ rows and columns, because a head cannot travel more than $t$ cells. Both endpoint tests apply when $`t=0`$. This uses the reviewed one-sided convention, including zero cost for a legal stop.

The new witness is coloured and cubic. The filter preserves the set of **orders**, with the same multiplier, the same transition count and no extra vertices, even though the graph encoding changes. The old map writing unary order in $`O_M((t+1)^2)`$ time is unchanged. The existing binary reductions for a fixed clock can use the identical output string. There is no implication here about the time needed to decide from an order alone. For example (1) admits the elementary test of divisibility by $2c$ and a positive perfect square quotient.

The [verified two-ball theorem](https://github.com/amcnamara/research-complexity/blob/b5d381bc729e2b9fc3b5ae061b3640adac6a6442/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md) concerns induced two-balls including degrees and boundary edges. The present result locates a failure upon adding the single bit $e$. The [ordinary rank-four contact rule](https://github.com/amcnamara/research-complexity/blob/c5870291674fc15d9f12895527fef6b53c4d7d6e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-four/contacts.md) uses sets of signatures, and the language has no supplied vertex colours. This proof does not identify those signatures with $e$ or realize the filter by such a sentence.
