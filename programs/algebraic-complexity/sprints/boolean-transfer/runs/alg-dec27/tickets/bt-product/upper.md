# A sublinear exponent for every pair of read-once factors

**CONTEXT · formal · conditional upper bound.** Work over $`\mathbb F_2`$. Let $A,B$ be binary read-once arithmetic formulas with field constants on a common universe of $N$ variables. A variable labels at most one leaf in each formula. Write $k$ for the smaller formal degree, say that of $A$. The zero polynomial gives a trivial case. Let $L$ be the unique multilinear polynomial agreeing with $AB$ everywhere on the Boolean cube. Count binary additions and multiplications in a division-free arithmetic DAG with free inputs, constants and reuse. Compute $L$ exactly as a formal polynomial. Intermediate degrees and overlaps are unrestricted.

**Claim.** Under the single external upper bound below, for every $`\epsilon\gt0`$ there is $`k_0(\epsilon)`$ such that whenever $`N\ge k\ge k_0(\epsilon)`$, every such $L$ has size at most $`N^{\epsilon k}`$. This rules out a lower bound $`N^{\Omega(k)}`$ with unbounded $k$ in this model. The bound permits superpolynomial growth. It is about minimum size and gives no uniform construction time.

## The cofactor baseline and a different expansion

A long string of constants in a source has no effect on the estimate. Process bottom up, evaluating constant children. A gate with one constant child acts by a unary affine map, and compositions of these maps again take constant size. After pruning, the number of two-child branches is at most the number of variable leaves minus one. Hence we can use equivalent read-once trees with $O(N)$ nodes. By disjointness of siblings both factors are multilinear.

Write $`x_S=\prod_{i\in S}x_i`$. For each monomial $`x_S`$ of $A$, form $`x_S B|_{x_i=1,\ i\in S}`$. This agrees on the cube, and the two parts have disjoint variables. The sum is $L$, by uniqueness (induct on variables by taking the zero and one restrictions). Thus an unconditional upper bound is

```math
 O\left(N\sum_{j=0}^{k}\binom Nj\right)
 \ \le\ O\left(N(eN/k)^k\right) \qquad (k\ge1).
```

The estimate follows by weighting the binomial sum by powers of $k/N$. The case $k=0$ costs $O(N)$.

For the improved bound put $`D_T=\prod_{i\in T}\partial_{x_i}`$, with the empty derivative equal to the identity. Then

```math
 L=\sum_{t=0}^k \sum_{|T|=t} (D_T A)(D_T B)\prod_{i\in T}(x_i+x_i^2).
 \qquad (1)
```

Indeed both sides are bilinear in the factors, with multilinearization on the left. For monomials of supports $S,U$, only subsets of $`S\cap U`$ contribute. At each shared variable, the two choices supply $`x_i^2+(x_i+x_i^2)=x_i`$. Variables occurring once are unchanged. This proves a formal identity, including every higher-degree cancellation. The term for $t=0$ is the original product.

## Compressing the marked paths

Fix $`1\le t\le k`$. In one source mark $t$ distinct variable leaves. A missing variable gives zero derivative. At a node having marks on both sides the derivative vanishes for addition, and for multiplication it is the product of the two derivatives. With marks on just one side it is that derivative times the unmarked sibling polynomial at multiplication, or times one at addition. A marked leaf has derivative one.

Consequently, for each tree it suffices to enumerate **ordered full binary tree shapes** with $t$ leaves. Their nodes are the marked leaves and their branching ancestors. Suppress all paths with marks in a single child, including an initial path from the source root. There are at most $`4^{t-1}`$ shapes, by the Catalan count. Each shape node has a state ranging over the $O(N)$ original node identifiers. Use the following local weights.

* A leaf state must be a variable leaf. A branch state must be a multiplication gate. Invalid choices have weight zero.
* For a left or right shape edge, the child state must be in the indicated original child subtree, possibly its root. Take the product of all unmarked sibling weights along the path **starting at that original child** and ending just before the child state. For the top shape node apply the analogous weight from the original root. Empty paths cost one.
* For a leaf of the first tree with variable $`x_i`$, include $`x_i+x_i^2`$ once. No such multiplier goes on the second tree.

