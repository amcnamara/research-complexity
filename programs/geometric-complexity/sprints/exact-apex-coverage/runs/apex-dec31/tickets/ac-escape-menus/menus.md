# A cheap supplier requiring exponentially many pieces or spaces

**Decision.** Arbitrary splitting does not give the supplier hypothesis of the [paid endpoint bound](../ac-subtract/endpoints.md) at `21151cba05f95f008499c20face36bd64f084dd7`. One polynomial-size graph forces an exponential list for every fixed positive fractional dimension deficit. The obstruction persists for **either child** of a last maximum and even for entries anywhere inside its actual hull meeting only a dense set of genuine contacts on one wall. The two children have no common positive-dimensional Minkowski summand.

A single segment serves the same one-wall requirement if the hull can change. This is a restricted counterexample, with no verdict on the endpoint theorem or bound on unrestricted $`L(k)`$.

## Finite statement

Use the [sprint model](../../../../SPRINT.md) with $`d=k(k+1)/2`$. Put $`N=\binom{k}{2}=d-k`$ and use the pair-coordinate space $`E=\mathbb R^N`$, embedded horizontally with all singleton coordinates zero. Let $`k\ge4`$. A single graph of $`O(N^2\log N)`$ binary additions and maxima, on the raw real prices and zero, has a wire $R$ and a last comparison with the following property. For every positive integer $r$ with $`17r\le N`$, allow $J$ common real linear spaces in the entire slope space, each of dimension at most $`N-17r`$. Every edge of every entry must have direction in their union. Then

```math
                 J\lt 2^{6r} \quad\Longrightarrow\quad H\ge 2^r . \qquad (1)
```

Here $H$ counts nonempty real polytopes, with free internal cost and unrestricted new vertices. Any one of the following demands suffices.

1. The entries are inside $R$ and their union has convex hull $R$.
2. The entries are inside one specified child of the comparison and their union has convex hull that child. The child can be chosen either way.
3. The entries are inside the comparison hull $M$. On a dense set of generic prices of the open apex wall for $`x=\{3,4\}`$ some entry meets the maximizing face of $M$. The entry may depend on the price and may touch anywhere on the segment.

The graph does not depend on $r$ or the spaces. For fixed $`0\lt\epsilon\le1`$ take $`r=\lfloor(\epsilon d-k)/17\rfloor`$ for all sufficiently large $k$. This allows dimension $`(1-\epsilon)d`$ and gives $`\max(H,J)\ge 2^{\Omega(\epsilon d)}`$. In particular even simultaneous budgets $`\exp(o(\sqrt{k}))`$ fail. For $`\epsilon\gt1`$ the dimension cap permits no spaces, so only point entries are possible. Equation (1) also applies with $`J=0`$. The finite version allows deficits shrinking to zero as a fraction of $d$, provided the loss of the $k$ singleton axes is charged.

## One wire with many simultaneous choices

Number the pair axes arbitrarily, with unit vectors $`f_1,\ldots,f_N`$. Form

```math
 B_j=\sum_{i\gt j}[0,i^{j-1} f_i],\qquad
 R_j=\mathrm{conv}(\{f_j\}\cup B_j),\qquad R=\sum_{j=1}^N R_j .
```

The empty sum is the zero point. In particular $`0\in R`$. Build the $N$ coordinate segments once by maxima with zero. For each $i$, successive powers in the scaled segment are obtained by multiplying the preceding segment by $i$ using $`O(\log N)`$ doublings and additions. Minkowski addition of positive copies gives the indicated dilation. Pay also for all the sums and $N$ pyramid maxima. This gives the stated physical cost, with shared wires and no constant input other than zero.

Write $`z_i\in\{0,1\}`$ for $`i\gt r`$ and take any nonzero such vector. Choose nonzero tail prices $`b_i`$ positive exactly on its ones. Avoid the finitely many proper equality hyperplanes for distinct vertices of the summands $`R_j`$ with $`j\gt r`$, which depend only on the tail. These summands expose points. In decreasing order from $r$ to one impose

```math
 b_j=\sum_{j\lt i\le r} i^{j-1}b_i+
             \sum_{i\gt r} i^{j-1}z_i b_i .
```

Each price on the left is positive. At every $`j\le r`$ the base has a unique exposed corner and the apex ties it. Thus the face of $R$ is a translate of a sum of $r$ segments with directions

