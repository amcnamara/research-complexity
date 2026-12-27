# One grid circuit for all the permuted path sums

**GRID · formal · candidate.** Even independent permutations at *every* internal vertex leave a gap between a summed identity and correctness on individual sparse inputs. We construct a single circuit for all layouts, terminal labels, permutations and common caps up to a given maximum. The cost includes computing the local functions.

## Claim and quantifiers

Use an $`r\times r`$ grid with $`d=r^2`$, $`Q=q+2`$ edge labels starting at zero and $`\log_2 q\ge d^3`$. Each vertex has a Boolean table $`X_v`$ indexed by the labels on its incident edges. The target $Z$ is the parity of all edge labellings with an enabled tuple at every vertex. The weight of a table is its number of enabled entries, and total weight is the sum of the weights.

Use [the parent's model (1)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#model), a binary arithmetic DAG over $`\mathbb F_2`$ with free affine leaves and reuse. On **all** Boolean inputs the function must be a sum of linear projections of products of band functions. Here all projections are identities over the binary field. Each factor uses at most two consecutive rows, so the span is one, and the sum of extension dimensions is the number of products.

Take any fixed integer $`a\ge1`$. For every sufficiently large $r$ and every maximum cap $`2\le H\le\lfloor Q^{1/d}\rfloor`$, there is **one** such circuit with

```math
 \text{binary gates and total dimension}\ \le Q^{O_a(1)},
 \qquad \deg\ \le O_a(d+rH)
 \qquad (7)
```

even before formal cancellation. Its construction does not take the following tests as input.

* It computes $Z$ on every input of total weight at most $ad$.
* For every common cap $`2\le l\le H`$ it passes every summed path test below. This includes all separated placements for either band direction.
* If $`H\ge a+1`$, it errs on an individual input **inside a separated path restriction**, of total weight exactly $`ad+1`$ and maximum local weight at most $`a+1`$. Thus this one example violates correctness for every cap above $a$ in the tested range.

In particular take $`H=r`$ for linear degree, and $`a=1`$ for a failure already at cap two. The wider range in (7) makes the degree cost explicit.

A layout consists of vertex-disjoint simple paths of length at least two, with any directions. At each internal vertex keep only the tuples with labels $`(i,\pi_v(i))`$ on the two directed edges and zero elsewhere. Each $`\pi_v`$ is an independent arbitrary permutation fixing zero. At a terminal keep its prescribed path label and zeros elsewhere, and at each unused vertex keep the zero tuple. Give each retained bit its own variable. Apply $`L_l`$ from [the local calculation](site.md) at each internal vertex and the positive filter on the sole bit everywhere else. The latter takes the difference of the on and off settings. Denote the product of these functionals by $`\mathcal L_l`$, with layout and permutations understood. This is the unexpanded left-hand test of [the parent identity (2)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#reused-expansion-and-a-new-way-to-bound-its-terms). The desired matrix in all terminal labels is

```math
 \mathcal L_l Z=\bigotimes_{\text{paths }P}
                     \ \prod_{v\text{ internal to }P}^{\text{path order}} P_{\pi_v}.
 \qquad (8)
```

Each consistent sequence on a path uses one bit at every vertex, which the filters keep. There is just one such sequence for a given start label if the end label is its prescribed image, and none otherwise. This proves (8) with the convention that rows index the entering label. Empty products equal one. Reversing a path in the test exchanges its endpoint indices and inverts each local permutation. We count undirected layouts just once and may fix one direction per path.

## A circuit for bounded total weight

Begin with the [stabilized cap construction (10)–(11)](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/allpaths.md#total-weight-by-differences-of-local-caps), using the tuple orders in [the local calculation](site.md). Here are the definitions and the properties we use. For a local cap $j$ and zero-based position $`u\lt j`$, select the vector whose entry at tuple $i$ is

```math
 Y_i=X_i\sum_{h=u}^{j-1}\binom hu e_h(X_{\lt i}),
 \qquad (9)
```

where $`e_h`$ is elementary symmetric in earlier bits. For each vector of positive caps $j$, define $`G_j`$ by summing over position choices, one per vertex. In each product use a unary factor $`\sum_i Y_i`$ at every vertex and an edge factor summing $`Y_iY'_t`$ over pairs of tuples agreeing on that edge. A zero cap anywhere makes $`G_j=0`$. Put

```math
 F=\sum_{\substack{t_v\ge1\\[0pt]\sum_v t_v\le ad}}
           \ \sum_{S\subseteq V}G_{t-\mathbf1_S}.
 \qquad (10)
```

On an input of local weights $w$, once $`j_v\ge w_v`$, (9) selects the specified enabled tuple or is blank. Indeed at a one with $b$ earlier ones, the untruncated coefficient counts pairs of nested subsets of those $b$ positions with the smaller of size $u$. It is odd exactly at $`b=u`$. Increasing such a cap leaves all common choices the same and introduces just a blank position. This stabilizes $`G_j`$ in that coordinate regardless of other caps. Thus terms with any $`t_v\gt w_v`$ cancel in the inner sum. For total weight at most $ad$ the remaining box telescopes to $`G_w=Z`$, including zero weights by the zero boundary.

For a layout with $p$ internal vertices, every evaluation needed to compute $`\mathcal L_k`$ by subset inversion has total weight at most $`d+p(k-1)`$. Hence $F$ needs a correction only for pairs of a layout and design cap $`2\le k\le H`$ satisfying

```math
 p(k-1)\gt(a-1)d .
 \qquad (11)
```

For each such pair the desired change to its filtered output is $`\mathcal L_k(Z+F)`$. We can describe this change before the permutations are known. The contribution of $Z$ is (8). In a term of (10), a position other than zero at a terminal or unused vertex kills the term. Otherwise the unused vertices give scalars and terminal vectors give their prescribed labels. Every edge outside the paths has both labels fixed to zero on enabled tuples, so it contributes just repeated unary factors, immaterial on Boolean points. Expand the remaining agreement factors into sums over the path-edge labels. The internal filters now act separately. Equations (1)–(3) of [the local calculation](site.md) show that each term gives a product over paths of ordinary matrix products with local matrices $`K_v P_{\rho_v}`$ or their transposes, in the indicated coordinate convention. For (8) use $`K_v=I`$. The $`K_v`$ are fixed binary constants. This describes the discrepancy without listing any of the permutations.

## Realizing one term of the discrepancy

### Assigning the computation to bands

Assign vertices in row $i$ to band $i$, consisting of rows $`i-1,i`$ when both exist, with rows numbered from zero. Move any upper endpoint of a vertical edge down one band if that vertex is a path terminal. It still belongs to the new band and its sole path neighbor is there. Every horizontal path edge now has its two vertices assigned to the same band. A path edge joining different assigned bands is vertical, with an **internal** upper vertex in row $i$ and a lower vertex assigned to band $`i+1`$. We call it a cut edge. Each upper vertex accounts for at most one cut edge. This uses no monotonicity of the path.

In each row divide its cut edges into groups of size at most $`k-1`$. If any cut edge exists, take one globally distinguished edge as a singleton group first. Pack the remaining edges in each row with at most one incomplete group. Each group uses one of its own upper vertices as a shared table. Denote their number by $s$. They are distinct, and

```math
 s\le p,\qquad s\le p/(k-1)+r+1 .
 \qquad (12)
```

Mark these tables, and mark other internal tables in any fixed order until the number marked is

```math
 M=\max\left(s,\left\lfloor\frac{(a-1)d}{k-1}\right\rfloor+1\right)\le p .
 \qquad (13)
```

This is possible by (11). If there are no cuts, designate one of the marked tables as distinguished. Thus the distinguished table has either one index to compare or none.

### Local factors and cut labels

Use the matrix $`K_v A_v`$ or its transpose at each internal vertex, with $`A_v`$ as in (4) of [site.md](site.md). At an unused vertex put

```math
 U_v=X_{v,0}+\sum_{P} W_{v,P,1},
 \qquad (14)
```

where the first term is the all-zero tuple and $P$ runs over unordered pairs of incident edges. The row sum in (4) is taken for pair $P$ in fixed coordinate order. At a terminal use a vector with default entry $`U_v`$ and other entries the single-edge bits on the required path edge with the respective nonzero label. On the intended restriction each of these vectors is the prescribed basis vector times its one bit. Every terminal and unused table is used linearly and once per expanded term.

On uncut edges contract the common path label within the band. For each cut edge choose one index class as in [site.md](site.md#fixing-the-pools-in-advance). The two bands now sum over their **own** label for that edge in the common class. Each side multiplies the corresponding coordinate by its code row sum at the group's shared table. Both sides can read that table in row $i$. Use identical padding rows on both sides. More precisely, enumerate the binary choices of row sets for the marked data matrices as in (4)–(5), then multiply by the two copies of $B$ per shared table. For a marked table without a cut group take zero comparisons and both padding copies in its own band. These constructions are products of band functions for each fixed choice.

At the distinguished table also add the alternative in (6), replacing its two code and padding products by a single product $E$ in its own band. Both labels are still summed independently in the same class if there is a cut. Implement the alternative as a second product of bands. Sum over all row-set choices and all class choices.

To verify the result, expand the edge sums for the purpose of the proof only. For each fixed pair of cut label lists, the filters act on separate tables. On the intended layout at cap $k$ the comparison (5) imposes equality on every cut. Formula (6) does the same at the distinguished table, and kills its entire contribution at every other cap. These identities hold for each data row before summing its matrix entries. Each equal pair of labels is in exactly one class, and each data term uses exactly one of the two row sets. Unmarked matrices give the desired local matrices directly by (4). Therefore we obtain the designated term of the discrepancy at the intended cap, simultaneously for all independent permutations. At every other cap the distinguished table makes the result zero even if other comparisons no longer enforce equality.

### Other layouts and low total weight

If an internal vertex of the constructed layout is absent as an internal vertex of the tested layout or has a different incident pair there, every term vanishes. Its data matrix needs two nonzero labels on precisely the constructed pair, even for a default transition. Conversely, if the tested layout has an extra internal vertex, the construction uses it linearly as a terminal or unused table. Its nondefault single-edge bits vanish. Formula (14) restricts to $`x_0+x_1`$, whose positive sparse filter gives zero for **every** permutation and every positive cap. This rules out all other layouts, since the internal vertices and their incident pairs determine the edge set for paths of length at least two.

On an arbitrary Boolean input each nonzero expanded monomial requires an enabled bit at every vertex and at least $k$ **different** enabled bits at each marked vertex. In fact the data row differs from every code and padding row and even one copy of the group supplies $`k-1`$ distinct rows. In the alternative term $E$ it supplies $k$. This argument works before restriction to a permutation graph. The necessary total weight is at least $`d+(k-1)M\gt ad`$. Thus adding all the corrections preserves the bounded-total guarantee.

Adding the designated products over all terms, design caps and layouts to $F$ proves (8) for the one fixed circuit. In particular the decomposition is valid on the full cube. The computation never branches on which layout or permutation might be under test.

## Paying for the factors and constants

For (10), there are at most $`B_0=(2(ad)^2)^d`$ products including all cap, subtraction and position choices. Successive updates to prefix elementary symmetric functions use the old values in $`e_h\gets e_h+X_i e_{h-1}`$. The construction costs at most $`O(d(ad)^2 Q^4)`$ binary gates per product, including edge marginals by grouping tuples by label. Each selected entry has degree at most its cap. A vertex appears once in a unary factor and at most four times in edge factors, so the degree is at most $5ad$.

For each correction, deleting the cuts leaves disjoint path fragments in each band, including isolated vertices. Each open end carries a vector of code row sums restricted to its chosen class, or the class indicator in the alternative term. The labels of different open ends in the band are independently summed. Even at a shared table the code part factors as **one row sum per cut edge** and padding, once its row set is fixed. Hence ordinary matrix and vector multiplication along each fragment computes the band factor, multiplying by the padding and other scalar factors separately. Repeated appearances of a table do not introduce a free summation over its possible assignments. The only indices needed for a fragment are the ordinary path labels. Computing all data matrices naively costs $`O(d Q^3)`$ gates per product. All remaining fragment contractions, row sums, endpoint vectors, padding, the outer product and the output addition take at most $`O(d(Q^3+k))`$ further gates. These counts include the gates inside each band. It is harmless to count affine sums as binary additions.

There is one linear data or exterior contribution per vertex. Marked tables use two further products of $`k-1`$ linear row sums, or $`k\le2(k-1)`$ of them in the alternative. Thus the formal degree of each such product, with all repeated uses counted, is at most

```math
 d+2(k-1)M\le d+2ad+2(k-1)(r+2).
 \qquad (15)
```

Here (12)–(13) give $`(k-1)M\le p+(a-1)d+(k-1)(r+2)`$. Boolean reduction and cancellation are needed for the **filter identities**, with no degree savings assumed in (15).

There are at most $`2^{2d}`$ layouts by edge subsets, at most $`1+B_0`$ terms per discrepancy, at most $`2^d`$ row-set choices and two versions for the distinguished table. In the stated range and for large $r$ we have $`N\ge Q/3`$ and $`n\ge N/(2(k-1))`$. Thus each of at most $d$ cuts has at most $`8k`$ classes. The summed dimension is bounded by

```math
 B_0+2H\,2^{3d}(1+B_0)(8H)^d
 \ \le\ 2^{O_a(d\log d)}H^{d+1}=Q^{O_a(1)} .
 \qquad (16)
```

This also pays for enumerating the structural choices. Each product needs at most $`O(dQ^2)`$ matrix entries and lists of $`O(d(Q+k))`$ labels. Tabulate the binary binomial coefficients through $`\max(Q,ad)`$ by Pascal addition in $`O((Q+ad)^2)`$ operations once. Formula (3) and its diagonal case then generate all $K_v$ in $`O(d(kad+k^3Q^2))`$ operations per term and cap. This is polynomial in $Q$ even with all repetitions, and indices and wires take polynomial bit length. Constants from the permutations never occur. The gate and construction costs in (7) follow.

## An error one bit beyond the total-weight guarantee

Use a single path snaking across all columns of the largest odd number of rows at most $r$, starting at the upper left. The terminals differ by at least $`r-2`$ in row and $`r-1`$ in column, so this test is separated for any fixed band span once $r$ is large. It has at least $`d-r-2`$ internal vertices. Use identity permutations and pin both terminals to zero.

Enable the zero tuple everywhere. Distribute $`(a-1)d+1`$ extra entries among the internal vertices, at most $a$ at each. There is room since $`a(d-r-2)\ge(a-1)d+1`$ for large $r$ at fixed $a$. At each black vertex use different equal-label pairs from $`1,\ldots,a`$ and at each white vertex use pairs from $`a+1,\ldots,2a`$, with the usual grid coloring. All choices on a path edge agree only at zero. Other edges are fixed to zero. The true value is one.

Every correction has a marked table. There it requires a code or padding row outside the first $2a$ positive labels, including in the alternative. There are no such enabled pairs anywhere for **any** layout. All corrections therefore vanish individually.

Let $w$ be this vector of local weights. Consider a positive cap vector $j$ in (10). On each path edge only the default entries can agree, so every path vertex must have position zero, and all unused vertices have just the default entry. At position zero it is selected with coefficient one since it is first. The unused edge factors merely repeat the unary factors. By summing (1) over the $`w_v`$ positions, the value of $`G_j`$ on this input is therefore

```math
 \prod_v f_{w_v}(j_v),\qquad
 f_b(j)=\sum_{h=0}^{j-1}\binom b{h+1},
 \qquad f_b(0)=0.
 \qquad (17)
```

Indeed $`\sum_{p=0}^{b-1}\binom ph=\binom b{h+1}`$ by counting subsets by their largest member. For a fixed $t$ the inner sum in (10) is now $`\prod_v\binom{w_v}{t_v}`$. The complete telescoping box gives one. Since $`\sum_v w_v=ad+1`$, the only omitted term inside that box is $`t=w`$, also one. Thus $`F=0`$ and the constructed circuit errs. This works at every integer $a$, with no power-of-two condition. The permutations could also be varied independently away from the reserved rows.

## Consequence for the degree threshold of these tests

The order of (7) is tight for this simultaneous family in the given model. This comparison uses only the earlier lower-bound argument. Write $`D=d+h`$ for the output degree after cancellation. A nonzero summed test already forces $`D\ge d`$ since the filters require a bit at each vertex. At cap $H$ take identity permutations and use the [diagonal lanes and moving gap](https://github.com/amcnamara/research-complexity/blob/a8b2d798668c99b77405a6a85a30fea5125059a7/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-bands/gap.md#forcing-a-gap-for-every-choice-of-high-filters) for any bounded band span $L$ and total dimension $`R\le Q^c`$. The proof after its equation (2) requires only the filtered identity. There are $`m=\lfloor c\rfloor+2`$ paths of height $`T=r-2m+1`$ with variation at most $`B=L+2m-1`$ in either orientation. It gives $`h\ge H(\lceil T/B\rceil-1)`$ for large $r$.

For the area term take cap two and the [short separated paths](https://github.com/amcnamara/research-complexity/blob/69dc3e1d7a4e89b7a26b022c3b3c84d6483cbd70/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-sparse/barrier.md#one-test-for-all-band-positions) with $`m'=\Omega(d)`$. Expand each $`L_2`$ as the positive filter plus the weight-above-two filter. A term using the latter at more than $`h/2`$ internal vertices vanishes by degree. Each high filter uses at most $`2+Q+\binom Q2\le Q^2`$ settings by subset inversion, and all other filters two settings. At any common setting the matrix has rank at most $R$, by separation and binary expansion of each extension projection. The rank bound is $`Q^{m'}\le2^{2d}R\,Q^h`$, so $`h=\Omega(d)`$. In fact one common cap $k$ between two and $r$ would suffice for this argument by using at most $`2+\sum_{i=1}^k\binom Qi\le 2Q^k`$ settings at each of at most $`h/k`$ high filters and absorbing the extra factor of two per table.

Thus the necessary excess is $`\Omega(\max\{d,rH\})`$ and the construction matches its order even with the bounded-total condition. For the single-cap version take $`H=k`$ and use the height and area tests at that cap. The lower bounds allow mixed orientations within products. The upper bound needs only horizontal factors. The actual per-table promise for unbounded $`k=O(r)`$ remains a separate question.
