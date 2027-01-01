# How small an error can hide a group?

**Negative tests of a dimension-only implication.** All the bodies here are controls. Every equality of sums is exact on the full real price space with ties. The averages use fixed real weights on actual feasible sublists. No price or membership point selects the coefficients. Both lifts are charged. The [general estimate](threshold.md) concerns the given presentation and reapplies after any redesign.

## 1. Full-dimensional missing group

For a $D$-simplex $P$, use $`C=Q=P`$, $`R=2P`$. The two simplex descriptions use $`2(D+1)`$ inequalities together, with all negative rows marked. Formula [(12) of the overlap calculation](overlap.md) at `bad8a06cd3cb1a67240fe34f91f3d4cef8bae1ca` omits the whole group at error exactly $`1/(2^{D+1}-1)`$ and (7) proves sharpness. A vertex meets $`2^D`$ nonempty faces, so its own threshold is $`2^{-D}`$.

A simplex thus understates the possible loss. Let $`P_m`$ be a regular $m$-gon and use

```math
 P=P_m^r\times[0,1]^s,\qquad r=\lfloor D/2\rfloor,\quad s=D-2r,\quad
 C=Q=P,\quad R=2P .
```

This polytope is simple. Every nonempty product face is a product of nonempty faces by coordinatewise maximization, so $`N(P)=(2m+1)^r3^s`$. All labels in (12) are available by pulling back faces, for **any** lift with all negative rows marked. The first error permitting any missing group is exactly

```math
 \epsilon_*=(2m+1)^{-r}3^{-s}.
 \qquad (13)
```

Choose $`m=2^q`$ with $`q=\lceil\log_2 D\rceil`$ and $`D\ge4`$. Direct descriptions cost $`2mr+4s=O(D^2)`$ in total. The reflected descriptions below cost $`4qr+4s=O(D\log D)`$ in total. At most half the latter rows are marked. Now $`\log_2(1/\epsilon_*)=\tfrac12 D\log_2 D+O(D)`$. Thus for **every** fixed $`c\gt0`$, all large $D$ admit a missing least-face group at error at most $`2^{-cD}`$, even with a full-dimensional target and a full-dimensional negative image. The same applies to a prescribed proper facet by using its threshold in (7). For a polygon edge the meeting count is six for $`m\ge4`$ (the edge, its two neighbors, its endpoints and the polygon), multiplied by all face counts in the remaining factors. This only loses $`O(\log D)`$ from the logarithm.

In fact fixing any $`q\ge2`$ with $`\tfrac12\log_2(2^{q+1}+1)\gt c`$ gives linear total cost with a constant depending on $c$. Allowing $q$ to grow polynomially in $D$ shows why the degree of a polynomial price allowance can matter. With the reflected price $`b=2qr+2s`$, (13) has $`\log_2(1/\epsilon_*)=\Theta(b)`$, of the order sufficient under the [fan hypothesis](overlap.md). The general sufficient exponent in (1) is larger. Omitting just one group by (12) need not change the order of the number of marked rows.

### The lift ledger for powers of two

