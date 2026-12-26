# The degree needed to correct every high-loss tournament

For integers $`q\ge1`$ and $`n\ge 2q+3`$, consider **all** tournaments on $n$ labels where every vertex loses at least $q$ times. On this domain the least possible maximum degree of a signed triangle list equal to one is exactly

```math
n-q+1 . \qquad (12)
```

This is true for real, rational and integer coefficients. Every refinement is allowed and degree counts **all** fixed comparisons in a term. In the full ordering problem any star terms vanish here. The price in (12) is a **maximum** over the list. The [regular test](regular.md) concerns a minimum and cannot replace it.

For the upper bound choose a fixed subset of $`n-q+1`$ vertices. Each of them loses to someone in that subset. Use the [direct insertion expansion](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937` for the subset with its final stars omitted. These are legal triangle columns on the original domain, with integer unit prices and no degree increase. Its mass and support are $`H_{n-q+1}`$ in that notation. The elementary [two-copy expansion](coherent.md) gives the same degree if only the degree claim is desired.

## Freeing comparisons by an orientation

Put $`D=n-q`$. Let $R$ be any set of at most $D$ unordered pairs. Except when $R$ consists of exactly $D$ pairs all incident to a single label, the remaining pairs can be oriented so as to give every vertex at least $q$ incoming edges **regardless of the directions of all pairs in** $R$.

To see this, give every vertex $q$ requests and match them to distinct incident edges outside $R$. A matching covering the requests suffices by directing each matched edge into its requesting vertex. By Hall's theorem it is enough to check all sets of vertices, since a collection of requests using $t$ distinct vertices has at most $`qt`$ members and the same neighborhood as all requests there. For one vertex at least $q$ edges remain by the exception in the statement. For $`2\le t\le n`$ the number of edges incident to those vertices is initially $`t(2n-t-1)/2`$, and

```math
t(2n-t-1-2q)\ge2(n-q).
```

Indeed the left side is concave in $t$ and both endpoint inequalities follow from $`n\ge2q+3`$, $`q\ge1`$. Thus even removing $D$ edges leaves enough. If $R$ is exceptional, its common vertex has only $`q-1`$ remaining edges. This proves the exact exception. The margin on $n$ matters. For $`n=2q+1`$ regularity requires every edge to contribute to the quota. There cannot be even one free comparison, and [bare triangles](regular.md) already work with real weights.

## Highest monomials

Use one independent bit per unordered pair. A conjunction on at most $D$ pairs has a multilinear polynomial of degree at most $D$ by replacing reversed literals by their complements. Let $P$ be a proposed triangle sum of such terms. The polynomial $`1-P`$ is nonzero, since it takes value one on every transitive tournament. Choose a monomial of highest degree with nonzero coefficient and let $R$ be its support. The exceptional case above is impossible. A monomial on $D$ pairs could only come from a term fixing exactly those pairs. A star-shaped graph has no triangle.

Fix the bits outside $R$ by the preceding orientation. On that entire free cube $`1-P`$ must vanish. Its coefficient on the product of all free bits is unchanged, since any other contributing monomial would strictly contain $R$. This contradicts uniqueness of the multilinear representation on a Boolean cube. Equivalently, take the alternating sum over all directions on $R$. This proves (12), including the case of arbitrary signs. It also shows that a polynomial vanishing on the domain and having degree at most $D$ is a linear combination of the outward partial stars fixing $D$ wins at one vertex. Subtract those stars to cancel the exceptional top monomials and apply the same argument at smaller degree.

## Consequence for the repair strategy

For each subset $A$ let $`E(A)`$ be the [earlier full list](coherent.md) with cutoff $K$, including its local stars. Choose $`b\ge0`$ and assume $`n\ge2(K-1+b)+3`$. Consider any number of correction terms of the following form.

* A signed triangle column $W$ with at most $d$ literals is multiplied by a scalar function of the values $`E(A)`$ over arbitrary sets with $`|V\setminus A|\le b`$.
* Add all these products to $`E(V)`$. The coefficient functions may differ, use overlapping sets and be nonlinear. They must be defined at the all-zero input and have no other dependence on the tournament. Global star refinements may also be used.

This deliberately allows free access to those values for the **impossibility** argument. In an actual list their expansions would have to be paid. On tournaments with at least $`q=K-1+b`$ losses per label all these earlier values are zero, since every induced set still has minimum indegree at least $`K-1`$. Thus the scalars become constants, leaving a triangle sum of degree at most $d$ required to equal one. By (12) it is necessary that

```math
d+b\ge n-K+2 . \qquad (13)
```

In particular the correction in [equation (11)](joint.md) has $`d=3`$, $`b=2`$ before multiplying by the earlier list. Adding arbitrarily many such corrections cannot solve the full problem for large $n$. Even a multistage construction is covered whenever expansion leaves a triangle in each product of ordinary literals, those products use at most $d$ pairs, and every consulted earlier value deletes at most $b$ labels in total from the original set. Gains from further dependence on the tournament, or from larger degrees, are open.

There is a second implication independent of this restricted family. For the original truncated extension, put $`b=0`$. Any correction written directly as a triangle list for the full problem needs a term of degree at least $`n-K+2`$. At the same time, an economical correction must have some **short** term by [equation (10)](regular.md). A uniform restriction to either extreme misses one of these tests. This lower bound on the range of degrees is not a lower bound of the same order on log mass.

[Loss.lean](Loss.lean) verifies the incident-edge inequality and the contradiction for a maximal monomial on a supplied free cube over the reals. Hall's application, the passage from column literals and the earlier list's behavior are hand arguments. [Exact checks](loss.py) enumerate the missing pair sets and all potential Hall obstructions through seven labels for the stated range, and check the fixed-subset upper hypothesis on the full promised inputs through six.
