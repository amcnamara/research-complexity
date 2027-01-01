# How many tight labelings can share a lift basis?

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [actual triple price and one-way transfer](contacts.md). Count simultaneous incidences at a point, allowing each labeling **any** generic positive tight law and putting no bound on walls. All logarithms here are natural.

## Result

Suppose $`a,H(R)=O(N^2\log N)`$ with $a$ inequalities in a lift of $R$. Fix $`n=2sm\le N`$ labels. Partition them into $m$ unordered groups each having $s$ copies of each sign of its own variable. Ignore choices of sign for an entire group. Write $T$ for triples on the chosen labels containing an opposite pair. Say that a point *wins for the labeling* if it wins for some law supported on $T$, positive throughout $T$, with all the tight readings constant on the whole winning face. Such laws exist by avoiding finitely many proper hyperplanes. The law may depend on the point.

Take $`s=\lceil(\log N)/2\rceil`$, $`m=\lfloor N/(2s)\rfloor`$. At **every** point $q$ at most

```math
                        B_q\exp(o(N))                                \qquad (1)
```

labelings can win there. Here $`B_q`$ counts the bases of the span of the inequality normals tight at a relative interior point of the preimage of $q$, in the lift's affine hull. Count bases by sets of indices. The bound is uniform over real lifts, all $q$ and all the specified contacts. For independent tight normals $`B_q=1`$. By contrast the logarithm of the number of labelings is

```math
               N\log N-N\log\log N+(\log 2-1)N+o(N).                 \qquad (2)
```

There is an arbitrarily small perturbation of the inequality bounds in the affine hull with **no increase** in $H$ or the number of inequalities, for which (1) holds with $`B_q=1`$ everywhere in the new image. On that body, hitting any selection of one generic tight winning face per labeling takes a set of points of log cardinality at least (2), including the linear term. This conclusion allows the faces to intersect.

The perturbation can change the body and the joint losses. It is used only in the implication from cost to $H$. The estimate for the original point includes **all** its possible bases. There is a separate count across all points without perturbation below.

## A basis gives a list of directions

For each eligible labeling let $G$ be a whole winning face at the specified type of law. Project its differences onto edges of the $n$ test labels. They vanish on all tight triples. Write $V$ for their space. With $`d(t)=1+\binom t2`$ we have

```math
  \begin{aligned}
         d(m)-D&\le\dim V\le d(m),\qquad D=2mL+1,\\[0pt]
 L&=\lceil2u\log(4N^3)\rceil,\qquad
 u=\min\{i\ge3:4\binom i3\gt H(R)\}.
  \end{aligned}                                                       \qquad (3)
```

