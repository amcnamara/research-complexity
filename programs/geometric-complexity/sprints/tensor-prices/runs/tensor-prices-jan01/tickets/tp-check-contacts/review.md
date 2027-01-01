# Independent review of contact costs and dilation

**Confirmed.** I reviewed [flags.md at the assigned revision](https://github.com/amcnamara/research-complexity/blob/0472b75f210815668f2ea2896af33010f7d6fefd/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-escape/flags.md) for `tp-escape`, checking the recorded SHA-256. These verdicts cover the five submitted claims. They exclude later files, tuple applications and claims about the cost of exact factorization by term count.

| Test | Verdict |
|---|---|
| Every nonempty real polytope | $`d\le f\le\eta\le e`$ |
| One body per size, every mixture | $`f=\eta=e=d`$ with $`a=\mathrm{xc}(Q_*)=n^{O(1)}`$, unconditionally |
| Positive support including losers | At most $a+d$ integral rectangles |
| One dilation for prescribed $`\epsilon\gt0`$ | Width at most $a+d$, entrywise between $`(1-\epsilon)S`$ and $S$, exact on contacts |
| Exact weighted sum for that same table | Individually dominated atoms, total weight at most $d+a+1$ |

Use the [direct objective and projection conventions](../../../../TRANSFER.md#1-the-actual-table). Here $`r=\lfloor n/12\rfloor\ge3`$, $`k=3r`$, $`d=\binom k2`$. Retain every word and vertex pair, including duplicates in the projected sums. The charge is for inequalities and for the stated terms or weights. Real coefficients, arbitrary nonnegative factor functions and nonuniform choices are allowed. No encoding bound on a dictionary or dilation is needed.

**Exposure.** From `tp-check` I knew the brief, run questions, program background, supplied controls and opening price laws. I had seen the commit title claiming one factor per dimension, which disclosed the direction. I had not read this proof. Before opening it I froze tests with distinct pure winners, nested mixture supports, near ties and zero word losses at losers. Pair words alone did not give me the lower triangle. I use the source's two modes and check a changed ordering below. I independently check the common comparison list by rational witnesses and the losing values by a uniform finite sum bound.

## How one vertex sees a full triangle

Let $X$ be the convex hull of the indicators of all pairs in each mask. Mixture rows give precisely $`w\in X`$. Each coordinate sum over pairs incident to a label is $r-1$ times its marginal. The total is $`\binom r2`$. Thus $w$ recovers the objective, and each word loss is affine in $w$. For a pure row, let $j$ count labels that belong to its mask and are set in the word. Direct substitution gives

```math
 M=t(1-s)+(s-t)j+\binom j2
   =\frac{(j+s-t)(j+s-t-1)}{2}\ge0 .
```

Use mode $`(s,t)=(0,1)`$ to vanish on one and two hits and charge one on no hit. Mode $`(0,0)`$ on two labels reads the pair.

Start with a core of $r$ labels and the empty mode $01$ word. Group single replacements by the **omitted** core label $i$. For each group insert each outside label $j$ in turn. The mode $01$ word uses $i$ and the earlier insertion labels in this group. It misses the current mask. It hits once on any earlier mask of this group, and once or twice on any other earlier mask. The source's grouping by inserted label also works since an earlier group supplies its inserted label and an earlier member of the same group retains $i$.

Next insert a fixed outside pair and delete each core pair in turn. Test the deleted pair in mode $01$. An earlier deletion differs, hence retains one or both tested labels, and a single replacement removes at most one. Finally fix the holes and insert each other outside pair, testing that pair in mode $00$. No earlier mask contains it. The count is

```math
 1+r(k-r)+\binom r2+\binom{k-r}2-1=d.
```

The triangular array has unit diagonal. In particular the masks are affinely independent, so $X$ has dimension $d-1$.

At each step restrict the previous maximizing face of $Q$ to the maximizers of the next pure objective within it. A sufficiently small positive perturbation by that objective exposes exactly this new face. Indeed each vertex outside the previous face has positive gap and there are finitely many vertices. Normalize after each step. Each prefix now has positive weight on all its masks and keeps every vertex of the last face. This also validates the source's single geometric parameter by taking the leading nonzero coefficient of each finite comparison polynomial. Pair all words with one final vertex. Diagonal entries are positive contacts and every later column on an earlier row is a zero contact. Off-contact freedom cannot help a rectangle cover two marks.

Consequently even a fractional cover costs at least $d$. Each nonnegative rank-one atom has rectangular support and misses all forbidden zeros. At a positive contact the total weight of atoms meeting it is at least one by individual domination. This proves $`f\le\eta`$ also for infima. Exact contact summands have the required domination and may take unit weights, giving $`\eta\le e`$.

## Why a polynomial lift suffices

### Which comparisons are needed

Triangulate $X$ by flags of nonempty faces, coning the subdivided boundary of each face to its vertex mean. These means lie in relative interiors. Induction on dimension gives compatible triangulations on intersections. Label a mean by the dimension of its face. Each maximal simplex has exactly one vertex of every color from zero through $d-1$.

In the fixed positive-sum hyperplane the $d$ vertices of any maximal simplex are linearly independent. Scale each column to the sum of its face vertices. Scaling is positive and each entry is at most $`2^k`$. The simplex is the nonnegative cone of these columns intersected with the hyperplane. The signed cofactor rows specifying its cone have integer norm at most $`H_0=d!\,2^{k(d-1)}`$ in $`\ell_1`$ by determinant expansion. Its bit length is polynomial. It suffices that every test $`b^\top w`$ with $`b\in\mathbb Z^d`$ and $`\|b\|_1\le H_0`$ have one weak sign on each closed winning cell. Take a simplex through a relative interior point of the cell. Any defining inequality tight there must vanish on the cell, since a nonconstant affine form crossing zero there would take both signs. This includes point cells.

### A common list for real input, including ties

I checked the [1982 theorem of Lenstra, Lenstra and Lovász, Proposition 1.39, page 525](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf#page=11) (established). For rational $y$ and rational $`0\lt\tau\lt1`$ it gives integers $`q,v`$ in polynomial bit time with

```math
 1\le q\le 2^{d(d+1)/4}\tau^{-d},\qquad \|qy-v\|_\infty\le\tau.
```

Use $`\tau=1/(8H_0)`$, the next power of two $U$ bounding the denominator and the least power of two $`N\ge U/\tau`$. Only the rounded input to this theorem needs a short encoding. For residual $R$ at scale $`s=\|R\|_\infty\gt0`$, a rounding error at most $1/N$ on $R/s$ gives

```math
 R'=qR-sv,\qquad \|R'\|_\infty\le(\tau+U/N)s\le2\tau s .
```

At each coordinate attaining the norm, or already zero, $`R'_i/s`$ is an integer of absolute value below one. Thus each positive round removes at least one nonzero coordinate and none return. Zero scale is absorbing. The process ends within $d$ rounds.

The continuous digit ramp in the pin agrees with the floor decision at exact integers. With earlier digits exact the current scaled input differs from the original by an integer after division by $s$. Hence the first interior digit requires a fractional part strictly between $`1-1/(2K)`$ and one, where $`K=4d^2`$. Of the $K$ equally spaced offsets at most one fails per coordinate. The top place $2N$ suffices even at positive saturation. Successful digits give a shifted floor, hence the required approximation also at negative saturation. Independent choices over rounds give total failure probability at most $`d^2/K=1/4`$ per point, conditioning on the history.

The rational computation has polynomial-size Boolean circuits by unrolling the fixed polynomial time bound. At endpoints the scaled Boolean gates act exactly. The positive and negative parts of a coordinate are bounded by $s$, so clipping each by a bit selects either both parts or neither. Signed sums of these selections implement the integer update. All graphs have polynomial size with rational constants of polynomial bit length. At failed digits they are still continuous homogeneous graphs.

**Independent check of simultaneous success.** Consider even the unselected graphs. Under any fixed branch choices every comparison, scale and digit endpoint test is a homogeneous rational form of polynomial bit length. A common denominator within a graph is the product of edge denominators, as a path in an acyclic graph uses each edge at most once. Summing over at most exponentially many paths adds only polynomially many bits. Each form can be cleared separately.

Every realized sign pattern of all these forms has a representative in the unit box with polynomial bit length. Keep its equalities and require each signed strict form to be at least a common margin $`0\le h\le1`$. A positive margin exists by scaling and finiteness. Maximize it at a vertex of this bounded polytope. Cramer's rule uses just $d+1$ independent tight constraints regardless of the total number, giving the claimed bound. This argument preserves exact ties and does not require the representative to lie in $X$. Every graph's success is the same there as at the original point. Thus there are at most $`2^{\mathrm{poly}(n)}`$ relevant representatives. The probability that any lacks a successful graph after $p$ independent complete trials is at most this count times $`4^{-p}`$. Fix a polynomial list making it below one. This is an existence proof, with no random choice at evaluation time.

### Turning comparisons into one physical body

Retain all maxima, including norms and the positive part of each violation $`\|R'\|_\infty-2\tau s`$. Split linear signals into differences of convex expressions with nonnegative coefficients on earlier maximum variables. For a maximum of two differences, cross-add their negative parts before the maximum and subtract the sum of the negative parts afterwards. This needs one convex maximum per original binary maximum, even with reuse. Two lower inequalities per maximum suffice because true evaluation is the componentwise least feasible vector by induction. For $G$ such variables LP duality gives

```math
 \min_{Ay\ge Bw}\mathbf1^\top y
   =\max_{z\ge0,\ A^\top z=\mathbf1} w^\top B^\top z .
```

The left side is attained and finite on all real $w$. The dual image is a nonempty polyhedron bounded in each signed coordinate direction, hence a polytope. Put $`-B^\top z`$ in the label-pair slots of the original space with all other slots zero. The minus sign cancels the objective's negative pair coefficients. This is a single body $`Q_*`$ of cost $`a\le2G`$.

On a closed winning cell its support sum is affine. Convexity gaps of the individual maxima are nonnegative and sum to zero on every segment, so every signal is affine there. Select a successful graph at a relative interior point. Its rounded digits and their slacks from the scale are nonnegative. Endpoint equalities, zero violation outputs and the zero terminal norm persist on the entire cell. Thus the same integers work there through the last positive round of the selected point. At a vanished scale the update is valid with those integers as both sides are zero.

For each allowed $b$, until the first nonzero $`b^\top v`$ the residual pairing is a positive multiple of the initial one. In that first nonzero round,

```math
 q b^\top R=s b^\top v+b^\top R',\qquad
 |b^\top R'|\le2\tau H_0s=s/4 .
```

This integer has magnitude at least one. Its sign controls the pairing at positive scale, and a vanished scale gives zero. If there is no such round, termination forces the pairing to vanish. This verifies the required sign refinement, with no external comparison conjecture.

## Shared terms, support and actual losing values

For a vertex $q$ choose a maximal simplex containing its entire winning cell, arbitrarily if empty. Let $`z_{qi}`$ be its vertex of color $i$. Global barycentric coordinates extended by zero outside each vertex's star are well-defined because only the shared face has positive coordinates on a simplex intersection. Sum these coordinates by color to get $`\alpha_i(w)`$. At any contact with $q$, every color of positive mass selects exactly the vertex used by that simplex. Consequently, writing $`g_x(w)`$ for the word loss,

```math
 H(w,x,q)=\sum_{i=0}^{d-1}\alpha_i(w)g_x(z_{qi})
```

is nonnegative everywhere and equals $M$ simultaneously on all contacts. No row factor depends on $q$. This gives $`e\le d`$, closing all three contact costs.

In a lift achieving $a$, choose one feasible preimage per vertex, fixed across objectives. The optimum is attained and finite since the image is $`Q_*`$. Pair an optimal dual vector for the objective with the inequality slacks of each preimage. The equations have zero slack, affine constants cancel and there is no extra constant term. Thus $T$ has nonnegative width at most $a$ even with unbounded fibers. Supports of these terms and the $d$ contact terms give the integral cover. If $T$ is positive a deficit term covers the entry. Otherwise $H=M$, so all positive contacts and no zeros are covered.

**One scale across the continuum.** On each closed winning cell, $H$ is affine for *every* column since its row coordinates are affine there. So are $M$ and $T$. Take all vertices $v$ of all these cells and all columns $j$. An explicit finite choice is

```math
 C=1+\sum_{v,j:\ T_{vj}\gt0}\frac{|M_{vj}-H_{vj}|}{T_{vj}} .
```

Zero denominators have zero discrepancy. Interpolate both discrepancy and deficit at the same vertices of any containing cell, using the triangle inequality. This gives $`|M-H|\le CT`$ even arbitrarily near ties. Bounding $M/T$ itself on losers need not work.

Let $J$ count **all** columns and choose $`\delta=\min(\epsilon,1/(1+J))`$ and $`L=2C/\delta`$. Dilation preserves lift cost in both directions, all vertices correspond by $`q\mapsto Lq`$, and the new deficit is $LT$. On its actual table,

```math
 S_L=M+LT,\qquad P=H+(L-C)T,\qquad
 0\le S_L-P\le 2CT\le\delta S_L .
```

The $d+a$ available terms of $P$ are nonnegative, individually dominated by $`S_L`$, and together exact at contacts. For each column use the additional atom supported on it with values $`(S_L-P)/\delta`$ there. This is a single outer product with the column indicator, individually dominated everywhere. Weight $`\delta`$ on each gives exact equality with total charge at most $`d+a+J\delta\le d+a+1`$. This can use $J$ additional terms. The first unproved step for an exact small-width conclusion is compressing the losing-column correction by **number** of terms or finding another joint representation.

## Reproduction and comparison

[Exact controls](seam.py) use $n=36$. The negative pair hull gives 84 distinct pure winners. Two orders each give 36 marks and a common vertex for all prefixes. Intersecting the zero faces of later words gives a flag since each prefix of length $h$ has affine dimension $h-1$ and the remaining independent equations force the matching upper bound. Swapping the last two marks changes only the penultimate face. On these two adjacent simplices a test segment scores the last two outside pairs, which both vanish on the earlier faces and tie at the full mean. It separates the two exceptional means by $6/77$.

I tested this restricted example at ties and down to mass $`2^{-300}`$, including both signs of discrepancy. For $`\epsilon=1/13`$, $C=3$ and $L=824633720832$, the check charges all $`2\cdot 2^{36}`$ columns. It passed 65,536 evaluations with repeats, including 16 losers with zero word loss and a positive value of $H$. It uses the endpoint budget $`J\delta=1`$. This segment only tests the two simplices. The global lift is justified by the argument above.

[Lean](Contact.lean) checks color sharing with the stated vertex selection property, the uniform bound from simultaneous finite interpolation, dilation and column correction, and combining two given factorizations by disjoint union. The row type is arbitrary. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for all five theorems. The triangle, geometric and bit-size arguments, comparison lift, LP duality and identification of their outputs with these hypotheses are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-contacts
python3 -B "$d/seam.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contact.lean")
```

**Attribution remains open.** The [earlier regional review](https://github.com/amcnamara/research-complexity/blob/9f1847f9ed55d239d322a771bdcab9d1b8062e2c/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-check-local/review.md) checked a separate factorization per region using [Black et al., v1, Sections 4 and 6–8](https://hexagonmath.org/pdf/2612.00451v1#page=10). The index flags changed source bytes. I compared the edits, including the singleton clarification outside this range. This check uses the established rational theorem directly. The [shared-region argument](https://github.com/amcnamara/research-complexity/blob/675d4b589b8aa2aed5d5f0ae347bd8f114321a0a/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-shared-regions.md) assumes a starting joint witness for its shifted price. Here coloring gives exactly $d$ common terms on contacts without such a witness. The [offset construction](https://github.com/amcnamara/research-complexity/blob/73eda8e451684e494278509b412b321342d633b1/programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-layers.md#5-a-common-finite-set-of-rounding-choices) and [flag colors](https://github.com/amcnamara/research-complexity/blob/73f31f4dfa139370a07ddc454445ca644e714b5d/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/order.md#2-flags-and-the-first-ceiling) have prior project uses. Compare [Fiorini et al., Section 5.3](https://arxiv.org/pdf/1111.0444#page=17) for fooling sets and [Fawzi and Parrilo, Lemma 1](https://arxiv.org/pdf/1404.3240#page=6) for the finite exact gauge.

I used program, historical and semantic searches, the academic index and primary texts. The older local index was stale. Citation checks included the preprint and journal IDs for the rectangle comparison. S2AG CS (10 November 2026), Crossref links (July 2026) and arXiv metadata (through 29 December 2026) have partial coverage, especially for recent Hexagon work and older papers. No exhaustive literature or edition comparison is implied.
