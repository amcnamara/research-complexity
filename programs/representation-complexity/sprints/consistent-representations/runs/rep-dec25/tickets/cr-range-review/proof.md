# Cut depth and the cost of one common square list

I rederived the two unrestricted bounds in [the pinned edge argument](https://github.com/amcnamara/research-complexity/blob/a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/edges.md). The first partition and scaled orthogonal matrices are shared ingredients. I use integer capacities for the second partition and literal table roots of order one. There is no interpolation or scale estimate.

## Choose the two thresholds together

Consider any rooted full binary tree with $`n\ge2`$ observed Boolean leaves and edge dimensions at most a fixed integer $`r\ge2`$. For each input word $x$, the function $`P(x)`$ sums the products of the specified nonnegative real tensor entries over the hidden edge labels. A leaf tensor also takes its observed bit as an argument.

Let $`d=2n-1`$ count **all** vertices. Take $`\beta=\phi=(1+\sqrt5)/2`$ on arbitrary binary trees or $`\beta=2`$ when the internal vertices form a path. Define

```math
 \alpha=\frac{1}{2+\log_r\beta},\qquad
 k=\min\{j\in\mathbb Z_{\ge0}:(r^2\beta)^j\ge d\},\qquad
 L=r^k,\quad T=\lceil L\beta^k\rceil,\quad b=2+3L .
```

Here $`d\ge3`$, so $`k\ge1`$. The choice gives $`d\le LT`$ and $`L\lt r d^\alpha`$ since $`(r^2\beta)^\alpha=r`$.

Process the original rooted tree in postorder. At each nonroot vertex cut its parent edge if the connected remainder below and including it has at least $T$ vertices. Each extracted part contains at least $T$ distinct vertices. Each child left attached contributes at most $`T-1`$, so every resulting part including the last has size at most $`2T-1`$. This is the [initial partition](https://github.com/amcnamara/research-complexity/blob/a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-free-range/slice.md#two-levels-of-cuts) with all vertices marked. Thus

```math
 \#\text{ initial cuts}\le d/T\le L,\qquad
 2T-1\le 3L\beta^k.
```

Fix the labels on these edges, with at most $`r^L`$ choices in all. For one choice the contraction factors over the parts. Later we concatenate the square lists over those choices. Every cut and every split of visible scopes will be independent of the label values and of the input word.

## Integer capacities on arbitrary trees

A connected remainder rooted at its highest original vertex has at most two children per vertex. Unary and childless vertices are allowed even at unobserved sites. A plan of height $h$ makes at most $h$ successive single-edge cuts on every descent and leaves pieces of size at most $b$. Put

```math
 C_0=C_1=b,\qquad C_{h+2}=C_{h+1}+C_h.
```

**Claim.** Every such rooted piece with at most $`C_h`$ vertices admits a plan of height $h$.

Heights zero and one need no cut. For height $`h+2`$ put $`A=C_{h+1}`$, $`B=C_h`$. A piece with $`a\le A`$ already fits. For $`A\lt a\le A+B`$, descend to a deepest vertex whose subtree exceeds $A$. Its two child subtrees have sizes $`x,y\le A`$, using zero for an absent child. The vertex itself together with everything outside its subtree has size $`z=a-x-y\le B`$.

If a positive child can be cut off leaving at most $A$, both parts fit in the remaining $`h+1`$ levels. Otherwise both children are present, since the only child of a unary vertex would leave just $z$. Also $`a-x\gt A`$ and $`a-y\gt A`$, so $`x,y\lt B`$. Cut off the first child. In the remainder cut off the second. The first part fits at height $`h+1`$. The second and the connected remainder of size $z$ both fit at height $h$. This proves the claim with actual edge cuts even if the chosen vertex is deep inside the piece.

Since $`\phi^2=\phi+1`$ and $`\phi\le2`$, induction gives $`C_{k+1}\ge b\phi^k`$. Thus the required height inside each initial part is at most $`k+1`$. [Range.lean](Range.lean) proves the plan theorem and growth inequality. Its context records the path and siblings above the chosen vertex, so that the second cut is made in the correct remaining tree.

## Internal paths with an arbitrary root

In any connected piece retaining internal vertices, these form an interval of the original path in its **undirected** order. Associate each surviving original leaf to its neighboring internal vertex. Each group has size one to three. A piece without an internal vertex is a singleton. This covers the original root at an endpoint, in the middle, or alone.

Write $`P_h=2+(b-2)2^h`$. A group list of total size at most $`P_h`$ admits a plan of depth at most $h$. For the step let $`A=P_h`$ and $`A\lt a\le P_{h+1}=2A-2`$. Take the first prefix of weight at least $`a-A`$. The overshoot is at most two, so the prefix has weight at most $`a-A+2\le A`$. Its complement also has weight at most $A$. Both weights are positive. The gap between these groups is a path edge. Smaller totals can use the prior plan, and $`P_0=b`$. [Range.lean](Range.lean) verifies this argument on group lists. Since $`P_k=2+3L2^k`$, height $k$ suffices here.

In both cases the maximum height $D$ of the second partition satisfies

```math
 r^D\le rL .
```

## The same representation at every split

For a fixed initial assignment, consider one node of a cut plan. Its only additional exterior indices come from cuts on its ancestor path. In particular an incident label fixed above the node is used with **the same value** wherever it is needed. A cut edge belongs to both child boundaries, with one shared choice at the parent. Thus there are at most $`r^D`$ calls per structural node even if we keep all ancestor settings separately and never merge equivalent calls.

For a node $U$ and its prescribed boundary, let $`p_U`$ be the sum over its remaining hidden assignments. At an edge $e$ with dimension $`r_e`$ it satisfies exactly

```math
 p_U=\sum_{j=1}^{r_e}p_{U_1,j}\,p_{U_2,j}.
```

The children inherit their own boundary and $j$. Their visible leaves are disjoint. The identity follows by partitioning hidden assignments by $j$. It remains true with zeros. If a zero-dimensional index is allowed, the whole contraction is zero and one full-scope zero amplitude suffices. Below all dimensions are positive.

For each nonempty visible scope build a real square matrix $A$ of scalar gates with order a power of two and

```math
 A^\top A=AA^\top=p_U I
```

pointwise. A terminal piece has at most $b$ vertices. Use the one-by-one matrix containing its literal table square root. On $s$ visible bits sum the $`2^s`$ assignment indicators weighted by the square roots of the table entries, using one fixed tree for all indicator products. This takes $`O((s+1)2^s)`$ gates and edges. A piece without observed bits gives a nonnegative scalar after conditioning. Absorb its root as a multiplier on its sibling, or evaluate a completely unobserved part as a scalar. Keep constant functions on nonempty scopes on their full trees even when identically zero.

Use the [scaled matrix rules](https://github.com/amcnamara/research-complexity/blob/920affd4871ad26e48b977431fb8a757bc85bc3e/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-build/lift.md#construction). For a product pad the smaller matrix by diagonal copies to the larger order and multiply. The two Gram identities give the product of the scales. Entries use only sums of products across the prescribed disjoint split. For a binary sum of two alternatives on the same scope with matrices $`A,B`$ of orders $`u,v`$, use

```math
 X=A\otimes I_v,\qquad Y=I_u\otimes B,\qquad
 Z=\begin{pmatrix}X&Y\\[0pt]-Y^\top&X^\top\end{pmatrix}.
```

The $X$ and $Y$ operators act on separate index factors and commute even if either is transposed. Thus the off-diagonal blocks of both Gram matrices vanish, and each diagonal block is the sum of the scales times identity. The entries of $Z$ are signed copies or zeros on the same visible scope. This uses **no** multiplication of two gate values from overlapping scopes. It pays for the extra matrix indices. Every formula also holds at scale zero.

For a control, omit the tensor copies and insert $`X=\left(\begin{smallmatrix}0&-1\\[0pt]1&0\end{smallmatrix}\right)`$ and $`Y=\mathrm{diag}(1,-1)`$ directly in the displayed block matrix. Each column has squared norm two, yet columns one and four sum to zero. Right multiplication by a matrix with columns $`e_1+e_4,e_2+e_3,e_2-e_3,e_1-e_4`$ should give squared column norms four under the product rule. The first instead vanishes. This tests the need for orthogonality in that rule.

To obtain **one** common tree, replace terminals by their chosen visible trees, suppress empty scopes and collapse joins having only one visible side. Use fixed binary bracketing across the visible initial parts. All copies at a sum reuse the same split tree, as do all choices of initial indices. The matrix operations only duplicate gates at an existing scope or join siblings of that tree. Take the first column after the final product for each initial assignment. Its squared norm is the conditioned contraction. Concatenating these columns recovers $P$ exactly at every word.

## Charging every edge

For order $N$ set $`m=1+\log_2 N`$. A literal root has $`m=1`$. Padding and multiplying takes the maximum of the two budgets. The binary sum has order $`2uv`$ and hence adds the budgets. At each cut there are at most $r$ product terms, so induction gives $`m\le r^h`$ at a node of remaining height $h$. This covers partial sums and unary scaling as well. The last product across initial parts still takes a maximum. In particular all orders are bounded by

```math
 W=2^{r^D-1}\le 2^{rL}.
```

There are $`O(n)`$ structural nodes including those last products, since each cut uses a different edge. Per initial assignment compute each matrix once per call with shared entries. Assembly of a product costs $`O(W^3)`$ scalar edges and gates. A binary sum costs $`O(W^2)`$, including signs and zeros. A table costs $`O((b+1)2^b)`$. Hence, writing $`G,E`$ for the amplitude gate and edge counts for this assignment,

```math
 G+E=O_r\!\left(n r^D\left((b+1)2^b+W^3\right)\right).
```

There are at most $W$ outputs here. A final product of scalar constants can be absorbed by weighted sums at the root. Unobserved contractions need no Boolean gates before their coefficients are used. This counts representation size only.

Compile equal-scope products of gates by ordered pairs with a cache. For two sums distribute over both sets of children. With just one sum distribute through it. For two product gates pair matching children and form one binary product over their disjoint scopes. Multiply two same-bit tables pointwise. The recursion decreases combined height and preserves all splits. In particular a square at the full scope is a **compiler request**, never a new overlapping product gate.

For gates with fan-ins $`a_i,a_j`$ the pair contributes at most $`(1+a_i)(1+a_j)`$ edges. Summing bounds the entire shared compilation by $`(G+E)^2`$. Even paying for separate amplitude copies, separate self-products, the output length and all final links, a sufficient total bound is

```math
 O\!\left(r^L W(1+G+E)^2\right)
 \le n^{O(1)}2^{O_r(L)}
 =2^{O_r(n^\alpha)} .
```

Here $`G+E`$ may be replaced by the uniform bound above. We used $`b=2+3L`$, $`r^D\le rL`$, $`L\lt r(2n-1)^\alpha`$, and $`\log n=O_r(n^\alpha)`$. In particular there is no product of the output lengths over the initial parts. The proof needs neither a positive lower bound on entries nor an algorithm for exact real arithmetic.
