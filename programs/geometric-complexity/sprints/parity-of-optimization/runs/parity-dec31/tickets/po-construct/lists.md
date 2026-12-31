# How many responses must two banks retain?

**Author result for [signed reuse](../../../../../../OBLIGATIONS.md).** A single gate can handle a grid of genuine wall contacts, as the [published comparison test](walls.md) shows. The necessary resource identified here is the diversity of the two **child slope residues**, conditional on one bank word each. The count holds for every choice of the two representatives at each contact. The conversion from this count to physical cost is open.

## 1. The finite bound

All arithmetic in this section is over the binary field. A cell is a pair $`(a,b)`$ of $m$-bit columns. Take **any subset** $E$ of the cells. In each covered cell choose two matrices $`L_{ab},R_{ab}`$ of order $m$. Both choices can depend on the entire cell. Allow an additional arbitrary response in **one fixed** subspace $U$ of dimension at most $r$. Suppose

```math
 ab^\top-L_{ab}-R_{ab}\in U \qquad ((a,b)\in E).
 \qquad (1)
```

Set $`k=\lceil\sqrt{2m+r}\rceil`$ for $`m\ge1`$. Count only distinct entries, with a separate list for each own word. Then

```math
 \begin{aligned}
 M_L&=\lvert\{(a,L_{ab}):(a,b)\in E\}\rvert,\qquad
 M_R=\lvert\{(b,R_{ab}):(a,b)\in E\}\rvert,\\[0pt]
 \lvert E\rvert&\le 2^{k+1}(M_L+M_R).
 \end{aligned}\qquad (2)
```

The same statement holds counting cosets modulo $U$. Choose one lift of each coset, since (1) absorbs all changes. This entire finite estimate for chosen lifts is [verified in Lean](Paths.lean) as `MixedLists.listBound`, for any positive $k$ with $`k^2\ge2m+r`$.

For perspective, on the full grid with $r=0$, either side may use a different list for every own word and pick its best entry with complete knowledge of the other word. Even then one side needs **average list length** at least $`2^{m-\lceil\sqrt{2m}\rceil-2}`$. If instead each side had one entry per word, just four cells of a rectangle would already fail. Their mixed difference is $`(a-a')(b-b')^\top\ne0`$ for distinct rows and columns. The path argument below applies even if the cells sharing responses do not contain a rectangle.

### Proof

Form a bipartite graph with the two sets of list entries as vertices. Include one chosen edge per cell in $E$. At any vertex, its neighbors have distinct opposite words, since two equal opposite words would repeat a cell. Different vertices on one side may have the same word.

Suppose a nonempty subgraph, after discarding isolated vertices, has minimum degree at least $`2^{k+1}`$. Start at one left vertex. Count alternating paths with words

```math
 a_0,b_0,a_1,b_1,\ldots,a_k,b_k
```

requiring affine independence separately on each side. At each step exclude the affine span of previous words on the destination side. Before choosing a new word there are at most $k$ previous ones there, excluding at most $`2^{k-1}`$ labels if nonempty. The empty set excludes none. Thus there are at least $`2^k`$ choices per step and at least $`2^{k(2k+1)}`$ paths. The argument only uses distinct neighbor words, even after vertex splitting.

Let $X$ have columns $`a_{i+1}-a_i`$ and $Y$ have rows $`(b_i-b_k)^\top`$ for $`0\le i\lt k`$. Both have rank $k$ by independence. The column increments and row differences each span the translation space of the corresponding affine hull. Write $`L_0,R_k`$ for the actual responses at the first and last vertices. Telescoping along the chosen edges gives

```math
 \begin{aligned}
 XY
 &=\sum_{i=0}^{k-1}(a_{i+1}b_i^\top-a_i b_i^\top)-a_k b_k^\top+a_0 b_k^\top\\[0pt]
 &\equiv a_0 b_k^\top-L_0-R_k\pmod U.
 \end{aligned}\qquad (3)
```

Each internal response cancels **at the same vertex**, with no comparison between different representatives of the same word. Thus each endpoint allows at most $`2^r`$ products. Given a product $`T=XY`$, the column space of $X$ is precisely that of $T$ since $Y$ has a right inverse. There are at most $`2^{k^2}`$ choices of ordered basis there. A left inverse of $X$ then determines $Y$. Given the endpoints, the two factors recover the successive left words and every right word. The cell labels recover the edges by the one-choice convention. No uniqueness assumption on factorizations is needed.

At most $`2^{2m}`$ final vertices are incident with edges. There are therefore at most $`2^{2m+r+k^2}\le 2^{2k^2}`$ paths. This contradicts the lower count. Every remaining nonempty edge set has an incident vertex of degree at most $`2^{k+1}`$. Remove such a vertex and its edges repeatedly, charging at most that many cells to each list entry. This proves (2).

