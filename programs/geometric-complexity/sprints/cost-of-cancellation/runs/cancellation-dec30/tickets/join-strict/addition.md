# Individually cheap additions can fail at a single offset

**Negative answer to positive-side equality.** Write $`\Pi Y=J(\mathrm{point},Y)`$, the pyramid with support $`\max(0,t+h_Y(v))`$. Use [the signed graph costs](rays.md) with all real prices, arbitrary redesign, and superscript $+$ for minimization over a single arbitrary added polytope. For each $`k\ge6`$ there are rational polygons $Y$ with $`m=2^k`$ vertices such that

```math
\begin{aligned}
 S^+(Y)&=G^+(Y)=k,\\[0pt]
 S^+(\Pi Y)&\ge k+2,\\[0pt]
 3g+\binom g2&\ge m-2\qquad\text{for }g=G^+(\Pi Y).
\end{aligned}                                                       \qquad (14)
```

This disproves $`S^+(J(P,B))=S^+(P)+S^+(B)+1`$ already for a point as one mode. The analogous physical equality also fails, with an exponential gap in $k$. Both examples remain counterexamples with a **segment** in place of the point. Indeed the join with the segment contains the pyramid as a codimension-one face, so (3) of [the first note](rays.md) supplies one more comparison. The segment costs exactly one. The argument also works for a simplex of any dimension in that role. These are failures of the proposed **upper** bound after separately minimizing the additions. They give no failure of the proposed lower bound or of ordinary strict equality. The same separation holds against all-price bounded absolute error by homogenization.

The family is a tractable control. Translating a vertex to zero, its support is that of a star with one priced edge per other vertex and the empty matching allowed. The construction below is existential and gives a polynomial bit bound in $m$. It makes no uniform selection claim.

## Many lengths at fixed directions

Take the convex $m$-gon with vertices $`p_i=(i,i^2)`$ for $`0\le i\lt m`$ in cyclic order. Write $`d_i=p_{i+1}-p_i`$ with cyclic indices. Choose $m-2$ scalars $`\lambda_i`$ for $`0\le i\le m-3`$ independently very near $1/2$. Solve for the last two by

```math
 \sum_i\lambda_i d_i=0.
```

Their determinant is $(m-1)(m-2)$. All lengths stay strictly between zero and one. For example, allow deviations at most $1/(16m)$ in the free coordinates. In the last two equations solved by determinants each free deviation has multiplier of magnitude at most two, since replacing one of the last two edge vectors gives determinant of magnitude at most $m(m-1)$.

