# A linear circuit passing even the small arbitrary-set test

MERGE · Candidate hand proof, continuing [the three kinds](singleton.md). Here $Y$ is exact MCSP at $`N=2^n`$, $`s=n^2`$ with the paid basis of [the decision comparison](decision.md). Logarithms are binary. Use $`\ell=\log s`$, $`L=s\ell`$, $`\Delta=s\log\ell`$. All assertions hold for sufficiently large $n$.

**Claim.** There is a strict subset $`Y^\dagger\subsetneq Y`$ whose exact membership circuit has $`O(N)`$ ordinary gates and which has all the properties of [the earlier control](singleton.md). In addition, a single law on $`Y^\dagger`$ satisfies
```math
\forall S\subseteq [N]\qquad H(X_S)\ \ge\ \min\{|S|,L\}-O(\Delta). \qquad (9)
```
In fact we get a relative estimate $`(1-O(1/\ell^2))\min\{|S|,t-2s\}`$ with $`t=L-O(\Delta)`$. This includes the small sets inside the common kernel where the earlier control failed. The relative error here is larger than the exponentially small error against cutoff $t$ in (4). Thus all the arbitrary-cut transcript bounds of [equations (6)–(7)](cuts.md) follow as well. The law for (9) can differ from the uniform law on the common equality family, as in [equations (1) and (4)](common.md). This example tests the conjunction of those conclusions. It gives no upper bound for deciding $Y$.

The idea is to label vertices of a fixed graph, writing the XOR of the two endpoint labels in each table position. The outer circuit computes a vertex label once, sharing it on many edges. Any small set of edges is almost a forest. On a forest one can get many independent edge labels even though each vertex uses just one row of a common data table. A parity row across banks lets the inner circuit read **two** rows with almost the cost of one.

## A graph on the given positions

Let $k$ be the least integer at least $`6\log n`$ congruent to $n$ modulo four. Put $`m=1+(n-k)/4`$. Work with polynomials over the binary field modulo $`z^m`$. Each side of a bipartite graph consists of the two-by-two matrices $W$ congruent to the identity modulo $z$. All are invertible since their determinants have constant coefficient one. The four lists of nonconstant coefficients use $`n-k`$ bits.

A point consists of $W$ and a $k$-bit word $a$. Use the coefficients of $a$ in degrees one through $k$ and a fixed leading term $`z^{k+1}`$ to form $`p_a`$. This point indexes the edge from $W$ on the left to $`W S_a`$ on the right, where
```math
U(p)=\begin{pmatrix}1&p\\0&1\end{pmatrix},\quad
D(p)=\begin{pmatrix}1&0\\p&1\end{pmatrix},\quad
S_a=U(p_a)D(z)U(p_a).
```
The graph has $N$ edges, $`2N/2^k`$ vertices and degree $`2^k`$. The two endpoint names include a side bit. Computing them from a point uses $`O(nk)`$ inner gates by three column additions with short polynomial multipliers. In the outer circuit the incidence pattern is fixed wiring.

Each $`S_a`$ is an involution. A non-returning closed walk of length $j$ would give an identity product of $j$ generators with distinct adjacent indices. Before reduction modulo $`z^m`$, merge each consecutive pair of upper shears. The resulting factors alternate upper and lower with all off-diagonal polynomials of positive degree, as $`p_a+p_{a'}\ne0`$ for distinct indices. In the highest degree, the product is a nonzero matrix unit times a monomial. Indeed, only taking every off-diagonal term can reach the sum of degrees, and the matrix units alternate. The degree is at most $`3j(k+1)`$. The product cannot equal the identity if $`3j(k+1)\lt m`$. This also excludes parallel edges. The girth $G$ is $`\Omega(n/\log n)`$.

