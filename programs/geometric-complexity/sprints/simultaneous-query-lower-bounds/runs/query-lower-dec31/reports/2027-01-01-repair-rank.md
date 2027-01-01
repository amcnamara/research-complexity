# Decoder rank between the two individual budgets

**Supervisor alignment · 1 January 2027 UTC · [slack and signed](../../../../../OBLIGATIONS.md).** On the [previous table](2027-01-01-table-span.md), the minimum decoder rank drops from asymptotically $`u^3`$ to half that as the allowance on selected words rises from $`2u-1`$ to $`3u-2`$. Halfway between, the rank must still be at least $`(2/3-o(1))u^3`$. Keeping the same anchors costs exactly $`(3/4+o(1))u^3`$ in minimum rank there. I give the intervening bounds and show why counting independent cancellations alone cannot settle the difference. The unrestricted smaller milestone remains open.

## The measurement question in this test

At each sufficiently large integer $u$ keep the **same** [dictionary](2027-01-01-table-span.md#dictionary) on real square matrices $W$ of order $u$. It has at most $`u^3`$ real scalar products. The word $`x\in\{0,\ldots,u^4-1\}^u`$ and design alone select a single set for exact linear recovery of all of $`W^\top x`$ for every $W$. Allow arbitrary real cancellation across outputs. Rank $R$ means the rank of the coefficient array indexed by word and output against all labels, zeros off the common lists.

There are $`Q=uN\sim u^2`$ special words $`a_z`$. In each output group $i$ the table stores one reading $`a_z^\top W_{\cdot i}`$ per such word. Any $u$ patterns are independent. The masked [checked backup](../tickets/ql-check-build/review.md) handles the rest of the grid at $`O(u^2(\log\log u/\log u)^2)`$ cost with $`o(u^3)`$ additional labels, using the second choice of mask count in the previous note. Short lists of at most $`3u-2`$ cannot use the backup with nonzero coefficient. These facts follow from the previously proved minor and mask conditions, with $`u=o(A)`$.

Impose **only on the special words** the additional cap

```math
          2u-1+a,\qquad 0\le a\le u-1,\qquad
          n=(u-1)Q,\qquad \lambda=a/(u-1).
```

Here $a$ is an integer. Define a continuous piecewise linear function $g$ on $`[0,1]`$ by $`g(0)=0`$ and $`g(1/k)=1/(k+1)`$ for integers $`k\ge1`$, interpolating between consecutive knots. Equivalently,

```math
 g(x)=\inf_{r\in\mathbb Z,\ r\ge1}
          \frac{1+r(r-1)x}{r(r+1)} .
```

Successive lines intersect at $`1/r`$ and their slopes increase with $r$. For the least whole-array rank under this cap,

```math
  1-g(\lambda)-o(1)\le \frac{R_{\min}}{n} \le 1-\lambda/2+o(1). \qquad (1)
```

If every group using at least $u$ active labels must include its fixed $u$ anchors among the **readings**, the upper side is sharp up to $`o(1)`$. Both upper comparisons keep the fast worst cost on the whole grid. The lower estimates allow any behavior off the special words. The general minimum inside the interval remains open. A separate sharp statement below measures the dimension of cancellations in place of the additional cap.

## From a common list to an exact repair inequality

First take $`a\lt u-1`$. By [the small group argument](2027-01-01-table-span.md#rank-after-arbitrary-redecoding) at most one group per word has at least $u$ active labels. Call it $`i(z)`$, choosing any group if none qualifies. Each other output $j$ has the row

```math
                 E_{j,z}+p_{j,z}
```

with $`E_{j,z}`$ the unit row for its own table entry and $`p_{j,z}`$ supported in group $`i(z)`$. This latter row gives zero as a measurement. Write $`d_z`$ for the dimension spanned by these correction rows at the word. The exceptional group has at most $`u+a`$ readings available, any $u$ independent. Its relations thus have dimension at most $a$, giving $`d_z\le a`$. No bound on the magnitudes or the shapes of these relations is used.

Restrict to the $n$ displayed rows and their $n$ pivot columns $`(j,z)`$, $`j\ne i(z)`$. Let $H$ be the **right kernel of this square submatrix** and $`M=\dim H`$. Then $`R\ge n-M`$. Denote its coordinate functionals by $`y_{j,z}\in H^*`$. They span $`H^*`$. Define

```math
 W_i=\mathop{\mathrm{span}}\nolimits\{y_{j,z}:i(z)=i,\ j\ne i\},
 \qquad A_0=\sum_i\dim W_i .
```

At a word centered at $i$, the kernel equations express its whole tuple of coordinates through the restricted correction matrix, of rank at most $`d_z`$. Consequently $`A_0\le\sum_z d_z`$. For distinct $`h,i`$, let $`S_{hi}\subseteq W_h`$ be the span of those $`y_{i,w}`$ with $`i(w)=h`$ whose columns occur in some correction at a word centered at $i$. Then

```math
 W_i\subseteq\sum_{h\ne i} S_{hi},\qquad
 B_0=\sum_i\sum_{h\ne i}\dim S_{hi}\le n.                             \qquad (2)
```

Indeed each pivot coordinate belongs to only one ordered pair of groups. A column used repeatedly within that pair is counted once. The incoming spaces recover the entire node space $`W_i`$. The direction of the arrows matters here. Nodes group the coordinates by the **center of their word**, while a correction uses columns indexed by its own **output group**.

The exact repair inequality for these subspaces gives, for every integer $`r\ge1`$,

```math
           r(r+1)M\le r(r-1)A_0+B_0 .                            \qquad (3)
```

Thus $`M/n\le g(\lambda)`$. At $`a=u-1`$ the [two-large-group endpoint](2027-01-01-table-span.md#the-two-pointwise-caps) already gives $`2R\ge n`$ even if there is no single exceptional group.

### Dimension proof of (3)

The argument uses real dimensions throughout. Fix an order on the groups, write $`T_i=\sum_{h\lt i} W_h`$ and charge only messages $`S_{ij}`$ from later senders $`i\gt j`$. Earlier messages are covered by $`T_j`$. Write $`[X:Z]=\dim(X+Z)-\dim Z`$. For a base subspace $Z$ put

```math
 m=[\sum_i W_i:Z],\qquad A'=\sum_i[W_i:Z],\qquad
 B'=\sum_{i\gt j}[S_{ij}:Z],\qquad
 Y=Z+\sum_i (W_i\cap(T_i+Z)).
```

Use subscripts $Y$ for the same three quantities with base $Y$. The three needed estimates are

```math
                  m_Y\ge 2m-A',\qquad A'_Y\le m,\qquad B'_Y\le B'-m. \qquad (4)
```

The increments $`[W_i:T_i+Z]`$ sum to $m$. Subtracting these increments from $`[W_i:Z]`$ pays for adding the intersections to $Z$, so $`[Y:Z]\le A'-m`$. This gives the first inequality. Each $`[W_i:Y]`$ is at most the corresponding increment because $Y$ contains the intersection.

For receiver $j$ begin with $`C=T_j+Z`$ and adjoin later messages $`S=S_{ij}`$ in increasing sender order. Just before a step, $`C+W_j\subseteq T_i+Z`$. Consequently $`S\cap(C+W_j)\subseteq Y`$. By the dimension formula,

```math
 [W_j:C]-[W_j:C+S]=[S:C]-[S:C+W_j]\le [S:Z]-[S:Y].
```

The terminal increment vanishes by repair. Summing proves the third inequality of (4).

Induct on $r$ for the ordered inequality $`r(r+1)m\le r(r-1)A'+2B'`$ at **every** base. For $`r=1`$ use $`B'\ge m`$. Apply the induction hypothesis at $Y$ and substitute (4) to obtain

```math
           r(r+1)(2m-A')\le r(r-1)m+2(B'-m),
```

which rearranges to the next inequality. At zero base, adding the two opposite orders gives (3). The [Lean proof](RepairRank.lean) checks the ordered inequality including its subspace and summation steps. No field-size conversion is needed.

## The cost of retaining common anchors

Even for an arbitrary set $P$ of table labels, restrict the kernel further by setting its pivot coordinates from $P$ to zero. This loses at most $`|P|`$ dimensions. Let $`b_z`$ count distinct labels outside $P$ touched by the correction rows at word $z$. Now $`B_0\le\sum_z b_z`$ on that restricted kernel, so (3) at $`r=1`$ yields

```math
                   R\ge n-|P|-\tfrac12\sum_z b_z .                \qquad (5)
```

At the endpoint a word with two large groups has no spill from either group to any other output. For the fixed-anchor conclusion there use the earlier endpoint bound directly. Otherwise take $P$ to contain the first $u$ labels in each group, the anchors. With the anchor requirement $`b_z\le a`$, proving the lower side $`R\ge n-u^2-Qa/2`$. More generally, beating the fixed-anchor fraction by a constant requires proportionally many touches outside **every** pool of $`o(u^3)`$ labels.

For the upper bound index words as $`(i,h)`$, with group $i$ and layer $`1\le h\le N`$. Recover output $i$ via its anchors. In each layer join group indices modulo $u$ at cyclic distances $`1,\ldots,\lfloor a/2\rfloor`$. For an edge $`\{i,j\}`$, use the [paired cancellation](2027-01-01-table-span.md#the-two-pointwise-caps) at both ends. At word $`(i,h)`$ this adds $`E_{i,(j,h)}-C_{i,(j,h)}`$ to the direct row for output $j$, where $C$ denotes the anchor expansion of the indicated entry. Leave nonedges direct. There are at most $a$ extra readings per word. Modulo the anchors each edge identifies two rows. The $`Nu\lfloor a/2\rfloor`$ disjoint pairs save that many dimensions up to the $`u^2`$ anchors and $`o(u^3)`$ backup labels. This proves (1).

## Sharpness when charging cancellation rank alone

Keep one center per word and the displayed direct rows outside it. Allow $`3u-2`$ readings on each special word. Replace the tighter word cap by the test $`\sum_z d_z\le x n`$ for fixed $`0\le x\le1`$. Then the minimum rank divided by $n$ tends to **exactly** $`1-g(x)`$. The lower side follows directly from (2)–(3).

For $`x=1/k`$ pack the complete graph on the $u$ groups with edge-disjoint cliques of size $`k+1`$, missing only $`o(u^2)`$ edges. Repeat the packing in each layer. At $`z=(i,h)`$ use anchors for $i$. For each clique $D$ containing $i$, add the **same** correction to each direct row for $`j\in D\setminus\{i\}`$,

```math
              \sum_{l\in D\setminus\{i\}}
                       (E_{i,(l,h)}-C_{i,(l,h)}).
```

Each incident clique costs at most one direction and $k$ extra readings. Thus $`d_z\le(u-1)/k`$ and the list fits $`3u-2`$. For one clique in one layer project away all anchor columns. On its $`k(k+1)`$ directed edges the formal rows have nullity at least $k$. Indeed assign $`y_{j,(i,h)}=b_i`$ for every edge there, with $`\sum_{i\in D} b_i=0`$. This annihilates every row. These formal row blocks are disjoint, and dropping any anchor columns can only lower rank. Together the savings are at least $`n/(k+1)-o(n)`$, after paying for anchors and the backup. For intermediate $x$ split the $N$ layers between adjacent knot constructions, rounding down the number assigned to the larger direction budget. For zero use direct labels.

For completeness, to pack cliques of fixed size $`l=k+1`$, in a set of $`v\ge l`$ vertices take $l$ equal parts of size $m$, the largest integer at most $`\lfloor v/l\rfloor`$ congruent to one modulo $`(l-1)!`$. Discard $`O_l(1)`$ leftover vertices at this step. Index each part modulo $m$. For each pair of residues $`s,t`$ take vertex $`s+it`$ in part $`0\le i\lt l`$. Every cross pair occurs once since nonzero differences of part indices are units modulo $m$ (for $`m=1`$ take one clique). Recurse inside parts. At most $`O_l(u)`$ edges are lost per level over $`O_l(\log u)`$ levels.

**Why the sharpness test stops here.** At $`x=1/2`$ a triple uses one direction but two extra readings per incident word. With seven groups the triples in the exact test have 21 directions on 42 off-center rows, saving 14 dimensions. They take 19 readings at peak. The actual intermediate cap would be 16. Thus equality in the rank estimate alone does not provide a decoder at that cap. Possible gains from changing the anchors across requests remain open.

## Evidence, comparison and scope

* The repair tradeoff is prior work. Compare [Prakash and Krishnan, v2, Theorem 1.1](https://arxiv.org/pdf/1501.03983v2#page=2) for linear codes, [Duursma, (9), Lemma 4.1 and Theorem 4.2](https://arxiv.org/pdf/1505.00178v1#page=8) for the intersection construction, and [Tian, v2, Sections 2.2 and 4](https://arxiv.org/pdf/2611.40189v2#page=3) for layers and ordered induction. Here the messages have unequal dimensions. The proof uses intersections in real spaces and sums actual dimensions, with no entropy assumption on a real scalar. The application to the decoder minor, the pool test and their implementation in the table are supervisor deductions. Priority open. No independent verdict on this note.
* [RepairRank.lean](RepairRank.lean) prints six axiom lists. The conversion from decoder rows to repair spaces, reversal, cliques and asymptotics are hand arguments. [Exact checks](check_repair_rank.py) use the earlier [anchor expansions](check_table_span.py) and [integer rank checks](check_forced.py). They test 25 anchored caps, 36 varying bases and three clique systems. The minor can have smaller rank than the full decoder after deleting other rows and columns. The tests measure both separately. The small tables omit masks and the asymptotic backup.
* These are structural results for one dictionary under extra restrictions. Invertible output mixing transports a valid decoder and preserves rank and support. Undo it before identifying direct rows. Mixing stored labels can destroy the sparse group description as in the [dense basis control](2027-01-01-table-span.md#controls-and-scope). Ordinary sign blocks violate the independence premise there. Spending the global budget on **all** words can still evade the test through the same backup. Neither a bound for arbitrary redesign nor an improvement of the unrestricted lower rate follows.

```sh
R=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/reports
python3 -B "$R/check_repair_rank.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/RepairRank.lean")
```
