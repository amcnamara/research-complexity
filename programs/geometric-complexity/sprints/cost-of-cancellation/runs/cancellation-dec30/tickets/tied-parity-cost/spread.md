# A linear number of binary coordinates detecting real displacements

The [direction count](locations.md) needs a property of the **real span** of a binary face. Pairwise distance of its binary generators does not suffice.

**Lemma.** For any power of two $`m\ge1`$ there are $`O(m)`$ binary variables, including $m$ inputs and a designated list of $2m$ output bits, and $`O(m)`$ homogeneous linear equations of bounded arity with integer coefficients of bounded magnitude, satisfying the following.

* Every binary input has a binary extension.
* In **every real solution** whose input is nonzero, at least $`2^{-60}m`$ output coordinates are nonzero.

The constants are absolute and large. Equalities can be used for copies so that designated positions are distinct. The statement about real solutions applies in particular to arbitrary linear combinations of binary extensions. We prove existence. Choices below serve only to specify exposed faces, with no construction time or decoder assumed.

## Recursive size and distance

For $`m\lt 2^{60}`$ output the input and $m$ zero bits. Otherwise set

```math
 a=2^{20},\qquad R=m/a,\qquad m'=32R=m/2^{15}.
```

Keep the $m$ inputs as the first half of the output. Write down a shorter list of $`m'`$ bits as below, use the lemma recursively once on it, then impose the last group of equations below on the $`r=2m'`$ returned bits. They give the second half of the output. All equations outside the recursive call have total size $`O(m)`$, so the geometric sum is linear.

### Getting a shorter nonzero input when the support is small

Independently permute the $m$ input positions eight times. In each order use the same $R$ numbered groups of $a$ positions. For each group sum the inputs in that group over all eight orders, with multiplicity. Equate this ordinary integer sum to the binary place-value sum of 32 new bits. This is a homogeneous linear equation. The largest sum is $8a$, so all binary inputs extend. These $32R$ bits are the recursive input.

We can choose the orders so every set of $s$ input positions with $`1\le s\le 2^{-60}m`$ has a group with exactly **one occurrence**. Otherwise at most $4s$ groups see the $8s$ occurrences. For fixed positions and a prescribed list of $4s$ groups the probability of containment is at most $`(4s/R)^{8s}`$ by sampling without replacement within each order. Here $`4s\le R`$. A union bound at size $s$ gives

```math
 \binom ms\binom R{4s}(4s/R)^{8s}
 \le\left[e^5 4^4 a^4(s/m)^3\right]^s\le 2^{-80s}.
```

Summing proves existence. On any real input with this support size the sum in a group with one occurrence is nonzero. At least one place-value coordinate there must be nonzero, independently of how a real solution distributes the sum among the bits. Hence the returned recursive list has at least $`2^{-60}m'=2^{-61}r`$ nonzero positions.

### Returning to the full length

There are $`M=m/64=256r`$ further equations. Each equates a sum of at most $`2^{62}`$ entries of the returned list, with repetitions allowed, to a place-value sum of 64 new bits. These $64M=m$ bits complete the output. Again every binary input extends.

For existence choose each left row independently by drawing $`2^{62}`$ uniform indices with replacement and including each occurrence with independent probability one half. For any fixed real vector supported on at least $`2^{-61}r`$ positions the probability of a nonzero evaluation is at least

```math
 \tfrac12(1-\exp(-2))\gt\tfrac13 .
```

Indeed with the indicated hit probability some sampled position has nonzero value. Condition on the indices and all inclusion decisions except at the first such occurrence. At most one of its two inclusion choices gives zero.

We need this simultaneously for an uncountable family of vectors. If a vector of this support size has at most $`M/8`$ nonzero row evaluations, the rows vanishing on it have a basis indexed by some $I$ of size at most $r$. For each fixed $I$, reveal just those rows. If their common kernel contains a vector of the given support size or larger, fix one such vector by a rule depending only on these rows. For the event in which $I$ is the asserted basis, **this** vector also has at most $`M/8`$ nonzero evaluations, since it kills the span of all the original zero rows. There are only finitely many possible revealed row lists.

The unrevealed rows are still independent for the test on this fixed vector. The bounded independent sum inequality of Hoeffding gives an upper bound for that lower tail of

```math
 \exp\left[-2M\left(\frac{255}{768}-\frac18\right)^2\right]
 \lt 2^{-M/10}.
```

The expected count is at least $`(M-r)/3`$ and there are at most $M$ remaining trials. There are at most $`\sum_{i=0}^r\binom Mi\le(256e)^{M/256}\lt 2^{M/20}`$ choices of $I$. Thus an array exists for which over $`M/8`$ distinct rows require at least one nonzero bit each. This gives at least $`m/512`$ nonzero output coordinates in the sparse case. In the complementary case the retained inputs alone suffice. This proves the lemma.

## Converting the equations into a graph face

Use $`\mathrm{COR}(H)`$ for the hull of all bits at the vertices of a graph $H$, together with their products along edges. Start with any graph on the $m$ input vertices of bounded degree, requiring its edge products to be zero for independent sets. Introduce the other variables as vertices and complete the variables in each equation to a clique. Add a new leaf bit $`z_j`$ at each output bit $`y_j`$. For each index independently one may require either $`z_j=0`$ or $`z_j=y_j`$. All these are restrictions on the **same graph**.

The negative sum of the squares of the linear equations and the negatives of the original input edge products is a linear score in these coordinates because bits square to themselves. Its maximum zero therefore exposes precisely the required hull. The face projects onto the whole independent-set polytope of the inputs. Inactive slots at the zero vector incur no penalty. This last property is important when taking the convex hull of disjoint copies of the graph hull. For either choice on each leaf the linear equations are homogeneous, so they hold for all directions of the restricted hull, even when different slots have different amounts of mass.

The graph has $`O(m)`$ vertices and edges. Large constant arities and repetitions are harmless for this bound. Join components by edges whose products get no objective coefficient. To achieve maximum degree three, replace a vertex of degree $l$ by a path of $`\max(1,l)`$ vertices with a separate incidence per path vertex. Impose equality along each path by further negative squared differences. Each original edge product is read on the edge between its incidence copies. First expose this equality face, then the other faces by the indicated readings. This is the ordinary graph-minor operation of [Aboulker, Fiorini, Huynh, Macchia and Seif, Observation 5](https://arxiv.org/pdf/1806.00541v2#page=3). We use its affine-image conclusion directly. The resulting connected simple graph $G$ has order $`\Theta(m)`$ and depends on neither the leaf choices nor any lifted descriptions. All projections to original variable bits are fixed.

## Comparison

The recursive use of a smaller intermediate list and two flanking layers has a precedent in [Spielman, 1996, section II and Figure 1](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=2). The needed conclusion here is about **all real solutions of equations with binary witnesses**. Reducing the equalities modulo two would lose the real displacement statement. The proof uses sparse occurrences and a basis of vanishing real rows to give it directly. This comparison concerns the geometry of the exposed face, with no decoding, error-correction or uniformity claim.