Use $`m/(u\log N)\to\infty`$ throughout. The upper bound follows from [the opposite-pair equations](incidence.md#why-the-dimension-bound-survives-on-every-branch). For the lower bound the same single-space argument there applies directly to these $m$ representatives. A codimension above $`2mL`$ on them gives $u$ new bits after signed identifications with zero surviving variation on the representatives. Small moves from the initial law give all $`4\binom u3`$ contacts, impossible. Old labels follow the substitutions and unused labels can be constants. The probability error in that argument can only decrease using $N$ inside the logarithm.

Work in the direction space of the lift's affine hull modulo lineality. Lineality projects to zero by boundedness of the image. Inequality normals span the dual. For $`q\in G`$, every inequality tight on the full preimage of $G$ is tight on the preimage of $q$. Choose a basis from the former set, extend it to one counted by $`B_q`$, then complete the latter in a fixed manner from all inequalities. For any one of the possible completed bases, form the list of dual vectors projected to the test edges. It has length at most $a$. It depends only on the completed basis.

**For this choice a subset of the list spans exactly $V$.** The direction space of the full preimage face is the simultaneous kernel of its tight inequalities. A relative interior point allows small moves of both signs in that kernel, including in the presence of rays. In the dual basis this kernel uses exactly the vectors complementary to the initially chosen basis of those tight inequalities. Projection gives the assertion. No knowledge of the subset is needed for the count.

## Counting labelings from one list

Pad the list with zeros to length $a$. Count all labelings for which some subset spans a space as in (3) vanishing on $T$. Put

```math
     b=\left\lceil\frac{4D}{m-1}\right\rceil\lt m,\qquad
     p=\prod_{j=b+1}^{m}\frac{j(m-1)}{4a}.
```

One list supports at most

```math
       C=\binom n2(m+1)(2n)^{4sb}/p                                  \qquad (4)
```

such labelings. In the proof take one valid subset for each labeling separately. For each of its directions $E$, use any opposite pair to read the common edge value $g$. Form the symmetric matrix

```math
         B_{ii}=-3g/2,\qquad B_{ij}=E_{ij}+g/2 \quad(i\ne j).
```

The same physical opposite pair works across the subset. By the tight equations rows for copies in a group agree up to their prescribed signs. Within a group $`E_{ij}=g`$ for opposite copies and $`E_{ij}=-2g`$ for equal copies, explaining the diagonal. The matrix determines $E$.

Choose $`m-b`$ independent uniform indices of the padded list. At a prefix using only directions from the valid subset, concatenate the corresponding matrix rows at each physical label. Count nonzero row classes up to sign, giving $`0\le r\le m`$. No two old classes can merge on extension. If a further valid direction leaves $r$ unchanged, it is zero on the zero rows and respects every existing equality with its sign, since any failure would create a new class. By symmetry the entire matrix then depends on just one entry per distinct pair of classes and a common diagonal. All these directions together span at most $`d(r)`$ dimensions. Consequently at least

```math
             \binom m2-\binom r2-D\ \ge\ (m-r)(m-1)/4
```

indices make progress whenever $`r\lt m-b`$. This counts even dependent lists correctly, since each remaining index can add at most one dimension to the span.

The probability of reaching $`r\ge m-b`$ along such a prefix is at least $p$. Indeed with $`j=\max(0,m-b-r)`$ steps still needed, use the lower bound $`\prod_{i=1}^j (b+i)(m-1)/(4a)`$. The next successful step supplies the last factor and leaves at most $`j-1`$ steps needed. All factors are at most one by (3) and $`a\ge\dim V`$ for large $N$. Once complete, ignore subsequent indices. This argument permits different subsets for different labelings.

For a fixed index sequence, specify the prefix length and the guessed opposite pair. These determine the signed row classes. Every visible class of size $`2s`$ is an entire group with its sign partition. If the zero class contains $z$ groups and the nonzero classes contain $`c_1,\ldots,c_r`$ groups, then $`z+\sum_i(c_i-1)=m-r\le b`$. The zero class and classes of size above $`2s`$ therefore contain at most $`2b`$ groups, or $`4sb`$ labels. Assigning these labels signed group names has at most $`(2n)^{4sb}`$ possibilities. Counting successful labelings for a single sequence and averaging proves (4). The first factor in (4) pays for the opposite pair without any assumption that its identity is visible from the list.

## Consequences across points

Since $`m!\ge(m/e)^m`$ and the factors omitted from the full product are at most one,

```math
      \log C\le O(\log N+sb\log N)
                      +m\log\frac{4ea}{m(m-1)} .
```

For $`s=\lceil(\log N)/2\rceil`$ we have $`b=O(N^{2/3}(\log N)^{4/3})`$, so both terms are $`o(N)`$. This proves (1). The number of labelings is

```math
            A=\frac{n!}{m!(2(s!)^2)^m}.
```

There are two sign classes per group and orientation is free. Using $`\log k!=k\log k-k+O(\log(k+1))`$, obtained also by integral comparison, gives $`\log A=n\log(n/s)-m\log m+o(N)`$. Here $`n=N-O(\log N)`$ and $`m\log m=N+o(N)`$, proving (2).

For the original lift any set of points hitting the chosen faces has $`\sum_q B_q\ge A/C`$. Across **all** choices of points one needs at least $`A/C`$ distinct completed bases, since the proof of (4) uses only their fixed lists. They can be taken at genuine lift vertices modulo lineality by choosing such a vertex in each preimage face and completing from its active inequalities. Each nonempty pointed polyhedral face has a vertex, and active normals there span the full dual. The same basis determines at most one vertex but the converse can fail. If one point wins for every labeling, the number of dependencies among its tight normals, counting nullity, must be at least $`(1-o(1))N`$. Indeed if $t$ is this nullity and $j$ is the number of those normals, $`B_q\le\binom jt\le(ea/t)^t`$ for $`t\gt0`$, while $`B_q\ge A/C`$. For $`t\le(1-\epsilon)N`$ the upper bound on its logarithm is at most $`(1-\epsilon)N\log N+O_\epsilon(N\log\log N)`$ by monotonicity, a contradiction for fixed $`0\lt\epsilon\lt1`$. Zero nullity also fails.

With pairs only, $`s=1`$, (4) instead gives $`\log C=O(N\log\log N)`$ and $`\log A=(N/2)\log N+O(N)`$ at $`m=\lfloor N/2\rfloor`$. Thus the loss per basis is still of lower order in the logarithm.

## Perturbation and the quantifier over contacts

In the same affine hull, delete identities and pass to the lineality quotient. For each subset of the inequality indices consider all right hand sides for which the lift has a feasible point tight on that subset. This is a closed polyhedron, by projecting the linear constraints with the right hand sides as variables. For every subset infeasible at the old bounds, there is a neighborhood excluding it. Intersect these finitely many neighborhoods. Feasibility with strict slacks persists for a small change since the original relative interior point had strict slacks after deleting identities. The recession cone is unchanged and projects to zero, so the new image is a nonempty polytope.

Choose new bounds in that neighborhood avoiding simultaneous equality on every dependent set of normals. Each dependence requires a proper linear equality on the bounds. Thus the new lift is simple, in the sense of independent active normals, with the same linear projection part. Every set of active inequalities at a new point occurs as a subset of the active inequalities at some single old point.

Take any finite collection of laws with a common winner in the new image. At one fixed preimage, every pulled-back functional is a nonnegative combination of the active outward normals, by duality or the tangent cone description. All these functionals win at the same old point furnished above. Hence the same laws witness the original contacts, with exactly the same labeling, masses and representatives. This proves $`H(R_{\rm new})\le H(R)`$, including arbitrary ties. It does not preserve genericity of a particular tight winner in reverse. Apply the whole argument (3)–(4) afresh to the new image. This reduction incurs no extra lift cost, uses no condition on the kernel of a joint factorization and does not transport a joint upper bound.

## Checks, context and gap

[Basis.lean](Basis.lean) verifies the inequality for the number of refining directions, the adaptive count of successful paths using different choices at different nodes and labelings, and the final comparison with a common capacity per terminal sequence. Use the indicator of success along a prefix, number of indices still needed as above and weight equal to the displayed product up to that number, extended constantly past $`m-b`$. For a completed prefix all later indices are allowed. All four axiom checks at trust zero on Lean 4.19 with warnings as errors report only `propext`, `Classical.choice` and `Quot.sound`.

[basis.py](basis.py) checks the rank and row classes on a shared list of balanced sign matrices $`B=3zz^\top`$ with $`E_{ij}=3z_i z_j+1`$. All 15 and 105 pairings of six and eight labels and the first 1,024 partitions of 12 labels into three groups with two copies per sign pass. It sums the successful paths exactly and checks uniqueness from the completed classes in these full-rank cases. Sparse directions with zero rows are checked separately through six groups for supports and five for the signed rows. Reproduce using [the previous commands](contacts.md#evidence-and-scope) with these filenames. The geometry, the interpretation of the count, (3), perturbation and asymptotics remain hand proofs.

The discussion of simple lifts is related to [Simple Extensions of Polytopes, Theorem 3.3](https://arxiv.org/pdf/1311.3470#page=8), on incidence closure for a fixed image with a simple extension. Here the image can change under perturbation. The signed row identities come from [DENSE](../om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality) at `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The list estimate counts how many assignments can have *high-dimensional* surviving span in one list, allowing a different spanning subset in every case. A semantic check on simple extensions and active bases returned prior local incidence and fan records. In the partial snapshots [already specified](contacts.md#evidence-and-scope), `arxiv:1311.3470` and `doi:10.1007/s10107-015-0885-2` each had two S2AG citing records and no S2AG references or linked Crossref citations or references. I checked the stated primary result in the preprint. Journal correspondence beyond the identifier link and priority are unresolved.

The gap is between these incidences and the paid inequalities. Even $`A/C`$ different vertices or bases can fit in the available $`2^a`$ bound. This leaves open whether an inexpensive lift forces many distinct patterns to win at a single point for a single labeling.
