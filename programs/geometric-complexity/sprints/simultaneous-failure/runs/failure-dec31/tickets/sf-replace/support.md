# How many disjoint pairs can a space of column functions cover?

**REPLACE · [recourse](../../../../../../OBLIGATIONS.md) · author proof, unreviewed.** [Sprint](../../../../SPRINT.md). The cubic decision remains open. Only the structural lower bound is considered here.

In every replacement one can test disjointness at a maximizing translate for each price. Even if we let the replacement use a different function for every disjoint entry and freely choose signed coefficients, a list of $`D^{3/2}`$ real spaces of dimension at most $`k/32`$ misses almost every disjoint entry on a restriction of the sprint panel. On all data labels the necessary list size is exponential, even for spaces of sufficiently small **linear** dimension. This is an obstruction to sharing the functions of the word across groups. Counting the actual inequalities still requires a bound on how many different functions one inequality can supply.

## 1. A support inequality

Use $h$ labels. Let $V$ be a real linear space of functions on all subsets of $`[h]`$, of dimension $d$. Say $V$ covers a disjoint pair $`(A,B)`$ if there exists $`f\in V`$ such that

```math
 f(B)\ne0,\qquad f(B')=0\quad\text{whenever }|A\cap B'|=1 .
 \qquad (1)
```

Allow arbitrary behavior at larger intersections, arbitrary signs and unbounded magnitudes. There are $`3^h`$ disjoint pairs, including empty sets.

**Theorem.** The fraction $p$ of these pairs covered by $V$ satisfies

```math
 p^2\le 2^d(17/18)^h .
 \qquad (2)
```

In particular, this bounds the disjoint support of any ordinary rank $d$ real matrix zero at all singleton intersections, by taking its row space. For an arbitrary list of spaces of dimensions $`d_j`$ the covered fraction is at most

```math
 (17/18)^{h/2}\sum_j 2^{d_j/2} .
 \qquad (3)
```

The list can depend on the whole instance. Only the list is fixed across cells. The choice of space and vector within it can see both arguments. Randomizing these choices cannot enlarge the union.

### Proof

Write $`y_B`$ for evaluation at $B$ in the dual of $V$. Put $`S_A=\mathop{\mathrm{span}}\nolimits\{y_{B'}:|A\cap B'|=1\}`$. For disjoint pairs let $`K(A,B)`$ mean $`y_B\notin S_A`$. This is exactly (1), by finite dimensional linear separation.

Draw a fair subset $T$ of the labels. Independently given $T$, sample $A$ outside $T$ and $B$ inside $T$ with bit probability $`2/3`$ each. All coordinates here and in subsequent masks are independent. Each label belongs to $A$, to $B$ or to neither with probability $`1/3`$ each. Thus $`E=\{K(A,B)\}`$ has probability $p$. Also draw an independent fair mask $H$ inside $T$ given $T$, and put $`C=B\cup H`$.

**Predict the hidden set.** Given only $`A,C`$, guess that the following labels belong to $`T\setminus C`$.

```math
 J=\{i\notin A\cup C:\ \exists B'\subseteq C,\ K(A,B'\cup\{i\})\}.
```

Count false positives $`F=|J\setminus T|`$ and misses $`M=|(T\setminus C)\setminus J|`$. Use the weight $`L=2^F3^M`$. Conditional on $`A,C`$, each label outside their union belongs to $T$ independently with probability $`1/3`$. Indeed its two remaining alternatives, inside $T$ but outside $C$ and outside both $T$ and $A$, have original masses $`1/12`$ and $`1/6`$. For a positive prediction its mean inverse weight is $`1/3+(2/3)/2=2/3`$. For a negative one it is $`2/3+(1/3)/3=7/9`$. Averaging the product gives

```math
 \mathbb E[1/L]\le (3/4+(1/4)(7/9))^h=(17/18)^h.
 \qquad (4)
```

**Outside errors cost dimension.** Given $T$, for each $`i\notin T`$ put

```math
 W_i=\mathop{\mathrm{span}}\nolimits\{y_{B'\cup\{i\}}:B'\subseteq T\}.
```

Expose the bits of $A$ in a fixed order outside $T$. Maintain the sum of the spaces $`W_j`$ for earlier selected labels. Test label $i$ if $`W_i`$ is not contained in that sum, deciding to test before seeing the bit. Let $N$ count tested ones and $`D_0`$ tested zeros. Each tested one increases the dimension, so $`N\le d`$. A test multiplies $`2^{D_0-N}`$ by $2$ with probability $`1/3`$ and by $`1/2`$ with probability $`2/3`$. An untested bit leaves it unchanged. Iterated conditional expectation gives

