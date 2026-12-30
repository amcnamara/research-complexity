# One mixed direction per product, with arbitrary preprocessing of the words

**Second obstruction.** The [first proof](proof.md) gave each block one linear combination of flags and unrestricted access to the table. Here we allow arbitrarily many flag directions, nonlinear continuous piecewise affine recoding, and a different recoding for each product. If each product block takes the table through a single linear form, the same $`pm^2`$ lower bound holds, including after signed cancellation between different products with proportional table directions. The resource that matters in this proof is the number of scalar flag inputs to the mixed comparisons. The more general inequality below permits overlapping table spaces and reuse.

## 1. Statement

Use the slice tests of [§1](proof.md). Write $A$ for the original real matrix of words. All other rows of $A$ must be allowed to vary over the entire cube when one row is fixed. Let $Z$ range over a relative open ball in an affine table space with direction $V$ of dimension $`d'`$. Suppose the answers are

```math
 F_{jb}(A,Z)=f_{jb}(A)+g_{jb}(Z)+
 \sum_i H_{i,jb}((\psi_s(A))_{s\in I_i},Z). \qquad (12)
```

Use finitely many continuous piecewise affine functions with finite polyhedral subdivisions. Each $`\psi_s`$ is a single scalar, common to **all** queries in which it occurs. For each fixed $`A_j=q`$ with $`q=0,e_1,\ldots,e_m`$ the answer must be affine in $Z$ with slope independent of $`A_{-j}`$. For $`q=e_a`$ minus $`q=0`$ this slope difference must be $`E_{ab}|_V`$. This holds for the direct private-price probes of (1). It also holds for the simultaneous shifts extracted in (2) **as functions of the original $A$**, before asking about surjectivity of any recoding. In this proof the recoding need not cover the flag cube.

Let $`W_i\subseteq V^*`$ contain all table slopes of summand $i$, across all queries. Put pure table bypasses in $`g_{jb}`$. Take linear maps

```math
 L_i\colon W_i\to\mathbb R^M,\qquad
 P_0\colon\mathbb R^M\to V^*/U,\qquad U\subseteq V^*,
```

with $`L_i=L_k`$ on $`W_i\cap W_k`$ and $`P_0L_i(w)=w+U`$. The quotient allows an exceptional space of table directions to be ignored. We can always take $`U=0`$ and ordinary common coordinates in $`V^*`$. We can also keep linearly dependent directions in distinct coordinates when their spaces have trivial pairwise intersection.

For coordinate $h$ in the target $`\mathbb R^M`$, let $`I(h)`$ be the **union** of $`I_i`$ over all summands for which the $h$-coordinate of $`L_i`$ is nonzero as a functional on $`W_i`$. Then

```math
 \boxed{\displaystyle
 p(d'-\dim U)\ \le\ \sum_{h=1}^M |I(h)|
 = \sum_s |\{h:s\in I(h)\}| .} \qquad (13)
```

## 2. Why this counts physical comparisons

A binary maximum is an affine bypass plus a positive part. After substituting wiring, each comparison gap has a direct scalar input depending on $A$, a table term, a possible constant per query, and a linear combination of earlier hinges. Pure flag preprocessing may be shared, and arbitrary pure table preprocessing may be restricted to a common affine cell. For each gap inside the mixed computation, regard the sum of its direct flag terms as **one** $`\psi_s`$. In particular this always works with raw affine inputs if the queries differ by constant offsets to the original prices, as in the fixed probes in (1). Nonlinear preprocessing that depends on the query can be included among the counted gaps, retaining just the raw common linear flag inputs at those gaps.

For separate product blocks followed by linear combinations, take $`I_i`$ from their constituent gaps. The span of the direct table covectors at those gaps contains all table slopes of the hinge outputs by induction. An arbitrary signed graph within each block is allowed. For one table linear form per block, take one coordinate per distinct line in $`V^*`$. On each line record the coefficient relative to one chosen nonzero vector on that line. Decode by summing the indicated multiples. Intersecting nonzero lines are identical and use the same coordinate. For disjoint blocks $`\sum_h|I(h)|\le N`$, the total physical comparison count, even if many separate blocks use the same line. This proves $`N\ge p d'`$. All pure preprocessing, readouts and any supplied graphs still count in total cost.

More generally, for pairwise trivially intersecting spaces of dimension at most $k$ use a separate basis per space, merging equal spaces. One also has this choice **modulo** a core $U$ when the distinct nonzero images in the quotient intersect only at zero. Another example uses a common basis in which each block sees at most $k$ coordinates, with arbitrary overlaps. Each of these cases for disjoint blocks gives $`kN\ge p(d'-\dim U)`$.

For shared intermediate computations one can take a summand for each hinge read directly by the affine output, including all its ancestors in its set of gaps. Overlap is permitted. In computing $`I(h)`$ a shared gap is included once for that coordinate, regardless of how many outputs use it. If each physical gap belongs to at most $k$ of these unions, (13) again gives $`kN\ge p(d'-\dim U)`$. In the full table case at $`p=m`$, a loss $`k=O(\sqrt{m\log m})`$ still excludes the requested little-oh. This last loss is a hypothesis on the graph, and can be much larger after nonlinear recombination. Taking a common basis for an arbitrary graph might give $`k=m^2`$.

## 3. Proof of (13)

**Consistent table derivatives.** Fix $`j,b`$ and a slice $`A_j=q`$. Use $`x=A_{-j}`$ for the remaining entries. In the open product of the background cube and the table ball, let $`d_i(x,Z)`$ be the table derivative of the composed summand in (12) on its affine cells. It lies in $`W_i`$. Consider the vector

```math
 D(x,Z)=\sum_i L_i(d_i(x,Z)).
```

