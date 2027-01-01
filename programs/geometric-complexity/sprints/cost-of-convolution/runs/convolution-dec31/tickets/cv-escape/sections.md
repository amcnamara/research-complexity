# Even the best balanced split can have high incidence rank

**Negative test of the final answer.** An ordinary bounded lift with $`O(D)`$ inequalities, paired with a point, can have exponentially large rank in $`\sqrt D`$ across **every** balanced coordinate split. This already holds for sign rank. It needs no assumption about the virtual cost of any family. A second application is to the published odd-component control itself. The separate [private exit argument](incidence.md) tests the original negative labels before the signed sum.

## The implication being tested

For a compact polytope $`C\subset\mathbb R^D`$ split the visible coordinates into red and blue, each with at least $`D/3`$ coordinates. Take all Boolean vectors $x,y$ on the respective sides. Form the incidence matrix $`M(x,y)=I_C(x,y)`$ of the corresponding point sections. This is the normalized signed answer of **any** exact presentation. Write $`\mathrm{sr}(M)`$ for the minimum real rank of a matrix strictly positive on its ones and strictly negative on its zeros.

**False proposal.** Some balanced split, chosen even after full redesign, has rank bounded by a fixed polynomial in $`D+V(C)`$. Even replacing rank by $`\mathrm{sr}(M)`$ fails. The claim concerns fixed visible coordinates. Free equations or changing the basis of either lift do not change them.

For both families below, uniformly in the split as $`n\to\infty`$,

```math
 \mathrm{rank}_{\mathbb R} M=2^{\Theta(n\log n)},\qquad
 \mathrm{sr}(M)=2^{\Theta(n)} .                                  \qquad (1)
```

## A priced section

