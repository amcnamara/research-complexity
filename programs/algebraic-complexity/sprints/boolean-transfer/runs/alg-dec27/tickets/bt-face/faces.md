# Faces common to all Boolean separators

FACE · `alg-dec27/bt-face` · [obligation](../../../../../../OBLIGATIONS.md) `face` · hand derivation, independent review and priority open

**Result.** On boxing a separator, exactly the fully accepted coordinate subcubes survive as exact faces in every separator. Every nonempty Boolean trace common to all separators is obtained by fixing coordinates. This holds for both ordinary and monotone separation. An additive linear increase in the number of inequalities suffices to remove all the other exact hull faces at once, at arbitrarily small relative loss of margin. At prescribed unit margin the conclusions change.

## Models and the test for a forced face

Let a nonconstant predicate on $N$ bits have yes set $A$ and no set $D$. Put $B=[0,1]^N$ and $H=\mathrm{conv}(A)$. An ordinary separator is a real polyhedron whose intersection with the Boolean vertices is $A$. For an increasing predicate, the monotone model separates by the upward closure of a projected seed. As in [Hrubeš, §3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=20), the $N$ inequalities for that closure are free in the seed size. We count them explicitly when forming the actual polyhedron. Allow arbitrary auxiliary variables, projections and free equations. Intersect the output with $B$ at cost at most $2N$. Monotonicity of a boxed output means upward closure **inside** $B$. Every such output can be used as a seed.

For $y\in D$ use one of the two affine distances on $B$.

```math
d_y^+(z)=\sum_{i:y_i=0} z_i,\qquad
d_y(z)=d_y^+(z)+\sum_{i:y_i=1}(1-z_i).
```

Write $K_t$ for $B$ cut by all the ordinary inequalities $d_y(z)\ge t$, or $K_t^+$ for their oriented analogues. Use $K$ for the relevant body at a prescribed $0\lt t\le1$. In either model it is the **largest** boxed separator with this margin. The smallest is $H$. In the increasing case $H$ is upward in the box since each point is the mean of a random accepted vertex and one can increase its marginals by turning zeros into ones. Every boxed separator $P$ has some positive margin by compactness and finiteness. In the ordinary case a zero would be $y$ itself. In the oriented case a zero would be dominated by $y$, forcing acceptance of $y$. Adjacency across the Boolean boundary caps the margin at one.

Take any nonempty $W\subseteq A$. Count the whole polytope as a face. Distinguish having $W$ as the **trace** of a face on the Boolean cube from having $F=\mathrm{conv}(W)$ as an **exact face**. Trace does not require the absence of other, fractional vertices.

* Intersect $K$ with equality in all its defining rows, including box rows, tight on every point of $W$. Call this $L$. It is the minimal face containing $W$ since the average of $W$ has precisely those tight rows and is relatively interior there.
* The trace is forced for every separator at margin at least $t$ exactly when $L\cap A=W$. The exact face is forced exactly when $L=F$. Necessity uses $K$ itself. For sufficiency, the same supporting equations on any $H\subseteq P\subseteq K$ cut out $P\cap L$. This test also covers unit oriented margin, where a row tight on $W$ says that every member of $W$ hits a particular zero set of a reject exactly once.

Any output face pulls back to a face of every extension, with the original face as its image. Conversely the identity extension is allowed. This proves the same universal criteria even if one only asks for some face in every extension projecting to the given set. A face of one particular extension can project to a nonface.

## All separators, and any fixed subunit margin

For $t\lt1$, no distance row is tight at any yes vertex. Let $C$ be the smallest coordinate face of $B$ containing $W$, fixing exactly the unanimous bits. Thus $L=K\cap C$. Its trace is $A\cap C$. If every corner of $C$ belongs to $W$, convexity forces all of $C$. If an accepted corner is missing from $W$, it lies in $L\setminus F$ since cube vertices are extreme.

Suppose $C$ contains a reject. By connectedness it contains an edge with rejected end $v$ and accepted end $w$. Then $(1-t)v+tw$ belongs to $L$ since each distance row is nonnegative at $v$ and at least one at $w$. The point lies outside $H$ since its ordinary distance to $v$ is less than one. This proves the result for fixed subunit margin, hence also for the unrestricted minimum.

