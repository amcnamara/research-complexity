# Projection after signing the exterior

**PRODUCT · circuit · candidate.** There is a pair of positive cut tests on the [fixed host](counts.md#experiment) using the true price $`s=P^5`$. These tests determine the actual affine components after the exterior restriction at run time, even if all the component locations change. Both very dependent and very independent pieces are inexpensive. More generally the rank of the **nonbasis columns** is what we need to be small. We do not have to predict a particular globally extendible point or particular covering equations.

## One system, two descriptions

Over the binary field take one coordinate per physical vertex and one per physical edge. The column at vertex $u$ for star $s$ is

```math
 m_{u,s}=e_u+\sum_{e\ni u}s_e e_e,\qquad
 \tau=\sum_u e_u .
```

This is the odd-total presentation of the [affine projection](../l3-product/product.md#the-map-and-constants) at `86682b0a0c758623998ecc4f32f4378a58c4789a`. Ask whether $`\tau`$ is in the span of the enabled columns. A solution gives an odd combination at every vertex with matching edge bits. A coherent row gives a solution. A covering table gives slopes on the edges and a constant at each vertex, obtained by adding its incident offsets to the original charge. Together these define a functional vanishing on all enabled columns and one on $`\tau`$. Conversely if the span test fails, take such a functional. Add the vertex constants to the charge, obtaining even total. This vector is a sum of edge boundaries using a spanning tree, giving common offsets for the tables. The span test is therefore sound on the two full closures with exactly the original singleton charge.

For each erasure $E$ in [condition (2)](counts.md#a-positive-computation-for-one-cut), let $J$ be the set of raw positions in those groups. Take the quotient by the span of **enabled exterior** columns. Keep the image $M$ of all columns of $J$ including disabled ones, and the image $b$ of $`\tau`$. This pair is computable from signed exterior data only. The actual residual test is whether $b$ is spanned by the enabled subset of $M$. On the equation side, failure means a functional on this same quotient taking one on $b$ and zero on that enabled subset. These are precisely the original functionals with zero value on the enabled exterior. This checks compatibility with the entire exterior, including a mixed restriction fixing some bits to one and some to zero. Contracting all exterior columns, or prescribing one preferred exterior solution, would not have these guarantees.

## What can be decided positively

Use a greedily selected column basis, labeling each pivot by its original column. If $b$ is outside the full column span, reject for either test. Otherwise write all vectors in basis coordinates. Join a nonbasis column to each basis element with coefficient one in it. Take the connected components of this graph, including isolated columns. Each component uses only its own basis coordinates. This is the direct sum decomposition into connected matroid components. Indeed each nonloop nonbasis element forms a minimal dependence with its neighbors, and every minimal dependence is contained in a single component by directness. This also shows that changing the basis cannot split such a component.

For a component $C$, with nonbasis columns $`N_C`$, put

```math
 d_C=\mathop{\mathrm{rank}}\nolimits M_{N_C},\qquad
 b_C=b\text{ restricted to the basis coordinates of }C.
```

Write $`k_*=\lfloor\ell/32\rfloor`$. Call a component small in the following proof if $`d_C\le k_*`$. This includes rank or nullity at most $`k_*`$ in the component, but the two latter parameters can both be arbitrarily large. For example take a long basis with many copies of its total sum. The nonbasis rank in the displayed basis is one.

On each small component compute all attainable sums of the enabled nonbasis columns, in a basis of their own span. Initialize with just zero. At column $i$ each state $s$ retains its old bit or gains the AND of permission $`z_i`$ with the old bit at $`s+M_i`$, expressed in these coordinates. For an attainable sum $u$ require every basis permission at a one in $`b_C+u`$. OR over the sums. The answer is exact by linear independence of the basis. It is a positive test in all the erased raw bits. A zero target is always feasible and a failure of the component test witnesses a true global inconsistency.

Use two terminal rules.

* The lower rule accepts if each nonzero target component is small and passes. It rejects on **all** negatives with correct supplied signs.
* The upper rule requires just the small components to pass. It accepts on **all** positives with correct supplied signs. Use the automatic rejection outside the full span for both rules.

For a fixed partition a positive is thus covered if, for **every** erasure of up to $h$ groups, all its nonzero target components are small. A negative is covered if for **every** such erasure the target is outside the full span or at least one inconsistent component is small. The witnesses, inconsistent components and their bases can vary with the erasure. The row and column conditions are independent. These are sufficient conditions for (2) since the tests ignore the extra profile data on the erased groups. A weaker negative hypothesis may require only erasures carrying an actual deficit. A different partition can cover each word if a bank of partitions is paid for.

### Cost of changing components

Here is an explicit budget for a single erasure. The dimensions are $`O(P)`$. All preprocessing uses only the exterior. Binary Gaussian elimination on an augmented matrix with the target and row operation data, and then a second elimination on the submatrix of nonbasis columns, cost $`O(P^3)`$ Boolean gates. Process columns in a fixed order. For one column take the first eligible row by prefix OR, select it by masked OR over rows and update all rows by controlled XOR. Mark its pivot slot and clear the column at every other row. Previously marked slots can participate in clearing but cannot be selected as new pivots. This takes $`O(P^2)`$ per column. For the first contraction, eliminate the enabled exterior columns first by supplying zero for disabled exterior columns, then keep just the unmarked rows for the next calculation. Relabeling basis coordinates by the pivot choices costs $`O(P^3)`$. Relabeling does not depend on any permission in $J$.

Connectivity and the least-index representative of each component use $`O(P^3)`$ gates by transitive closure. For the second elimination the union of the selected local bases is a basis of the nonbasis span by disjoint coordinates. Scan the selected columns of each component to compute their local numbers and mark a component large on overflow, even if the input has arbitrarily many components. One may tabulate every representative, column and ordinal up to $`k_*+1`$ by prefix counts capped there. Route each nonbasis column's coordinates into local slots by masked OR and do the inverse for expanding an attainable sum to the first basis. These operations fit $`O(P^3(k_*+1)^2)`$.

It suffices to allocate $P$ candidate representatives. For each, scan all columns, skipping the other components by known flags. For each state the XOR shift is a permutation implemented by $`k_*`$ successive conditional exchanges of pairs, using both signs of the coefficient bits. Even allocating a full table over the first basis for every representative and every sum, expansion and the final positive checks fit $`O(P^3(k_*+1)^2 2^{k_*})`$. All fixed Boolean flags and arithmetic on signed exterior information use both rails by De Morgan. All decisions to ignore a component or a column, and all permutations, depend only on these flags. This is $`o(P^{7/2})`$ binary gates, inside [the price calculation (3)](counts.md#mean-implication-and-physical-cap). In particular no oracle for selecting a component after seeing the input is needed.

## A sufficient condition requiring no public basis

The following analysis uses the whole physical word $z$ of either sign. No data from this analysis are supplied to the circuit. Let $B$ be any basis of the enabled columns, $A$ the other enabled columns, $C$ additional disabled columns extending $B$ to a basis of all columns, and $D$ the remaining disabled columns. The letters here denote disjoint sets of physical positions. In this basis the original matrix has form

```math
 \begin{array}{c|cccc}      & B&A&C&D\\ \hline    B & I&R&0&F\\    C & 0&0&I&G  \end{array} . \qquad (5)
```

Use a graph on just $`B\cup D`$.

* Join two positions of $B$ when they both occur in one column of $R$.
* Join two positions of $D$ when they both occur in one row of $G$.
* Join $B$ to $D$ at entries of $F$ equal to one.

For **every** set $J$ of erasures the terminals above have the following property. If each connected component of the induced graph on $`J\cap(B\cup D)`$ has size at most $`k_*/2`$, then every projected component is small, with **any** basis used by the terminal.

**Proof.** Contract the enabled basis elements outside $J$ first, deleting their rows. All remaining $B$ rows belong to $`B\cap J`$. Each $A$ column touches at most one component of those rows, by the first edge rule. Contracting the remaining exterior enabled columns, which are in $A$, can therefore be done separately there. Each $C$ row interacts with at most one component of $`D\cap J`$ by the second rule. Attach that row and its unit column when present to the corresponding component. An unattached row has at most its unit column. All remaining cross terms are within components by the third rule. Zero columns and lone unit columns cause no problem. This gives a direct sum splitting of the quotient, which the intrinsic component decomposition can only refine.

Within any part belonging to $u$ erased $B$ and $w$ erased $D$ locations, the surviving $`B,A`$ columns have rank at most $u$. The $C$ columns are independent and there are at most $w$ columns of $D$. Consequently, for any subcollection inside this part, split it as $L$ of types $`B,A`$ and $H$ of types $`C,D`$. Then

```math
 \mathop{\mathrm{rank}}\nolimits L\le u,\qquad
 |H|-\mathop{\mathrm{rank}}\nolimits H\le w .
```

Any selected basis of that subcollection leaves at most $`w+u`$ elements of $H$ outside the basis, since it uses at most $u$ elements of $L$ and has size at least the rank of $H$. The rank of all the nonbasis columns is at most $`2u+w\le2(u+w)`$. This proves the claim. In particular one does not have to identify the adapted basis of (5) by a positive computation. Exchanging the point and equation sides explains the two kinds of cliques. Looking only at contacts in $R$ misses the common row of $G$ that can constrain many disabled choices together.

## One bank for every word

Use the scaling of (3), $`\gamma=1/4096`$. Take $`1\ll h\le c_0\ell`$, reducing $`c_0`$ to $`\gamma/1024`$ for this consequence. There is **one** fixed bank of at most $P$ partitions such that the lower test covers every positive, and the upper test every negative, admitting **some** basis (5) with graph of maximum degree at most

```math
 2^{\gamma\ell/(4h)} . \qquad (6)
```

To see this, fix one such graph per qualifying word. Color all raw positions independently and uniformly with $m$ colors where $`m=\lceil h\,2^{\gamma\ell/h}\rceil`$. Empty groups can be dropped. For a fixed choice of at most $h$ colors, erasing all its positions includes a given connected set of $`l=\lfloor k_*/2\rfloor+1`$ vertices with probability at most $`(h/m)^l`$. At degree at most $d$ there are at most $`P\max(1,d)^{2(l-1)}`$ such sets, by walking the spanning tree twice. A larger connected set contains one of size $l$. The probability that **some** choice of erased groups violates the condition for this word is at most

```math
 \binom{m+h}{h}P\,2^{-\gamma\ell l/(2h)} .
```

Since $`l\ge\ell/64-1`$ and $`c_0=\gamma/1024`$, the failure probability is at most $`P^{-4}`$ eventually. Independent repetition $P$ times and a union bound over at most $`2^P`$ words supply the bank. No randomness is used by the final positive tests.

Thus at a sufficiently small linear multiple of $`\ell`$, the bound applies to any fixed degree by choosing the multiple small enough. At $`h=\Theta(\sqrt\ell)`$ it permits degree $`2^{\Omega(\sqrt\ell)}`$. For any $`h\to\infty`$ below that it permits $`2^{\Omega(\ell/h)}`$. Arbitrary larger components in the host, unknown locations of the inferred pieces, long deterministic wires and arbitrary changes in the chosen basis are allowed subject to the stated condition. The full mean implication applies if at least one of the two laws has the requisite mass there or in the larger classes defined by the terminals. The adverse construction tests the limitation of requiring a small projected component.
