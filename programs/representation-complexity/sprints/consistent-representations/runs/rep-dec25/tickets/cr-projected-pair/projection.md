# A separate summand stays expensive after arbitrary linear projection

COINS · `rep-dec25/cr-projected-pair` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate theorem

## Decision and scope

The obstruction to realizing the summands of [the exact real pairing (19)](../cr-fixed-contrast/pairing.md#an-exact-real-pairing) survives **arbitrary loss of coordinates**. The linear maps can even be specified separately for each coordinate, with unrelated product lists on the two sides. The same graph block without the visible segments admits a projection to the scalar pair $`(1,1)`$. The combined source still has polynomial exact compatible squares. This result therefore restricts a particular method of constructing the output.

Here is a precise statement. Fix integers $b$ tending to infinity and set

```math
n=2^{2b-1},\quad K=\lceil\log_2(n+1)\rceil=2b,\quad
\delta=2^{-32},\quad M=\lfloor n^{1/4}\rfloor,\quad
h=\lfloor(\log_2 n)/4\rfloor .
```

Use the normalized source $Z$ and the **component-degree** truncations $`A_p`$ at `4e603a4985f1aa52eb56efe98ee18d2c50711bac`, recalled in [the segment proof](probe.md). There is a family of full binary trees on $n$ Boolean leaves with nonnegative leaf tables, positive internal tables of ratio at most $`1+\delta`$ including the root, and bond $`O(\sqrt n)`$ with the following property.

For arbitrary finite $J$, let $`a,b'`$ be two vectors of $J$ real functions. Each entry may be any real linear combination of real and imaginary parts of products $`\prod_i A_{p_i}`$ of at most $M$ factors, with $`|p_i|\le1`$. The exponent sum must be $`1/2`$ on side $a$ and $`-1/2`$ on side $`b'`$. Choices may depend on the entire source and must work for all words. Assume $`a^\top b'=1`$ pointwise. Define

```math
C=Z+\lVert a\rVert^2,\qquad
R_{ij}=C b'_i b'_j-b'_i a_j-a_i b'_j .
```

**Theorem.** For some ordered pair and sign, the scalar

```math
(1\pm J R_{ij})(a_i\pm a_j)^2 \qquad (3)
```

requires $`2^{\Omega(\log^2 n)}`$ edges on **every** binary tree, even as an arbitrary signed smooth structured-decomposable scalar output. This applies when each part of (19) is realized separately, including by lists of squares. We do not assume that all $`1\pm J R_{ij}`$ are nonnegative. The conclusion applies in particular to choices for which there are square lists for these factors. [The earlier paired construction](../cr-fixed-contrast/pairing.md#an-exact-real-pairing) supplies admissible pairs for large $n$ since its factor count is logarithmic.

The [supervisor's split test](../../reports/2026-12-26-093558-splits.md) at `cf79596a96f026b0d1ace651298339fd49e3b0ca` used the existence of one long product followed by injectivity. A long product may disappear under projection. Here we suppose **every projected coordinate** has low graph degree at every setting of the segments. This forces an identity for the linear combination defining each coordinate. The identity can be used on the same union of exponent tuples as the unit pairing. We never infer the degree of a projection from its input degree.

## Source and graph response

Take the [bipartite graph block (21)](../cr-fixed-contrast/slice.md#one-common-source) at `b3f74fc58dd0b35a4a27775d97cf63be99beb36a` on $`2^b`$ leaves. We recall the relevant properties. On its two halves of $`2^{b-1}`$ spins use a constant number of perfect matchings whose union has linearly many edges between any two opposite sets of at least a quarter of their half. Parallel pairs count with multiplicity. The permutation argument there gives such a choice. For the spin score $`S=\sum_{ij}\sigma_i\sigma_j`$ the exact normalized block is a positive constant plus a positive multiple of $S$.

In detail, the block has a distinct zero-mean orthonormal Walsh sign for each edge occurrence on a uniform label set of size $`O(2^b)`$. Choose signs with a common first frequency bit one, so the two possible leaf labels can set all signs to the observed spin. At a nonroot join let $`T_v`$ be the mean over graph edges touching its descendants of the product of the corresponding outgoing sign and the sign on the child leading to the unique local endpoint. At the block root average the two child signs multiplied for each edge. Use tables $`1+\delta(1+T_v)/2`$, with uniform hidden averages implemented by constant divisions. Both extrema of each $`T_v`$ are attainable. The extracted scale is one with these divisions. A nonconstant sign term must reach the block root and the chosen root channel must propagate along both paths, by orthogonality. The marked contraction therefore equals

```math
\prod_{v\in V}(1+y_v/2)+
\sum_{e=ij}\sigma_i\sigma_j
\prod_{v\in P_e}\frac{y_v}{2q_v}
\prod_{v\in V\setminus P_e}(1+y_v/2),
```

where $V$ is the set of internal block vertices, $`P_e`$ the internal path through the block root, and $`q_v`$ the number of edge occurrences in the local average. Regularity makes $`q_v`$ depend only on the level. All paths have $`\ell=K-1`$ sites. Two insertions of spin terms already have excessive connected degree through the root. One insertion forbids every additional mark on or adjacent to that path. For $`X=S\prod_{v\in P_e}\delta/(2q_v)`$, independent of the edge used for the scaling, this gives

```math
A_p^{\rm graph}=\alpha(p)+p\,g(p)X,\qquad
\alpha(0)=g(0)=1,\qquad
\deg\alpha,\ \deg(p\,g(p))\le D=(2^b-1)(K-1). \qquad (4)
```

Here $`\alpha`$ is the truncated power of the background product and $g$ is its version outside the closed neighborhood of one path. Those remaining forests are isomorphic. The polynomials in $p$ have the degree bound by the binomial expansion, since each vertex carries at most $`K-1`$ units. No nonvanishing condition on $g$ away from zero will be used.

Adjoin [the visible segments (1)–(2)](probe.md) with parameters

```math
m=2M,\qquad T=2^{2h}-1,\qquad G=MD+T .
```

Use constant-one spacers and trivial bonds outside the specified pieces. Pad with dummy leaves and joins to exactly $n$. This fits for all sufficiently large $b$ since the graph uses $`2^b`$ leaves and the segments with spacers use

```math
O(K(m^2 K^2+G))=
O(n^{1/2}\log^3 n+n^{3/4}\log^2 n)=o(n).
```

The spacers have perturbation zero, so the truncated powers on the two parts multiply exactly. Write $y$ for a **visible setting of the segments** from here on, and $`V_y(P)`$ for their product of responses on an exponent tuple $P$. For concatenation $`P\sqcup Q`$, one has $`V_y(P)V_y(Q)=V_y(P\sqcup Q)`$, with the very same $y$. On each fixed setting the full $Z$ is affine in $X$ with nonzero slope because every exact segment value is positive.

## What coefficient cancellation forces

Use ordered tuples $`P=(p_1,\ldots,p_M)`$ padded with zeros. Write $`e_s(P)`$ for their elementary symmetric functions, including $`e_0=1`$. In a polynomial in the symbols $`e_1,\ldots,e_M`$, call the ordinary total degree the test degree. We will keep track of this degree, since the segment budget is $G$.

We use a form of the [symmetric polynomials theorem, Milne, Theorem 5.30](https://www.jmilne.org/math/CourseNotes/FT400.pdf#page=63). A symmetric polynomial of degree at most $D$ **in each argument** has test degree at most $D$. For a direct proof take the lexicographically leading monomial with exponent vector $`\lambda_1\ge\cdots\ge\lambda_M`$, and subtract the matching multiple of $`\prod_i e_i^{\lambda_i-\lambda_{i+1}}`$ with $`\lambda_{M+1}=0`$. That product has test degree $`\lambda_1\le D`$, has the requisite leading term, and each argument still has degree at most $D$. The finite elimination terminates. If every monomial involved at least $`s+1`$ distinct arguments, each subtracted product contains a factor $`e_k`$ with $`k\gt s`$ and preserves this property.

Define

```math
B(P,X)=\prod_{i=1}^M(\alpha(p_i)+p_i g(p_i)X)
      =\sum_{s=0}^M B_s(P)X^s,\qquad
H(P)=\prod_{i=1}^M g(p_i).
```

All these coefficients, and $H$ itself, have test degree at most $D$. In $`H e_s-B_s`$, for each $s$-element subset $I$, the common factor $`\prod_{i\in I}p_i g(p_i)`$ multiplies

```math
\prod_{i\notin I}g(p_i)-\prod_{i\notin I}\alpha(p_i).
```

The latter difference has zero constant term. Its remaining monomials use at least one index outside $I$. Applying the preceding elimination, with individual degree at most $D$ since $`\deg(p g)\le D`$, gives the triangular relation

```math
H e_s=B_s+\sum_{k=s+1}^{M} c_{sk} e_k,\qquad
\deg_{\rm test} c_{sk}\le D . \qquad (5)
```

Take a projected coordinate on either side. Write it as a complex linear combination $`\sum_P\lambda_P B(P,X)V_y(P)`$. This includes the real projections in the question, because conjugation of $`A_p`$ conjugates $p$ and the exponent totals are real. Define its linear functional $`\mathcal L(f)=\sum_P\lambda_P f(P)`$. The weights and exponents are fixed before choosing $y$.

Suppose this coordinate has degree at most $h$ in $X$ at every setting $y$, allowing zero. Then for each $`s\gt h`$ one has $`\mathcal L(B_s V_y)=0`$ everywhere. Applying (2) as a linear test in $y$ gives

```math
\mathcal L(B_s u)=0
\quad(s\gt h,\ \deg_{\rm test}u\le G).
```

It follows that

```math
\mathcal L(H^M e_s u)=0
\quad(s\gt h,\ \deg_{\rm test}u\le G-(M-1)D). \qquad (6)
```

Indeed, in $`H^M e_s`$ repeatedly use (5) on one factor $H$ and the displayed elementary variable. Each continuation strictly increases the variable index. It must reach a term $`B_k`$ with $`k\ge s`$ after at most $M$ steps, since $`H e_M=B_M`$. If it terminates at step $j$, its multiplier has $`j-1`$ factors $c$ and $`M-j`$ remaining factors $H$. Its test degree is at most $`(M-1)D`$. This clears the factor without any reciprocal, even at a root of $g$.

## One test of the unit pairing

Suppose all coordinates of both vectors have the low-degree property used in (6). Let $`\Phi`$ express the symmetric polynomial

```math
\prod_{\varnothing\ne I\subseteq[2h]}
\left(1-2\sum_{i\in I} z_i\right)
```

in its $2h$ elementary variables. It has test degree at most $T$ by the preceding bound, and $`\Phi(0)=1`$. This is the [split separator](../../reports/2026-12-26-093558-splits.md#interpolation-using-only-visible-inputs) applied to **shortened** tuples. For two actual tuples $`P,Q`$ of length $M$ put

```math
\Psi(P,Q)=\Phi\big(e_1(P\sqcup Q),\ldots,e_{2h}(P\sqcup Q)\big).
```

Since $`e_j(P\sqcup Q)=\sum_{i=0}^j e_i(P)e_{j-i}(Q)`$ with missing indices zero, the test degree of $`\Psi`$ is at most $T$ in each side separately. Set the elementary variables of index above $h$ on each side to zero in this expression, obtaining $`\Psi_{\rm low}`$. On every permitted pair,

```math
\Psi_{\rm low}(P,Q)=0. \qquad (7)
```

To see this, there exist $h$ complex numbers with the specified first $h$ elementary values of $P$. Take the roots with multiplicity of the monic degree-$h$ polynomial with those alternating coefficients. Do the same for $Q$. Their concatenation has exactly the elementary data used in $`\Psi_{\rm low}`$. The first $h$ roots have sum $`e_1(P)=1/2`$, killing one factor. These are auxiliary roots of a polynomial identity. They need not satisfy any node bound. In particular (7) makes no assertion that the true tuples are short.

Fix one graph word, giving $`X=X_0`$. For a coordinate $i$ let $`\mathcal L_i^+,\mathcal L_i^-`$ be its two functionals as above. The identity at this graph word for every $y$ gives

```math
1=\sum_{i=1}^J
(\mathcal L_i^+\otimes\mathcal L_i^-)
\left[B(P,X_0) B(Q,X_0)V_y(P\sqcup Q)\right].
```

Use the single test on $2M$-tuples $U$ given by

```math
F(U)=
\left(\prod_{p\in U}g(p)\right)^M
\Phi(e_1(U),\ldots,e_{2h}(U)).
```

Here the product runs over positions, counting repetitions. Its base before taking the power of exponent $M$ has test degree at most $D$ by the individual degree bound, even on the doubled tuple. Thus $F$ has test degree at most $`MD+T=G`$. The segment lemma applies. The left side gives $`F(0)=1`$, whereas the right becomes

```math
\sum_{i=1}^J
(\mathcal L_i^+\otimes\mathcal L_i^-)
\left[B(P,X_0)B(Q,X_0)H(P)^M H(Q)^M\Psi(P,Q)\right]. \qquad (8)
```

The portion with $`\Psi_{\rm low}`$ vanishes by (7). Every monomial of $`\Psi-\Psi_{\rm low}`$ contains $`e_s`$ with $`s\gt h`$ from at least one side. If it comes from $P$, hold $Q$ fixed. Besides the displayed $`H(P)^M e_s(P)`$, the test degree on $P$ is at most $`D+T=G-(M-1)D`$, **including** the graph evaluation $`B(P,X_0)`$. It vanishes under $`\mathcal L_i^+`$ by (6). Terms with a high variable on the other side vanish the same way under $`\mathcal L_i^-`$. Thus (8) is zero, a contradiction. It was essential that the clearing factor on the two sides was the restriction of one symmetric function of their concatenation.

## From a surviving coordinate to a separate scalar

Fix a visible segment setting witnessing the contradiction. The real graph polynomials in the projected vectors have respective maximum degrees $`q,r`$ with $`h\lt\max(q,r)\le M`$. Both vectors have at least one nonzero component by the unit pairing. We include the [supervisor's degree step](../../reports/2026-12-26-093558-splits.md#turning-the-factor-count-into-a-rank-obstruction) to make the order of choices explicit.

The positive leading sum of squares for $`q\ge1`$, and the affine $Z$ for $`q=0`$, give $`\deg C=\max(1,2q)\gt q`$. Choose $j$ with $`a_j`$ and $`b'_j`$ both nonzero as polynomials, which exists by evaluating at one graph word. Choose $i$ with $`\deg b'_i=r`$. The term $`C b'_i b'_j`$ strictly dominates both subtractions in $`R_{ij}`$. One of the two signs gives $`a_i\pm a_j\ne0`$. For that choice (3) has degree $s$ satisfying

```math
h\lt s\le 6M+1.
```

The lower bound follows from $`\deg C+r\ge\max(q,r)`$ and the nonzero factor $`b'_j`$. This choice precedes the target tree. There is no need for a uniform witness over the different coordinates.

Now choose any target tree for that scalar. Descend by larger active-spin count until the first subtree containing at most two thirds of the active spins. Both sides contain at least a third. The graph half richer in the first side has at least a third of its vertices there, and the opposite half at least a third in the second side. The expansion condition gives $`\Omega(\sqrt n)`$ crossing edges. Greedily discarding edges meeting a selected endpoint or its neighbors yields an induced crossing matching of length $`v=\Omega(\sqrt n)`$ since the degree bound is constant. Pin remaining spins to one, and pin the other inputs to the witnessing setting.

The [Fourier slice argument](../cr-fixed-contrast/slice.md#a-cut-on-every-candidate-tree) now applies. The variable $X$ is a constant plus linear terms plus a sum of matched spin products with nonzero coefficients. In the matrix in Boolean character bases on the two sides, the row and column subsets of size $s$ give a diagonal submatrix. Only the leading power can supply $2s$ different spins, and must choose $s$ distinct matched products. Each diagonal entry is the nonzero leading coefficient times $`s!`$ and the product of those edge weights. Hence the rank is at least

```math
\binom vs\ge(v/s)^s=2^{\Omega(\log^2 n)},
```

using $`s=O(n^{1/4})`$ and $`s=\Omega(\log n)`$. This also justifies reading the surviving formal degree on the Boolean cube. A scalar smooth structured circuit factors across that cut by its entry gates, so its edges plus one bound the rank from above, as in [the explicit cut convention](../cr-growing-bond/exchange.md#cuts-for-separately-redesigned-terms) at `bb504844f4f389c0259e0e1f80998c47338f0705`. An explicit list realizing the separate scalar yields such a circuit by retaining its self-products and summing its outputs, even with shared gates. This charges the output links. Recombining different parts before they become separate scalar outputs lies outside the conclusion.

## A projection that really cancels on a single graph

Remove the visible segments, keeping the graph, the total $n$ by inactive padding and the very same $K$. For the background in (4), the degree $d$ of $`\alpha`$ is the largest total mark sum of any retained configuration on the block. Indeed each configuration contributes a product of binomial polynomials in $p$, with strictly positive leading coefficient. The same description holds for $g$ on the outside vertices. Any retained outside configuration can be extended by putting $`K-1`$ units on one path site, isolated from its support. Therefore $`d\ge\deg g+K-1\gt\deg(p g)`$ for large $b$.

For $`u=1/2`$ or $`-1/2`$, consider $`A_p A_{u-p}`$ on this source. The coefficient of $`p^{2d}`$ is the nonzero constant $`(-1)^d`$ times the square of the leading coefficient of $`\alpha`$. Interpolate this coefficient at $`2d+1`$ distinct real $p$ between zero and $u$ and rescale. Every product is legal, with both exponents of modulus at most one. This gives exactly the constant one on each side by genuine projection. The list of products used is polynomial and each has degree at most two in $S$, hence polynomial edge cost on any tree by expanding spin monomials. With $`J=1`$ the sole potentially nonzero summand is $4Z$. The constant and edge squares of the graph realize it cheaply.

Even **with** the segments, the original scalar $Z$ has polynomial compatible squares. On a segment its exact value is a positive unary product plus a nonnegative correction only at the all-ones word. Its square root is the unary product of roots plus a constant times that indicator. Multiply the segment roots on disjoint scopes into each elementary graph amplitude. For a graph weight $`a_0+cS`$ with $E$ edge occurrences use the constant $`a_0-cE\gt0`$ and $`c(1+\sigma_i\sigma_j)^2/2`$ per occurrence. The constant is positive by evaluating at opposite spins on the two halves. On one tree grouping the separate blocks there are $`O(E+1)`$ amplitudes with $`O(n)`$ edges each, and $`O((E+1)(n^2+1))`$ edges suffice with separate quadratic self-products and final links. See [the sharing convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`. Thus an unrestricted lower bound would contradict a direct construction on this family.

## Verification

[Eliminate.lean](Eliminate.lean) proves the passage from (5) to (6) for arbitrary additive functionals on multivariate polynomials over a field with the stated degree budgets. The proof uses `propext`, `Classical.choice` and `Quot.sound` at trust zero. [eliminate.py](eliminate.py) symbolically checks the triangular coefficients and all cleared identities for tuple sizes two through four with $`\alpha(p)=1+2p+3p^2`$ and $`g(p)=1-p`$, allowing a root on the closed disk. It checks the two-sided separator at $`h=1`$ and verifies the single-graph highest coefficient at both signs on a height-two block. That block has degrees six and twelve before and after doubling. The graph realization, general symmetric elimination, shortened tuple argument, degree-to-rank inference and application of the [probe lemma](probe.md#checks) remain hand arguments. Independent review and priority remain open.

Replay with [the same Lean setup](probe.md#checks) and SymPy 1.14.0.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-projected-pair
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Eliminate.lean")
.research-cache/venv/bin/python -B -Werror "$ticket/eliminate.py"
node graph/github_math.cjs "$ticket/projection.md"
```
