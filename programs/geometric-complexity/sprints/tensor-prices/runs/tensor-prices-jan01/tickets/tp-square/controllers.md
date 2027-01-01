# Even the exterior length equations can rule out every plane

SQUARE · [Boolean receiving test](../../../../SPRINT.md#two-independent-receiving-tests) · transfer · 1 January 2027 · candidate

**Claim.** Suppose a strictly positive table $f$ on $n$ bits has a compatible real sum of squares of total cost $S$. There is one such representation of cost polynomial in $`n+S+2`$ with the following property. In **every** partition into at least two nonempty blocks on which $f$ is a product, for **all but at most one block**, no two-dimensional subspace of the joint row span satisfies even the prescribed exterior squared lengths. The partition can be chosen after seeing this vector. The tree is free. The construction uses the given tree except when small factors permit direct tabulation.

This strengthens the [row line obstruction](lines.md) for product partitions. It uses only pointwise norms at ordinary exterior words, without requiring a subspace to satisfy all quadratic relations among rows. It does **not** separate the size classes. In particular the construction needs a first compatible vector to start with in the large factor case.

## The test and the price

For one block $A$ write the product as $`f(a,d)=P(a)D(d)`$ with $d$ the entire exterior. For actual amplitudes $v$ set $`r_a=(v(a,d))_d`$. Use the ordinary Euclidean norm on their joint row space $`R=\mathop{\mathrm{span}}\nolimits\{r_a\}`$. The test seeks $`L\subseteq R`$ of large dimension such that

```math
 \|u_d\|^2=\frac{D(d)}{\sum_e D(e)}\,\|u\|^2
 \quad\text{for all }u\in L,\ d .
 \qquad (1)
```

Every actual row passes individually. Equivalently, the Gram operator of each exterior evaluation on $R$ must compress to a **specified** scalar on $L$. Compare [Li and Poon, Section 1](https://www.theta.ro/jot/archive/2011-066-002/2011-066-002-004.pdf#page=2) on joint higher rank numerical ranges. Here the field is real, the scalars are fixed and the simultaneous operators must arise from an inexpensive representation of a prescribed Boolean table. Rank bounds on each operator separately miss the test. Arbitrary isometries on the output for each exterior word preserve it.

Why ask for (1)? The vector descends to a multilinear map on the block row spans, as in [the earlier argument](lines.md#which-comparison-fails). A norm formula on a product of selected subspaces that **also** remains valid on replacing any of its other inputs by actual rows gives (1) for each selected subspace. Indeed actual row norms are fixed multiples of the corresponding factor square roots. If each selected space has dimension $q$, the formula on synthetic inputs would yield the product of Euclidean squared lengths after a scalar normalization. On $t$ blocks this gives $`2^t`$ orientations, each with cut rank bounded by the output count, on $`2t`$ slots carrying $t$ alphabet-$q$ wires. [G379](probes.md#consequence-for-varying-cuts) would then charge at least $`q^{\sqrt t/2}`$ outputs in the stated large-alphabet range $`2t\le(\log_2 q)^{1/3}`$, conditional on the external preprint. This route cannot force even $`q=2`$ on every cheap witness of a positive product table. Testing (1) alone is only a necessary step for that route. It does not guarantee the formula on synthetic inputs.

## A construction for any chosen factor

Fix **one** factorization $`f(x,b)=F(x)G(b)`$ over complementary sets of bits $X,B$. Assume both are nonempty. Pin $B$ at one fixed word and divide the given amplitude vector by the corresponding $`\sqrt{G}`$ to obtain $w(x)$ with $`\|w(x)\|^2=F(x)`$. Similarly obtain $g(b)$ with $`\|g(b)\|^2=G(b)`$. Keep the tree, replacing each pinned unary table by the constant equal to its pinned value. Absorb the scale into one leaf scope, which occurs once per complete product by smoothness and decomposability. The argument of [the real line theorem](lines.md#proof-of-the-change-of-representation), with the whole of $X$ as row and empty exterior, supplies a vector $`h(x)\in\mathbb R^r`$ of squared norm $F(x)$ on the same tree. Its homogeneous vanishing quadrics cut out exactly the union of the observed real lines. Equivalently, one can use the theorem with the extra bits pinned. No exponential search for zeros or basis is charged in this nonuniform edge model.

Choose symmetric matrices $`Q_1,\ldots,Q_p`$ giving a basis of those quadrics, $`p\le r(r+1)/2`$. Put $`Q_j[u]=u^\top Q_j u`$. We will make the exterior **length** of a contracted vector encode their evaluations as the coefficients of a single polynomial.

Number the bits of $B$ from zero. Set $`s(b)=2^{-\sum_i 2^i b_i}`$, a product of unary factors taking distinct values in $`(0,1]`$. Build a vector $`c(b)`$ with initial entries $`1,s(b),\ldots,s(b)^p`$ and constant squared norm $`p+1`$. For each $`1\le j\le p`$, write $`s(b)^j=\prod_i a_i`$ in those unary factors raised to the power $j$. Append the products $`(\prod_{k\lt i} a_k)\sqrt{1-a_i^2}`$ for all $i$. Their squared sum telescopes to $`1-s(b)^{2j}`$. Each coordinate is a product on any tree.

On $`c\otimes h`$ take the identity Gram matrix with additional symmetric blocks $`\epsilon Q_j/2`$ at positions $`(0,j)`$ and $`(j,0)`$, for $`1\le j\le p`$. Here $0$ denotes the reference entry. Choose $`\epsilon\gt0`$ small enough for positive definiteness, for instance making the perturbation's maximum absolute row sum less than one. Let $`H^\top H`$ be this matrix. Then for arbitrary $u$,

```math
 \|H(c(b)\otimes u)\|^2=(p+1)\|u\|^2+
             \epsilon\sum_{j=1}^p s(b)^j Q_j[u].
 \qquad (2)
```

Use the single vector

```math
 v(x,b)=\frac{H(c(b)\otimes h(x))\otimes g(b)}{\sqrt{p+1}} .
 \qquad (3)
```

For actual $x$ every perturbation vanishes. This proves exact pointwise equality of squared lengths with $f$.

### A single exterior fiber suffices

Take **any** row set of bits $`A\subseteq X`$, and write $`x=(a,y)`$. Allow arbitrary pins in $X$, any nonempty subset of row words and any set of retained exterior words $`(y,b)`$. Form the row span on this restricted table. Suppose that for one $`y=y_*`$ the retained exterior includes at least $`p+1`$ different $B$ words. For this conclusion we require only that on these words the right side of (1) has the form $`\rho G(b)\|u\|^2`$ with $`\rho\gt0`$ fixed. This holds in particular if the restricted table is a product across the row cut. The other exterior equations can all be dropped.

For $`u=\sum_a \lambda_a r_a`$ put $`J u=\sum_a\lambda_a h(a,y_*)`$. This is well-defined and linear. The restriction of $u$ to just one tested exterior word gives $`J u`$ via (3), since $H$ is invertible and $`c(b),g(b)`$ are nonzero. For every $u$ in a subspace passing the test, cancel $`G(b)\gt0`$ in (2) and (3). The polynomial

```math
 (p+1)(\|Ju\|^2-\rho\|u\|^2)+
         \epsilon\sum_{j=1}^p z^j Q_j[Ju]
 \qquad (4)
```

has at least $`p+1`$ distinct roots $`s(b)`$. All coefficients vanish. The constant makes $J$ injective on that subspace. The others put its whole image in a finite union of real lines. Two independent vectors would give an affine pencil meeting each such line at most once. Hence $`\dim L\le1`$. Arbitrary pinning or erasure of $B$ words is harmless while the stated fiber survives. This includes selecting the words after seeing $v$.

### Charge the construction

Put $`T=n+S+2`$. By the [edge counts for the auxiliary list](lines.md#edge-count), $`r=O(T^{15})`$ and each $h$ coordinate can be made in $`O(T^{29})`$ edges using $`R=O(T^3)`$ there. Each $g$ coordinate takes $`O(T^2)`$ even with padding. The number $`d_c=1+p(1+|B|)`$ of entries of $c$ is $`O(T^{31})`$. Form any one product of a coordinate from each of $c,h,g$ by compatible pairing twice in $`O(T^{32})`$ edges. Sum at most $`d_c r`$ of these for one coordinate of (3). With at most $`d_c r(S+1)`$ outputs, separately compiling every self-product at quadratic cost and charging all sum links costs $`O(T^{203})`$ edges. This deliberately loose accounting permits interleaved trees, arbitrary reals and no external randomness. It says nothing about bit complexity, conditioning or approximate identities.

## Simultaneous choice before the partition

Use the unique multilinear expansion on the Boolean cube of $`\log f`$. Join variables occurring together in a monomial with nonzero coefficient and take connected components, including isolated bits. Then $f$ factors over the components by exponentiating the separate pieces. Conversely the logarithm of any positive product is a sum on its blocks. Uniqueness of the expansion shows that no product partition can split a component.

Take a largest component as $B$. If $`X=\varnothing`$ there is no nontrivial product partition. Otherwise use the dimension $p$ for that split above.

* If $`2^{|B|}\ge p+1`$, use (3). In **every** product partition, all blocks except the one containing $B$ see a full $B$ fiber. Equation (4) proves the claim. The stronger restriction statement applies whenever the new row set avoids $B$ and the fiber condition holds. A partition appearing only after pins could split $B$.
* If $`2^{|B|}\lt p+1`$, every component has at most $p$ words. Compute the scalar positive root by tabulating each component's positive root as a sum of word indicators and multiplying on a tree grouping the components. The total cost including the square is $`O((np+n+1)^2)`$. This scalar factors on **every** positive product cut, even a newly appearing one after pins, so every such row span has dimension one.

This argument is unconditional. It costs polynomially in the **given compatible size**, with a uniform exponent. It gives no polynomial bound relative to the monotone source alone in the large component case.

## Why synthetic exterior inputs are a genuine escape

Even this very construction can allow the norm formula on large spaces of formal combinations if no agreement with the observed exterior is imposed. Take two factors and scalar $`g(b)=1`$. Then the two row spans identify with the spans of $h$ and $c$ by invertibility of $H$. To identify the row norms with the input norms up to fixed constants, the perturbations in (2) must cancel on summing over $b$ for every linear combination on the $h$ side. We enforce this explicitly.

In this example replace each power entry $`s^j`$ by $`(s^j-\mu_j)/2`$ where $`\mu_j`$ is its average on $B$. A constant-length list exists at the same polynomial cost. Rotate a pair $`(s^j,-\mu_j)`$ by a fixed orthogonal matrix and scale by $`1/\sqrt 2`$ so the first entry is the desired difference divided by two. Include both entries and the scaled original defects and scalar complement $`\sqrt{1-\mu_j^2}/\sqrt 2`$, giving unit squared length for this list. Couple the reference only to the centered entries. Equation (4) still recovers every $`Q_j`$ from the nonconstant coefficients. The perturbations now sum to zero over $b$ for **every** input on the $h$ side. On the $c$ side the perturbations vanish for every actual $h(x)$ even when the $c$ input is arbitrary. Thus the two joint row norms indeed induce the input norms up to fixed constants.

In the span of the centered lists, the subspace with reference entry zero has dimension at least $p$ if $`2^{|B|}\ge p+1`$, by Vandermonde rank on the reference and centered powers. All perturbations vanish on this subspace tensored with **the whole span of** $h$. Hence the two-factor norm formula holds there after normalization. For instance with $h$ the coordinate indicators of $r$ distinct words one can use $`p=\binom r2`$ cross terms and take $r$ arbitrarily large through powers of two. The table can even be constant. This refutes any automatic inference from a formula on selected synthetic spaces to (1). It does not supply a many-factor formula of small output count.

## Verification

[Lean](Controllers.lean) checks the defect step, interpolation given the degree and exterior equations, injectivity given a faithful energy, and the finite-line pencil contradiction. All four reports use only `propext`, `Classical.choice` and `Quot.sound`. [Rational replay](controllers.py) uses the uncentered Gram with four coordinate rows, six cross terms and eight exterior words. It checks 688 energies, 37 Vandermonde submatrices, 516 cases of cancellation on six independent reference-zero combinations and 86 centered sums on the row side. Six evaluations alone leave a one-dimensional polynomial ambiguity in that example. No sharp threshold for (1) is claimed. The representation, simultaneous choice, centered example and asymptotic bounds are hand proofs. Independent verification and priority are open.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
python3 -B "$ticket/controllers.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Controllers.lean")
node graph/github_math.cjs "$ticket/controllers.md"
```