```math
 \mathbb E[2^{D_0-N}\mid T]=1,\qquad \mathbb E[2^{D_0}]\le 2^d .
 \qquad (5)
```

Every false positive was a tested zero. Its witness comes from $`C\subseteq T`$ and gives a vector of $`W_i`$ outside $`S_A`$. All selected spaces are contained in $`S_A`$ because each associated column meets $A$ exactly at its selected label. Thus $`F\le D_0`$.

**Inside errors cost forced zeros.** Fix $`T,A,H,B\setminus H`$. Consider the successful completions of the revealed bits of $B$ inside $T$, meaning those satisfying $K$ with this $A$. Let $Z$ count labels of $H$ omitted by every successful completion, setting it to zero if none succeeds. The hidden bits of $B$ are independently zero with probability $`1/3`$, so the conditional success probability is at most $`3^{-Z}`$. Since $`D_0`$ is fixed given $`T,A`$, (5) yields

```math
 \mathbb E[\mathbf 1_E\, 2^{D_0}3^Z]\le 2^d .
 \qquad (6)
```

Now fix successful $`T,A,B`$ and vary the mask. For every missed label $i$ at mask $H$, map $`(H,i)`$ to $`(H\cup\{i\},i)`$. At the enlarged mask, $B$ still succeeds. Any successful completion containing $i$ would, upon removal of $i$, be a subset of the old $`B\cup H`$. That would witness $`i\in J`$ at the old mask, a contradiction. Thus $i$ is forced zero at the new mask. The map is injective because the old mask omitted $i$. Masks have equal weight, and $E$ does not depend on the mask. Consequently

```math
 \mathbb E[M\mid E]\le\mathbb E[Z\mid E]
 \qquad (p\gt0).
 \qquad (7)
```

The comparison is between means. No simultaneous change of several missed bits is needed.

**Combine.** For $`p\gt0`$ set $`u=\mathbb E[\log L\mid E]`$. By (7), the outside bound and Jensen's inequality,

```math
 \begin{aligned}
 p\exp(u)&\le p\exp(\mathbb E[D_0\log 2+Z\log 3\mid E])
 \le\mathbb E[\mathbf 1_E\,2^{D_0}3^Z]\le 2^d,\\[0pt]
 p\exp(-u)&\le\mathbb E[\mathbf 1_E/L]\le(17/18)^h.
 \end{aligned}
```

Multiply to get (2). The case $`p=0`$ is immediate. The union bound gives (3).

## 2. What survives simultaneous replacement

Use $`C_n`$, $Q$, $`R=C_n+Q`$, $`D=n(n+1)/2`$ and lift costs $`a,b`$ as in the sprint. Consider a putative sequence with $`a+b=o(D^{3/2})`$. Work first on one positive lift, of width $r$, possibly completely redesigned. It can have free equations, an affine output and arbitrary fibers. No common inequalities with the negative lift are assumed.

Keep the entire [replacement matrix, Section 1](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/replacement.md) at `69bcb707a334f28d7a288f711c8d4bc3390245ff`. With row functions $`f_i`$, vertices $v$ of $R$, groups $g$, offsets $`e_{ig}`$ and chosen points $`x_{gB}`$ in $R$, its necessary factorization is

```math
 \left[\ (f_i(v))_{iv}\quad(e_{ig})_{ig}\quad
 (f_i(x_{gB})-e_{ig})_{i,gB}\ \right]
 = U[V_0\ M_0\ Y],\qquad U,V_0,M_0,Y\ge0 .
 \qquad (8)
```

Include every relative facet and every challenged price. Use all groups on each row. In particular an inequality coordinate $`\ell`$ in one group has a *single* profile $`B\mapsto Y_{\ell,gB}`$ across all rows, and its coefficient $`U_{i\ell}`$ in a row is the same on all groups.

Use the linearizations $`w_A`$ of $`-(z-\sum_{i\in A}x_i)^2`$ for every nonempty set of data labels. The support on $`C_n`$ is zero. Write $`c_B`$ for the word image with selector one and data set $B$, all other bits zero. Include the origin as a separate point. For ordinary translations $`x_{gB}=c_B+q_g`$, $`q_g\in Q`$, on the whole body with $`f_A(x)=d_A-w_A\cdot x`$, (8) gives

```math
 U_A Y_{gB}=(1-|A\cap B|)^2+\delta_{Ag},
 \qquad \delta_{Ag}=d_A-w_A\cdot q_g-e_{Ag}.
 \qquad (9)
```

This holds also when $A$ belongs to another group. The origin column has value $`\delta_{Ag}`$, hence this shift is nonnegative. For projected faces use (8) unchanged on cross entries. Only use (9) where the row and the selected points actually have the indicated scores. The following exact test is present on the whole body for **every** lift, irrespective of what other operations are requested.