These tests and path polynomials can be prepared for all endpoint pairs with $`O(N^3)`$ gates by traversing paths independently, using the precomputed source values. Every legal assignment of states embeds its leaves into pairwise disjoint positions, since at their first branching ancestor they go to opposite children. Its branches are exactly the lowest common ancestors forced by those leaves. Conversely a specified set of leaves in a given source forces one ordered shape, all its states and all paths. If a forced branch is an addition the term vanishes. This correspondence includes $t=1$ with just the initial path.

For a pair of shapes we need to sum the products of weights subject to equality of the **sets of variable identifiers** at their leaves. This is the only coupling. Given equal sets, each ordered embedding contributes to exactly the term of (1) with that set. A sum over all leaf permutations could cost $t!$, which is too expensive when $k$ is a power of $N$.

## Counting each pairing once

Fix an integer $r\ge 3$ independently of $N,k$. Use $r$ groups. Distribute the first shape's leaves in order cyclically among the groups. Distribute the internal nodes of each shape cyclically as well, using any fixed traversal. Enumerate at most $`r^t`$ group assignments for the second shape's leaves, keeping only those having the same leaf counts per group as the first shape. For each assignment impose **local** equality of the two leaf sets within each group.

For a valid pair of embeddings with equal sets, each leaf in the second shape must go to the group of its unique mate in the first shape. This gives exactly one allowed assignment. Conversely the local equalities imply global equality. This uses read-once on both sides. There is no averaging or division by the number of perfect matchings. Each group receives at most $`4\lceil t/r\rceil`$ shape nodes, each of degree at most three.

Build one table per group. Each crossing shape edge carries the ordered pair of endpoint states, on an alphabet of size at most $`(cN)^2`$ for an absolute constant $c$. At a group, fix the incident labels and sum over its node states. Enforce agreement with its end of every incident label. Check the local leaf sets and include the node weights, initial paths, internal edge weights and the crossing edge weights for which the parent belongs to the group. These latter weights can read both endpoints. Empty groups contribute one. All validity and set checks concern fixed indices. Computing every table entry as a polynomial costs in total

```math
 r(cN)^{O(\lceil k/r\rceil)}
```

gates per grouped pair, since each group has at most $`12\lceil k/r\rceil`$ incident edges. Contracting the tables, that is, summing their product over common choices of the crossing labels, gives exactly the requested contribution. Every global state assignment forces all those labels.

## The external upper bound and the order of limits

