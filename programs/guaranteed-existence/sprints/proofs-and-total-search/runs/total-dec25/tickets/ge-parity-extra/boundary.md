# How many groups this test needs

This addresses the [signed test](proof.md#a-signed-test-for-any-number-of-groups) itself. Its exponential group count as a function of the number of extra residuals is necessary for cancellation at each label and answer **within this family of weights**. This places no optimality claim on the row bound or other tests.

Let $`\ell\ge1`$ be the number of extra decoder observations and $`n=2^{\ell+1}`$. For each $`1\le j\lt n`$ take $t$ large enough to accommodate $`\ell+1`$ disjoint pairs of sites and the $j$ disjoint groups, each of size at least $`\ell+3`$. The pairs may overlap the groups. Fix the observation tag $w$ with word $100$ everywhere. For each of the disjoint pairs take the direction that flips only the second bit at both sites of that pair. Add each such direction separately to $w$ to obtain $`z,a_1,\ldots,a_\ell`$. The directions are linearly independent even after deletion of any one site. The affine span $C$ has $n$ tags and every word of every tag in $C$ is nonzero.

Use a disjoint two-vertex component as in the [one-extra example](proof.md#why-the-two-group-calculation-fails). Vertex $w$ names $z$ as successor exactly on $`R(w)=0`$, and $z$ names $w$ as predecessor exactly on $`R(z)=0`$. Leave the other two pointers null. At $z$ return its own tag. At $w$ query all $`a_i`$ and return $`a_1`$ if all their residuals are zero, returning $w$ otherwise. These fixed choices are allowed in the adaptive model. Whenever the edge is present both endpoints are correct. The component uses zero paid rows. It can coexist with a distinguished path in the same graph.

The event $E$ that the edge is retained and the source reports $`a_1`$ is exactly the event that all $`\ell+2`$ observed residuals vanish. It has probability $`4^{-(\ell+2)t}`$ by affine independence in every punctured row. On this event all tags in $C$ are valid. Start with the test at parameter one and remove $`a_1`$ using validity. Only full injections of $j$ tags avoiding $`a_1`$ remain. Any injection using a tag outside $C$ averages to zero conditional on $E$ by the separating translation from the proof, since each group has more than $`\ell+2`$ sites. Each remaining injection has product one. Thus, writing $T$ for all tags,

```math
\mathbb E[D(G,T,1)\mid E]
=\frac{(n-1)!}{(n-1-j)!}\qquad (|G|=j\lt n).
```

This is positive. The signed contribution of that source and answer has negative mean against the test. For $`j=n`$ there is no surviving injection. A different functional or a cancellation across several answers could avoid this restriction. Indeed, the unsliced source and sink of this component balance each other exactly.

## Finite controls

[check.py](check.py) has no dependency beyond Python. Its three tests use exact arithmetic.

1. On a single three-bit punctured block enumerate all 256 affine maps to two bits. For each of 512 ordered observation triples and each fourth word, check the xor relation, count the joint image and require equal fiber sizes. Of the 4,096 choices, 1,688 fourth words were determined and 2,408 had a uniform value independent of the three observations. This includes repeated observations.
2. On all 65,536 two-site inputs test both endpoint answers of the component with words $001,010,100$. There were 256 retained edges and 16 cases in which the additional source reported the third tag. In every such case the fourth tag $111$ was also valid. This test checks local decoding. The mean calculation requires larger groups.
3. For 341 matrices of zero through four rows and five tags, compare the recursion at parameter one against explicit partial injections with signed factorial coefficients and the recursion at zero after deleting a column of ones. All agree. With four surviving columns of ones the conditional means for one through four groups are $`3,6,6,0`$. This last calculation uses the proved reduction to the affine span. It does not enumerate large input matrices.
