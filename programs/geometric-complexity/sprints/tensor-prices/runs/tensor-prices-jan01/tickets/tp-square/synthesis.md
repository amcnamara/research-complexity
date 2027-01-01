# One real vector defeats both row extensions and avoids the polynomial zeros

SQUARE · [Boolean receiving test](../../../../SPRINT.md#two-independent-receiving-tests) · transfer · 1 January 2027 · candidate

**Result.** Fix a strictly positive Boolean table $f$, any compatible real solution of size $S$ on any tree, and an integer $`D\ge1`$. There is an output count $M$ bounded by a fixed polynomial in $`T=n+S+D+2`$, chosen before the tests. For any finite list of polynomials in those $M$ amplitudes, each monomial reading at most $D$ different Boolean words, there is **one real vector** on the given tree with polynomial total edge cost, squared lengths exactly $f$, and all three properties below.

1. On **every** bit cut after any pins the common real zero set of the homogeneous quadrics through its joint rows is just the union of the observed lines, in the terminology of [the first real obstruction](lines.md).
2. For **every** partition into at least two blocks on which $f$ is a product, **all but at most one block** have no plane in their joint row span satisfying even the exterior length equations [(1)](controllers.md#the-test-and-the-price).
3. Every listed polynomial nonzero somewhere on unrestricted real vectors of these lengths is nonzero on this very vector. In particular every supported matching minor through order $D$ in every joint flattening can be required to be nonzero, [including after pins](rotations.md).

The polynomial bound is independent of the list length and degrees. The quantifier in part 3 is a single vector for any given finite list. It cannot hold with one fixed vector chosen before arbitrary tests with real coefficients. The operations all take place on this one vector. In particular the partition need not be specified in advance. No assumption about the relationship between a cut and a tree edge enters these three conclusions.

The difficulty in combining the results is that an arbitrarily small perturbation of a vector can **increase** its row span. The obstruction on the old span then says nothing about the extra directions. We construct a fixed, possibly larger space of coefficients on which a plane is already impossible. All added rotations act through this space.

## 1. Exposing the factors of the rotations

We choose a whole factor $B$ of $f$ below, with complementary bits $X$. Write $`f(x,b)=F(x)G(b)`$. By pinning as in [the construction for one factor](controllers.md#a-construction-for-any-chosen-factor), take $`w(x),g(b)`$ with squared norms $`F,G`$ and at most $`S+1`$ outputs each. If $X$ is empty take $`w=1`$. Use $`w\otimes g`$ as the starting real vector for [the rotation family](rotations.md), padded to $`m=\max\{(S+1)^2,2D+2\}`$. Denote an arbitrary member of that family by $Z$. After diagonalizing its eight variable layers each entry is a linear combination of terms

```math
 w_j(x)\,\phi(x)\,g_k(b)\,\psi(b),
 \qquad (1)
```

where the two scalar multipliers $`\phi,\psi`$ are products of complex unary factors on their respective sets of bits. Use real and imaginary parts of each multiplier. There are $`O(m^{10})`$ terms over all entries. This separation holds on the chosen cut even for an interleaved tree.

Apply [the normalized list construction](lines.md#a-normalized-list-of-intermediate-values) to $w$, including all the $X$ multipliers as extra signed computations. This gives $`h(x)\in\mathbb R^r`$ of squared norm $`F(x)`$ with the line property in part 1. The reference and gate entries of its tag expose by fixed linear maps both $w$ and each $`w_j\phi`$ in real coordinates. Any initial output rotation can be undone in those maps. On $B$ we will similarly use a vector $`k(b)`$ with squared norm $`G(b)`$ exposing every $`g_j\psi`$. In the short case we can instead use $`k(b)=\sqrt{G(b)}\,e_b`$ in the word basis, which exposes **every** function of $b$ since $G$ is positive. In both cases $Z$ is a fixed linear image of

```math
 U(x,b)=h(x)\otimes k(b).
 \qquad (2)
```

Here and below linear maps on output coordinates are common to all words.

**Why (2) keeps part 1.** For a product of two such features on disjoint bits, joint rows on any cut are the tensors of the two separate joint rows, up to one permutation. This holds afresh after pins. The indicator feature on $B$ has independent joint rows on each cut, by disjoint nonempty supports. In coordinates on their span the pairwise cross monomials vanish and force the union of the coordinate lines. In general every two-by-two minor of the reshaping into the two factors is a vanishing quadric. A nonzero point of the common zero set is therefore a simple tensor. Contract with a functional nonzero on the second factor and pull back any vanishing quadric of the first factor. The first factor must lie on an observed line. Exchange sides and conclude that the point lies on a joint observed line. This works because all pairs of factor words occur. The line property also survives an injective output map. Squared linear equations force membership in the image and a left inverse pulls back all the old quadrics. These arguments apply even to one-dimensional factors.

## 2. Choosing the exterior bits

Let $`Q_1,\ldots,Q_p`$ be symmetric matrices representing a basis of the quadrics vanishing on the full vectors $`h(x)`$, with $`Q_j[u]=u^\top Q_j u`$. Their common real zero set is a finite union of lines by part 1 with empty exterior on $X$. Use a fixed integer polynomial bound $`P(T)\ge p`$ uniform in the factor split and rotation parameters, justified in Section 5. Set

```math
 L=\max\{1,\lceil\log_2(P(T)+1)\rceil\},\qquad K=4L .
```

Take the multiplicative components of the positive table as given by [the multilinear expansion of its logarithm](controllers.md#simultaneous-choice-before-the-partition). Every product block is a union of components.

* If one component contains at least $K$ bits, take that component for $B$.
* Otherwise if $`n\ge K`$, accumulate components until $`K\le |B|\lt 2K`$. This is the short case.
* If $`n\lt K`$ take all bits for $B$ and use the short case with $`h=1`$, $`p=0`$ and Fourier level one below.

If a single component contains all bits, part 2 is vacuous. The entire construction still allows parts 1 and 3.

## 3. A fixed space with no plane

In each case we build a vector $V$ with the required lengths, an injective linear image of (2). We will finally use the concatenation

```math
 V_\theta=(\cos\theta\,V,\ \sin\theta\, Z,\ 0)
 \qquad (3)
```

followed by a constant orthogonal matrix. For all sufficiently small $`|\theta|`$ this is still an injective linear image of (2). More importantly the exterior test fails on the relevant blocks for all such angles.

### One large component

Use the auxiliary product list $`c(b)`$ and matrix $H$ from [the exterior norm encoding](controllers.md#a-construction-for-any-chosen-factor). Construct $k$ from $g$ by the normalized list construction with both the $B$ multipliers and the entries of $c$ exposed, so $`c\otimes g`$ is a linear image of $k$. Take

```math
 V(x,b)=\frac1{\sqrt2}\left(U(x,b),\space
       \frac{H(c(b)\otimes h(x))\otimes g(b)}{\sqrt{p+1}}\right).
 \qquad (4)
```

For a product block avoiding $B$, fix the remaining exterior bits in $X$. A combination of joint rows then gives $`u=\sum_a\lambda_a h(a,y)`$ at this fixed exterior $y$. Use the whole space $`\mathbb R^r`$ for $u$. At angle zero the squared output length divided by $`G(b)`$ is

```math
 \|u\|^2+\frac{\epsilon}{2(p+1)}\sum_{j=1}^p s(b)^j Q_j[u] .
```

Requiring constancy over $b$ forces every $`Q_j[u]=0`$ by interpolation on $`p+1`$ words. There are enough words by choice of $K$. Thus no plane even in the full ambient coefficient space has constant normalized lengths. At the fixed exterior any element of the joint row span determines its $u$ uniquely since (4) contains the unchanged feature and $`k(b)\ne0`$. This remains true in (3) for small angles. The additional $Z$ portion at each $b$ is linear in the same $u$ by (1) and (2).

### Short set, possibly split between row and exterior

Write $`N=2^{|B|}`$, use the indicator feature $k$, and let $l$ equal $L$ for $`n\ge K`$ or one for $`n\lt K`$. Use every set $`C\subseteq B`$ of cardinality $l$. Give the sets distinct real numbers $`t_C`$ and let $`\chi_C(b)=(-1)^{\sum_{i\in C}b_i}`$. On the space indexed by words of $B$ with payload dimension $r$ per word, define a symmetric block matrix

```math
 \Delta_{bb'}=\sum_{|C|=l}
 \frac{\chi_C(b)+\chi_C(b')}{2}
 \left((1-\delta_{bb'}) I_r + \sum_{j=1}^p t_C^j Q_j\right).
 \qquad (5)
```

Use $`V=H_0 U`$, reordering the factors when necessary, with $`H_0^\top H_0=I+\epsilon\Delta`$ positive definite by sufficiently small $`\epsilon\gt0`$. This is injective. On actual words the perturbation contributes zero because the identity difference vanishes on diagonal blocks and all $`Q_j[h(x)]`$ vanish.

For a product block $A$ let $`J=B\cap A`$ and $`E=B\setminus J`$. In the ordinary short case require $`|E|\ge 2L`$, which fails for at most one block of any product partition since $`|B|\ge4L`$. In the tiny case require just $`|E|\ge1`$, true for every proper block. Write $`b=(\gamma,\eta)`$ on $`J,E`$. The product hypothesis implies $`G(b)=G_J(\gamma)G_E(\eta)`$, seen by fixing all bits in $X$. Fix the exterior $y$ in $X$. For a joint row combination with coefficients $`\lambda_{a,\gamma}`$, form

```math
 u_\gamma=\sqrt{G_J(\gamma)}\sum_a\lambda_{a,\gamma}h(a,y),
 \qquad u_*=\sum_\gamma u_\gamma .
```

After dividing out $`\sqrt{G_E(\eta)}`$ the input to $`H_0`$ at $`(y,\eta)`$ is $`\sum_\gamma e_{(\gamma,\eta)}\otimes u_\gamma`$. In particular this tuple is determined by any one such exterior restriction. Again the $Z$ portion of (3) depends linearly on the very same tuple. Allow all tuples in $`(\mathbb R^r)^{2^{|J|}}`$.

Suppose the squared length after that division is constant on $E$ at angle zero. For each $`C\subseteq E`$ with $`|C|=l`$ take its normalized Walsh coefficient on $E$. The identity contributes zero. In (5) any different $l$-set misses an exterior bit of $C$. Flipping that bit cancels its contribution. Only $C$ itself remains. After dividing by $`\epsilon`$ the answer must be

```math
 0=\|u_*\|^2-\sum_\gamma\|u_\gamma\|^2
                  +\sum_{j=1}^p t_C^j Q_j[u_*] .
 \qquad (6)
```

Indeed the shared block sums over **all** pairs of row labels, while the Kronecker delta subtracts only the diagonal pairs. At least $`\binom{2L}{L}\ge 2^L\ge p+1`$ choices of $C$ are available in the ordinary case, by choosing one bit from each of $L$ pairs. In the tiny case $`p=0`$ and one choice suffices. Interpolate (6). The constant coefficient says aggregation preserves squared length on the tuple. In particular on a subspace of such tuples aggregation is injective. The other coefficients force the image into the finite union of observed lines of $h$. Again no plane works in the fixed ambient tuple space.

### Why perturbation is safe

For either construction look at the requirement that the normalized exterior squared lengths be equal for **every** vector of a plane in the indicated ambient space. On an orthonormal pair it suffices to check each member and their sum by polarization. These are closed conditions jointly in the pair and $`\theta`$. The set of orthonormal pairs is compact. A sequence of good planes at angles tending to zero would give a good plane at zero, a contradiction. Finitely many choices of the cut and fixed exterior allow a common neighborhood.

Finally (1) of [the exterior test](controllers.md#the-test-and-the-price) requires precisely such constancy on the chosen fiber, with a strictly positive multiple of the squared joint row norm. Hence the linear restriction to the ambient tuple is injective on any passing subspace. A passing plane of joint rows would give a forbidden plane there. This proves part 2 near zero. Merely asserting upper semicontinuity for row spans of varying dimension would not justify this step.

## 4. Simultaneous choice of angles and outputs

Take $M$ large enough for (3), using a uniform polynomial upper bound, and reserve a fixed segment of $m$ coordinates for $Z$. Pad $V$ to the same upper bound in all cases, so these positions are independent of the eventual feature dimensions. To justify part 3 first choose a single final special orthogonal matrix $O$ in dimension $M$ so that at $`\theta=\pi/2`$ every active test remains active as a test of unrestricted $Z$ in dimension $m$ in (3).

For one test, change at most $D$ words of the base $`\sqrt{f(x)}\,e_1`$ in dimension $M$ to achieve nonzero value by [the sparse change argument](probes.md#a-sparse-change-suffices-for-a-single-test). This is only an unrestricted base used to choose a subspace. The resulting table spans at most $`D+1\le m`$ dimensions. Rotate a coordinate subspace of dimension $m$ to contain it. Thus the desired nonzero value is achieved for this test with one choice of $O$ and a particular unrestricted table in dimension $m$. Keep that test table fixed separately for each test. The [rational parametrization by reflection pairs](rotations.md#the-real-family-and-its-cost) makes each evaluation a nonzero rational function of the same free parameters for $O$. Choose them simultaneously off the finitely many zero sets. Substitution of the fixed output map is wordwise linear, so the word bound per monomial is unchanged.

Now use [the real rotation theorem](rotations.md) to choose a **single** $Z$ making all these restricted tests nonzero. With this choice fixed, construct the features and $V$ as above. The split, dimension budgets and final $O$ were independent of this choice. At $`\theta=\pi/2`$ the result $`O V_\theta`$ passes the nonvanishing tests. Each evaluation is polynomial in the sine and cosine and thus can be kept nonzero simultaneously at arbitrarily small positive angles. For instance use the rational half-angle parameter and avoid finitely many roots. Near zero parts 1 and 2 hold, and applying $O$ preserves them. This proves all claims for one vector.

## 5. Resource order and scope

Here are loose bounds to make the choice of parameters explicit. All constructions are nonuniform and use arbitrary real scalars. The proof does not charge discovering coefficients or bound their precision.

* $`m=O(T^2)`$. Each extra unary product multiplier in (1) uses two real message coordinates on the relevant tree for the complex product. The width of the combined list on $X$, including the earlier messages and flips, is at most $`O(T^{22})`$ even by direct copying. By [the list count](lines.md#edge-count), $`r=O(T^{91})`$, so one may take $P$ a sufficiently large constant times $`T^{182}`$. This bound precedes the choice of $B$. The number of extra product multipliers in (1) does not depend on $`2^{|B|}`$.
* In the short case $`N\le 2^{8L}`$ is polynomial in $T$. All $N$ indicator channels cost $`O(nN)`$ edges. In the large case the extra $`1+p(1+|B|)`$ entries of $c$ are each unary products. Adding them on $B$ gives width $`O(T^{184})`$, and $`O(T^{739})`$ coordinates for $k$. No new quadrics on $k$ are needed to set $P$. Both cases give polynomially many coordinates for $U$ and $V$ and hence a polynomial bound for $M$ before seeing the tests.
* A tag coordinate at width $R$ needs $`O(n R^6)`$ edges. Pair with a base amplitude on the same tree at product cost as in [the tag proof](lines.md#edge-count). To form a product of two feature functions on disjoint bit sets, extend each to the given full tree by constant leaves and multiply compatibly. A restricted tree is obtained by suppressing unary nodes, which can be restored with sibling ones. All maps on outputs are ordinary dense sums of polynomial dimensions. For example if $C$ bounds the cost per coordinate of $U$ and $a$ is its dimension, expressing each final channel directly from $U$ and compiling its self-product costs $`O(M(a+1)^2(C+1)^2)`$ in total including output links. These are edge bounds on the given tree including its interleavings. No solver or efficient search for these maps is asserted.

**Boundary.** The theorem is conditional on having a first compatible real representation. It shows that a method demanding one of these row extensions, even after a search over product partitions, misses an entire class of polynomial-cost redesigns. Passing finite algebraic nonzero tests of the stated kind at the same time does not restore the extension. This does not rule out selecting a different representation, requiring agreement only on synthetic exterior vectors, or using a different charged operation. [The centered example](controllers.md#why-synthetic-exterior-inputs-are-a-genuine-escape) demonstrates the second distinction. No lower bound on the optimum cost follows here.

## Checks

[Lean](Synthesis.lean) checks recovery from vanishing minors at a nonzero entry, the sign cancellation under a flip, block aggregation for scalar coordinates and openness of absence of witnesses for continuous equations on a fixed compact space. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact integer replay](walsh.py) takes six bits, degree two and payload rows the two coordinate vectors. It checks the matrix identities before applying them to a tuple, using 64 labels, 15 parity sets, 694 assignments of row bits, free exterior bits and pins with at least three free exterior bits, and 16,575 surviving block coefficients. The identity scale 8611 makes the perturbed matrix strictly diagonally dominant. The replay includes extra pins as a cancellation check. The theorem in part 2 asserts the original product partitions. It does not assert coverage after arbitrary pins. The synthesis and bounds are hand arguments. Independent review and priority are open.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
python3 -B "$ticket/walsh.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Synthesis.lean")
node graph/github_math.cjs "$ticket/synthesis.md"
```
