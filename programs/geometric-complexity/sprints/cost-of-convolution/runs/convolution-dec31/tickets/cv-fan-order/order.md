# Boolean labels on refined fans

**Hand proof, author candidate under scale.** For a full dimensional polytope $P$ in dimension $d$ let $N$ count its nonempty faces and $F$ its complete flags. Write $B$ for the minimum number of Boolean coordinates for an **order embedding** of the entire cone poset of a permissible fan. Subscript $p$ requires a normal fan of a polytope. Then

```math
\log_2 N\ \le\ B(I_P)\ \le\ B_p(I_P)\ \le\ O\bigl(d\log(d+1)+\log F\bigr).
```

In particular both charges on the correlation hull are $`\Theta(D\log D)`$ for $`D=n(n+1)/2`$. On its **unrefined** fan the cost is at least $`(3/2)^n-1`$. All three cost inequalities in the [decision tests](../../../../LITERATURE.md#5-decision-tests) hold with constant one. Thus passing from [all weak diagram counts](../cv-cost/diagrams.md) to a single embedding still cannot improve the reviewed floor. There is no bound here on the price of realizing labels as rows.

The main step is a simultaneous code for an additional subdivision of the flag fan. A point of a cone has coefficients on flags of the original fan. Sorting those coefficients specifies a sequence of initial subflags. We allocate more letters to an extension when the number of chambers containing the subflag drops sharply. Even if a cone spans many sequences, a fine subdivision limits how many letters can change in the part that distinguishes two subflags.

## 1. Cost and comparison with a fixed fan

Use the [normalized support moment](../cv-cost/diagrams.md#from-euler-convolution-to-a-real-fan) of the previous test. On compactly supported real PL constructible functions of nonzero Euler mass, expand in closed compact convex indicators $`f=\sum a_i I_{P_i}`$ and put

```math
p_f=\frac{\sum a_i h_{P_i}}{\sum a_i},\qquad
p_{f\star g}=p_f+p_g,\qquad p_{f^{-1}}=-p_f .
```

Here $`h_P`$ denotes support. The first moment of the jumps of the closed halfspace Euler integral gives the numerator, independent of expansion. Compact convex fibers give multiplication of indicators by Minkowski sum, proving the identities by expansion, with inversion on units. The functions need no choice of unknown maximizing points for this definition.

Permit any finite complete real polyhedral fan of linearity of $`p_f`$, allowing common lineality including the entire space. A common refinement of the normal fans of the terms is itself polytopal by taking the normal fan of the sum. Indeed, on each cone where a sum of supports is linear the nonnegative convexity deficits of every term vanish, and homogeneous linearity follows. The face exposed on the relative interior of any cone of linearity is constant for each term. A maximizing point has nonnegative linear deficit there and a zero at one relative interior point makes it zero throughout. This proves the refinement assertion in both directions. For a given fan $`\Sigma`$, a label $`L:\Sigma\to 2^{[m]}`$ must satisfy

```math
S\subseteq T\quad\Longleftrightarrow\quad L(S)\subseteq L(T).
```

Principal downsets show finiteness. Minimize the nonnegative integer $m$ over the indicated fans, with a single label map for all cones.

* Inverse invariance follows from identical permissible fans.
* For convolution intersect the two fans. The two smallest containing cones of each intersection recover it by intersection. The carrier maps preserve inclusion, so concatenating the two labels preserves and **reflects** inclusion. This gives subadditivity, including for the polytopal choice by the sum argument.
* For a nonempty bounded affine image of a real polyhedron with $m$ inequalities, label a normal cone by all inequalities tight on the full preimage of its exposed face. Tight sets recover preimages as feasible sets with those equalities. To see this, average strict witnesses in the preimage for all other rows, taking any preimage point $z$ when there are none. For a feasible $y$ satisfying the marked equalities, $`z+\epsilon(z-y)`$ stays feasible for small positive $`\epsilon`$, so $y$ cannot have a strictly inferior composed objective. Thus inclusion of tight sets gives **reverse** inclusion of preimages, hence of faces by surjectivity. Conversely reverse inclusion of faces implies inclusion of labels. Normal cones reverse face order. Equations are free, and the proof tolerates repeated rows, ties, points with no inequalities and unbounded fibers.

For every single pair $`R=P+Q`$ working for all signed real objectives, with $a$ rows for $Q$ and $b$ for $R$, each charge is at most $`b+a`$ by the three inequalities. It is even at most $b$ by the fan of $R$. These bounds allow full redesign. Positive rescaling leaves the fan choices unchanged. Hidden cubes forgotten in projection leave the image unchanged. No ordinary small description of a factor is inferred from a small charge.

For the lower estimate every nonempty face, including $P$ at zero, occurs in the relative interior of some cone, in the sense proved above. Thus there are at least $N$ distinct labels in **every** permissible fan. Dimension zero needs no bits. A lower dimensional polytope admits the upper bound in its intrinsic dimension by working modulo normal lineality and pulling back.

On the fixed normal fan in positive dimension the minimum is exactly the rectangle covering number of the positive support of the facet versus vertex slack matrix. This is [Fiorini, Kaibel, Pashkovich and Theis, v2, Theorem 2.12](https://arxiv.org/pdf/1111.0444v2#page=10) after complementation. The missing empty face can be given all bits in cone order, since each vertex label misses a bit from an incomparable vertex. See [the reverse-incidence argument, section 4](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-minima/intervals.md#4-reverse-incidence-gives-an-exact-characterization). For the correlation hull use the valid square slacks $`(1-|A\cap B|)^2`$. For nonempty $A$ the zero face is nonempty, and its nonincidences are the union of those of the facets containing it. Enlarge each rectangle to include such rows when it includes one of their facets. One extra rectangle covers the empty index. By [Kaibel and Weltge, v6, section 2, p. 3](https://arxiv.org/pdf/1307.3543v6#page=3) each rectangle avoiding intersection one covers at most $`2^n`$ of the $`3^n`$ disjoint pairs. This is a fixed-fan obstruction.

## 2. Flags and the first ceiling

For a pointed complete fan take its barycentric subdivision $K$, choosing one nonzero vector inside each nonzero cone's relative interior. The chambers correspond to complete flags. Every simplex of rays is a subflag with distinct colors given by the old dimensions $`1,\ldots,d`$. Here and below faces of $K$ mean sets of rays spanning cones, including the empty set. Write $F$ for the number of chambers. For a normal fan it is the complete flag count above.

A first simultaneous code uses a disjoint block per color. Give each ray within its color an incomparable nonempty binary name, using one of two positions for each binary digit, with at least one digit. Take unions over subflags. No cone uses two rays of a color, so inclusion is reflected at cost $`O(d\log(2F))`$. Merely sharing these blocks can give false inclusions. On a triangle flag take an incident ray and chamber with names $00$ and $11$ in the same two digit pairs. Their union contains the name $01$ of a missing ray. The sharper bound below changes the subdivision and the code together.

## 3. A separation lemma for nested faces

The following argument only needs a pure simplicial complex with $F$ chambers of size $d$, where $`d\ge1`$. Let $`f(A)`$ be the number containing a face $A$. Put

```math
q=8(d+1+\lceil\log_2 F\rceil),\qquad
h(A)=|A|+\left\lceil\log_q\frac{F}{f(A)}\right\rceil,\qquad
H=d+\lceil\log_q F\rceil .
```

The height starts at zero, increases by at least the number of added elements and ends at $H$. We have $`2H+1\le q`$. For every face $A$ and position $`1\le k\le 2H`$ choose a letter $`b(A,k)`$ from an alphabet of size $`q^{16}`$.

**Claim.** The letters can be fixed once with the following property. Let $`P_0\subseteq X\cap Y`$ with $`h(P_0)=p`$ and $`h(X)=h(Y)=p+\ell`$, $`\ell\ge1`$. On the $`2\ell`$ consecutive positions $`2p\lt k\le 2(p+\ell)`$, take any two weakly increasing sequences of faces

```math
P_0\subseteq U_k\subseteq X,\qquad P_0\subseteq V_k\subseteq Y,\qquad U_k\ne V_k\ \text{at each position}.
```

Then the letters $`b(U_k,k)`$ and $`b(V_k,k)`$ differ on **more than** $`\ell`$ positions.

**Proof.** Take independent uniform letters. The probability of failure for particular data is at most $`2^{2\ell}q^{-16\ell}\le q^{-15\ell}`$ by choosing at least $`\ell`$ matching positions. The position index gives independence even for repeated faces.

For fixed $`P_0`$ there are at most $`q^{3\ell}`$ choices for each endpoint. Indeed, at most $`\ell`$ rays were added and $`f(X)\ge f(P_0)q^{-\ell-1}`$ by the ceiling formula. Each chamber through $`P_0`$ has at most $`(d+1)^\ell\le q^\ell`$ such subfaces, by listing the additions with padding. Count incidences and divide. For fixed endpoints each sequence has at most $`(2\ell+1)^\ell\le q^\ell`$ choices by the first occurrence of each addition, including absence.

A particular letter variable participates in at most $`q^{10\ell}`$ bad events of length parameter $`\ell`$. Choose a side, delete at most $`\ell`$ rays from that variable's face to get $`P_0`$ in at most $`q^\ell`$ ways, then choose both endpoints and both sequences as above. The height of $`P_0`$ fixes the position window.

Apply the asymmetric Lovász local lemma, joining events sharing variables. Give each event of parameter $`\ell`$ weight $`x=q^{-12\ell}`$. The sum of weights incident to any variable is at most $`\sum_{j\ge1}q^{-2j}=1/(q^2-1)`$. Each event uses at most $`4\ell`$ variables. The product of $`1-x`$ over neighbors is at least $`\exp(-8\ell/(q^2-1))\ge q^{-\ell}`$, so the event probability is bounded by its own weight times this product.

For completeness this criterion follows by induction on the number of other events conditioned away. Omit the conditioned neighbors from the numerator of the conditional probability, leaving the original event probability by joint independence from nonneighbors. The denominator for avoiding these neighbors given avoidance of nonneighbors is at least the product of their $`1-x`$ factors, by conditioning on them successively and using the induction hypothesis. This bounds every such conditional probability by the event's weight and keeps avoidance probabilities positive, starting with the unconditional bounds. Hence a simultaneous choice exists.

## 4. The refined fan and its common coordinates

Fix a vector on each ray of $K$. In each chamber, use the nonnegative coefficients in these vectors, indexed by the $d$ colors. On intersections the coordinates agree, with zeros for absent colors. Inside a chamber this is a linear identification with the orthant. Separate weak orders of these coefficients and denote their decreasing rearrangement by $`t_1\ge\cdots\ge t_d\ge0`$. Write $`t_{d+1}=0`$. For adjacent ranks $`i\lt d`$ cut by

```math
t_{i+1}=2^{-j}t_i,\qquad 1\le j\le M=2dH+1 .
```

Use the resulting closed cones and their faces. These are homogeneous linear cuts in each order chamber. On order ties the sorted values agree, and on faces of $K$ the sorted lists extend by zeros, so the subdivisions restrict identically. This gives a real complete fan $`\Delta`$ refining $K$. Call the image of a cone in color coordinates its pattern. Inside any fixed chamber of $K$ a point is uniquely determined by its color coordinates.

**Polytopality.** When starting from a normal fan, $K$ is obtained by stellar subdivisions at the original cones in decreasing dimension. On each original cone this first cones its boundary from the selected interior ray, then subdivides the boundary recursively. For one stellar subdivision with vector $v$ interior to the chosen cone, on each maximal cone $S$ containing it take

```math
u\longmapsto -\max\{\lambda\ge0:u-\lambda v\in S\},
```

and zero on the other maximal cones. For facet forms $`b\ge0`$ on $S$ the value is the maximum of $`-b(u)/b(v)`$ over $`b(v)\gt0`$. Its domains cone the facets missing $v$ from the new ray. It agrees on shared faces since any subtraction feasible from a point in a face containing $v$ stays in that face, and on faces missing $v$ only zero subtraction is possible. Add a sufficiently small positive multiple to a strictly bending convex support of the old fan. The new walls have positive bends inside each chamber and the finitely many old wall pieces retain theirs.

For the next subdivision use the same principle. Inside each chamber of $K$ the function $`\sum_{i=1}^d(d+1-i)t_i`$ is convex, being the maximum over permutations of the coefficients, with strict bends at order walls. Add a small positive multiple of

```math
\sum_{i=1}^{d-1}\sum_{j=1}^M |t_{i+1}-2^{-j}t_i|.
```

This has the required strict new bends within each order chamber. The sorted formulas glue continuously across chambers of $K$. Add a small positive multiple of the combined function to the support for $K$. In both steps positivity of all wall bends gives convexity by restriction to generic transverse segments and continuity. A convex homogeneous piecewise linear function is the maximum of its finitely many linear pieces, hence the support of the hull of their gradients. Strict bends give exactly the specified fan. This existence argument places no row bound on that hull.

**Label the patterns.** Use disjoint blocks as follows.

1. The order of the $d$ colors and the additional value zero, allowing all ties, needs $`O(d\log(d+1))`$ bits under specialization. These cones are the part of the braid fan with the additional coordinate minimal, modulo translations by the all-ones vector. Indeed subtract that coordinate. The braid fan is the normal fan of the permutahedron by rearrangement. Apply the fixed-fan row bound of section 1 to [Goemans, Theorem 3 and the AKS bound on pp. 3–4](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=3). Only the existence of these order labels is used.
2. At each adjacent rank with $`t_i\gt0`$ take the smallest closed cell containing $`t_{i+1}/t_i`$ on the subdivided interval with endpoints $`0,2^{-M},\ldots,2^{-1},1`$. Read this and all strict comparisons at a relative interior point. When $`t_i=0`$ assign the bottom symbol. Give consecutive endpoints alternating disjoint name blocks, with incomparable nonempty names within each, as in section 2. Give a closed elementary interval the union of its endpoint names and bottom the empty set. This reflects cell inclusion for $`O(\log(M+2))`$ bits per rank.
3. At each strict gap $`t_i\gt t_{i+1}`$ record the height of the first $i$ rays, by an incomparable nonempty name in a block for rank $i$. Leave the block empty without a gap. Include $`i=d`$.

The first two parts preserve and reflect inclusion of patterns. In a specialization, strict comparisons may become ties and ratios can go to endpoints or become undefined at a zero pair. Conversely these conditions imply every defining weak comparison and equality of the larger pattern, by multiplying the ratio constraints by $`t_i`$, including when both entries vanish. The third part preserves cone inclusion since a gap present anywhere in a cone is strict at its relative interior, with the same initial set wherever that gap is strict. In particular, this block fixes the height of a smaller support even against a cone having additional colors.

## 5. Sharing letters and excluding false inclusions

For a point with positive support $X$ in $K$, order the rays as above, breaking ties arbitrarily. Write $`A_i`$ for the first $i$ rays. At each position $`1\le k\le 2h(X)`$, set

```math
j(k)=\min\{i:2h(A_i)\ge k\},\qquad Z_k=\{v_i:t_i\ge 2^{-dk}t_{j(k)}\},
```

where $`v_i`$ is the ray at sorted position $i$. All other positions are blank. At zero all positions are blank. The cutoff weight is independent of tie breaking because the first tied group reaching the required height is determined by the prefixes at the ends of the groups. Thus $`Z_k`$ is well defined, also across chambers on their overlaps. It is a nondecreasing sequence of faces, since $`j(k)`$ cannot decrease and the threshold decreases. At position $k$ use an incomparable nonempty binary name for $`b(Z_k,k)`$, in a separate block per position. A cone gets the **union over all its points** of these names, with blanks contributing nothing. This finite set of bits preserves inclusion without requiring the cutoff test to be constant in a cone.

**Reflection.** Suppose the entire label of $S$ is included in that of $T$, for cones of $`\Delta`$. Their patterns are nested by section 4. Take a relative interior point of $S$ and the point in $T$ with the same color coordinates. If they coincide then $`S\subseteq T`$ by the fan axiom. Otherwise the positive supports $X,Y$ of these two points differ, since fixed rays and coefficients identify a point. Order their $r$ positive colors the same way, consistently with one closed order chamber containing $T$. The gap after $r$ at the two points and block 3 give $`h(X)=h(Y)=h`$. Indeed the gap is strict somewhere in $T$, even if that point is on its boundary.

Let $a$ be the length of the common initial list of rays. Its underlying face $`P_0`$ has height $p$. On positions $`2p\lt k\le2h`$ the two selected faces contain their respective rays at rank $`a+1`$. Those rays have the same color and are different, so the faces are different at every such position. They contain $`P_0`$. With $`\ell=h-p\ge r-a`$, section 3 gives more than $`\ell`$ letter disagreements.

**Variation bound.** Within $T$, on those same positions, ignore any point blank at the position considered. The remaining points all use the same $`j(k)`$ at a given position, with $`a+1\le j(k)\le r`$. In fact fix the ordered chamber containing $T$ and take the first prefix reaching $`k/2`$ on its full list. Every nonblank point has at least that many positive entries, and the chosen point of support $Y$ has exactly $r$. No ray later than $r$ can enter the selected face. If $`r\lt d`$, at the chosen point the ratio after $r$ is zero, so throughout $T$ we have $`t_{r+1}\le 2^{-M}t_r`$ and $`M\gt dk`$.

Fix a rank $i$ from $`a+1`$ through $r$. At most **one** position in this window can vary in whether rank $i$ is selected among nonblank points. For $`i\le j(k)`$ selection is certain. Otherwise inspect the adjacent ratios from $`j(k)`$ through $`i-1`$. If any lies in the last interval $`[0,2^{-M}]`$ throughout $T$, selection is impossible. In all other cases, starting with positive $`t_{j(k)}`$, the base-two log loss to rank $i$ is a sum of at most $`d-1`$ nonnegative terms each ranging over a fixed closed interval of length at most one. Write their total bounds as $`[L_k,U_k]`$. Variation requires

```math
L_k\le dk\lt U_k,\qquad U_k-L_k\le d-1 .
```

For any later varying position $`k'`$ at that rank the new sum is a suffix of the old one, so $`U_{k'}\le U_k\lt d(k+1)\le dk'`$, impossible. Thus at most $`r-a`$ positions can vary at all. Ranks up to $a$ are always included.

At a disagreeing position outside these exceptions, every nonblank point of $T$ carries precisely the name from the point with support $Y$. That name cannot contain the different one supplied by the chosen point of $S$. This contradicts inclusion and proves reflection for **all** cones, including faces containing ties. A zero cone already has the required inclusion.

## 6. Price and limits

The pattern and gap labels cost $`O(d\log q)`$ since $`M=2dH+1`$. The $`2H`$ positions use $`O(H\log q)`$ bits altogether. Consequently the total is

```math
O(d\log q+\log F)=O(d\log(d+1)+\log F).
```

Indeed $`d\log(1+(\log F)/d)=O(\log F)`$. This includes all common labels, regardless of the number of cones. For an arbitrary pointed complete input fan the refinement argument still applies, without needing the polytopality part.

For a binary hull in dimension $D$, $`F\le D!(D+1)!`$ by the [flag volume bound](../cv-cost/counts.md#flag-counts-and-the-prism-operation). A compatible pulling triangulation has at most $`D!`$ top simplices by integral volume in the cube. A complete flag lifts to a flag of simplices by extending successively in each face. Minimal carriers recover the original flag. For $`C_n`$ the [reviewed prefix faces, parts 1–2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) give $`\log_2 N\ge\lfloor n/2\rfloor\log_2(\lceil n/2\rceil!)=\Omega(D\log D)`$. Full dimension follows by taking words of weights zero, one and two. These bounds prove the stated order for both minima.

A simplex and a cube of dimension $d$ already have normal fans labeled with $`d+1`$ and $`2d`$ bits by their rows, respectively. Strict cone chains require at least $d$. Their flag subdivisions alone have $`(d+1)!`$ and $`2^d d!`$ chambers respectively, so *any* further subdivision there costs at least the log of those counts by injection. Our ceiling attains that order on those subdivisions. The global minimum can choose a different fan. On the correlation hull the earlier lower bound survives every subdivision.

The same binary ceiling applies to the odd-component control in its ambient edge dimension. The test need not recover ordinary extension complexity, the size of an enumerated normal fan, or any uniform bit cost. It gives neither an all-large-size improvement nor a consequential transfer. What is missing is a necessary condition for **row realizability across prices** that survives redesign and costs more than these abstract labels. An embedding supplies no such implication.

## Evidence boundary

Sections 1–6 are hand deductions by the author of [the earlier test](../cv-cost/diagrams.md) at `6527f80100f7308fd40ec3933f33b8b91f21dba1`. The comparison in section 1 uses [the fixed-body result](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-minima/intervals.md) at `ad604045ed858a4fc22bdc505061d4be23e77292`. The face lower bound was reviewed at `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54`. The flag estimate uses [the triangulation argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c`. External inputs and prior comparisons are separate from verification. No independent review of the new ceiling or assertion of priority is intended.