* For each $A$ take any maximizer $`q_{g(A)}`$ on $Q$ and use $`d_A=h_R(w_A)=h_Q(w_A)`$. One group per distinct translate suffices to index the test. Choose arbitrary feasible preimages for all its columns and all vertices, fixed across rows.
* Each facet or support slack is a nonnegative combination of the original inequality slacks by LP duality modulo the equations. A maximizer has a preimage, so there is no extra positive constant. This applies to unbounded fibers. Take the coefficients as $U$ and the vertex slacks as $`V_0`$. In the raw test take zero offsets and the selected slacks as $Y$. Alternatively take coordinate minima for each group as $`M_0`$, set $`e_{ig}=U_i(M_0)_g`$, and subtract them within each group to obtain $Y$. All cross entries hold by the same identities. Any existing test rows with their own dual multipliers and selected columns continue to satisfy (8) when the raw tests are included.
* In both cases $`\delta_{A,g(A)}=0`$ since the chosen group contains the translated origin with zero support slack on this row. An exact support cap $`d_A-e_{A,g(A)}\le w_A\cdot q_{g(A)}`$ also forces this equality on any such whole-body test in (8).

Now at every singleton hit in an exact group, the nonnegative products $`U_{A\ell}Y_{\ell,g(A)B}`$ vanish individually. At every disjoint cell they sum to one. Every contributing profile therefore witnesses (1). This is true for **each** disjoint cell and **each** positive contribution there. Extra groups, changed preimages, vertex constraints and cross prices cannot invalidate this necessary condition. It applies also to exact rows on projected faces with the same table on their own points.

### Numerical consequence at the sprint budget

Take $`k=\lceil24\log_2 D\rceil`$ and any $`h=2k`$ of the $`4k`$ panel labels. Restrict rows to all nonempty subsets of these labels and columns to subsets of size at most $k$. Restrict each proposed space of profiles to these columns and extend by zero on all larger subsets. This preserves (1) on the retained pairs without increasing dimension.

Under the uniform disjoint law, $`\Pr(A=\varnothing)=(4/9)^k`$ and $`\Pr(|B|\gt k)\le(4/3)^{2k}/2^k=(8/9)^k`$ by the moment of $`2^{|B|}`$. Thus if at least one contributing profile at every retained disjoint pair lies in a list of $`L_0`$ spaces of dimension at most $`k/32`$, (3) implies

```math
 1-(4/9)^k-(8/9)^k
 \le L_0\,2^{k/64}(17/18)^k .
 \qquad (10)
```

At $`L_0\le D^{3/2}\le2^{k/16}`$ the right side tends to zero because $`32\cdot17^{64}\lt18^{64}`$. In fact, outside a fraction tending to zero, **all** the mass on the retained disjoint cells must come from profiles outside any such list. This is uniform over lists in the sense that the same numerical estimate holds for each list, with its own exceptional cells.

For a common lift of width $r$ reused for $G$ groups, one line per inequality per group gives $`L_0=rG`$. For independent group lifts of widths $`r_g`$ use $`L_0=\sum_g r_g`$. Both count every repeated use. With a separate list of $`L_\ell`$ spaces for each physical coordinate the actual list charge in (10) is at most $`\sum_\ell L_\ell`$, even if each space serves arbitrarily many groups. Duplicated spaces can be merged. If this sum were at most $`C(a+b)`$ for a fixed $C$ along the hypothetical sequence, (10) would contradict subcubic cost, even if we needed only one contributing profile on a fixed positive fraction of the cells. This is where the budget would enter. The physical bill for the common positive lift itself is just $r$.

The same test after [padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) applies to $`Q+R,2R`$, at total cost at most $`a+2b`$. Indeed $`2R=C_n+(Q+R)`$, so the exact maximizing-translate argument applies anew, even after both lifts are replaced. Nothing here bounds the list charge by either physical bill.

### Signed transfers from other groups and positive shifts

At an arbitrary fixed reference group in (9), even with an arbitrarily large shift, the sum of the row products less the scalar $`\delta_{Ag}`$ witnesses (1) at every disjoint $B$. More generally suppose the products are pooled into pieces, each constant on singleton hits, with the constants subtracted. Some corrected piece must be nonzero at each disjoint cell. This reasoning permits signed coefficients. For a space of uncorrected pieces one pays at most one extra dimension for the constant. The same conclusion holds if just one linear combination separates the cell from every singleton hit. Its choice, reference group and coefficients may all vary with the cell.

For example take the raw test on $`h=n-1`$ labels, with all word columns. From any bank of $P$ fixed profiles across any groups, allow one constant and at most $s$ selected profiles per cell. Equation (3) bounds the fraction admitting a separating linear combination by

