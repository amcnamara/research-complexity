# A real representation with only the observed row lines

SQUARE · [transfer](../../../../SPRINT.md#two-independent-receiving-tests) · 1 January 2027 · candidate

**Result.** Given any compatible real sum of squares of a **strictly positive** Boolean table, one can change the vector at polynomial total cost on its own tree so that the following holds simultaneously after arbitrary bit fixings, on **all** bipartitions of the remaining bits in either orientation. The common real zero set of the homogeneous quadrics vanishing on the joint amplitude rows is exactly the union of the lines through those rows. In particular it contains no two-dimensional real linear space. This includes cuts crossing arbitrarily many tree edges. Contracting the new vector with one fixed output projection and rescaling recovers the original vector.

This gives a method obstruction directly in the real model. It says nothing about how to obtain the first representation of an arbitrary monotone source. It addresses a stronger necessary condition one might try to use when converting Boolean observations to a field-price comparison.

## Which comparison fails?

For a vector $v$ and a cut $`A\mid B`$, let

```math
 r_a=(v_j(a,b))_{b,j},\qquad
 \mathcal Z=\{u: Q(u)=0\text{ for every real homogeneous quadratic }Q
                        \text{ with }Q(r_a)=0\text{ for all }a\}.
```

The output index stays with $B$. Squared linear forms already put $`\mathcal Z`$ inside the row span. The definition is invariant under invertible changes of coordinates there, and in particular under output rotations and isometric padding. Rows may equivalently be rescaled by arbitrary nonzero scalars.

Here is the attraction of this test. For $`f(x)=c\prod_{i=1}^t f_i(x_i)`$ with all factors positive, use one real amplitude vector throughout. At block $i$ the squared length of its joint row equals $`c_i f_i(x_i)`$ for a fixed $`c_i\gt0`$ by summing over exterior words. The vector descends to a multilinear map on the block row spans. Indeed any relation among the rows kills every exterior evaluation, so the multilinear map on free word spaces passes to each quotient. On actual row tuples its squared norm is $`c\prod_i(\|r_i\|^2/c_i)`$. This equality extends, one argument at a time, to the product of the $`\mathcal Z_i`$, by homogeneity and the definition. If each contains a $q$-space, use orthonormal coordinates and rescale to get a composition formula for $`\prod_i\|y_i\|^2`$ with the same number of outputs. This is [the simultaneous extension argument](https://github.com/amcnamara/research-complexity/blob/4b9d193cf33ffe3422889ec97237110433dc53f1/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-paired-chain/tree.md#simultaneous-extension-across-independent-blocks) applied to Boolean row sets. That record treated formal real inputs.

In that formula the two copies of each local argument give a pair of slots. Polarize by averaging over all $`2^t`$ swaps within the pairs. The target is the tensor of $t$ independent equality wires of dimension $q$. Each orientation of the output Gram has rank bounded by the number of outputs across its own cut separating all pairs. This contraction pays the actual output index. By [the G379 comparison and ranges](probes.md#consequence-for-varying-cuts), for $`2t\le(\log_2 q)^{1/3}`$ with sufficiently large alphabet, the output count must then be at least $`q^{\sqrt t/2}`$, conditional on that external premise. The construction below forces $`q\le1`$ from this particular extension test, **even if the selected blocks depend on the vector**. No external price premise is used for the construction.

## Proof of the change of representation

Use $z$ for the given $m$ amplitudes on $n$ bits. Let $S$ include all edges of the compiled squares and sum as in [the model](probes.md#model). Without loss of generality first apply one orthogonal change of output basis making **every** $`z_j(x)`$ nonzero. A generic first unit vector avoids the finitely many perpendicular spaces. Equivalently, whenever a coordinate is zero somewhere, rotate its plane with a nonzero coordinate at that word through an angle avoiding the finite set that would lose any current nonzero or fail to gain this one. This terminates, and the product is one fixed real matrix.

For each word we will append a unit vector $`\tau(x)`$ by setting

```math
 v_{j,k}(x)=z_j(x)\,\tau_k(x).
 \qquad (1)
```

This preserves $`\sum_{j,k}v_{j,k}(x)^2=f(x)`$ exactly. The original amplitudes can be recovered from the constant coordinate and inverse output rotation. Each new amplitude is compiled on the given tree by compatible multiplication. We need three properties of the auxiliary vector.

1. Up to a common constant normalization it includes $1$ and each bit sign $`1-2x_i`$.
2. It includes, up to fixed nonzero factors, every $`z_j(x)`$ and $`z_j(x^{(i)})`$, where $`x^{(i)}`$ flips bit $i$.
3. After the bit signs, its coordinates in a fixed order are polynomials of degree at most two in **earlier** coordinates, allowing constants. This concerns coordinate values. The actual structured circuits must be costed separately.

### A normalized list of intermediate values

In fact any polynomial list of signed scalar circuits on the given tree can be exposed this way. Build one vector-valued tree calculation for all requested functions. To see the widths, collect reachable gates at each scope, expanding same-scope linear sums to product gates with two child entries. At the root use the requested linear outputs. Direct sum over the unchanged and each single-flip copy, changing the two leaf entries at the indicated bit. Allow a constant coordinate at every scope. The paired product convention keeps the diagonal gate pairs, so $`m\le S+1`$ and even copying the constituents separately takes $`O((S+1)^2)`$ edges before rotation. Thus all message lengths and $m$ are at most some

```math
 R=O((n+1)(S+1)^2),\qquad R\ge 2 .
```

The list at each internal node has the form $`w=T(u\otimes v')`$ for child messages $u,v'$. Scale each leaf message by a fixed positive constant making both possible lengths at most one. Going upwards, divide each local matrix by at least one and at least its operator norm. All messages retain a known nonzero scaling relative to their original values because both child scalings are common across entries. At the root we recover the desired functions times a known factor. A single leaf can use the requested unary list directly.

At every node make a list $E_w$ of squared length $`1-p^2`$ where $`p=\|w\|^2`$. Use the unary defect root at a leaf. At a join write $`a=\|u\|^2`$, $`b=\|v'\|^2`$, choose $`L^\top L=I-T^\top T`$ with at most $`R^2`$ rows, put $`l=L(u\otimes v')`$ and concatenate $`d=(u\otimes v',w)`$. Set

```math
 E_w=(E_u,\ a E_{v'},\ l\otimes d),\qquad
 \|E_w\|^2=(1-a^2)+a^2(1-b^2)+(ab-p)(ab+p)=1-p^2.
 \qquad (2)
```

This is [the earlier fourth-power construction, equation (2)](https://github.com/amcnamara/research-complexity/blob/0314ffca1c88029f2c2bc79f733201fbd62f1ee6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond/fourth.md#one-scalar-multiplier-for-every-inherited-list). Now expose **both** lists at **every** node, padded to the full scope by ones,

```math
 (w\otimes w,E_w),\qquad
 (w,(1-p)/\sqrt2,E_w/\sqrt2).
 \qquad (3)
```

Each has squared length one since $`p+(1-p)^2/2+(1-p^2)/2=1`$. Concatenate these lists with $1$ and the bit signs, then divide by the known constant length. Call the unnormalized list $U$ with reference entry $`U_0=1`$.

For property 3, the leaf lists are affine in the bit signs. At a join expose $w$ first and its pairs second. The scalar $a$ is a linear combination of exposed child pairs. The inherited lists in (2) therefore require at most quadratic expressions. A product $`l_i d_j`$ is a linear combination of $`(u_s u_t)(v'_h v'_k)`$, quadratic in **already exposed pairs**. This is why we included those pairs. All duplicated and scaled coordinates have linear definitions.

### Edge count

The list $E_w$ has $`O(nR^4)`$ entries by (2), since each vertex contributes at most $`R^2(R^2+R)`$ new coordinates. Over all nodes there are $`O(n^2 R^4)`$ auxiliary coordinates. For any one coordinate carry the constant, ordinary messages and pair messages at each scope, and one extra slot for the desired inherited defect above its origin. The join uses at most $`O(R^6)`$ edges by dense expansion in the two child lists of order $`R^2`$ each. At ancestors multiply the defect by the sibling constant or its sum of diagonal pairs. Thus no join needs a product of overlapping scopes. This realizes an individual auxiliary coordinate in $`O(nR^6)`$ edges, and a $z$ coordinate in $`O(nR^3)`$.

Multiply compatible circuits in (1) at cost $`O(n^2 R^9)`$ per amplitude by pairing gates. Charge another quadratic bound per self-product, then all $`O(m n^2 R^4)`$ links. A loose total is $`O(m n^6 R^{22})`$, even with separate copies. The construction uses arbitrary real coefficients. No bound on finding a minimal representation or on parameter bits is asserted.

### Reading any cut from homogeneous quadrics

Fix any pins and cut. Suppress the global normalization. Use $i$ to label a pair $`(b,j)`$ of an exterior word and an original output. A row is a list of blocks $`z_j(a,b)U(a,b)`$. Take any nonzero point of $`\mathcal Z`$ with blocks $`W_i`$ and reference entries $`h_i=W_{i,0}`$.

* The equation $`\|W_i\|^2=\|U\|^2 h_i^2`$ has constant coefficient $`\|U\|^2`$. Over the reals it kills a block whenever $`h_i=0`$. In any remaining block divide by $`h_i`$. Each bit-sign square equals one and the pinned and exterior signs are prescribed. Cross-multiplying any row-bit coordinate by the other block's reference in both orders shows that all nonzero blocks recover the **same** row word $a$.
* Homogenize each defining relation of property 3 to degree two with the block's reference. It holds on all actual rows. Induction in the specified order gives $`W_i=h_i U(a,b)`$ for every nonzero block and hence also for zero blocks.
* Join two indices $`i=(b,j)`$, $`k=(b',j')`$ when the exterior words agree or differ in one bit. This graph is connected. Write $`z_i=z_j(a,b)`$. For each adjacent pair property 2 gives linear functionals of $`W_i`$ reading $`h_i z_k`$ and $`h_i z_i`$. The following equation is therefore homogeneous quadratic in the proposed point and holds on all actual rows.

```math
 (h_i z_k)\,h_i=(h_i z_i)\,h_k .
 \qquad (4)
```

Starting from a nonzero block, every neighbor must be nonzero with $`h_k/z_k=h_i/z_i`$. Connectivity gives one common scalar. The point is a multiple of the recovered actual row. Conversely every such multiple satisfies all the homogeneous quadrics. This proves equality of the cones. A plane cannot lie in a finite union of real lines. The proof works anew after each fixing, including when only one exterior word remains.

Positive lengths matter in (4). With zeros the same construction still gives agreement of the bits and forces the ratios on any connected component of positive completions containing a nonzero block. A missing completion need not transmit a ratio. If the recovered word has no positive completion, even an equation comparing every pair of completions this way is vacuous. The proof also uses the real field in killing a zero-reference block.

## Why encoding just the bits can fail badly

Take $q$ exterior choices labeled $`j=0,\ldots,q-1`$, encoded by bits for $q$ a power of two. Use one amplitude on $N$ row bits

```math
 z(x,j)=b_j^{|x|},\qquad b_j=2^{2^j}.
```

The source $`z^2`$ and the amplitude have nonnegative structured size $`O(q(N+\log q))`$ by summing the products with the exterior indicators. The unordered pair products $`b_j b_k`$ are distinct by binary expansion, including doubles. In place of (3) append all parity signs on sets of size at most $s$ with a common normalization. Write this list as $`P(x)`$. Put $`M=q(q+1)/2`$ and take $`N\ge (M-1)(2s+1)+2s`$. Then $`\mathcal Z`$ contains $`\{v\otimes P(x):v\in\mathbb R^q\}`$ for **each** $x$.

Indeed any vanishing quadric expands on the rows as

```math
 \sum_{j\le k} (b_j b_k)^{|x|} p_{jk}(x)=0
```

with each multilinear $`p_{jk}`$ of degree at most $`2s`$. Fix a target pair with product $b$. Reserve any $`2s`$ coordinates. For every other base $c$ select disjoint sets of $`2s+1`$ nonreserved coordinates and contract each coordinate in its set with $`(-c,1)`$. This kills the $c$ term because each monomial leaves at least one of those coordinates unused. On the target term, values of the remaining nonreserved bits may be fixed to zero. Divide out $`b^{|x_{\rm reserved}|}`$ on the retained coordinates. Every coefficient of degree $`2s`$ supported there survives multiplied by a nonzero product of $`b-c`$ factors, since a term using that many retained bits contains no other bit. This kills the top degree on every such subset. Descend in degree, choosing the reserved set to contain each monomial in turn. Thus $`p_{jk}=0`$ separately for each pair. The same quadric vanishes after replacing the weights by arbitrary $`v_j`$. The full list (3) instead gives only lines. For fixed $s$ both descriptions have polynomial cost in $N$.

## Scope and checks

The theorem defeats a requirement that a high-dimensional subspace be present in the common zero set of **all** row quadrics for **every** inexpensive real solution. A proof could select a different solution, undo redundant channels, or extend only the particular norm identities it needs. The fixed reference channel in this construction makes the first two possibilities especially important. Nothing here bounds the largest subspace admitted by that smaller set of identities. Moving cuts alone does not fix the loss. This does not decide Question 1 or imply a bound in geometry.

[Lean](Lines.lean) checks the two energy identities, the real zero-reference step, common bit labels, a homogeneous product step and the propagation in (4) given reachability. All five trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact replay](lines.py) uses four bits, two product outputs with one-bit flips and scalar contractive joins. It checks 1,045 unnormalized coordinates per word, 1,040 assignments of roles and values, 9,024 adjacent comparisons with one changed-reference control each, and column rank 111 modulo 1009 in the parity control at $`N=8,q=2,s=1`$ with bases rescaled to one and two. These are checks of the formulas. The cone equality, cost, normalization construction and parity argument rely on the hand proof. Independent verification and priority remain open.

```sh
ticket=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-square
python3 -B "$ticket/lines.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Lines.lean")
node graph/github_math.cjs "$ticket/lines.md"
```
