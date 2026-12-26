# Fixed contrast on unrestricted binary trees

COINS · `rep-dec25/cr-fixed-contrast` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate partial result

Consider a full binary tree on $n$ observed bits, with edge dimensions at most $r$. All internal tables, root included, are positive with maximum at most $`1+2^{-24}`$ times their own minimum. Leaf tables are arbitrary nonnegative functions of the incident index and their observed bit. For the contraction $P$ write $`P=LZ`$, where $L$ is a nonnegative product of unary functions and a constant, and $Z$ is strictly positive as defined below. Put $`K=\lceil\log_2(n+1)\rceil+s`$, $`s\ge1`$ integral and $`\eta=2^{-K}`$.

**Claim.** There are strictly positive signed-circuit outputs $`A,B`$ on one common tree of size polynomial in $`n,r,2^s`$ such that all four functions

```math
1\pm\eta^{-1}(Z B^2-1),\qquad
1\pm\eta^{-1}(A B-1) \qquad (6)
```

have exact compatible real square lists of polynomial **total expanded edge size** on that tree. In particular $`P B^2`$ has such a list. Also $`F=\sqrt L\,A`$ is a single amplitude with

```math
(1-5\eta)P(x)\le F(x)^2\le(1+5\eta)P(x) \quad\text{for every word } x . \qquad (7)
```

One may choose inverse polynomial error. Neither the multipliers in (6) nor the error in (7) can be dropped by this argument. No search over input words or restriction to unambiguous outputs appears in the size bound.

## Normalize and introduce marks

For $`n=1`$ take $`L=P`$ and $`Z=A=B=1`$. Otherwise use the tree $G$ of the $`m=n-1`$ internal vertices. Move each observed bit to the adjacent internal vertex. At the leaf for bit $i$, extract the sum of its entries as a function of $`x_i`$. Interpret the normalized entries as a probability on that edge. In case of zero sum, put a fixed probability there. Give all other edges the uniform law. All edge indices are now independent at fixed $x$. Put the product of extracted sums, the dimensions of all uniform internal edges, and all internal minima into $L$. Write the normalized internal tables as $`1+\delta H_v`$ with $`\delta=2^{-24}`$ and $`0\le H_v\le1`$. Define

```math
Z(y,x)={\mathbb E}\prod_{v\in G}(1+y_v H_v),
\qquad Z(x)=Z(\delta\mathbf 1,x).
```

This gives $`P=LZ`$ including every zero leaf slice. The uniform laws add no factor at the root output.

For complex $`|y_v|\le1/16`$, contract towards the root. Normalize every outgoing message by dividing by its mean under its outgoing edge law. Before this division it is $`1+e_i`$ at each parent edge value $i$. Indeed the child messages have mean one independently, with leaves sending one. By induction the two child messages have absolute value at most two, so $`|e_i|\le4/16`$. Its mean $`g_v`$ is in the disk of radius $`1/4`$ about one. The normalized message has modulus at most $`5/3\lt2`$. At the root use a dummy outgoing edge of dimension one. Thus $`Z(y,x)=\prod_v g_v`$ has no zero in the closed polydisk, and $`g_v=1`$ whenever $`y_v=0`$. All denominators stay nonzero in an open neighborhood by compactness.

For real $`|p|\le1`$, define $`Z^p=\prod_v \exp(p\log g_v)`$ using logs near one. This agrees with the positive power at real nonnegative arguments. To estimate a coefficient with marks $`d_v\ge0`$ set all variables outside its support to zero. Only at most $`|d|=\sum_v d_v`$ factors can then differ from one, each bounded by two in modulus. The multivariate Cauchy bound gives

```math
\left| [y^d] Z(y,x)^p\right|\le32^{|d|}. \qquad (8)
```

If only sites in $U$ are active, different connected components of $`G[U]`$ involve disjoint sets of independent edge indices. Hence $Z$ factors over those components and so does its power as a series at zero. The coefficient in (8) is the product of the coefficients on the components of $d$. It uses only strings at marked sites.

## Truncate by component degree

Define $`A_p(y,x)`$ by keeping the constant and exactly the monomials of $`Z^p`$ in which **each** connected component of the positive marks has degree strictly below $K$. Disconnected pieces of arbitrarily high total degree can be retained. Take $`A=A_{1/2}(\delta\mathbf 1,x)`$ and $`B=A_{-1/2}(\delta\mathbf 1,x)`$.