```math
 v_j(z)=f_j-\sum_{j\lt i\le r}i^{j-1} f_i
                  -\sum_{i\gt r} z_i i^{j-1} f_i,\qquad
 L_z=\mathrm{span}\{v_j(z):1\le j\le r\}.
```

The first $r$ rows of the column matrix are unit triangular. The face is a parallelotope $F$ with $`2^r`$ vertices and direction space $`L_z`$. This is why cancellation between pyramids matters. Counting individual directions, or coloring the endpoints of the original edges, would not control arbitrary new edges of inscribed pieces.

## One parallelotope avoiding a whole list

For any list of $`J\lt2^{6r}`$ subspaces of $E$ of dimension at most $`N-17r`$, there is a **single nonzero** $z$ for which $`L_z`$ meets each space only at zero.

To prove this, fix one space $V$. In $`E/V`$ the tail axes have rank at least $`16r`$, since the first $r$ axes add at most $r$ dimensions. Keep a set $I$ of $`m=16r`$ independent tail images. Take a linear map on the quotient sending those images to distinct standard basis vectors in $`\mathbb R^m`$, extending arbitrarily on a complement. Fix every bit outside $I$. After this linear map the matrix of the projected segment directions has rows

```math
              A_i-z_i(1,i,\ldots,i^{r-1}) \qquad (i\in I)
```

with arbitrary fixed real offsets $`A_i`$. If $`L_z\cap V\ne\{0\}`$, this matrix has rank less than $r$.

Consider the family of masks on $I$ with that rank defect. No $r$ coordinates are shattered, meaning that the masks do not give every restriction to any such set. Indeed the determinant on those $r$ rows depends only on their bits. The alternating sum over the $`2^r`$ choices is, up to sign, the determinant of their Vandermonde rows by multilinearity. It is nonzero because the indices are distinct. Hence at least one restriction cannot occur.

By the Sauer–Shelah bound the number of bad masks is at most

```math
 \sum_{j=0}^{r-1}\binom{16r}{j}
 \ \le\ 4^r(1+1/4)^{16r}\ \le\ 2^{10r}.
```

For completeness, the set-family bound follows by splitting at the last coordinate. The union of the two sections shatters no $r$ coordinates, and their intersection shatters no $`r-1`$ because the last coordinate could be added. Their sizes sum to the original size. Induct by Pascal's identity, starting with the empty ground set and with the fact that a family not shattering the empty set is empty. The last numerical inequality uses $`(5/4)^2\le2`$.

This bound holds separately for every fixing of the other bits. Each subspace therefore rules out at most a $`2^{-6r}`$ fraction of the full tail cube, even though its selected rows may differ. Since $J$ is an integer below $`2^{6r}`$, the surviving fraction is at least $`2^{-6r}`$. There are at least $`16r`$ tail bits, so a nonzero mask survives.

## Why new real vertices cannot evade the count

For demand 1 use the intersections of the given spaces with $E$. Take the simultaneous face just obtained. If an entry meets $F$, its intersection with $F$ is an exposed face of the entry. A positive-dimensional face has an edge, also an edge of the entry, whose direction would lie both in $`L_z`$ and a listed space. Thus the intersection has at most one point. All $`2^r`$ vertices of $F$ are vertices of $R$ and must be in the union, by extremality. This proves (1) for a whole wire.

## Visibility on an actual apex wall

Denote the singleton unit vectors by $`g_i`$, the zero-height correlation slopes by $`c_x`$ and the height axis by $e$. For $`x=\{3,4\}`$ and $`i=1,2`$ let

```math
 t_i=2(c_{x\cup\{i\}}-c_x),\qquad
 A=c_x+\mathrm{conv}(R\cup\{t_1\}),\qquad
 B=e+\mathrm{conv}(R\cup\{t_2\}),\qquad
 M=\mathrm{conv}(A\cup B).
```

The point $`t_i`$ is twice the sum of $`g_i`$ and the two axes for pairs from $i$ to $x$. Thus only constantly many further gates are needed. Both children use the same $R$. **No nonpoint common Minkowski summand is possible.** Every difference of points of a summand of $B$ has zero first singleton coordinate, since $B$ is constant in that coordinate. The first singleton price alone exposes a single point of $A$. A common summand would be exposed in its entirety there and hence would have to be a point. This covers arbitrary real removals with no cost restriction.

