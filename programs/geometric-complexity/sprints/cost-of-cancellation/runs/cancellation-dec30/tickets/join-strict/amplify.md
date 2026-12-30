# A growing gap for minimum strict cost with additions

The [rational polygons](addition.md) separate individually minimized positive costs from the cost of a join. The **strict** gap too is unbounded. The issue is that the offset comparison has to encode information about both independent blocks.

## An equality test for the vertex bound

Suppose $Y,Z$ have $`2^p,2^q`$ vertices, respectively, and each has positive dimension. Use affine-hull coordinates. Then

```math
 T(Y\times Z)=p+q\quad\Longrightarrow\quad G(Y)=p\ \text{or}\ G(Z)=q.
                                                                    \qquad (15)
```

Here $T$ is the [strict budget only on the offset tie](packing.md), allowing arbitrary additions. The right side concerns ordinary physical minima. The comparison-count bound gives $`T(Y\times Z)\ge p+q`$ without any further hypothesis.

**Proof.** Fix a graph attaining equality. Put $b=p+q$. The tie surface is parametrized by

```math
 (u,v)\longmapsto(u,v,-h_Y(u)-h_Z(v)).
```

For each ordered pair of vertices there is an open product of price cones exposing that pair uniquely. Call it a patch. Select a generic representative in each patch, independently, as in [the proof of (10)](packing.md#a-weighted-bound-with-a-one-sided-comparison). The only test facts needed from that proof are as follows.

1. As long as the subspace of possible prices has not lost the interior of the pyramid's losing cone, with $n$ strict signs remaining at most $`2^n`$ vertex patches can be represented below a node.
2. At the first non-forced tie for a vertex patch the substituted linear form vanishes on its entire tie-price hyperplane. In particular the form is proportional to $(y,z,1)$ for its vertex pair $(y,z)$. It identifies at most one patch at this node and all other representatives there have the same strict sign.

These facts hold for **every** independent generic selection. In particular, at a node with $`2^n`$ representatives and no preceding non-forced ties, an ordinary binary split must have exactly $`2^{n-1}`$ on either side. If a contact identifying one patch occurs, the count there is at most $`1+2^{n-1}`$ for $`n\ge1`$. Such a contact is impossible for $`n\ge2`$.

**Before the offset is read.** Put the tests in normalized order as in [the first proof](rays.md). Consider the prefix strictly before the first test with a nonzero **raw** coefficient of $t$. Such a test exists because the pyramid has positive width in the offset direction. All prefix tests depend only on $(u,v)$. A substituted nonzero prefix form cannot vanish on the open price product of any one patch. Therefore all ties at generic representatives in the prefix are forced.

Induct over this prefix. Each open cone of the preceding prefix partition contains a full share $`2^{b-j}`$ of the representatives after $j$ strict splits on its path, starting with all of them. Each nonempty full-dimensional open cone contains a representative of some patch whenever all earlier signs were constant within every patch. This holds at the start. A test that is nonzero as a linear form on a cone must split the representatives there evenly, since either strict child has capacity $`2^{b-j-1}`$. If $j=b$ it must vanish. A split cannot cut the interior of any one patch. Moving only that representative to the other strict side would overfill one of the two children. Thus patch constancy and full shares persist.

At a given prefix index the test is either globally zero or splits **every** previous full-dimensional open cone. Indeed a cone where the test is zero cannot neighbor one where the test splits. The shared relatively open facet forces the latter linear form to vanish on its supporting hyperplane. A nonzero such form has constant strict sign inside that convex cone. Connectivity of the adjacency graph follows by joining generic interior points by a perturbed polygonal path avoiding the finitely many faces of codimension at least two. This also proves the statement if the partition is described by several different lists of redundant inequalities. Discard globally zero prefix tests.

Each remaining test depends on just one block. To prove this successively, suppose all earlier ones do. The new difference has form $a(u)+b'(v)$ with positively homogeneous summands. Two nonzero opposite signs of $a$ and $b'$ on generic arguments would let us change the strict sign within one patch by positive rescaling of one argument. If both summands are nonzero and no such opposite signs occur, the total cannot take both signs. This contradicts the required splitting. Thus one summand vanishes identically, and the test can be realized by keeping only its own block contributions. This argument also starts the induction.

The prefix therefore acts as a Cartesian product of two partitions, with $i$ active tests on $Y$ and $j$ on $Z$. There are $`2^i`$ and $`2^j`$ cells respectively, so $`i\le p`$ and $`j\le q`$. Each parent product contains $`2^{b-i-j}`$ patches. All these statements refer to the original test values, even if algebraic cancellation made a test depend on only one of its displayed inputs.

**The first offset test.** With nonzero raw coefficient $`\alpha`$, its restriction to the tie surface is

```math
 f(u)+g(v),\qquad
 f(u)=a(u)-\alpha h_Y(u),\quad g(v)=b'(v)-\alpha h_Z(v),
```

where $a,b'$ are computed by the two prefix graphs with a linear readout. There is no forced tie because of $`\alpha`$. Each patch either ties throughout or admits just one strict sign. To verify the last assertion, a test cutting a patch would give two independently selectable signs there. No other patch at that parent could have a contact since the corresponding supporting plane allows only one strict side. The two strict children would have to be exactly full for both selections, which is impossible. With no signs remaining even one strict selection is impossible.

If $f+g$ takes both signs, the rescaling argument just used implies $f$ or $g$ is identically zero. That block's ordinary support is then given by the corresponding prefix readout divided by $`\alpha`$, proving (15) by the vertex lower bound. The same conclusion holds if $f+g$ vanishes throughout, by setting either argument to zero.

Otherwise there is just one strict sign in the whole graph at this test on the tie surface. Put $n=b-i-j$. If $n=0$ no strict sign is possible. If $`n\ge1`$ each parent can place at most $`2^{n-1}`$ patches on the strict side and must use a contact for the rest. Thus $n=1$ and every parent has exactly one tying patch. Since $i+j=p+q-1$, either $i=p$ or $j=q$. Suppose $j=q$. Every $Z$ cell has a single vertex patch in that block. Each such cell participates in a tying product patch, on which $f(u)+g(v)=0$ for all independent prices in the product. By homogeneity $g$ vanishes throughout that $Z$ patch. This holds for every vertex, so continuity gives $g=0$ everywhere. The other case gives $f=0$ by the same argument. This proves (15).

## Amplification

Fix any one $Y$ from (14), so $`G(Y)\gt k`$ while $`S^+(Y)=G^+(Y)=k`$. The [product inequality](packing.md) and (15) give

```math
 T(Y^r)\ge rk+\lfloor r/2\rfloor,\qquad
 S^+(Y^r)=G^+(Y^r)=rk.
```

Indeed pair the factors for the first bound. The second uses the separate additions for the upper bound and $`2^{rk}`$ vertices for the lower bound. Consequently for every nonempty $P$,

```math
 S^+(J(P,Y^r))\ge S^+(P)+1+rk+\lfloor r/2\rfloor .
                                                                    \qquad (16)
```

The same proof gives $`G^+(P)`$ in place of $`S^+(P)`$ for the physical version. Taking $P$ a segment keeps both modes nontrivial. Taking $k$ fixed and letting $r$ grow gives a strict excess linear in the number of factors. This is an excess over the **separately minimized** positive costs. It does not exclude an ordinary join evaluating the actual two supports separately. A product here is realized by independent stars on separate vertices, with the edge prices pulled back from two arguments per star.