Use the [marked alphabet](local.md#statement) with local strings for positive marks. The coefficient tensor of $`A_p`$ has edge ranks $`2^{O(K)}`$ on $G$. At any edge, split the coefficient matrix into four blocks by whether its endpoints are marked. In each of the three blocks without a crossing component the entries are products of independent side values, including the cutoff. In the fourth block specify the entire connected component through the edge, the degrees on it and its strings. Require the neighbors outside that component to have mark zero. Conditioned on these data the remaining entries again factor across the edge, with one constant for the specified component. For degree $`j\lt K`$ there are at most $`10^{j-1}4^j`$ choices by the walk count in [the coefficient bound](local.md#separate-coefficients-from-evaluation), starting at the fixed endpoint. This proves the rank claim. The exact polynomial $Z$ itself has marked ranks at most $r$, with local tensors chosen from the constant and $`H_v`$ and contracting the indicated leaf laws. This latter option retains all components.

These ranks give signed circuits simultaneously on the balanced hierarchy of [the certificate](local.md#boundary-data). Indeed a piece has at most three exterior edges. Use the column space of its flattening and decompose in products of the child spaces as in [conditional projections](local.md#conditional-projections). Contract the local letters at the singletons with indicators for the observed strings and powers of $`\delta`$. Each piece has polynomially many coordinates and products, each singleton at most two bits, and one may remove the empty scopes in the same way for all outputs. The product with $`\sqrt L`$ just weights the unary entries and applies the constant. This is a size result for real weights, without a bit cost or time guarantee for finding them.

## Zero sum of exponents

Form a product $Q$ of at most four factors, each a truncated $`A_p`$ or the exact $Z$ with exponent one. Suppose the exponents sum to zero. For a nonempty mark vector $d$ the coefficient in $Q$ factors over its connected components. Indeed we may first set all variables outside the support of $d$ to zero in every factor. The cutoff operates separately inside the resulting disjoint components even when a factor's support splits further. If one component has degree below $K$, all splits of its degrees among the factors use only retained monomials there. Its coefficient agrees with that of the untruncated product $`Z^0=1`$, hence vanishes.

The number of splits among at most four factors is at most $`4^{|d|}`$, by assigning labeled units first. Use (8). For $`d\ne0`$ the coefficients of $`E=2^K(Q(\delta\mathbf 1,x)-1)`$, grouped by marks, satisfy

```math
2^K\delta^{|d|}\left| [y^d]Q\right|
\le 2^K(128\delta)^{|d|}\le 2^{-16|d|}
\qquad\text{whenever the coefficient survives}. \qquad (9)
```

The entry for zero marks cancels. The rank bound is still polynomial. Take tensor products of the factor representations and at each vertex sum over splits of that site's mark, keeping the same string wherever that split has positive degree. Subtracting one costs one extra rank. The new mark bound is at most $4K$. Applying [the exact list construction](local.md#exact-lists-and-edge-count) yields $`1\pm E`$. Its edge charge includes all amplitude outputs, quadratic self-products and final links. The construction needs the small-component cancellation in the **product**, even though individual factors can have contributions on many isolated vertices.

Now apply this to $`Q=Z A_{-1/2}^2`$ and $`Q=A_{1/2}A_{-1/2}`$ to get (6). The same bounds hold at every common argument between zero and $`\delta`$. Since the two products stay positive, both polynomial outputs remain positive by continuity from one. Mixing the first plus sign with one in proportions $`\eta,1-\eta`$ and multiplying each amplitude by $`\sqrt L`$ gives the assertion about $`P B^2`$. Finally,

```math
\frac{(1-\eta)^2}{1+\eta}\ \le\space
\frac{A^2}{Z}=\frac{(A B)^2}{Z B^2}
\ \le\ \frac{(1+\eta)^2}{1-\eta}.
```

For $`\eta\le1/4`$ this gives (7) after restoring $L$. This last comparison is a pointwise inequality. The implemented lists are for (6).

## What changed

In [the earlier estimate, (12)](../cr-growing-bond/estimate.md) at `270ddc66b62ac5c1ba2cfe16da944bedee633a18`, reducing the per-vertex directional error to order $`1/n`$ by depth takes logarithmic radius for fixed small positive contrast. In a complete tree this can expose polynomially many leaf bits, hence superpolynomially many possible local strings. For example if the test depth is $`\alpha\log_2 n+O(1)`$ with $`0\lt\alpha\lt1`$, take a subtree of that height. Its leaves alone give $`2^{\Theta(n^\alpha)}`$ strings. Here the number of connected descriptions per edge depends on the number of *participating sites*, with logarithmic cutoff regardless of height. This substitution keeps a single signed approximant cheap on all words. It bypasses the [unambiguous scalar estimate obstacle](../cr-growing-bond/exchange.md) but does not give the exact output previously obtained on the narrower families.

[Molnár, Schuch, Verstraete and Cirac, Theorem 1, (43) and the construction on pp. 7–8](https://arxiv.org/pdf/1406.2973#page=7) use small connected clusters and local tensor indices in approximating Gibbs operators. [Patel and Regts, `3.2](https://arxiv.org/pdf/1607.01167#page=11) use bounded-degree connected enumeration. [Yao, Yin and Zhang, Theorem 3.5](https://arxiv.org/pdf/2201.12772#page=6) study scalar approximation with a zero-free region and coefficient access conditions. The deductions here involve fractional powers of hidden marginals, common-tree size uniformly over input words, and exact signed error lists after cancellation. Priority remains open.

## Verification

[Power.lean](Power.lean) verifies the per-step quotient inequality and the comparison from the two product bounds to relative error. Both use `propext`, `Classical.choice` and `Quot.sound` at trust zero. [power.py](power.py) enumerates the 32 words on a star of four internal vertices with fair binary hidden edges. With $`K=3`$ the binomial convolution retains terms of degree six on three disconnected sites. After exact cancellation there are 3,136 nonconstant coefficients across words for $AB$ and 14,144 for $`ZB^2`$. The component threshold and (1) hold on all these coefficients. Every word has a nonzero relative error for $`A^2`$, the maximum about $`5.55\cdot10^{-23}`$. The check uses rational arithmetic until printing. The analytic bound, series factorization, general rank construction and applicability of the previous lemma remain hand proofs pending review. Replay with [the same Lean setup](local.md#scope-and-replay).

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Power.lean")
python3 -B -Werror "$ticket/power.py"
node graph/github_math.cjs "$ticket/power.md"
```