**Forest loss.** Any set of $`a\le L`$ edges contains a forest of size at least $`a-O(a\log^2 n/n)`$. Delete leaves and isolated vertices. The number of edges to remove to leave a forest is unchanged. In the remaining nonempty graph let $v,e,c$ count vertices, edges and components. Then $`c\le v/G`$, $`v\le e`$. Write $`\bar d=2e/v`$. For $`j=\lfloor G/3\rfloor`$, take a uniform directed edge followed by $j$ uniform non-returning steps. The directed edge stays uniform by counting possible predecessors. Conditional on the initial directed edge the walk is determined by its endpoint, since $`2(j+1)\lt G`$. Its conditional entropy is at most $`\log v`$ and equals
```math
j\sum_x\frac{d_x}{2e}\log(d_x-1)\ \ge\ j\log(\bar d-1).
```
The inequality uses convexity of $`d\log(d-1)`$ for $`d\ge2`$. Hence $`\bar d\le 2+O(\log L/G)`$, giving $`e-v+c=O(a\log^2 n/n)`$ deletions. This is the [irregular Moore bound](https://web.math.princeton.edu/~nalon/PDFS/ahl1.pdf) via the [entropy argument of Babu and Radhakrishnan](https://arxiv.org/abs/1011.1058).

## A small list of local matrices

Use $`u,M,g,D,t`$ from [the table construction](common.md#a-linear-family-inside-the-yes-set), so $`M`$ is a power of two, $`g=\Theta(\ell^6)`$, $`D=Mg`$, $`t=\lfloor(1-4/\ell)D\rfloor=L-O(\Delta)`$. From here $D$ denotes payload length. Put $`P=2^{\lceil5\log g\rceil}`$, $`J=2^{\lceil6\log g\rceil}`$.

Fix a list of $J$ binary matrices of shape $`P\times g`$ with this property. Select, in a specified order, any $`b\le3g`$ distinct rows, obtaining the matrix $B$ from a uniform list member. For **any** linear map $R$ out of $`\mathbb F_2^b`$,
```math
\mathbb E\mathrm{rank}\,(RB)\ \ge\ \min(g,\mathrm{rank}\,R)-2. \qquad (10)
```
Require also that the loss in (10) is at most $`1/g`$ if $`b\le g/2`$. To see existence, choose all entries independently fair. For $`d=\min(g,\mathrm{rank}\,R)`$ project the image of $R$ onto $d$ dimensions. The projected product is a uniform $`d\times g`$ matrix. Its left nullity $h$ has $`\mathbb E 2^h=1+(2^d-1)2^{-g}\le2`$ by counting coefficient vectors. For $J$ independent matrices the chance of average nullity greater than two is at most $`2^{-J}`$, by Markov on the product. Only the kernel of $R$ affects the ranks. There are at most $`2^{b^2}`$ kernels by using square representatives. Summing over $b$, row lists and kernels gives at most $`(3g+1)P^{3g}2^{9g^2-J}=o(1)`$. For $`b\le g/2`$ the same argument uses $`1+2^{-g/2}`$ for the expected kernel size. The bad probability for average loss exceeding $`1/g`$ is at most $`(1+2^{-g/2})^J2^{-J/g}\le 2^{-J/(2g)}`$ eventually, still sufficient for that union bound. The fixed list occupies $`\mathrm{poly}(g)`$ bits.

### A random seed and deterministic labels

Take independent uniform binary affine maps $A,H$ on the vertex names to indices in $`[M],[P]`$, respectively, using the bit lengths of the ranges. Distinct names have independent uniform indices for each map. For each bucket $i$ independently choose a uniform list index $`j_i\in[J]`$. These maps and indices constitute a seed of length
```math
B_0=O(n\ell+M\log g)=o(s/\ell).
```
Let $Z$ consist of $M$ rows of $g$ bits. With $`B_j`$ denoting the full list matrix, the vertex bit at $v$ and the edge bit at $`xy`$ are
```math
f(v)=B_{j_{A(v)}}[H(v),:]\cdot Z_{A(v)},\qquad T(xy)=f(x)\oplus f(y). \qquad (11)
```
The map from $Z$ to an edge restriction is linear at a fixed seed.

### Why every fixed forest has high expected rank

Take a fixed forest of $`a\le t`$ edges with no isolated vertices. Form its edge-by-vertex incidence matrix over the binary field. Root each component. The columns for the $a$ nonroots form a basis, for instance by removing leaves. For bucket $i$, let $`p_i`$ count its nonroots, $`b_i`$ its vertices.

First imagine $g$ ideal columns per bucket, choosing $`\min(p_i,g)`$ of its nonroot incidence columns and padding with zeros. Their joint rank is $`\sum_i\min(p_i,g)`$. Each $`p_i`$ has mean at most $g$ and variance at most $g$ by pairwise independence. Thus $`\mathbb E(p_i-g)_+\le\sqrt g`$. With at most $`2a`$ vertices, $`b_i`$ has mean and variance at most $`2g`$, so $`\Pr[b_i\gt3g]\le2/g`$. In a bucket of size at most $`3g`$, collisions of $H$ cost probability at most $`9g^2/P`$ conditional on $A$.

Now fix the maps and replace the buckets one at a time in a fixed order. The actual columns for bucket $i$ are its $`b_i`$ incidence columns multiplied by the $`b_i`$ selected rows of $`B_{j_i}`$. Hold the other columns fixed, including the still ideal ones, and quotient by their span. The map taking combinations of the bucket incidence columns into that quotient is a fixed $R$ independent of the fresh $`j_i`$. The old contribution is at most $`\min(g,\mathrm{rank}\,R)`$. By (10) the expected loss is at most two in a good bucket. In any oversized or colliding bucket the loss is at most $g$. This replacement argument handles dependencies between the two ends of an edge. Treating all the vertex labels as mutually independent would exceed the payload budget.

Summing, the expected deficit from $a$ is at most
```math
M\left(\sqrt g+2+g(2/g+9g^2/P)\right)=O(D/\sqrt g)=O(s/\ell^2).
```
For $`a\gt D/8`$ this is $`O(a/\sqrt g)`$. For smaller forests the refinement in (10) matters. Now $`\mathbb E b_i\le 2a/M\le g/4`$, so $`\Pr[b_i\gt g/2]\le32a/(Mg^2)`$ by the variance bound. Each such bucket costs at most $g$ in replacement loss. For overflow itself use
```math
\mathbb E(p_i-g)_+\le\frac{\mathbb E(p_i-\mathbb E p_i)^2}{g-\mathbb E p_i}
\le\frac{2a}{Mg}.
```
All remaining nonempty buckets, at most $`2a`$ of them, have expected replacement loss at most $`1/g+9g^3/P`$ each, conditional on the addresses $A$. This gives $`O(a/g)`$ total in this range. Together with the forest loss, for the unmodified edge map $T$ and every fixed $S$ of at most $t$ positions we obtain
```math
\mathbb E_{\mathrm{seed}}\left[|S|-\mathrm{rank}\,(T_S)\right]=O(|S|/\ell^3). \qquad (12)
```

## Two reads within the inner budget

Use $`K=2^{\lceil2\log\ell\rceil}`$ data banks each with $`M/K`$ rows of $Z$. Add one bank containing at each offset the XOR of the rows at that offset in all data banks. These are stored data of the inner circuit. Read one row from each bank. If the two endpoints require different banks, read their own offsets. If they need the same bank, read the first row there and read the second offset everywhere else including the parity bank. XOR the other replies to get the second row. This is the elementary two-request construction of [Ishai, Kushilevitz, Ostrovsky and Sahai](https://web.cs.ucla.edu/~rafail/PUBLIC/62.pdf#page=3), with entire rows as symbols. The index controls, routing and reconstruction take $`\mathrm{poly}(\ell)`$ gates. This works also for two equal addresses.

Apply the shared table synthesis in [equation (2)'s cost proof](common.md#a-linear-family-inside-the-yes-set) separately to each bank with $`R_0=2^{\lceil3\log\ell\rceil}`$ low settings and groups of $u$ indicators. Summing the costs gives
```math
(1+1/K)(D/u+2D/R_0)
 +O\left((M/R_0+K R_0)\log M+K\lceil R_0/u\rceil 2^u\right).
```
Here $`2^u\le s/\ell^6`$, so all terms beyond $`D/u`$ are $`o(s/\ell)`$. The two affine maps, endpoint computation, list lookup and dot products cost $`O(n\ell+\mathrm{poly}(g))`$. Fetching the two list indices from their hardwired array costs $`O(M\log g)`$ with binary multiplexers. The overwritten positions below cost $`o(s/\ell)`$ as well. Since $`D/u\le s-2s/u`$, each resulting word belongs to $Y$. Simply duplicating the full table circuit for the second endpoint would lose this estimate.

## Keeping the seed and payload recoverable

We add a fourth kind of word to [the three kinds](singleton.md). A coordinate half fixes any one of the $n$ point bits. We will be able to recover a fourth-kind word from **either** half of any coordinate split. Write $r$ for the earlier sparse radius.

Simply storing the seed verbatim twice would make two known positions equal. To retain nearly full entropy on even very small sets we instead reserve disjoint groups of
$`h=2^{\lceil2\log\ell\rceil}`$ positions. Only the **parity** of each group is prescribed. Give the first $`h-1`$ positions separate mask bits and determine the last bit by the parity. Below the mask bits will be linear functions of a common shorter payload.

### Where the parity groups go

* To exclude [the middle words](singleton.md), take the common kernel of [the stacked addresses](limit.md), of dimension at least $`n/2`$. Divide the coordinates into three parts of sizes differing by at most one. For each part take $h$ distinct kernel elements vanishing on that part, and also their antipodes as a second group. Require parity one in both groups. Each choice has a space of dimension at least $`n/2-\lceil n/3\rceil`$ to draw from, so one can avoid all earlier points and their antipodes. The two groups for the same part differ on its coordinates. Every half contains a whole group. A middle word is constant there, hence has even parity.
* To store the seed and exclude sparse or completion words use $C$ groups per copy, where $C$ is the least power of two at least $`B_0+2r+1`$. Index the groups by $`\log C`$ point coordinates. The first $`B_0`$ group parities are the seed bits and all remaining group parities are one.
* Make four copies. Use two disjoint chunks of $`\log h`$ point coordinates, disjoint also from the group index and the first two point coordinates. For each chunk make one copy in which the free coordinates of every group are this chunk. Give the non-index, non-chunk coordinates a common fixed setting. Make a second copy by taking all antipodes while retaining the logical group indices. Thus each copy occupies one subcube of size $`Ch`$. Choose fixed settings to keep all four copies disjoint from each other and the six earlier groups. For example choose distinct prefixes on the remaining coordinates, distinct also after complementation and avoiding all earlier points there. There are exponentially many possible prefixes.
* For each half, use a chunk avoiding its fixed coordinate. For each group index, the group or its antipodal copy is entirely in the half. Hence each half determines the whole seed and contains at least $`2r+1`$ disjoint odd groups on coordinate subcubes. On any such group every signed literal and either constant has even parity, since $`h\ge4`$. Thus even agreement on a half with a sparse word or an earlier completion word is impossible.

The number of positions overwritten is
$`b_0=(6+4C)h=O((1+r+B_0)\ell^2)=o(s/\ell)`$.
An inner witness can store all these labels as constants, including mask values. The six exceptional groups need $`O(nh)`$ gates by point tests. The four subcubes use prefix tests and binary multiplexers at cost $`O(n+b_0)`$, so the inner budget is respected.

### Four small data readings

Choose four fixed sets of $t$ edges each so that every half contains one set before overwriting. The $k$ label bits have room for two disjoint chunks of $`\lceil\log t\rceil`$ bits. For each chunk vary only it over $t$ settings, setting all remaining point bits to zero or all to one. This gives four stars. For a fixed coordinate use a chunk avoiding that coordinate. Remove all overwritten positions from each star, reducing rank by at most $`b_0`$. By (12), Markov and a union bound, all four ranks are at least $`t-s/2`$ for probability $`1-o(1)`$ of seeds.

Use one common binary linear map $`P_0`$ from $`d_0=t-s`$ bits to the concatenation of the $D$ data bits and the independent mask slots. We need two properties of this map.

1. For at least half the seeds, all four remaining star maps composed with the data part of $`P_0`$ are injective.
2. Fix **any** seed and $`1\le a\le t-2s`$ table positions. Before composing with $`P_0`$ they are affine forms in the data and mask slots. On composition their linear parts lose at most $`a/\ell^2`$ rank.

Choose a uniform random matrix. For a seed passing the four rank bounds, the probability of failing injectivity on any of the four is at most $`4\cdot2^{d_0-(t-s/2)}`$ by testing nonzero source vectors. The expected fraction of failing seeds is $`o(1)`$, so the first property holds with probability $`1-o(1)`$.

For the second, a fixed rank-$R$ set of rows has a basis which becomes $R$ independent uniform draws of $`d_0`$-bit rows under this random map. A drop by at least $`j=\lfloor a/\ell^2\rfloor+1`$ requires $j$ independent row combinations to vanish. There are at most $`2^{Rj}`$ choices, each with probability $`2^{-d_0j}`$. Since $`R\le a\le d_0-s`$, the total failure probability over **all** seeds and tested sets is at most
```math
\sum_{a=1}^{t-2s}2^{B_0+na-sa/\ell^2}=o(1),
```
using $`B_0=o(s/\ell^2)`$ and $`n=o(s/\ell^2)`$. Fix a matrix with both properties.

Call a seed allowed precisely when its four composed star maps are injective. Accept as fourth-kind words all the modified tables (11) at allowed seeds and any $`d_0`$-bit string $z$ with data and masks given by $`P_0 z`$. The matrix $`P_0`$ is needed only by the **outer** decider. Every half determines the seed and then $z$ by one star, proving uniqueness across this kind.

## Consequences for the union

Take $`Y^\dagger`$ to be this fourth kind together with $`Y_+`$. The half projections of the new kind are disjoint from the half projections of every previous kind. Their outside assignments are unique within the new kind. Thus all live residuals on halves are still singleton classes, and the [subblock argument](singleton.md#why-live-patterns-must-be-recovered) still applies. The AND of the first two coordinates fails the odd subcube prescription as well, giving strict inclusion in $Y$. The original $F$ remains present. All prohibited completions in (1) were excluded even in $Y$.

For (9) choose a uniform allowed seed and independent uniform $z$. For any fixed $S$ take $`a=\min(|S|,t-2s)`$ positions. The expected deficit in (12) for the nonreserved positions at most doubles on conditioning on allowed seeds. Before composition the reserved positions use separate mask slots, losing one dimension per fully included parity group and none for a partial group. This costs at most $`a/h`$ dimensions. Composing costs at most $`a/\ell^2`$ more. Given the seed, entropy on these bits equals their affine rank. Removing conditioning can only increase entropy. Thus
```math
H(X_S)\ge a-O(a/\ell^3)-a/h-a/\ell^2
          \ge (1-O(1/\ell^2))\min\{|S|,t-2s\}.
```
This proves (9) for every fixed $S$ with the same distribution.

**Exact membership cost.** Read the seed from the designated parities. Form the four small matrices and test their ranks. Recover the unique $z$ from the first star if consistent, compute $`P_0z`$ and check every prescribed reserved bit. All these dimensions and the fixed list length are polynomial in $n$. Ordinary elimination by successive pivot tests and conditional row XORs unrolls into polynomially many binary gates, including rejection on a failed rank or consistency check.

Compute each of the $`2N/2^k`$ vertex bits once with the supplied seed and reconstructed payload. With input data now on wires, binary multiplexers, two affine evaluations and the small list use $`O(D+n\ell+\mathrm{poly}(g))=O(n^3)`$ gates per vertex. Thus this part costs $`o(N)`$. For each nonreserved edge compare its raw input bit with the XOR of the two endpoint bits. AND all checks. This costs $`O(N)`$. The checks are necessary and certify the entire word on success. OR with the earlier linear circuit to finish. No table entry, oracle or guessed witness is an extra input.

The argument uses a sparse incidence graph, a probabilistic rank estimate and once-per-vertex evaluation. The known Moore and two-read results alone do not give this comparison. Priority and independent verification of the combined construction are open.

## Verification boundary

[EdgeHybrid.lean](EdgeHybrid.lean) proves the bitwise identity recovering the second reply from the parity bank, and that one-step losses add for the unnormalized sum of a score over a product of independent finite choices. In the latter statement take one stage per bucket, the score equal to $g$ times rank to clear denominators, and the initial choice equal to the ideal block. The capacity in `viaCapacity` is $g$ times the sum of the other columns' rank and $`\min(g,\mathrm{rank}\,R)`$ in the quotient. Each step can depend on every previous choice. The proof of (10) and the argument that it applies in this quotient are by hand. From the root run

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/EdgeHybrid.lean)
```

Lean 4.19.0 reported `propext` for `readSecond`, no axioms for `viaCapacity`, and `propext` and `Quot.sound` for `replacement`.

Run `python3 -B edge_checks.py` here. [Small tests](edge_checks.py) cover 16,384 labeled edges and 4,372 reduced products, 16,384 two-read cases, 33,032 projected binary matrices, 1,736,704 choices on forests, and 65,792 subsets of two parity groups. A small four-star test uses four edges per reading, three source bits and a fixed map for data. Of 1,000 sampled seeds, 68 pass all four rank tests and the source is then recoverable in each of their 56 halves. Group availability is checked separately. The finite acceptance rate provides no asymptotic estimate. The code checks rounding of the bank costs at $`\ell=8192,16384,32768`$ with a numerical overhead allowance. None of these finite tests supplies the asymptotic hand proof, an enumeration of MCSP or a formalized circuit-size bound.
