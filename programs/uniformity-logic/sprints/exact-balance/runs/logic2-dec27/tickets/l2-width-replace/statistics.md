# What the component bound gives for local statistics

WIDTH · ancillary consequence of the [finite replacement proof](proof.md), Sections 1–4 · candidate hand argument

Use induced rooted balls at **radius two**, maximum degree three, on simple undirected graphs. Fix any finite vertex alphabet. Degrees on the boundary may be included. For nonempty finite graphs divide the histogram by the order. For graphings sample a vertex from the defining probability measure. For unimodular random rooted graphs take the law at the root. None of these laws includes vertex identities.

Let $P$ be the convex hull of the normalized histograms of the connected graphs on the finite list in Section 5 of the proof. Write $h$ for the dimension of the ambient histogram vector space. Then

```math
\begin{aligned}
\text{finite laws} &= P\cap\mathbb Q^h,\\[0pt]
\text{graphing laws} &= \text{unimodular laws} = P
 = \overline{\{\text{finite laws}\}}.
\end{aligned}
```

Here each set refers only to the indicated ball marginal. The polytope is rational and computable. The same descriptions apply after any rational linear projection, in its own ambient dimension. This concerns [Lyons, Terlov and Vidnyánszky, Problems 16 and 17](https://arxiv.org/pdf/2505.06215v3#page=8) for degree bound three and radius two. It excludes a gap at these parameters and gives an effective description for every selection of rooted coordinates. The general question of finding a separating radius remains outside this argument. We use the problem numbering of the preprint, [published version](https://doi.org/10.1112/blms.70176).

## Finite laws

Disjoint union gives rational convex combinations with weights proportional to vertex counts. Conversely any rational combination is possible by clearing the denominators of each weight divided by its component order. A rational point of a rational hull has rational such coefficients, for example by taking a vertex of the feasible coefficient polytope. This also proves the projection statement on the finite side. The closure is immediate. Arbitrary real combinations arise as graphings by mixing the corresponding uniform measures on disjoint finite graphs. For a nonatomic space take copies indexed by a uniform interval, with edges only inside copies.

For the fixed parameters this gives an explicit order bound for approximation. If the list has $m$ members of orders $`n_i\le b`$, choose an integer $`N\gt 2mb/\varepsilon`$ for $`0\lt\varepsilon\le1`$. For weights $`w_i`$ take $`\lfloor N w_i/n_i\rfloor`$ copies of member $i$. The missing mass before renormalization by the actual order is at most $`mb/N`$ as a fraction of $N$. Renormalization costs at most the same in $`\ell_1`$. This gives error below $`\varepsilon`$ with at most $N$ vertices. Theorem 3 of the cited preprint concerns a bound computable jointly in tolerance and radius.

## Why every unimodular law lies in this hull

Unimodularity means that for every nonnegative measurable rule for sending mass between ordered pairs of vertices in the rooted component, invariant under isomorphism and independent of the choice of root, expected mass sent by the root equals expected mass received there. Graphings give such laws. Indeed their edge measure is symmetric, giving the adjacent case, which suffices by [Aldous and Lyons, Proposition 2.2](https://arxiv.org/pdf/math/0603062#page=11). The same works for Borel vertex colours.

**Make the blocks without choosing a root.** Give vertices independent uniform marks in the unit interval, distinct almost surely in the countable component. The resulting marked law is still unimodular by integrating any mass rule over the independent marks first. All auxiliary choices can be made measurably and equivariantly. In particular, among cycles of each length give conflicting cycles (sharing three consecutive edges) distinct natural numbers by the following colouring. Encode a cycle by the lexicographically first sequence of its vertex marks over starts and directions, using binary digits interleaved to give an infinite code. Take a finite prefix distinguishing it from all its finitely many same-length conflicts and number these prefixes injectively. Use the shortest such prefix. Within each length process numbers in increasing order, selecting every cycle with no already selected conflict, after processing all shorter lengths. Each stage is measurable by finite incidence tests and countable unions. Every omitted cycle still has a selected partner.

The shortest-path lemma, fixed number of rounds, bounded blocks and cancellation property (3) all apply unchanged on a locally finite graph. Order by marks to make the remaining finite choices, including local numberings and orientations. Discard the marks from the stored decorations. This gives the same finite vocabulary of block types as in Section 3. In particular **no real mark is a port label**.

For a block type $t$, write $`s_t`$ for its size, $`p_t`$ for the probability the root lies in that type divided by $`s_t`$, and $`v_t`$ for its vector of plus counts minus minus counts by class. Let $`h_t`$ count the ball types of all its slots in the original graph. This vector depends only on the block type. The recorded view determines every trace up to five steps of the original graph. By (3), closure in that graph is equivalent to cancellation on block ports and equality of final and initial slot. Thus the comparisons in Section 4 recover each ball.

For any bounded vertex statistic, its expectation equals the expectation of its average over the root block. Send the value, divided by the block size, to each vertex of that block and use mass transport, splitting signs if needed. Apply this to the ball indicators and to the signed incidence of each class, counted at the actual endpoints of the surviving interblock edges. Each class has equal expected outgoing and incoming counts by sending one unit along each such oriented edge. Consequently the root marginal $q$ satisfies

```math
\sum_t p_t s_t=1,\qquad
\sum_t p_t v_t=0,\qquad
q=\sum_t p_t h_t .
```

**Return to finite graphs.** On the support of $p$ the first two equalities and nonnegativity define a compact rational polytope, so $p$ is a convex combination of rational solutions. For each such solution clear denominators, making a multiset of block types with balanced port counts. Multiply all counts again so every used class is larger than $`2\Delta W_{L+1}(\Delta+2)`$ in the notation of Section 3. Use the switch there with one group and no frozen pairs to form a simple base graph of girth greater than $`L+1`$.

Each type used came from an actual block and prescribes its old view. Pairing by signed classes realizes these views by the same depth induction, even when representatives were taken from different graphs. Restore the slot instructions. Every closed base walk of length at most $L$ cancels by girth. Conversely every old closed vertex walk of length at most five gives cancellation by (3). The comparison in Section 4 now works without any frozen-edge argument. Each slot realizes its prescribed ball and the resulting finite normalized histogram is the rational solution's image under $`(p_t)\mapsto\sum_t p_t h_t`$. All these images lie in $P$ by the finite result. Convexity gives $`q\in P`$.

For cubic graphs impose zero weight on lower root degrees. This restricts the finite list to cubic components since degree counts are nonnegative. As an example, the joint densities of triangles, squares **and pentagons** per vertex are the linear image obtained by counting cycles through the centre and dividing by length. Every vertex of each such cycle lies in the ball. Compare [Harangi, Theorem 1.2](https://arxiv.org/pdf/1111.6007#page=2) on triangles and squares for arbitrary fixed regular degree. Here the description is by an effective finite hull at degree three. No practical vertex list, spectral-measure approximation at all orders, or priority claim is inferred.
