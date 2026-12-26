# A fixed fourth power for growing bond on arbitrary trees

**COINS · cr-growing-bond · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate.** A signed component of bounded Euclidean norm, added to a product reference, admits an exact polynomial conversion even on trees of arbitrary depth and polynomially growing bond. One consequence covers **every** deterministic Boolean tree computation on hidden bits tested for agreement with a visible parity. The nonnegative sources for that class use only zeros and ones. A grid family requires growing bond and exponentially many high-degree features on **every** binary tree, yet the conversion here takes polynomial total edges.

## A source criterion

Fix a full binary tree on $n$ Boolean inputs. Use unit-ball vectors $`u_i(x_i)`$ in finite real coordinate spaces, with no restriction on inner products between the two choices. For a real coefficient tensor $A$ on the product of those spaces write

```math
F(x)=\left\langle A,\bigotimes_{i=1}^n u_i(x_i)\right\rangle,\qquad
P(x)=a\left(\prod_i w_i(x_i)\right)(1+F(x)).
```

Assume $`a,w_i\ge0`$, $`\lVert A\rVert_F\le1`$ and every edge flattening of $A$ has real matrix rank at most $r$. A signed tree tensor network of bond at most $r$ for $A$ suffices. The condition concerns the source. It makes no reference to the ranks or number of amplitudes of a target.

**Claim.** For $`R=\max(2,r)`$ there are $`O(nR^4)`$ real amplitudes on this one tree giving $P$ pointwise, with at most $`O(n^2 R^{16})`$ edges for their explicit self-products and final sum. The expression is a loose upper bound. It allows no free discard of hidden outputs or evaluation of high powers. Singleton tables and real constants have unrestricted precision.

One direct test on a nonnegative scalar tree network $P$ is to choose a strictly positive product $`C=a\prod_i w_i`$, and check

```math
\sum_x (P(x)/C(x)-1)^2\le1. \qquad (1)
```

Use the standard basis at the leaves and $`A=P/C-1`$ of bond at most the original bond plus one. Division here is by singleton constants and a global scalar. The test is a paired tree contraction. More generally, for invertible two-by-two local matrices with rows $`u_i(x_i)^\top`$, applying their inverses to $`P/C-1`$ gives $A$ without increasing the edge ranks. The more general formulation permits choices of local geometry, including projections onto a line. It does not bound the cost of finding the best product or local matrices.

## Contract each split in orthonormal coordinates