**Cost near the optimum.** From any boxed separator $P$ of margin $m$ and $0\lt\lambda\lt1$, form

```math
P'=(1-\lambda)P+\lambda B .
```

Its margin is at least $(1-\lambda)m$ by affinity. Use the two witnesses and one affine output equation per bit, paying only $2N$ extra inequalities. For upward $P$, each coordinate increase in the output can be split between the unused capacities in the two inputs. Every support maximizing at a yes vertex of $P'$ must maximize there on $B$ because $(1-\lambda)w+\lambda v\in P'$ for every $w\in A$ and $v\in B$. Thus the only incident faces are coordinate slices. Along a mixed edge $P'$ contains a nonintegral point starting from the yes end, ruling out exact survival as above. The construction simultaneously removes every unforced trace and exact face. Including initial boxing and closure costs at most $4N$ additional inequalities for the ordinary model or $5N$ from a monotone seed. This does not promise the same margin or an unchanged minimum size.

Without boxing there is **no** nonempty face of $H$ that must be an exact face of every output. Enlarge $H$ by adding a sufficiently small symmetric box, then take upward closure in the monotone case. All yes vertices are interior, so only the entire yes set survives as a nonempty trace. The finitely many rejects stay outside by positive distance to the original closed body (use the upward closure of $H$ for the monotone case).

## Endpoint for ordinary distance

At $t=1$ the complete list of exact forced faces is as follows.

1. The simplex on any nonempty subset of the accepted neighbors of a common rejected vertex.
2. The hull of all accepted corners in a coordinate face with at least one yes corner and **no adjacent rejected pair**.

The trace list consists of the vertex sets in item 1 and all nonempty coordinate traces. Indeed, a tight distance row common to $W$ makes $W$ a subset of the neighbors of some $y\in D$. Inside the box, $d_y=1$ gives the simplex on all neighbors. Pinning coordinates outside the flips used by $W$ leaves precisely $F$. This includes the face on the unit vectors for OR, which no coordinate slice alone can expose for at least two bits.

With no such common row, $L=K_1\cap C$. Rows from outside $C$ are redundant there. Independent rejected corners can be cut off one at a time by their distance rows without creating new vertices. Each next rejected corner still has every original neighbor, hence its incident edges are exactly the coordinate edges (they generate the entire inward orthant). The new plane cuts all of them at those neighbors. This is also the independent deletion case of [Angulo, Ahmed, Dey and Kaibel, Proposition 7](https://www2.isye.gatech.edu/~sdey30/forbidden.pdf#page=3). Conversely, if two rejected corners are adjacent, take a square in $C$ containing their edge. Its center satisfies every distance row but is outside $H$. A convex combination there could use only corners in that square, and all accepted ones lie on the opposite edge. Dimension one with two rejects would have no yes corner. This proves completeness.

For increasing predicates a nonempty down-set of rejected corners in a slice, if independent, consists only of its bottom corner. Thus each forced exact face at ordinary unit margin has a description with at most $2N+1$ inequalities, using the box and at most one distance row plus free equations. This conclusion concerns **faces**. It leaves open high rank for whole systems of inequalities whose slacks have no common zeros.

## Checks and scope

[Exact enumeration](cube.py) constructs the vertices of each maximal body from triples of tight planes by integer determinants, then intersects their incidence sets. Run `python3 -B cube.py` here. It checks all 254 nonconstant three-bit tables at ordinary margins one and one half, and all 18 increasing nonconstant tables at oriented margin one half. The first increasing-case simplification missed the neighbor simplices. The corrected test includes both cases. Finite checks do not prove the general statement.

[Hrubeš, Theorems 2.3, 2.5 and 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf) (Computational Complexity 29, 2020) supply the separator and rank comparisons. [Hrubeš and Talebanfard](https://users.math.cas.cz/~hrubes/PDFs/Sep.pdf) (Discrete & Computational Geometry 70, 2023) study the optimum over separators. For ordinary unit distance compare the canonical relaxation and vertex inequalities in [Cornuéjols and Lee, Theorems 2–3](https://www.andrew.cmu.edu/user/gc0v/webpub/ChvatalRankIPCO.pdf#page=2). The case of isolated deletions is established. The scope claimed here is the common-face and trace test with a costed change of separator. No result on the complexity of a particular projection alone suffices for a Boolean lower bound.