### Two adverse checks

**Path collisions really occur.** Label each side by the seven nonzero three-bit columns in cyclic order $`1,2,4,3,6,7,5`$, using binary notation for the indices. Include each diagonal cell and the cell from the next left label to the current right label. The sum of edge matrices is zero. Indeed the next-label map is linear, taking $`1,2,4`$ to $`2,4,3`$, and $`\sum_a aa^\top=0`$ over these seven labels by counting. Hence consistent vertex responses exist on this cycle, by propagating the equality from any chosen starting value. The two length-seven paths from left 1 to right 3 have independent words on each side and the same product (3) with $U=0$. Identifying a path solely by its endpoints would be false.

**Dependence on the error dimension.** For $`r=d^2`$, take $U$ supported in the last $d$ rows and last $d$ columns simultaneously. Partition the labeled table by the two prefixes of length $`m-d`$. In each block every mixed rectangle difference vanishes modulo $U$. Thus the block is additive in the quotient, as seen by subtracting a reference row and column. Each own word belongs to at most $`2^{m-d}`$ such blocks. The resulting list bound from above differs in its base-two exponent from the full-grid lower bound by at most $`\sqrt{2m}+3`$. This is a test of (1) as an abstract condition on **already labeled** cells. It supplies no choice of labels from prices or circuit for the objective.

## 2. A common price for the actual wall tests

Fix one graph on the $D$ prices and zero with binary addition and maximum, arbitrary sharing, repeated inputs, unrestricted depth and all signed integer prices as in the [brief](../../../../SPRINT.md). Assume validity on every such price including ties. Put $`n=2m+1`$ with $`m\ge1`$. A larger instance can keep spare bits off by strictly negative single and incident pair prices. Use one anchor bit $j$ and two banks of $m$ other bits. Write $A$ for the words of weight $`\lfloor m/2\rfloor`$ in the first bank and $B$ for those of weight $`\lceil m/2\rceil`$ in the second. Each family has $`N=\binom{m}{\lfloor m/2\rfloor}\ge2^m/(m+1)`$ words.

Take a **single nonzero price** $`w^*`$ with the following fields.

| Field | Price |
|---|---|
| Anchor singleton | $`m^2`$ |
| Other singles | $`2m-1`$ |
| Nonanchor pairs | $-2$ |
| Anchor pairs | $`-2m`$ |

With $z$ nonanchor bits on, the score without the anchor is $`m^2-(z-m)^2`$. With the anchor it is $`m^2-z^2`$. Thus the singleton ties with every nonanchor word of weight $m$. In particular all $`N^2`$ required anchored edges lie in this one exposed face.

For each cell $`(a,b)\in A\times B`$, give its selected nonanchor singles an increment of one, the other nonanchor singles minus one, and the anchor singleton $m$, with no pair increments. Add this to a large integer multiple of $`w^*`$. The cell word and singleton gain exactly $m$ and are the only winners. Indeed the nonanchor increment at overlap $h$ is $`2h-z\le m`$ with equality only for the cell word. A word using the anchor and $`z\gt0`$ additional bits gains at most $`m+z`$, insufficient against the scaled loss $`z^2`$. Rescaling shows genuine relative-open wall patches arbitrarily close to $`w^*`$, with **every raw input sign fixed**.

There is also a joint generic choice. Add a common small perturbation of all fields except the anchor singleton. At each cell vary that singleton by the induced change in its nonanchor word score. This last scalar can depend on both banks. For each cell the map from perturbations to its equality hyperplane is onto. Avoid the finitely many other wire vertex equalities that do not contain that hyperplane, simultaneously for all cells, and keep all strict gaps. Thus even the *pair prices* can be identical across all probes. Rational choices and common rescaling are allowed. No information bound on the compensating scalar is assumed.

Take the probes close enough that all strict graph comparisons at $`w^*`$ keep their signs. Then every gate reached through maximizing children and sum inputs at a probe is reached at $`w^*`$ as well, and every comparison tied there at a probe is tied at $`w^*`$. This does not add charges at incompatible prices. The [one-comparison control](walls.md) has a strict terminal gap at the center since $`2m(2m-1)\gt m^2`$. Its earlier successful patches cannot be moved here by varying a common even output addition.

## 3. What a reached comparison must supply

Here is the application of the [proposed gate argument, §§2–3](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change). It needs no compilation hypothesis.

