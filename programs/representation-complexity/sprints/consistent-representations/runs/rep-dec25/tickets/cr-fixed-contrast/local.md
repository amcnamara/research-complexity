# A square certificate for small connected contributions

COINS · `rep-dec25/cr-fixed-contrast` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate lemma

The calculation below sums terms on arbitrary unions of connected sets in a degree-three tree. It gives an exact polynomial list even if the dependence on observed bits extends to the entire tree. The threshold applies to the **total degree in each component**. There is no threshold on the number of components, nor a requirement that a metric ball contain few leaves.

## Statement

Let $G$ be a tree of maximum degree three with $`m\ge1`$ vertices. Place zero, one or two distinct observed Boolean inputs at each vertex, $`n\ge1`$ in total. Write $`x_v`$ for the local string. At $v$ allow a mark $`d_v\in\{0,\ldots,D\}`$. For a mark vector $d$, let $`|d|=\sum_v d_v`$. Call the components of the subgraph induced by $`d_v\gt0`$ the components of $d$. Each has degree equal to the sum of its marks.

Fix $`K\ge\lceil\log_2(m+1)\rceil`$. Consider a function

```math
E(x)=\sum_{d\ne0} e_d((x_v)_{d_v\gt0}),\qquad
|e_d|\le 2^{-12|d|}. \qquad (1)
```

Assume $`e_d=0`$ unless **every** component has degree at least $K$. Use one alphabet per vertex, consisting of the symbol zero and the symbols $`(d_v,b)`$ for $`d_v\gt0`$ and every local string $b$. The coefficient tensor has entry $`e_d`$ on the indicated strings, with the all-zero entry set to zero. Suppose its matrix ranks across the edges of $G$ are at most $r$. A network of that bond with this vertex alphabet suffices.

**Claim.** Both $`1+E`$ and $`1-E`$ are pointwise sums of compatible real squares with total expanded edges polynomial in $`m,D,K,r`$. The tree for both lists depends only on $G$ and the placement of inputs. In particular we can use one tree for many applications with different coefficient tensors.

## Separate coefficients from evaluation

Put $`t=1/16`$ and $`h=1/2`$. Let $A$ be the coefficient tensor divided entrywise by $`t^{|d|}`$, preserving the ranks by local scalings. At each vertex use a query vector $`b_v`$ equal to one at zero and to $`t^{d_v}`$ times the indicator of the specified string at every other symbol. Then $`E=\langle A,\bigotimes_v b_v\rangle`$. Raw query norms can grow exponentially in the product. We use only the portions compatible with the component constraint.

The number of single components of degree $j$ including mark choices is at most $`m\,10^{j-1}`$. For a set of $s$ vertices choose a start and a depth-first traversal of its induced tree. At most $`3^{2(s-1)}`$ walks per start and $`\binom{j-1}{s-1}`$ assignments of positive marks suffice. Sum over $s$. Multiple components can be bounded by ordered lists of such choices, even allowing intersections in the count. Thus, since there are at most $`4^{|d|}`$ local string choices,

```math
\lVert A\rVert_F^2
\le \sum_{q\ge1}\left(m\sum_{j\ge K}10^{j-1}4^j 2^{-16j}\right)^q
\lt 1/4. \qquad (2)
```

For example the inner expression is at most $`2m\,2^{-10K}`$ using $`40\lt64`$.

## Boundary data