Starting at the origin, use edges $`\lambda_i d_i`$ for $Y$ and $`(1-\lambda_i)d_i`$ for $R$. Both are convex polygons with the same cyclic normal fan as the original. Indeed for any price the signs of the successive edge increments are unchanged. They form a positive arc and a negative arc with possible zero endpoints, so precisely the same vertices maximize, also at ties. The zero price keeps all vertices. Corresponding vertices sum to $`p_i`$. Thus $Y+R$ is exactly the original polygon. The [fold and vertex count](packing.md#sharp-examples-far-above-dimension) give $`S^+(Y)=G^+(Y)=k`$.

## Each comparison list must encode all the lengths after taking the pyramid

Use the normalized form of [the first proof](rays.md#graph-model-and-the-common-input) for a graph of $g$ maxima on three prices, computing $`h_{\Pi Y+Q}`$ for **any** fixed $Q$. There are at most $`N=3g+\binom g2`$ real parameters in the ordered tests. The free output row is not needed. Each test on a specified earlier binary branch has a linear form in prices with coefficients polynomial of degree at most $g$ in these parameters, by successive substitution. There are at most $`g2^g`$ choices of test and branch.

For every vertex $y$ of $Y$, consider the relatively open part of the plane $`t+y\cdot v=0`$ with $y$ uniquely optimal in $Y$. The pyramid support has a genuine kink throughout it. Adding $`h_Q`$ preserves that kink, since two distinct winners remain distinct after adding a common maximizer. At each such point some nonzero substituted test form vanishes. Otherwise a consistent substitution remains valid on a neighborhood by strict inequalities and identically zero tests, and the graph is locally linear. Finitely many proper subspaces cannot cover an open part of a plane. Thus **some test has coefficients proportional to $(y,1)$**. Normalizing by the last coordinate recovers $y$.

Consequently, for a fixed choice of one such test and branch per vertex, each of the $M=m-2$ free lengths is a rational function of the $N$ parameters. Use the difference of consecutive first coordinates since $`(d_i)_1=1`$ there. Numerators and denominators have degree at most $2g$. If $`N\lt M`$ these functions obey a nontrivial polynomial relation over the rationals. This is the same parameter-count principle used for generic polygons by [Fiorini, Rothvoß and Tiwary, v2, Theorem 3](https://arxiv.org/pdf/1107.0371v2#page=5). There the resource is ordinary extension complexity and the polygon coordinates are generic. Here all edge directions are fixed, the coordinates can be rational, and taking the offset recovers the vertices from the **comparison planes** even after addition.

For precision, take the largest integer $g$ with $`N\lt M`$ and pad all smaller graphs to that size by identically zero tests. Put $`D=(2gM+2)^M`$. The $`(D+1)^M`$ monomials in the lengths with individual exponents at most $D$, after clearing a common product of denominators to power $D$, give polynomials of total degree at most $2gMD$ in the parameters. The space has dimension at most $`(2gMD+1)^N\lt(D+1)^M`$. A rational linear dependence proves the claim with degree at most $MD$ in the lengths. Discard choices with identically zero required denominator.

Take a product of one nonzero relation for each possible list of choices. The polynomial is nonzero of degree at most

```math
 K=MD(g2^g)^m .
```

It cannot vanish on the whole Cartesian grid with coordinates $1/2+j/(16m(K+1))$ for $`0\le j\le K`$. This follows by the univariate root bound applied in each variable. Choose a surviving tuple. The free lengths share a denominator, and the last two introduce only the additional determinant. All vertex coordinates have $`O(m^{3/2})`$ bits since $`\log_2(K+1)=O(m\log m+mg)`$ and $`g=O(\sqrt m)`$. No graph up to this size works, proving the physical bound in (14). The polynomial proof specifies an existence argument, with no need to build the list of relations.

## Why the strict equality fails too

This step needs more than a physical count. A graph with many physical gates could in principle be sparse on each price.

**Saturation lemma.** Let $Y$ be any polygon on $`2^k`$ vertices. If a homogeneous signed graph for $`h_{\Pi Y+Q}`$ has worst strict count at most $k+1$, it reduces to at most $k+1$ physical comparisons by deleting globally tied tests.

At $e=(0,1)$ in block notation, the pyramid exposes the entire high mode. At least one test is strict, since the first nonzero raw offset coefficient is strict there. The derivative on directions $(v,0)$ computes $`h_Y`$ plus a projected exposed addition. It needs at least $k$ strict tests somewhere by the vertex bound for a support on the full plane. These directional strict tests occur simultaneously with the old strict ones at a small step by [the directional identity](rays.md#graph-model-and-the-common-input). Hence **just one** index $j$ is strict at $e$ and the directional graph has strict budget $k$.

Here is the equality case of that vertex bound. Split the two-dimensional direction plane into open sign cones, skipping a test when identically zero on a current open cone. A nonzero linear test on a cone consumes one strict comparison there, even if only one strict sign occurs. The binary tree has depth at most $k$ and at least $`2^k`$ leaves. Each vertex occurs on an open set, and the output is linear on each leaf, fixing the winner in $Y$ by the maximizing-pair argument. Therefore the tree is full to depth $k$. Every nonzero test on every current cone splits its interior into two.

For a fixed test index the earlier open cones run around a circle, with neighboring cones sharing a boundary ray. If this test vanished on one cone but were nonzero on a neighboring cone, continuity would force the latter linear form to vanish on their common ray. Such a form cannot split the interior of the latter convex cone, since the line through a boundary ray supports it. This also holds for a half-plane. With only the whole plane there is no neighboring case. Therefore each test is either zero everywhere or splits **every** earlier open cone. There are exactly $k$ nonzero directional tests. Their positive parts are linearly independent modulo linear forms. In any proposed dependence take the last hinge with nonzero coefficient. It splits the interior of an earlier cone on which all its predecessors are linear, which rules out the dependence.

Return to the original graph. Orient and scale test $j$ as $`z_j=t+g(v)`$, absorbing its positive factor and any sign correction in later affine gates. Earlier tests do not use $t$, by the choice of $j$. Write $`r_i=(z_i)_+`$. For $`i\gt j`$ the raw coefficient of $t$ and the coefficient of $`r_j`$ sum to zero, since $`z_i(e)=0`$ and only $`r_j(e)=1`$ is nonzero. Consequently on $`t+g(v)\ge0`$ every other test depends on $v$ alone and equals its directional test, by induction or by taking the derivative at $e$. The $k$ nonzero directional tests are all strict for the same generic $v$.

We claim every index other than $j$ and those $k$ vanishes globally. This holds already for earlier tests. Proceed inductively for a later such $i$. Using previous deletions write

```math
 z_i=\ell(v)+c(r_j-t)+\sum_{a\lt i,\ a\ne j}b_a r_a .
```

On the positive side $`r_j-t=g(v)`$, a combination of raw prices and earlier hinges before $j$. As $`z_i`$ vanishes there, independence of the directional hinges forces all coefficients of the nonzero tests strictly between $j$ and $i$ to be zero. The earlier terms cancel identically with $c g(v)$ for all $v$. Globally this leaves just $`z_i=c(r_j-t-g(v))=c(-t-g(v))_+`$. At a generic fixed $v$ the $k$ nonzero tests are strict at $t=-g(v)$ and remain strict slightly below it. Test $j$ is then strict as well. A nonzero $c$ would exceed $k+1$ simultaneous strict tests. Thus $`z_i`$ vanishes identically. Induction proves the saturation lemma.

For the selected polygons $`3(k+1)+\binom{k+1}{2}\lt2^k-2`$ for $`k\ge6`$, by direct substitution at six and comparison of increments. The physical bound precludes the conclusion of the lemma, giving $`S^+(\Pi Y)\ge k+2`$. This proves (14). It does not quantify an unbounded additive gap for **strict** cost and does not assume that $S$ and $G$ agree in general.