1. Every wire is a support function of a lattice polytope. On an open common cone of unique output and word slopes, validity forces coordinatewise equal residues. Scale an interior rational price to an integer price so far inside that all positive unit coordinate shifts stay in the cone. Subtract the congruences for these prices. This works for each representative separately. It also follows immediately with an arbitrary even lattice summand from the slopes $`p(x)+2q`$.
2. At each generic anchored wall probe, exposed faces on every wire are points or segments parallel to the primitive difference $`p(0,a,b)-p(e_j)`$, writing the anchor first. Otherwise a forbidden equality would hold there. The output segment has odd primitive length by the two adjacent slopes. Among reached odd segments take a topologically earliest one. A sum adds lengths and a strict maximum inherits a length, so this is a tied maximum with two even child lengths. Points have length zero.
3. The two extremes of the odd segment come from opposite children. Each child's **endpoints** have a single residue, even if there are interior terms with other residues. The sum of the two residues on the mixed coordinates is $`ab^\top`$. This restricts the observed children of the comparison itself, irrespective of later consumers, repeated paths or the output representative. It requires no stable child representative across two different probes.

Assign each cell to any one such gate. Allow either child to be associated with the first bank **independently in every cell**. Let $`s_*`$ count the physical reached tied maxima at $`w^*`$, each once. For each assigned gate $g$, independently choose any subspace $`U_g`$ of dimension at most $r$, even after the assignments. Count $`M_g`$ distinct entries as in (2), adding both banks, using the child residues **modulo** $`U_g`$. This counts distinct responses within each own word, even when many cells share the same response. Applying (2) per gate yields

```math
 N^2\le 2^{k+1}\sum_g M_g,\qquad
 s_*\,\Lambda\ge \frac{2^{m-k-2}}{m+1},
 \qquad
 \Lambda=\max_g\frac{M_g}{2N}.
 \qquad (4)
```

With no additional subspace, every polynomial-size valid graph would therefore require at one reached tied gate an average of $`2^{m-O(\sqrt m)}`$ responses per own word on at least one side. The conclusion holds for *every* joint choice of the probes as above and all boundary assignments. If the lists and graph both have polynomial size, (4) instead requires $`r\ge m^2-O(m\log m)`$ for any successful explanation by fixed subspaces. The arbitrary even summand costs **zero dimensions** in this statement.

**A stronger frequency test.** In the chosen table charge each cell to a low-degree endpoint when its edge is removed in the proof. At most $`2^{k+1}`$ cells are charged per entry. If both of a cell's entries occur in more than $H$ cells each within their gate, this cell is charged to a frequent entry. There are at most $`2N^2/H`$ such entries over all gates. So the fraction of cells with both entries that frequent is at most $`2^{k+2}/H`$. For a common $U$ one may first forget the gate identity and apply the proof to the entire grid. This controls the frequency of individual responses with the own word fixed. It imposes no promise about which side is rare.

## 4. The missing physical cost

There is a direct graph interpretation for the subspace discount. At the common price fix one reference maximizing child at every tied maximum, coherently for all uses. Record the mixed slope difference of the two reference inputs to each such gate. Every nearby child slope differs from its reference slope by a binary linear combination of the recorded differences below it, after reducing modulo two. Induct in topological order. Sums add the two deviations. A maximum taking its reference branch inherits that deviation. Switching to the other branch also adds the recorded difference. The induction counts a repeated difference with its actual path parity. Every strict choice is fixed near the center.

Consequently one may ignore **all** variations in any fixed span of dimension $r$ per gate and still require (4) for the remaining responses. For example, erasing the whole span of the tied ancestors feeding each comparison leaves at most one reference response per child, or two per bank after exchanges. In a polynomial graph at least one of those spans must then have dimension $`m^2-O(m\log m)`$. This polynomial consequence alone cannot decide the size question.

A sufficient missing implication would give, for some permitted assignment and discounts $`r\le m^2/4`$, the estimate $`\log_2(\Lambda+1)\le(\log_2(s+2))^{O(1)}`$ from the total physical size $s$ of every valid graph. Equation (4) would then force a stretched-exponential lower bound. The direct bound by binary switch strings permits $`2^s`$ responses. The [two-patch failure](walls.md) refutes a small-list inference based only on one good patch per anchored pair without the prescribed center or global validity. In the balanced subgrid its point children have residues zero and $`ab^\top`$ and its total cost is quadratic. Even with the common price constraint, counting slopes alone is unsafe. The published [disjoint cycles](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md#an-exact-control-on-the-same-type-of-integer-grid) have both matchings tied in each component at all unit prices and exponentially many nearby choices with every sign fixed. They lack the mixed product table.

**Falsifier for the remaining local step.** A polynomial graph with correct child changes on this whole balanced anchored grid near the common price, even if wrong elsewhere, would refute the same inference from those local tests alone. It would still leave the global problem open. No conclusion about arbitrary real lifts, signed networks with unrestricted real coefficients, or the value of P versus NP follows.

[Verification and sources](evidence.md) separate the Lean coverage, exact checks, published antecedents and open priority.