Use the [matching contraction](../cr-branch/branch.md#balance-before-increasing-powers) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a`. Recall the argument. In a current tree on $`s\ge3`$ vertices with $a$ trivalent vertices there are $`a+2`$ leaf edges. The $`s-2a-2`$ bivalent vertices lie on at most $`2a+1`$ chains after suppression. Thus at least $`s-4a-3`$ edges join bivalent vertices. Adding the leaf edges gives at least $`s-3a-1`$ eligible edges **in total**. The larger of this bound and $`a+2`$ is at least $`s/4`$. A maximal matching covers all available edges by incidence, at most five per matched edge. Simultaneous contraction reduces the count by at least $`s/20`$, with each new cluster incident to at most two remaining edges. Merge the last two directly. This gives a binary hierarchy of height $`O(\log(m+1))`$ with connected pieces having at most three outgoing edges including the initial singletons. Each split merges across one edge.

In a piece record which outgoing edges touch a marked vertex on the inside, and which of these contacts belong to the same component inside the piece. This is the **type** $g$, from a bounded set. These touching components are open. Others are closed. For the **state** $`\sigma`$ also record each open component degree capped at $K$. Write $`s(\sigma)`$ for the sum of these caps. Reject a component of degree below $K$ only when it closes. Every globally eligible configuration survives. At a merge connect the two inside endpoints if both are marked and remove the joined edge from the contacts. Capped addition gives the exact new states. The new type and number $c$ of newly closed components depend on the child types alone before rejection. If child states $`\lambda,\mu`$ give an allowed parent $`\sigma`$, then

```math
s(\lambda)+s(\mu)-s(\sigma)\ \ge\ cK. \qquad (3)
```

Indeed caps add subadditively for every open component, and the child caps contributing to each successful closure sum to at least $K$. In particular this handles joining a marked side to an unmarked side.

For each piece and type define a weight $`W_g`$ using **all** marks, ignoring the degree constraint for closures. A configuration contributes
$`\prod_v(t/h)^{2d_v}`$ times $`h^{2K}`$ per closed component. Local strings are omitted. Use just the vertices of that piece. At a singleton this is a finite sum. At a merge it is

```math
W_g=\sum_{(a,b)\to g}h^{2K c(a,b)}W_a W_b . \qquad (4)
```

Only types of positive weight need be kept. The root has just the empty type. Counting as in (2) with the empty configuration now included gives

```math
W_{\rm root}\le\sum_{q\ge0}
\left(m h^{2K}\sum_{j\ge1}10^{j-1}(t/h)^{2j}\right)^q\lt 2,
```

since the inner expression equals $`m4^{-K}/54`$. The main benefit of (4) is that **only a constant number of child types are tried at each level**. The degrees within a type will be ordinary coordinates of a norm.

## Conditional projections

At each piece take the column space of the flattening of $A$ with that piece as rows. Its dimension is at most $`\max(1,r)^3`$. Indeed the complement separates into at most three exterior trees. On each exterior tree the tensor is fixed by the projection onto the corresponding column space of dimension at most $r$. The three disjoint projections commute. At the root take just $A$ itself as the single row vector to contract with, scaled by $`\sqrt{W_{\rm root}}`$, of norm at most one by (2).

Below the root restrict the column space separately to each allowed state by zeroing coordinates outside that state. Take an orthonormal basis of each resulting image. They have disjoint supports across states. Each parent basis vector is in the span of the products of the two child bases for all child state pairs producing the parent state. Before restriction this is containment in the product of the child column spaces by projection on the two disjoint children. After restriction the mask is the disjoint union of the compatible pairs of child masks. Discarded states cannot occur in a nonzero coefficient. The same inclusion holds at the scalar root. Consequently the row map $T$ from the direct sum of the compatible child product spaces to the parent coordinates is contractive, including jointly across all parent states of one type.

At every piece store the inner products of the query on that piece with these basis vectors, **divided** for state $`\sigma`$ of type $g$ by $`h^{s(\sigma)}\sqrt{W_g}`$. The root conventions return precisely $E$. Write $`Z_g`$ for the sum of squares of all these stored coordinates in type $g$. A singleton has $`Z_g\le1`$ by orthogonal projection. Indeed a fixed mark has only one matching string. Before the division by $`W_g`$, its squared contribution is at most $`t^{2d_v}h^{-2s(\sigma)}`$. This is at most the mark weight in (4), since $`s(\sigma)+cK\le d_v`$ with $c$ the number of already closed components there. This includes a tree of one vertex.

For a merge and parent type $g$ write $`x_a,y_b`$ for the child vectors of types $`a,b`$, with energies $`X_a,Y_b`$. Put

```math
p_{ab}=h^{2K c(a,b)}W_aW_b/W_g,\qquad
H=\sum_{(a,b)\to g}p_{ab}X_a Y_b .
```

Stack the products $`\sqrt{p_{ab}}\,x_a\otimes y_b`$. Their squared norm is $H$. For child states $`\lambda,\mu`$ in that stack insert the scalar

```math
h^{s(\lambda)+s(\mu)-s(\sigma)-Kc(a,b)}
```

when accepted and zero when rejected. These scalars are in $`[0,1]`$ by (3). Apply $T$. The factors combine to the stated normalization of the parent. Thus the map from the stack to the parent is a fixed contraction $U$, and $`H-Z_g`$ is a sum of squares by factoring $`I-U^\top U`$. This argument permits many child states to contribute simultaneously to the **same** row. Bounding each row independently would lose control of the norm.

## Exact lists and edge count

Use a separate list for $`1-Z_g^2`$ per type, starting with the square root of the nonnegative singleton table. At a merge use

```math
\begin{aligned}
1-Z_g^2
={}&\sum_{(a,b)\to g}p_{ab}
 \left[(1-X_a^2)+X_a^2(1-Y_b^2)\right]\\[0pt]
 &+\sum_{(a,b)\to g}p_{ab}(X_aY_b-H)^2+(H-Z_g)(H+Z_g).
\end{aligned} \qquad (5)
```

This follows by expanding the variance using (4). As in [the fourth-power calculation](../cr-growing-bond/fourth.md#one-scalar-multiplier-for-every-inherited-list) at `0314ffca1c88029f2c2bc79f733201fbd62f1ee6`, the right list requires just **one scalar** $`X_a`$ per type pair. The left list gets a constant multiplier and the right constant function for scope. The energy $`H+Z_g`$ is the sum of the squares in the stack and in its image, so pair those with the list for $`H-Z_g`$ at this merge only. All locally added amplitudes are of degree at most two in each child vector separately. At the root $`Z=E^2`$. Finish with

```math
4(1\pm E)=2(1\pm E)^2+(1-E^2)^2+(1-E^4).
```

Here are explicit polynomial charges. Let $b$ be a constant bounding the number of types per piece, $`d_*`$ the hierarchy height and $`R=1+O(b(K+1)^3\max(1,r)^3)`$ bound the number of stored coordinates across types. Each stack has dimension at most $`R^2`$. Each merge adds $`O_b(R^4)`$ slots. Each child slot branches into at most $b$ copies in its parent as the sibling type varies. Hence $`J=O_b(m b^{d_*}R^4)`$ slots suffice, polynomial since $`d_*=O(\log(m+1))`$. Per scalar, carry constants, all message entries, all pairs and one chosen slot above its origin. This takes $`O_b(R^2)`$ functions per scope, each a linear combination of at most $`O_b(R^4)`$ disjoint child products. Multipliers on inherited slots use only the sibling. At a singleton each function uses at most two observed bits with a fixed split, so any such table takes constant cost. Empty scopes evaluate to constants. After their removal, unary chains are linear maps on this basis and can be composed. The resulting tree and all product splits are the same for every scalar. These charges give $`O_b(m R^6)`$ edges per amplitude. Even separate quadratic self-products with a final incoming edge each cost $`O_b(J(mR^6+1)^2)`$ by the [scope convention](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`.

The capped degree is essential to this estimate. If one permits isolated components of degree one at every vertex, independent positive choices $`E=(1+\delta)^m-1`$ for fixed $`0\lt\delta\le2^{-12}`$ already violate the sign conclusion for large $m$. Here $`e_d=\delta^{|d|}`$ on nonempty binary marks, of coefficient ranks at most two. Conversely, branching over all fine states for every inherited slot would give a factor depending on $K$ at each level. Equation (5) uses only types there.

## Scope and replay

The orthogonal coordinates use the fixed-tensor idea of [Shi, Duan and Vidal, Theorem 1](https://arxiv.org/pdf/quant-ph/0511070#page=2). [Quist et al., Theorems 3 and 4](https://arxiv.org/pdf/2605.00106v1#page=6) relate tree tensors and structured circuits. The extra deductions here are the restriction by capped boundary states, the coarse weights and an exact squared list for the signed readout. This lemma assumes a suitable coefficient tensor. It does not assert that the entire positive source is close to a constant.

[Lean](Local.lean) proves the arithmetic for the combined eligible edge count, the cap inequalities for a combined pair, the column and projection loss, (5) given the means and loss, and the scalar identity. At trust zero the edge count and two cap results use `propext` and `Quot.sound`. The others also use `Classical.choice`. [The exact arithmetic control](local.py) uses one conditional basis row per fine state, proportional to restricted products of local letter weights on surviving configurations. It requires one specified site marked. It tests all 16 words and 621 contributing mark patterns on a seven-vertex branching tree with $`K=3`$. In 256 type checks there are 144 positive projection losses. It tests 144 transitions leaving two open components and 464 rejected transitions, counting over words. It uses squared norms of the basis rows before normalization, and computes the projection loss by within-row variance. It checks the final row normalization and both scalar signs, without constructing full circuit DAGs. General basis selection, complexity, support counts and the recursion are hand arguments pending review.

Run in the repository with Lean 4.19.0 and built sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-fixed-contrast
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Local.lean")
python3 -B -Werror "$ticket/local.py"
node graph/github_math.cjs "$ticket/local.md"
```