For generic fixed $Z$, this vector is constant over generic $x$. To prove this, examine a relative open facet of the common subdivision. At a mixed facet each nonzero slope jump of a summand is parallel to the full normal by continuity. Its table part is a multiple of the same nonzero covector $w$ for all jumping summands. The sum of those multiples vanishes since the prescribed answer has constant table slope on this slice, with no mixed jump from either pure term. Each participating $`W_i`$ contains $w$, so the agreement on pair intersections implies cancellation also after applying the $`L_i`$. At a pure background facet the table parts of the jumps vanish individually. A generic fixed table avoids the pure table facets and permits background paths crossing one facet at a time, as in [§3](proof.md).

The same conclusion holds for **any two fixed backgrounds**, as an equality of functions of $Z$ up to sets of measure zero. At each chosen background, including boundary points, exclude the finitely many proper table sections of the wall hyperplanes. The remaining incident walls have zero table normal. The restricted table slopes equal the slopes from incident open cells, by continuity along the whole local table slice. Thus both backgrounds give the same $D$ almost everywhere. This ordering permits the exceptional set of tables to depend on the two backgrounds. It imposes no genericity assumption on the flag values found below.

**Each changed coordinate needs a separate scalar per separated row.** Write $`D_{jb,q}`$ for that vector function modulo equality almost everywhere. Let $`J_h`$ contain exactly the rows $j$ for which some $`a,b`$ give unequal $h$-coordinates of $`D_{jb,e_a}`$ and $`D_{jb,0}`$. For each such row choose one witnessing $`a=a(j)`$ and $`b=b(j)`$.

Consider the single map $`A\mapsto(\psi_s(A))_{s\in I(h)}`$. It has disjoint images on the two opposite slices $`A_j=0`$ and $`A_j=e_{a(j)}`$ for each $`j\in J_h`$. Otherwise equal flag signals would make all contributing summands for that coordinate identical functions of the table on the two inputs for the same query. Their table derivatives would agree almost everywhere, contradicting the witness. This is where the independence of the remaining rows matters.

Restrict to the $`r=|J_h|`$ dimensional cube $`A_j=t_j e_{a(j)}`$ for $`j\in J_h`$, fixing all remaining rows to zero. A continuous map from this cube to fewer than $r$ scalars identifies a pair on opposite faces if $`r\ge1`$. Indeed parameterize the boundary by

```math
 \theta\in S^{r-1}\ \longmapsto\space
 (\mathbf{1}+\theta/\|\theta\|_\infty)/2 .
```

Pad the output with zeros to $`r-1`$ dimensions if needed and apply [Borsuk–Ulam, Matoušek Theorem 2.1.1 (BU1a)](https://www.maths.ed.ac.uk/~v1ranick/papers/matousek1x.pdf#page=34), attributed there to [Borsuk, Satz II](https://doi.org/10.4064/fm-20-1-177-190). Antipodes differ between zero and one at some common coordinate. This contradicts separation. Consequently $`|J_h|\le|I(h)|`$, including the trivial empty case.

For affine raw inputs this step also follows without topology. A linear part with fewer rows than columns has a nonzero kernel vector. Normalize it to maximum absolute coordinate one and take the corresponding opposite boundary points.

**Recover all table directions.** For each $`j,a,b`$, the vector difference $`D_{jb,e_a}-D_{jb,0}`$ decodes by $`P_0`$ to $`E_{ab}|_V+U`$ almost everywhere, since the pure table derivative cancels. Its nonzero coordinates belong to $`\{h:j\in J_h\}`$ up to a null set. There are finitely many inputs to this dimension argument, so choose a common generic table. These decoded vectors span $`V^*/U`$ for each $j$. At least $`d'-\dim U`$ coordinates are therefore required per row. Sum over $j$, interchange the two finite counts and apply $`|J_h|\le |I(h)|`$ to obtain (13).

## 4. Where the two obstructions differ

The first bound handles a scalar linear flag control with many table directions in one block, even if their spaces overlap densely. The second allows many control inputs including nonlinear joint functions of the flags and protects independent table directions. In particular keeping each payload of a fast bilinear algorithm scalar, then trying to repair fractional row contamination by adding arbitrarily many flag features inside each leaf, still meets a cubic cost if the outputs are combined affinely into the required shifts. Both arguments allow cancellation. Neither gives a small value of the incidence factor for a general circuit with deep interactions between different payloads.

## 5. Adverse checks

[overlap.py](overlap.py) gives each two-bit word a scalar code which can depend on the other word in the interior. At binary rows recover the bits by sums of piecewise linear hats and feed separate table reads. Equation (13) is tight for the number of **input signals counted by coordinate** in this example. Each of two codes appears for each of four directions. This does not assert equality of the larger count of physical maxima. The script verifies 1,024 exact reads including arbitrary choices from a grid of nuisance rows.

It also tests two planes sharing coordinate $z$. With $`r=x-1/2`$ depending on a background flag and two additional table entries $`s,t`$, take the two summands $`s+[z+r]_+`$ and $`t-[-z-r]_+`$, then subtract the pure flag term $r$. The result is $`s+t+z`$. The two table slopes along $z$ switch from $`(0,1)`$ to $`(1,0)`$ as the background varies. Assigning separate coordinates to the same $z$ in those planes would invalidate the background-independence argument. The common assignment works even at the wall, as checked by exact one-sided differences.

Run `python3 -B overlap.py` here. [Incidence.lean](Incidence.lean) proves the finite count $`p(d'-\dim U)\le kN`$ conditional on the recovery, separation and reuse inequalities. Use the [Lean command](proof.md) with `Incidence.lean`. Its axiom report contains only `propext`, `Classical.choice` and `Quot.sound`. The geometry and the Borsuk–Ulam application are hand arguments.
