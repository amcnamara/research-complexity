# A polynomial price for defeating the common-translation test with a target gap

**GROUP · Conditional obstruction under arbitrary real redesign.** Use the [mixture table](../../../../MODEL.md) only. Set $`s=a+b+D+3`$. Suppose some real negative polytope costs at most $a$ and the joint table on all mixtures, words and negative vertices costs at most $b$. For any prescribed finite $`W\ge0`$ and $`0<\epsilon\le1`$, there is a possibly different negative polytope with **total** negative lift and joint width at most

```math
             O\left(a+b+b\left[s^2\log s+\log(1/\epsilon)\right]\right) .         \qquad (31)
```

For this one body, simultaneously on every logical cube of dimension $m$, the following requirements force $`L\ge\binom m{\lfloor m/2\rfloor+1}`$ groups.

* Cover every nonempty subset row. Choose arbitrary mixtures and positive row scales.
* Within each group choose one binary word and one negative point per logical column, common to that group's rows. There are no literal, dimension, injectivity or sign conventions on the bit encodings.
* In row units, require target loss at least one on misses, target loss at most $`1-\epsilon`$ on single hits, and actual negative loss at most $W$ on single hits. Ignore other intersections and allow losing translations.

Thus **if polynomial mixture tables exist, there are polynomial mixture tables avoiding every such efficient grouped witness**, even starting with arbitrary real data. This holds for fixed gap or $`\log(1/\epsilon)`$ polynomial in $n$. The allowed negative hit loss may be chosen separately at each size before the redesign. With a mean target gap use [the mean version](ratio.md#when-only-the-mean-hit-loss-is-small) instead. This is a barrier to forcing common near optimizers by polynomial affordability alone. It does not rule out exploiting a strict smaller budget, requiring minimality, using a translation to pay the miss, or recomputing the supports after tightening. No cheap starting example is inferred.

The issue left by [the ratio argument](ratio.md) was the smallest positive normalized factor entry $`\eta`$. We show that after redesign one may take

```math
                         \log(2+\log(1/\eta))=O(s^2\log s)                         \qquad (32)
```

at the initial widths $`a+1,b+1`$. The many columns must **not** be counted as independent real parameters in a radius bound. Only two affine sections are shared. The proof is existential, with no rationality or effective bit-cost conclusion for the final pair.

## Two small sections and one domination condition

Use $`\Delta_j=\{z\in\mathbb R^j:z\ge0,\ \sum z_i\le1\}`$, allowing $`j=0`$. The sections $`Y_-,Y_+`$ are intersections of $`\Delta_a,\Delta_b`$ respectively with affine subspaces. They have affine maps $`P_-,P_+`$ into the physical space. Use the vector of pure readings $`U(y)=(u_A(y))_A`$, ordered componentwise. All the $`u_A`$ have integer entries in $`\{-1,0,1\}`$. We require the following three properties.

1. Both sections are nonempty.
2. For each section vertex $`z\in Y_-`$ and every word $x$, some $`y\in Y_+`$ has $`U(P_+(y))=U(P_-(z))+U(p(x))`$.
3. For each section vertex $`y\in Y_+`$, some $`z\in Y_-`$ has $`U(P_-(z))\ge U(P_+(y))`$.

**Existence from the starting costs.** For the negative lift choose one preimage of each vertex. The output is affine on its slack vectors. Indeed any change preserving the free equations and the inequality readings is a line direction, killed by boundedness of the image. In their affine hull every nonnegative vector of slacks comes from a feasible point, by taking the corresponding affine combination. Rescale all sampled slacks by the same positive scalar to have sum at most one, and intersect this hull with the simplex. Its projected image is still exactly the original polytope. This argument allows unbounded fibers.

For $`Y_+`$ take the affine hull of the given joint column vectors, rescaled into the simplex, and intersect it with the simplex. As in [the bounded slice](ratio.md#from-any-joint-dictionary-to-the-common-addition), the pure readings of the sums are well defined affinely on this hull. A linear section of the image of $U$ gives a physical map with these readings. Every point of the slice satisfies the upper support inequality at every mixture by nonnegativity of its coordinates and the row coefficients. Property 2 follows also for newly sampled negative points by convex interpolation on the original vertices.

To see property 3, the readings of any point satisfying these upper inequalities belong to the convex set

```math
                       U(P_-(Y_-))-\mathbb R_{\ge0}^{\#\mathrm{masks}}.
```

It is closed by compactness of the first summand. A strict separator of an outside point must have nonnegative coefficients by the negative orthant. Normalizing their sum to one gives a violating mixture. In particular domination uses **one** negative point against all masks for that positive vertex. Checking individual pure maxima alone would be weaker.

**Sufficiency.** Conversely take the negative polytope $`P_-(Y_-)`$. Property 3 bounds every mixture support of the positive section by that of the negative one. Property 2 at the zero word forces equality. Every negative image vertex has a section vertex mapping onto it. For each word paired with this vertex choose one witness in property 2. Its $`b+1`$ nonnegative simplex slacks give a joint column. Indeed the support multipliers in the positive section evaluate exactly this slack at each mixture, with the section equations free and the optimum attained. This proves the required width on every column including losses, and leaves all ties and choices of nonnegative row coefficients free. The negative section costs $`a+1`$. The argument does not require the original dictionary to survive.

## Which determinants suffice

The free parameters are the section equations and the two affine output maps. At most $j$ independent equations suffice in $`\mathbb R^j`$. Pad with zero equations if needed. The total number of real parameters is $`O(s^2)`$. The following finite sign conditions suffice. Their number can be exponential.

* For the individual sections take the signs of the determinants of all square row bases and all determinants giving residuals of the remaining rows at such bases. Include the simplex inequalities as possible basis rows. Nonemptiness and which independent sets of active rows describe vertices are determined. Indeed a nonempty compact polyhedron has a vertex and the equality and active inequality rows there span the dual, or a short line segment through that point would be feasible.
* For property 2 fix any negative vertex basis in this list and any word. Keep **both** section variables, impose both sections and equality on the negative basis rows, and add the pure reading equalities of property 2. The same determinant signs for this bounded system decide its nonemptiness when that basis is feasible. The negative point is then pinned uniquely. For property 3 interchange the pinned side and use the pure domination inequalities. Include these determinants for every choice. No new section parameters are introduced. The actual points in the systems are local variables, eliminated by the basis descriptions.

In detail, if $`Bz=c`$ is a nonsingular basis and $`v^\top z\le d`$ is a test row, its residual is

```math
               d-v^\top B^{-1}c =
            \frac{\det\begin{pmatrix}B&c\\[0pt]v^\top&d\end{pmatrix}}{\det B}.
```

Use the same expression for equality rows and for **each simplex slack**, including basic ones. In dimension zero the empty denominator is one. Repeated bases cause no problem. This proves sign sufficiency even for degeneracies and lower-dimensional sections.

The determinants have order at most $`a+b+1`$. Every entry is affine in the shared parameters with integer coefficients bounded by a polynomial in $s$, by the mask formulas and integrality of the words and their products. Their degrees are $`O(s)`$ and their integer coefficient bit sizes are $`O(s\log s)`$ by expanding the determinant, allowing $`O(s^2)`$ monomials per entry. The number of polynomials is at most $`2^{\mathrm{poly}(s)}`$ since each system has at most exponentially many rows and bases select at most $`a+b`$ of them. These are existence bounds on the formula, with no enumeration cost assertion.

## One scalar controls all positive entries

Fix the realized signs for one valid starting pair of sections. With a single additional real parameter $`H\ge2`$, impose zero for every zero determinant and $`Hf\ge1`$ for every nonzero determinant with sign adjusted to make $f$ positive. Also require $`H-f\ge0`$ for each of these positive values. This system is feasible by finiteness. It still has $`O(s^2)`$ variables, degree $`O(s)`$, coefficient bit sizes $`O(s\log s)`$ and logarithm of the polynomial count bounded by a polynomial in $s$.

Apply [Basu and Roy, Theorem 4, p. 4](https://arxiv.org/pdf/0911.1340#page=4) ([journal](https://doi.org/10.1016/j.jsc.2010.06.009)) to one realized sign condition on this augmented polynomial list, including the inequalities just added. This is the ball **meeting** components of realizable sign conditions, so no bounded component is required. For $k$ variables, degree $d$, coefficient bit size $`\tau`$ and list length $N$, their explicit bound has logarithm at most $`(\tau+\log(2N)+1)(2+d)^{O(k)}`$ up to polynomial factors in $k$. Hence there is a realization with

```math
                    2\le H\le 2^{\,2^{O(s^2\log s)}}.
```

All the required signs persist. In property 2 choose any feasible **vertex of the pinned system**. Each positive slack used for the new dictionary is a ratio of two nonzero determinants with absolute values between $`1/H`$ and $H$. Thus it is at least $`H^{-2}`$. The slacks are at most one, so normalizing nonzero column functions by their maxima can only increase their entries. This proves (32), with no bound on the conditioning of the original real lift. Apply [the order obstruction (27)–(29)](ratio.md) with $`\delta=\epsilon/16`$ to obtain (31).

## A limit on extending the claim to arbitrary target points

For positive hit tolerance the binary-word qualification matters. With **any** negative polytope, take two pure mixtures whose masks differ by exchanging one label. On a short enough segment from the first toward the second, one negative vertex wins throughout, by finiteness. Use the first endpoint and a point at fraction $`0\lt t\lt1`$ in this segment. Mode $`(0,1)`$ with each exchanged singleton as the word gives the two pure loss pairs $`(1,0),(0,1)`$, and the empty set gives $`(1,1)`$.

Use logical rows $`\{1,2\}`$ and $`\{1,3\}`$, respectively. At a miss of both use the last word. At a miss of just the first use a convex combination of weight $`z>0`$ on the first word and the rest on the common zero word. At a miss of just the second use the second word. Otherwise use the common zero word. All columns use the same winning negative vertex. Take scales $`z,t`$. All normalized misses are at least one, while normalized single hits are at most $`(1-t)z/t`$, arbitrarily small. These two intersecting incomparable rows violate the pairwise exclusion if one permits freely chosen target points after seeing the body. This does not give a large grouped table.

## Scope and evidence

The sign argument uses the [Basu–Roy preprint](https://arxiv.org/abs/0911.1340), Theorem 4 including the last clause on realizable sign conditions. The earlier sentence in that display mentions the zero set from the preceding theorem. The application here uses the final clause and the semi-algebraic bound, not a claim that one zero set suffices. The local academic index linked both editions and eleven S2AG citing records, with no local full text hit under the identifier. Edition and correction coverage is incomplete. [The mixture completion example](../../reports/2027-01-01-completion.md) concerns a fixed list of functions. Here the body, sections and dictionary can all change. See [the order argument](ratio.md#scope-and-verification) for the reflection and perturbation sources.

[Exact checks](test_redesign.py) use the three-mask segment, the simplex section of a four-cube and all displayed words, with 2,880 mixture entries. An extra positive point passes the three pure bounds and fails at a mixed tie. The checks also exercise 144 determinant residuals with both denominator signs and 96 convex control entries. The section equivalence, radius application and complexity accounting are hand proofs. [Ratio.lean](Ratio.lean) covers only the earlier scalar comparisons. Priority and independent review remain open.

```sh
python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-group/test_redesign.py
```