```math
 (17/18)^{h/2}2^{(s+1)/2}\sum_{j=0}^{\min(s,P)}\binom{P}{j}
 \le (17/18)^{h/2}2^{(s+1)/2}(P+1)^s .
 \qquad (11)
```

The last bound encodes a subset by its sorted list padded to length $s$. For polynomial $P$ this tends to zero exponentially whenever $`s=o(n/\log n)`$. Thus even a polynomial number of reference groups of polynomial width cannot transfer the exact separation sparsely on a positive fraction of disjoint cells. The full cross identity always transfers it with all coordinates of one reference group. This does not bound the number of inequalities used jointly by many rows.

A positive shift alone does not give singleton constancy piece by piece. Even a unit shift permits the scalar split $`1=t(B)+(1-t(B))`$ with $`t(B)\in\{0,1\}`$ varying on the hits of one row. There may be no zeros at all in the shifted table. For shifts up to one and common nonnegative factors, the [reviewed grouped theorem](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/review.md) at `b68593cc3391d01059190648b0045c729fdae37e` still gives $`1+\sum_g r_g\ge 2^{k/16}`$ on the full $k$-label test. Its hypotheses differ from (1). Here arbitrary shifts are subtracted only when testing a linear combination with the needed exact zeros.

## 3. Scope, comparison and the remaining implication

**A consequence for block supports.** In the proof of (2) we may replace each evaluation vector by a subspace $`Y_B`$ of a $d$-dimensional space, each span by a sum of subspaces, and the event $K$ by $`Y_B\not\subseteq\sum_{|A\cap B'|=1}Y_{B'}`$. The same predictor works. The sum maintained at tested ones increases in dimension by at least one, and a witness to a false positive still prevents containment. The erasure argument only uses the success predicate.

Consequently a nonnegative table positive on all disjoint pairs and zero at singleton hits needs exponentially many additive positive semidefinite blocks even when each block has size up to $`h/64`$. Indeed in a block $`\mathrm{tr}(P_A Q_B)`$ of real positive semidefinite matrices this trace is the squared Frobenius norm of $`P_A^{1/2}Q_B^{1/2}`$. Thus at a singleton hit every block vanishes and $`Y_B=\mathrm{range}(Q_B)`$ lies in $`\ker P_A`$. A positive trace at a disjoint cell implies noncontainment in the sum of the hit spaces. Apply (3). For example $`2^{h/32}`$ such blocks cover a fraction at most $`(2^{5/64}\cdot17/18)^{h/2}`$. This is a statement about table decompositions. A physical inequality whose column varies with the row's group need not be such a block.

**Earlier bounds.** [Kaibel and Weltge, v6, Theorem 1, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3) bound the number of disjoint pairs covered by one valid rectangle by $`2^h`$, stronger at rank one. [Fawzi and Parrilo, v1, Theorem 1 and Section 2.5](https://arxiv.org/pdf/1311.2571v1#page=3) use the disjoint support of positive semidefinite blocks for the correlation polytope. Their displayed exponential base $`(1-3^{-d})^{-1/d}`$ for fixed block size $d$ tends to one too rapidly to give this linear-size conclusion. Neither result is required in the proof above.

The program's [triple test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md) at `b712922c76912b4cec0f91cb2c33fa5a62b6f04b` forces nearly quadratic ordinary rank in some payment when the number of payments is polynomial and the specified higher levels are bounded. High rank is compatible with a union of many lines. Here the choice among many spaces can vary on every cell, there is no assumption on higher levels, and singleton zeros are exact. The dimension threshold here is only linear.

**Search coverage.** Compared the program records and historical search for replacement, grouped slack, rank, profiles and nonnegative completion, including semantic hits as leads. Checked the local academic graph for unique disjointness, nonnegative rank and fixed-size positive semidefinite rank. Checked both directions for `arXiv:1311.2571`, `arXiv:1307.3543` and `10.1007/s00454-014-9655-9`. The graph includes arXiv 316 with metadata through 29 December 2026, S2AG CS v2 of 10 November 2026 with citing years from 2020 and abstracts from 2018, Crossref to arXiv of July 2026 and selective updates. Outgoing links for the first preprint were missing. A separate published edition of that result was not verified. Also searched public literature on growing block size, rank and unique disjointness and checked the primary preprints above. Priority remains open.

**Decision.** The proof rules out sharing exact payments through a small list of small spaces across *any* replacements. The [reviewed unrestricted lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` remains $`\Omega(D\log D)`$. To reach a cubic lower bound via (10), one would need to extract the listed spaces from a subcubic physical budget, or charge their absence directly to that budget. A different column of (8) for every maximizing translate allows the same inequality to supply different profiles. No bound on this reuse follows here from the vertex and cross equations. No upper construction or change of assignment is pursued.