**EXT-UP · EXTERNAL-PREPRINT.** Use only the graph upper bound from [Huanyi Zhou, arXiv:2611.38525v3, 7 December 2026](https://arxiv.org/pdf/2611.38525v3#page=128), Theorem 6.32, with Definitions 2.16 and 3.26. For a fixed loopless multigraph $H$ on $r$ vertices of maximum degree $D\ge1$, put an independent binary label on each edge. Let $`Z_{H,2^\lambda}`$ denote the state sum in independent vertex tables with labels consisting of $`\lambda`$ bits per edge. Equivalently this is the coefficient polynomial of the grouped Kronecker power of the binary graph tensor. Write $C$ for exact formal gate size. The premise used is

```math
 \limsup_{\lambda\to\infty}
 \frac{\log_2 C(Z_{H,2^\lambda})}{\lambda}
 \ \le\ C_0 D\,\frac{r}{\sqrt{\log_2 r}}.
 \qquad (2)
```

Indeed the largest local dimension of the base tensor is $`2^D`$. Parallel wires group into a single label. For an edgeless graph just multiply the tables. The input here is an arithmetic circuit identity over $`\mathbb F_2`$. An estimate for computing scalar values alone would not justify substitution of table polynomials.

Here are the details that allow (2) to apply when the original shapes vary. Take $`k\ge r^2`$ and put

```math
 b=\lceil k/r^2\rceil,\qquad
 a=\left\lceil\log_2((cN)^2)\right\rceil,\qquad
 \lambda=ab .
```

Group the $`m_{ij}`$ crossing edges between each pair of groups into $`\lceil m_{ij}/b\rceil`$ bundles, each with $b$ slots of $a$ bits. Set entries with invalid codes or nonzero padding to zero at the incident tables. Each valid assignment has a unique encoding. This gives the graph $H$ in (2), of maximum degree at most

```math
 12\lceil k/r\rceil/b + r \le 25r .
```

For **fixed** $r$ there are only finitely many such graphs. Thus one threshold on $`\lambda`$ suffices for all of them in (2), increasing the exponent by one. It is reached for all sufficiently large $k$ uniformly in $`N\ge k`$. Substituting the already computed table entries into this exact circuit is valid even with shared variables and cancellations. Since $`\lambda=O((k/r^2)\log N)`$, the contraction costs $`N^{O(k/\sqrt{\log r})}`$ with absolute constants.

Adding all terms and preparation, the size is bounded by

```math
 O(N^3)+ k(16r)^k
 \left(r(cN)^{O(\lceil k/r\rceil)}
        +N^{O(k/\sqrt{\log r})}\right).
 \qquad (3)
```

First choose $r$ large enough for the desired coefficient of $k$ in the exponent. Then take $k$ sufficiently large for the fixed graph thresholds and to absorb $`(16r)^k`$ and all other overhead, using $`N\ge k`$. This proves the claim. There is no use of a uniform rate of convergence in (2). In particular (3) does not justify substituting $r=k$.

The contribution here is the reduction of the two read-once derivatives with their unknown matching to finitely many graph formats per fixed $r$. The contraction exponent itself is Zhou's.

## How much read-once syntax does the upper bound need?

The same argument yields $`(N+s+2)^{o(k)}`$ for two division-free DAGs of total size $s$ with **multilinear outputs** $A,B$, even when their intermediate polynomials have arbitrary degrees. In this statement the small exponent is uniform as $`k\to\infty`$, with the same premise (2). Here are the two changes needed.

1. To compute $`D_T A`$ use the coefficient of $`\prod_{i\in T}z_i`$ in $A(x+z)$, and similarly for $B$. For a fixed nonempty set $T$ the coefficient recurrence at addition passes all marks to one input and sums over the two input positions. At multiplication sum over ordered disjoint partitions of $T$ between the inputs, using the unmarked value for each empty part. The terms with just one marked child give a linear recurrence with edge weights one at additions and the other input at products. Sum those path weights between every pair of nodes by acyclic dynamic programming in $`O((N+s+2)^3)`$ gates, including the length-zero paths. Count two input positions separately even when both point to the same gate. The remaining terms branch at multiplication with both parts nonempty. Repeated application gives the same ordered shapes with gate states, now using summed weights along unary paths. For a shape edge start at the prescribed input position of the branching gate. For the initial path start at the output. A leaf can be any input of the specified identifier. Once all leaf identifiers are distinct, the sets sent down both sides at every branch are determined. The recurrence counts each decorated expansion with its proper multiplicity even when paths reconverge. It uses squarefree coefficients at intermediate gates, so terms divisible by $`z_i^2`$ cannot contribute.

2. Enforce distinctness inside each tree as well as equality between trees. Sort the desired $t$ identifiers conceptually and divide them consecutively into $`\min(r,t)`$ nonempty groups of prescribed nearly equal sizes, each at most $`\lceil t/r\rceil`$. Enumerate the last identifier in each group in increasing order and the group assignment of **both** leaf lists. Each group checks the prescribed counts, distinctness in each list, equality of the sets, membership in the interval open at the previous endpoint and closed at the current endpoint, and attainment of the current endpoint. Start just before the first possible identifier. The disjoint intervals forbid cross-group repeats. For any legal pair of decorated shapes there is exactly one choice, namely the sorted division and its actual maxima. Requiring attainment is essential even for the last group. This costs at most $`N^r r^{2t}`$ choices. Internal nodes are distributed as before.

All graph bounds are unchanged upon replacing $N$ in the cost estimates by $N+s+2$. The additional factor is absorbed for fixed $r$ and growing $k$. Formula (1) still requires multilinearity of the two outputs. Applying this argument recursively to arbitrary Boolean gates would also require controlling the sizes of the multilinear inputs at every step.