This is the reflection relation of [Kaibel–Pashkovich v1, Section 4.1.1, Proposition 4 and Theorem 3](https://arxiv.org/pdf/1011.3597v1#page=7), with a direct power-of-two count here. Their general regular polygon count is $`2\lceil\log_2 m\rceil+2`$ rows. Use the vertices with indices $i$ at angles $`2\pi i/m`$, starting with index zero. At stage $j$, $`0\le j\lt q`$, the current hull has indices $`0,\ldots,2^j-1`$. Reflection in the line of angle $`(2^j-1/2)2\pi/m`$ sends $i$ to $`2^{j+1}-1-i`$. The current hull is in one closed halfplane because all its vertex angles lie less than $`\pi`$ back from that line. With an inward unit normal $`a_j`$ to this halfplane, the two inequalities and free affine equations are

```math
 0\le t_j\le 2a_j\cdot x_j,\qquad x_{j+1}=x_j-t_j a_j .
```

The output lies between the input and its reflection, and contains both endpoint images of the current hull. Convexity proves the exact next hull. The initial point costs only equations. The resulting bounded lift costs $`2q`$ rows, and dilation of the image costs no more. All statements use arbitrary real coefficients. Each additional interval costs two inequalities on each side.

## 2. A direct stress test at one cap height

Take $`C=\{0\}`$ in the plane and $`Q=R=P_m`$ with **odd** $`m\ge3`$. For each edge $E$ the term $`1_{P_m-E}`$ near zero is exactly the closed halfspace indicator $`1_{\{u_E(d)\le0\}}`$ for the outward normal $`u_E`$. This follows by taking the tangent at zero as in [the general proof](threshold.md#price-the-passage-to-containment). The empty sublist gives $`1_{P_m-P_m}`$, locally one. Use weight $`2/m`$ on each edge and $`-1`$ on that whole group. The signed sum equals one at zero. At any nonzero sufficiently small $d$, a closed semicircle of the equally spaced normals contains $`(m-1)/2`$ or $`(m+1)/2`$ normals, including ties. Thus the error is exactly $`1/m`$ there.

There is no vertex term. At a price $u$ exposing just one vertex, the containment sum $`s(Q^u)`$ is zero, at distance **one** from its required value. The signed error at the origin vanishes, so the boxed slice integral of the error is one. For the regular polygon starting at angle zero and $`u=(1,0)`$, the single tangent slice $`d_1=1`$ has $`m-1`$ distinct finite cuts. One normal is parallel to $u$ and no two are antipodal. Any box retaining all the cuts with strict room at the ends thus sees many cells even in dimension two. This checks that linear growth of the cap loss in the number of pertinent facets is possible in the plane. The observed error on the original neighborhood is computed directly from memberships.

Two direct lifts cost $`2m`$ inequalities total, with $m$ negative rows marked. Replacing both by the cited regular polygon lifts costs at most $`4\lceil\log_2 m\rceil+4`$ total. A full tight preimage per edge supplies the same observation with at most $`2\lceil\log_2 m\rceil+2`$ marks. This example separates the primal and dual errors even if the long direct descriptions are replaced.

## 3. Even the logarithmic mark count can be lost on a different body

The next test separates **physical marks** from the number of faces under error. Unlike Section 1 it uses a target of codimension two. Let $`D\ge3`$, $`s=D-2`$, $`B=[0,1]^s`$ and

```math
 C=\{0\}\times B,\qquad Q=P_{2^q}\times B,\qquad R=P_{2^q}\times 2B,
 \qquad 2\le t\le q-2.
```

Use the same reflection lifts on the polygon factors. In the negative polygon lift consider the intermediate output after $`q-t`$ stages, a hull of $`L=2^{q-t}`$ consecutive vertices. Add **one redundant inequality** on that output supporting its middle edge with endpoints $`L/2-1,L/2`$. Mark this inequality and just the $`2t`$ bounds on the last $t$ reflection parameters of that lift.

One mark at the middle edge together with one endpoint equality per last stage specifies a feasible sublist. Its image is exactly one edge of the final polygon. Indeed each endpoint equality enforces either identity or reflection on the current output, and the earlier lift covers the entire middle edge. Inductively each stage retains the edges already present and reflects them in reverse order into the new half of the list. Thus the $`2^t`$ sublists have distinct images, the middle edges of the consecutive blocks of $L$ vertices. The two endpoints in block $j$ are $`jL+L/2-1`$ and $`jL+L/2`$. The corresponding outward normals are equally spaced, with antipodal pairs. This uses only sublists of the paid original rows in this presentation.

On the polygon factor use weight $`2/2^t`$ per selected edge and $`-1`$ on the empty list. At zero the value is one. In every sufficiently small nonzero direction exactly half the normals satisfy the closed inequality except that at a tie one antipodal pair contributes both instead of one. The error is at most $`2^{1-t}`$, with equality on those rays. On each interval use weight one on each endpoint list and minus one on the empty list. This is exact since

```math
 1_{[0,2]}+1_{[-1,1]}-1_{[-1,2]}=1_{[0,1]} .
```

Use product weights on the disjoint blocks of physical rows and zero elsewhere. Images and domains of these sublists are Cartesian products. Hence the signed sum is the planar signed value times $`1_B`$ throughout a neighborhood of every target vertex, with the same error bound. In particular the unmarked rows have all been kept for feasibility.

The complete ledger is

```math
 \begin{aligned}
 a&=2q+1+2s,\qquad b=2q+2s,\qquad k=2t+1+2s,\\[0pt]
 N(Q)&=(2^{q+1}+1)3^s,\qquad
 \#\{\text{nonzero terms}\}=(2^t+1)3^s .
 \end{aligned}
 \qquad (14)
```

Choose $`q=\lceil D\log_2 D\rceil`$ and $`t=\lceil cD\rceil+1`$ for fixed $`c\gt0`$ and large $D$. This gives error at most $`2^{-cD}`$ and $`k=O_c(D)`$ despite the exact requirement $`k\ge\log_2 N(Q)=\Theta(D\log D)`$ on this pair. Every exact pair here already means equality of support sums in all directions. The last inequality on marks concerns the **exact membership observation**. Both lifts together cost $`O(D\log D)`$. Even a redesign of either lift of these same images would still need at least $`\log_2 N(Q)`$ rows per lift, by pulling back faces, since $`N(R)=N(Q)`$. No such lower bound is asserted on all marks in approximate tests or after replacing the summands.

All these control targets have the elementary point-negative redesign. In Section 1 use the same lift for $C$ alone, in Section 2 use a point, and in Section 3 use $`2s`$ rows and equations for the zero coordinates. The examples concern what follows **on a given pair** from having many faces. They neither give such a pair for the correlation family nor refute a stronger necessity specific to that family.

## Checks

[Integer angle checks](polygon.py) via `python3 -B polygon.py` use one turn of length $`8m`$, with a nonpositive dot product exactly from the quarter turn to the three-quarter turn, endpoints included. They test all boundary rays and one point in every open sector. For odd polygons through 101 sides there are 10,400 sign cases and 2,550 interior cuts on the single-height slices. The slice tests sum the signed errors at cut points and endpoints and subtract those on the open intervals, recovering the unit integral. For 36 power-of-two layouts the checks follow all 2,008 specified reflection words, then test 4,016 signs. There are also eleven endpoint and interval checks. No numerical angle or tolerance comparison enters.

[Polygon.lean](Polygon.lean) checks the reflected middle edge indices, coverage of the doubled block index interval and the signed excess bound under the antipodal pair counts. Its three additional reports via `python3 -B replay.py` in [the pinned setup](threshold.md#checks) use at most `propext`, `Classical.choice` and `Quot.sound`. The reflection geometry, semicircle counts, product arguments and asymptotics are hand proofs.