One bit, zero $A$ or zero scalar output can be handled directly. On every proper subtree take the span of the columns of the flattening of $A$ with that subtree as row index. At a split the span is contained in the tensor product of the two child spans. Indeed the orthogonal projector onto either child span fixes $A$ on that leg, and the two projectors commute. Choose orthonormal bases of all these spaces. This is the usual tree canonical form, related to [Shi, Duan and Vidal, Theorem 1](https://arxiv.org/pdf/quant-ph/0511070#page=2).

A leaf sends the coordinates of the projection of its chosen vector. A join with child messages $x,y$ sends

```math
z=T(x\otimes y).
```

Every row of $T$ is a parent basis vector in the product of the two child bases. Thus $T$ has orthonormal rows. At the root take just the row for $A$, of norm at most one. By contraction the final scalar is precisely $F$. Set $`D_v=1-\lVert z_v\rVert^4`$ at every vertex. The leaf defect is a single square on that bit.

## One scalar multiplier for every inherited list

Let $`a_0=\lVert x\rVert^2`$, $`b_0=\lVert y\rVert^2`$, $`p=\lVert z\rVert^2`$. Factor $`I-T^\top T=L^\top L`$ using at most $`R^2`$ rows. Write $`w=L(x\otimes y)`$ and let $u$ concatenate $`x\otimes y`$ with $z$. Their squared lengths are $`a_0 b_0-p`$ and $`a_0 b_0+p`$. Thus

```math
1-p^2=(1-a_0^2)+a_0^2(1-b_0^2)+\sum_{i,j}(w_i u_j)^2 . \qquad (2)
```

Pass the left defect list unchanged, multiply each amplitude from the right list by **the single scalar** $`a_0`$, and start one group at the current join for the at most $`R^2(R^2+R)`$ local amplitudes. For a second-power defect the corresponding multiplier of the right energy would be $`a_0`$ itself, generally a sum of many squares. With (2) its square root as a multiplier is already an available polynomial. No higher power is required at the next level. This avoids both repeated Cartesian products of lists and increasing the degree down the tree.

Apply the identity all the way to the root and add two slots there using

```math
4(1+F)=2(1+F)^2+(1-F^2)^2+(1-F^4). \qquad (3)
```

Rescale by one half and the square root of the nonnegative product reference in each amplitude. This restores the original table even on zeros.

## Edge accounting

Each defect amplitude originates at exactly one vertex. For one scalar output, below its origin and on siblings store the constant one, ordinary message entries and all pair products of message entries. This takes $`O(R^2)`$ functions per scope. At a join each function is a linear combination of products of one left and one right function from these lists. Indeed expansion of any pair of coordinates of $`T(x\otimes y)`$ separates its two left factors from its two right factors. The same statement holds for a chosen local $`w_i u_j`$. Thus these functions use $`O(R^6)`$ edges per scope even with dense coefficient lists. At leaves they are explicit real singleton tables.

At and above the origin of a defect amplitude carry one extra coordinate. At each ancestor multiply by either the sibling constant or the sibling sum of squares $`a_0`$ already obtained from its pair entries. This pads every scope and never multiplies two gates on the same child scope. The two root slots in (3) use the same basis. Multiply every occurrence of a singleton table by the local square root of $`w_i`$ only **after** constructing the amplitudes. Smoothness and disjoint products ensure exactly one such factor per bit in every term.

Materialize each self-product with the ordinary compatible pair cache, as in [the earlier scope audit](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`. Pair only gates of equal scope. At a sum distribute, including a sum against a product, at two products pair matching children, and at singleton scope multiply the two tables entrywise. At one scope the sum of one plus fan-in over gates is $`O(R^6)`$, so all pairs there cost $`O(R^{12})`$ edges by multiplying these fan-in bounds. This gives $`O(nR^{12})`$ per compiled square, hence the stated total even without sharing among the $`O(nR^4)`$ outputs. Include one incoming edge per output at the final sum. The target is one fixed vector on the given tree across all inputs, regardless of tree depth.

## A nonnegative class with unit entries

Take any distribution $`\prod_i\mu_i(t_i)`$ of independent local choices. Suppose $`\phi(t)\in[-1,1]`$ has a tree representation of bond $r$ and $`|s_i(x_i,t_i)|\le1`$. Then

```math
1+\mathbb E_t\left[\phi(t)\prod_i s_i(x_i,t_i)\right] \qquad (4)
```

satisfies the criterion. Use $`A(t)=\phi(t)\prod_i\sqrt{\mu_i(t_i)}`$ and $`u_i(x_i)_{t_i}=s_i(x_i,t_i)\sqrt{\mu_i(t_i)}`$. The squared norm bound is $`\mathbb E\phi^2\le1`$. The local inputs have norm at most one, and multiplying the tensor by local factors preserves the rank bound.

For instance let $`\phi`$ be the mean sign at the root of a stochastic tree computation with $r$ states on the hidden letters. Its conditional transition tables are nonnegative and sum to one over the output state for each pair of incoming states. Independently generate a sign of mean $`s_i(x_i,t_i)`$ at each leaf. Attach the product of these signs as one extra bit to the state of every edge and accept exactly when this product agrees with the root sign. The resulting nonnegative tree computes half of (4) by conditioning on all hidden letters. Thus the theorem applies to a whole class of nonnegative sources, including arbitrarily complicated correlations among the hidden labels inside the tree.

For the **zero and unit control**, let each $`t_i`$ be an independent uniform bit, $`s_i=(-1)^{x_i t_i}`$, and let $`\phi`$ be the sign output of any deterministic bottom-up Boolean tree computation of width $r$ on $t$. Keep the chosen bit itself in the leaf state to distinguish both choices. All transitions now use only zero and one. A terminal transition accepting equality, without dividing by the number of hidden assignments, computes $`2^{n-1}`$ times (4). Each hidden word has one computation for a fixed observed word, and many hidden words can contribute together. This is a scalar nonnegative tree of bond $`O(r+1)`$ and local positive-entry log range zero. Every such computation has polynomial conversion for polynomial $r$.

## Growing ranks and a failed test on every common tree

Put the $`n=m^2`$ bits in an $`m\times m`$ array, $`m\ge32`$. Let $`\mathcal A`$ consist of the $`2m`$ masks of the whole rows and whole columns. Choose $`\phi(t)=-1`$ exactly on these masks and one elsewhere. A deterministic state records which restriction of a mask matches the hidden word in that subtree, merging equal restrictions, with one additional state for no match. A transition concatenates the two restrictions and looks up the resulting state. Thus the construction works on any tree with bond $`O(m)`$. For $`\chi_a(x)=(-1)^{\sum_i a_i x_i}`$ the normalized source divided by $`2^{n-1}`$ is

```math
P_0(x)=1+\mathbf{1}_{x=0}-2^{1-n}\sum_{a\in\mathcal A}\chi_a(x). \qquad (5)
```

The unit source computes precisely $`2^{n-1}P_0`$. Orthogonality of the full sign table gives (5) and $`\lVert P_0-1\rVert_F=1`$. This is the boundary value in (1).

Choose **any** full binary tree on the bits. Following the larger child until the first subtree of size at most $`2n/3`$ gives an edge with each side $L,R'$ containing at least $`n/3`$ bits. Call a line good if it has at least two cells on each side. There are at least $`m/8`$ good lines in one orientation. To see this, assume there are fewer such rows. Each side has at least $`m/6`$ rows with all but at most one cell on that side, since the other rows together contribute at most $`m^2/8+m`$ cells to that side. Among these nearly full rows at most $m$ cells are missing. Thus at most $`m/(m/6-1)\le8`$ columns can have fewer than two cells on that side. At least $`m-16`$ columns are good, as required.

Take $s$ good lines of one orientation, $`s\ge m/8`$. Their restricted masks on $L$ are disjoint and nonempty. Each of their restricted masks on $R'$ is nonzero and different from **all** other restricted line masks. A perpendicular line shares at most one cell. Choose a nonzero mask $b$ on $R'$ not used by any line, possible since $`2^{|R'|}\gt2m+1`$. Multiply (5) by $`\chi_{a|_{R'}}-\chi_b`$ and average over the outside variables. This kills the constant by orthogonality and the exceptional delta by equality of the two characters at zero. What remains is $`-2^{1-n}\chi_{a|_L}`$. Hence each of the $s$ independent inside signs belongs to the column space of the scalar flattening. In particular its rank is at least $s$. For any compatible amplitude vector of joint rank $q$ there, expanding its squared norm in a common row basis gives rank at most $`q(q+1)/2`$, even if the number of outputs is unrestricted. Thus the joint rank must grow as well.

Consider the [homogeneous evaluation test](../cr-branch/directions.md#source-condition) at `6ccfee94f2e17481865d773192967f9d80fb7e39` on any exact scalar tree representation of this law. Its message entries on $L$ span the scalar columns, so each of these $s$ signs is a linear form in those entries. At every degree $`U\ge s`$, multiply the forms for any subset of the $s$ signs with cardinality congruent to $U$ modulo two, padding with pairs of a repeated form. Each pair evaluates to one. This gives $`2^{s-1}`$ different orthogonal characters, since the chosen inside masks are disjoint. Rescaling each nonzero message by its sum preserves the rank at fixed degree. No inside row can vanish since (5) is positive everywhere. The homogeneous evaluation rank is therefore at least $`2^{s-1}`$, including at the degree $U$ required there. This argument applies after any rebalancing. The ordinary rank bound also excludes bounded gate span.

Thus the polynomial cases of [the reviewed bound](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9`, [cr-branch](../cr-branch/branch.md) at `b1f6802aa2719e2b7f62adfcf693e49af95a8e5a` and its evaluation test do not certify this family even under tree redesign. [The switch result](../cr-switch/return.md) at `721eba39c431b928a955597dc9ffd08288148002` assumes a width-two source with a particular optional mixing operation. Every tree here needs growing scalar bond. In the opposite direction a general switch law need not satisfy (1). Use four data bits with identity switches selected. The first two tables each choose between $`\mathrm{diag}(8,1)`$ and $`\mathrm{diag}(1,8)`$. Take the last two tables to be identity and both boundaries ones. At each of the four settings of the last two bits the first two give a matrix with diagonal entries 65 and off-diagonal entries 16. If (1) held, at one setting the squared errors would sum to at most $`1/4`$, so all four ratios would lie in $`[1/2,3/2]`$. Their diagonal product over off-diagonal product would be at most nine. The product reference cancels from this quotient, which is $`(65/16)^2`$. The next control allows arbitrary product references.

## Why the new criterion is sufficient only

Take the indicator of exactly one active bit on three bits. It has a small zero and unit tree by recording the count capped at two and is already its own square. A product reference in the opening criterion would have to be strictly positive on both symbols at each position since each occurs in a positive word. At a zero word the inner product would equal $`-1`$. Equality in Cauchy–Schwarz forces $A$ to be the negative of the product of its three input vectors, all unit. The zero words 000 and 110 force the two choices at each of the first two sites to be proportional by a sign. Comparing 000 and 011 gives the same conclusion at the third site. Thus the set of zeros would have to be the entire cube or one parity class of a nonempty subset, of size eight or four. There are five zeros. This rules out the criterion even with extra local dimensions and any common tree. It precludes using failure of the criterion as a lower bound for general signed lists.

## Checks and scope

[Fourth.lean](Fourth.lean) proves the list scaling, pair products, (2) with the two local energies given, the root identity and the saturation calculation. In this checkout with Lean 4.19.0 and the built sibling mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
ticket=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-growing-bond
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Fourth.lean")
python3 -B "$ticket/fourth.py"
```

All five reports list only `propext`, `Classical.choice` and `Quot.sound`. [The rational control](fourth.py) uses the orthonormal basis of normalized class indicators, carrying their means and squared factors separately. Conditional projection onto each parent class gives the local loss by within-class variance. On a balanced and a comb tree, every one of the 16 two-by-two and 512 three-by-three inputs gave the direct accepting count. The root slot counts including the two recovery slots were 342, 252, 3,813 and 1,769 respectively. Another 126 balanced partitions of arrays of side 32, 48 and 64 verified 6,048 isolated signs. These tests compute the squared contributions directly. They do not construct the full DAG. The general choice of bases, circuit implementation, rank bounds and controls remain hand deductions.

The [disk construction](../cr-rank-three/disk.md#propagate-one-local-correction-at-a-time) at `6782ce249a2f8086fd825350fb25b1e7885ecead` transports a planar defect with quaternion products. Here the input dimension can grow with the bond because (2) requires just one sibling scalar, at the cost of the contractive tensor condition. The [original branching proof](../cr-branch/branch.md#proof-of-3) raises the error power at each level. Here it stays fixed. These results address a restricted positive case of [Loconte, Mengel and Vergari, Question 1](https://arxiv.org/pdf/2408.11778v3#page=6). No general separation, priority finding or independent review is claimed.