For $`n\ge3`$ let $`S_n`$ be the convex hull of edge sets on $n$ labeled vertices in which two given vertices $s,t$ are disconnected. Delete the always-zero edge $st$, so $`D=\binom n2-1`$. This is a coordinate section of the [odd-component hull](incidence.md#the-counterexample-after-full-redesign) $`P_{2n-2}`$. Attach a private leaf to each vertex other than $s,t$, pin those edges to one, and pin all other new edges and $st$ to zero. The resulting graph has an odd component exactly when the two terminals are separate. A convex combination attaining a binary coordinate bound must attain it in every positive-weight term, so the pinned section is the claimed hull, including fractional points.

Price the section independently. The following bounded system projects to $`S_n`$ with $`4D+2n`$ inequalities and two free equations. Use a zero-row negative point.

```math
 0\le x_{ij}\le1,\qquad \pm(h_i-h_j)\le1-x_{ij},\qquad
 0\le h_i\le1,\qquad h_s=0,\quad h_t=1.
```

On a disconnected binary word take $h$ to indicate the component of $t$. Conversely, separate the vertices by thresholding the potentials at a common uniform level in $`(0,1)`$. Each edge stays on one side with probability $`1-|h_i-h_j|\ge x_{ij}`$. On that event keep the edge with conditional probability $`x_{ij}/(1-|h_i-h_j|)`$ when the denominator is positive, and omit it otherwise. The resulting distribution on finitely many disconnected words has mean $x$. This convex combination proves equality everywhere. Compare the potential inequalities for the directed cut dominant and the undirected discussion in [Conforti, Cornuéjols and Zambelli, October 2012, Section 4.2, (9) and Theorem 4.7](https://www.andrew.cmu.edu/user/gc0v/webpub/ExtendedFormulation.pdf#page=14). Here the edge variables are complemented and bounded, with direct proof for the specified section.

Thus the signed fiber is closed compact convex or empty, of weight $`I_{S_n}`$ at every real parameter. For a second, genuinely two-sided test use $`Q=S_n`$, $`R=2S_n`$, costing $`8D+4n`$ in total. Convexity gives the sum and [the signed identity](incidence.md#every-parameter-and-both-prices) including all ties. On the binary grid $`T_\varnothing`$ is full because $`0\in Q`$ and $`z/2\in S_n`$ for every grid word $z$ by setting nonterminal potentials to $1/2$. Thus $`\chi(N_z)=1-(-1)^{\dim B}I_{S_n}(z)`$ for the marked boundary nerve, by closed inclusion–exclusion. Its matrix rank differs from the answer rank by at most one. The point redesign erases that nerve while preserving the high answer rank.

For the second family take $`P_n`$ itself, $n$ even and $`D=\binom n2`$. Its polynomial total price is the external [Black–Hertrich–Kober–Loho v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) premise. The proof of (1) for its incidence table needs only the defining edge sets.

## A common submatrix for every split

The graph comparison follows the partition method of [Hajnal, Maass and Turán, STOC 1988, pp. 187–190, Lemma 8 and Theorems 10–11](https://igi-web.tugraz.at/PDF/38.pdf#page=2). Their communication model minimizes over nearly equal splits. Here a pairing argument handles the one-third balance condition, fixed terminals, and odd component sizes together. All randomness below is a counting proof for the test coordinates. The lifts and answers have no randomness or error.

Take $`h=\lfloor n/2^{20}\rfloor`$ abstract labels, two distinguished. For sufficiently large $n$, each color has at least $`n/8`$ vertices with at least $`n/6`$ neighbors of that color. Otherwise its degree sum is at most $`n^2/8+n^2/6`$, less than $`2D/3`$. Choose distinct red and blue representatives for each label with the respective degrees, all $2h$ vertices different. Reserve two other vertices, the actual $s,t$ for $`S_n`$, excluding them already when choosing representatives. Pin the edge connecting each pair of representatives to one. Attach the reserved vertices by fixed edges, one to each distinguished label.

There exist two disjoint pools of disjoint ordered vertex pairs, one per color, avoiding these vertices. For every two distinct representatives of one color there are at least $h$ pairs in that pool whose first vertex is adjacent to the first representative and whose second vertex is adjacent to the second, both by that color.

* To see this, expose $`m=\lfloor n/64\rfloor`$ pairs for each pool successively without replacement, uniformly from unused vertices. Fewer than $`n/12`$ vertices in total are reserved or used, for large $n$. For a fixed ordered request, even after every earlier draw the next required neighbor in the appropriate pool has conditional probability at least $`1/12`$. Thus each pair works with conditional probability at least $`1/144`$.
* For the count $Y$ of successes, iterated conditioning gives $`\mathbb E[2^{-Y}]\le(1-1/288)^m`$. The probability of fewer than $h$ successes is at most $`2^h e^{-m/288}`$. Summing this over fewer than $`2h^2`$ requests gives less than one for large $n$. Fix both pools once.

Pin the internal edge of every pair to one. For $`P_n`$ pair up the remaining unused vertices with fixed edges as well, which is possible by parity. For $`S_n`$ leave them isolated. Set all other unused edges to zero. A partition $`\pi`$ of the labels specifies a red word. Connect consecutive labels of each block using a fresh pair from the red pool for each link, with its pinned edge in the middle of the path. Fewer than $h$ pairs are needed, so the stated availability suffices. Fix choices as a function of $`\pi`$ alone. A partition $`\rho`$ similarly specifies a blue word independently. The pinned edges of either color are constant across the entire table.

The components on labels are exactly the blocks of $`\pi\vee\rho`$, the equivalence relation generated by the two partitions. Each label contributes two vertices, each used pair contributes two, and only the distinguished labels contribute one extra each. The unused vertices and pairs make only even components in $`P_n`$. In $`S_n`$ they cannot connect the terminals. For either hull membership is exactly **separation of the two distinguished labels in the join**. At a Boolean point membership in a binary hull is membership in the defining set by coordinate extremality. This proves the submatrix claim. No coordinates, hidden variables or inequalities of a lift are changed when choosing the split or the submatrix.

## Exact rank and a convention check

Let $`B_h`$ be the Bell number and $Z$ the zeta matrix with $`Z_{\pi,\tau}=1`$ when $`\pi`$ refines $`\tau`$, zero otherwise. It is unit upper triangular in a linear extension. The separated table equals $`Z\,\mathrm{diag}(a)\,Z^{\mathsf T}`$, where for a partition $`\tau`$ with $b$ blocks

```math
 a_\tau=
 \begin{cases}
 (-1)^{b-2}(b-2)! & \text{if the distinguished labels are separate},\\[0pt]
 0 & \text{otherwise}.
 \end{cases}
```

For integer $`q\ge h`$ color the join blocks with the distinguished labels prescribed different specific colors. For a separated join with $j$ blocks there are $`q^{j-2}`$ choices and otherwise none. Group by the partition $`\tau`$ into equal colors. Each separated coarsening contributes $`(q-2)(q-3)\cdots(q-b+1)`$ with $b-2$ factors. Evaluate this polynomial identity at $`q=1`$ to obtain the coefficients. The rank is $`B_h-B_{h-1}`$ because merging the two distinguished labels counts all remaining partitions. Already keeping the two labels singleton and pairing two equal halves of the others gives at least $`\lfloor(h-2)/2\rfloor!`$ partitions, leaving one more singleton if needed. Conversely a row word in either original table matters only through its component partition on the $n$ vertices. There are at most $`B_n\le n^n`$ possibilities. This proves the real-rank bounds.

**The convention changes one unit.** [Hajnal, Maass and Turán, p. 187, definition of the second matrix and Theorem 3](https://igi-web.tugraz.at/PDF/38.pdf#page=2) print $`B_h-B_{h-1}`$ for the **same-block** predicate and credit Lovász and Saks. With all partitions included, that rank is $`B_h-B_{h-1}+1`$. The all-ones matrix contributes just the previously zero coefficient at the one-block partition when taking the complement. Already at two labels the same-block matrix has rows $`(0,1)`$ and $`(1,1)`$, of rank two. This observation is about that printed convention only and leaves the asymptotic communication conclusion intact. No correction is attributed to another edition.

## Allowing a separate real weight in every cell

Take $`k=\lfloor(h-2)/6\rfloor`$. Among the abstract labels use two tracks at levels $`0,\ldots,k`$ and four auxiliary labels $`L_i^0,L_i^1,R_i^0,R_i^1`$ for each step. Mark track zero at the start and track one at the end. A red bit $`x_i=0`$ joins each track directly to the same track at the next level. For $`x_i=1`$ it joins each old track $a$ to $`L_i^a`$ and each new track $a$ to $`R_i^a`$. Blue joins $`L_i^a`$ to $`R_i^{a\oplus y_i}`$ for both $a$. Use the component partitions of these red and blue relations as the two indices.

The two paths exchange tracks exactly at steps with $`x_i=y_i=1`$. Unused auxiliary pairs do not join the paths. Consequently the separated predicate, with signs positive on ones, has the Hadamard submatrix

```math
 H_{xy}=(-1)^{\sum_i x_i y_i},\qquad HH^{\mathsf T}=2^k I.
```

Orthogonality follows by pairing columns that differ at one coordinate of row disagreement. [Forster, JCSS 65 (2002), p. 612, square-matrix bound](https://www.sciencedirect.com/science/article/pii/S0022000002000193) gives sign rank at least the matrix order divided by its spectral norm, here $`2^{k/2}`$. This established theorem is needed only for the sign lower bound. It also rules out low rank with arbitrary nonzero weights on the ones and exact zeros elsewhere. Entrywise squaring such a witness of rank $r$ gives rank at most $`r^2`$ by expanding the products. Subtracting a positive constant smaller than every positive entry gives the prescribed strict signs at rank at most $`r^2+1`$.

For the matching exponential scale, in the two-terminal case test each shore separating the terminals. In the odd case use odd shores. A shore with no selected edge across it exists exactly on the positive words, since a union of even components has even size. For each shore the test factors into a red and a blue indicator. Their sum over the at most $`2^n`$ shores minus one half has the prescribed signs and rank at most $`2^n+1`$. This finishes (1).

Both tests persist away from the boundary. Each hull contains zero and the coordinate unit vectors, hence the barycenter $c$ of that simplex is interior. Replace a binary grid point $z$ by $`(1-\delta)z+\delta c`$, $`0\lt\delta\lt1/(2D)`$. Positive probes become interior. On a missing word the sum of coordinate disagreements with $z$ is affine on the cube and at least one throughout the hull. At the moved probe it is at most $`D\delta\lt1/2`$. The affine change respects every split.

## Which upper implication is lost

For a direct display by $m$ halfspaces on the visible space, put $`g_i(x)+h_i(y)\le0`$ for each inequality on the grid. The real matrix

```math
 m+1-\sum_i \exp(\lambda g_i(x))\exp(\lambda h_i(y))
```

has rank at most $`m+1`$ and the desired signs for sufficiently large $`\lambda`$. Each violated inequality has positive excess on a finite grid. Free visible equations, if needed, add at most $`2D`$ tests by a basis of the consistent system. **The missing premise is preservation of this separation bound under projection.** In the explicit lift of $`S_n`$ one hidden potential vector must work jointly for all rows at a given point and can vary across points. The rank bound for visible halfspaces fails even with a point negative factor. The counterexample thus applies before any additional cancellation and survives arbitrary replacement of both lifts. It prices neither the number of distinct tables across families nor the number of original inequalities by the rank of one table.

**Scope.** These are structural counterexamples on the two stated controls. They give no improvement to the correlation lower bound and no new transfer for it. [Verification and attribution](checks.md) separate the interpolation, topology, formal checks, finite controls and external comparisons.