Throughout the open wall for $x$, both $`t_i`$ have strictly negative price by the comparison with $`x\cup\{i\}`$. Since $R$ contains zero, the exposed faces of both inner pyramids lie in their bases there. All earlier maxima have fixed height coordinate and hence expose points at any graph-generic wall price. With $p$ the unique exposed vertex of $R$ at such a price on the specified wall, the sole last maximum exposes exactly

```math
                         p+[c_x,e].
```

On any other generic wall a nonpoint last face would have to join the two single child points, with height difference one. In the orientation from $A$ to $B$, the negative of its singleton difference is the indicator of $x$ plus two in position one if the first pyramid uses its apex, minus two in position two if the second uses its apex. Only the base-base case is binary, and it forces the wall label to be $x$. Thus the graph covers exactly this one open wall among the generic tests.

For demand 3 take the linear projection on slope differences

```math
             \pi(\alpha,u,b)=b+\alpha(c_x)_{\rm pairs}
```

in height, singleton and pair coordinates. This fixes $E$ and kills $`e-c_x`$. Apply the avoidance proof to the **images** of the listed spaces under $`\pi`$, whose dimensions cannot increase. At the selected pair price $b$ giving $F$, choose singleton prices making $x$ strictly exposed and tie the apex by its height price. Such prices exist for every $b$. For example, use a sufficiently large positive price on bit four, price $`-b_{34}+\eta`$ on bit three for any $`0\lt\eta\lt1`$, and sufficiently large negative prices on the remaining bits. This makes $x$ exceed the word with bit four alone by $`\eta`$ and all others by more. Here $`b_{34}`$ refers to the price of pair $`\{3,4\}`$ in the chosen numbering. The price on bit four can remain fixed as $`\eta`$ decreases, and the normalized margin can approach zero.

At this possibly nongeneric price the face of $M$ is $`F+[c_x,e]`$. Each vertex $p$ of $F$ has a nonempty relatively open patch of the wall nearby where the segment is exactly $`p+[c_x,e]`$. Perturb the pair prices toward a linear functional selecting that vertex within $F$, keeping the strict base inequalities and resetting the height on the wall. The perturbations can be arbitrarily small by finiteness. Generic prices are dense on each patch, so every one of the $`2^r`$ segments must be met by some entry.

For each entry meeting the large face, its intersection is again an exposed face of the entry. Every edge of this intersection projects into $`L_z`$ and into an allowed projected space, so its projection is zero. The edge graph of a polytope is connected, hence the entire intersection projects to one point. The required segments project to the distinct points $`p+(c_x)_{\rm pairs}`$. Even an entry allowed to touch only interiors of segments can therefore meet at most one. This proves (1) for demand 3. Demand 2 implies demand 3 because each child supplies its endpoint at every generic contact and a convex-hull cover contains every child vertex.

## Boundary of the obstruction

* Replacing the supplied hull by $`[c_x,e]`$ gives the same generic wall coverage at constant cost with a point entry. At every contact above, the shared contribution from $R$ cancels locally. The global no-common-summand statement does not prevent this local replacement. A charge for arbitrary redesign, or one forcing many different wall labels after local cancellation, is still missing.
* For the sum $P$ of all physical maximum polytopes, any other generic open wall gives point faces of $P$ and $C$ and a segment of $K$. Thus $`P+C=Q+K`$ cannot hold, including for $`Q=P\cap(P+C-e)`$. The face arguments require exact equality at arbitrarily small positive margins. A bound on support error cannot supply the contacts. An auxiliary approximation control missing every generic wall of weight at least two supplies no alternative on the tested wall.
* Multiple witnesses can share both children by comparing translated copies. Add the same input to both children for each copy. The large faces, fibers and entry argument translate back separately for every copy, and the bound applies to the total number of entries with their common spaces. The [shifted tent padding](../ac-escape/chambers.md#other-controls) at `d0f517154fe37b6bfc9234ad774eb2a1b815800c` has exponentially many unrelated height breaks at linear cost in the stage count. Its slopes use only height and one pair coordinate, so it cannot supply a generic witness on the weight-two wall.
* The unproved step in the [faces obligation](../../../../../../OBLIGATIONS.md) is a bound on menus after arbitrary changes to the paid representation.

The result is an author argument. The comparison with prior work, formal scope and remaining tests are recorded separately.
