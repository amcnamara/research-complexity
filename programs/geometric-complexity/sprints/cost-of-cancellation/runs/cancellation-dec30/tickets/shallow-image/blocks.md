# One cut face transverse to many subspaces

The [earlier signed partition](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/face-transfer/rank.md) at `5165194a19e0aab44348d9392703b0d0cb44509c` works in **one** quotient chosen before the partition. Here the distribution on partitions is independent of the quotient. The main change is that many independent choices of a star replace one tailored anchor. This gives an exponentially small failure probability, including for subspaces of dimension nearly the whole ambient dimension.

## Simultaneous restriction

Write $E$ for the real space of edge coordinates of the complete graph on $N$ labels, of dimension $`D=\binom N2`$. For integers $`2\le t\le k`$ and any fixed subspace $V$ of codimension at least $128Nk$, the experiment below produces $t$ nonempty signed blocks with cross vectors linearly independent modulo $V$, except with probability at most

```math
4t^2 \exp(-k/(16t)). \qquad (1)
```

The cross vector for blocks $i,j$ has the product of the endpoint signs on edges joining them and zero elsewhere. In particular **one** signed partition works simultaneously for a prescribed finite family $`V_s`$ of codimensions at least $`128N k_s`$ if

```math
k_s\ge t,\qquad \sum_s 4t^2\exp(-k_s/(16t))\lt 1. \qquad (2)
```

A partition with a zero cross vector counts as failure. Empty families impose no conditions, and require $`t\le N`$ separately.

To see the geometry, encode a cut by zero or one on each edge according as its endpoints are on the same or opposite sides. Require equal signs within each block to have equal sides, and opposite signs to have opposite sides. Penalize each violation by one. This linear objective up to a constant exposes precisely the hull of all such cuts. Flip signs on a whole block if necessary so a chosen representative has positive sign. The face projects by representatives onto the entire cut polytope on $t$ labels. The inverse repeats each cross distance or its complement and fixes internal entries. The smaller cut polytope spans its space by the zero cut and differences of the two singleton cuts and their union giving twice each edge unit. Thus the direction space $W$ of the face has exactly the cross vectors as a basis. Independence in the quotient means $`W\cap V=\{0\}`$.

## The experiment

For $`i=1,\ldots,t-1`$, assign each still unused vertex independently to block $i$ with probability $p=1/(16t)$. Assign all remaining vertices to block $t$. Give each assigned vertex an independent fair sign. Use fresh randomness at each step. Write $`a_i`$ for the signed indicator of block $i$. A coordinate at an early step on unused vertices has largest atom $1-p$. At the last step the largest atom is $1/2$.

Fix one quotient $E/V$. Write $`z_{vw}=z_{wv}`$ for the edge-unit images with $`z_{vv}=0`$. Set

```math
B(a,b)=\sum_{v,w}a_v b_w z_{vw},\qquad
H_j=\mathrm{span}\{B(a_i,e_v):1\le i\le j,\ 1\le v\le N\}.
```

The cross vectors have images $`B(a_i,a_j)`$ for $`i\lt j`$. It suffices that, for each $`i\lt t`$, the images with this first index be independent modulo $`H_{i-1}`$. In a dependence take the **largest** first index present. All smaller first indices disappear in that quotient. Also $`\dim H_{i-1}\le Nt`$ even if this span uses columns on vertices already assigned.

### Leave enough independent edges

Take $128Nk$ independent edge images. Some bipartition $`A,B_0`$ has at least half of them crossing, by averaging independent fair colors. Fix exactly $64Nk$ such independent crossing edges. This choice is for analysis of this quotient only.

Except with probability at most $`e^{-k}`$, at least $32Nk$ of these edges have both endpoints in the final block. Indeed each endpoint is assigned before the last step with probability at most $1/16$, independently between vertices. Put $`d_v`$ equal to the degree in this fixed list divided by $N$. Then $`0\le d_v\le1`$ and $`\sum d_v=128k`$. The sum $X$ of $`d_v`$ over early vertices bounds the number of lost edges divided by $N$. As $`2^x\le1+x`$ on $[0,1]$,

```math
\mathbb E\,2^X\le\prod_v(1+d_v/16)\le e^{8k},\qquad
\Pr(X\ge32k)\le e^{8k}2^{-32k}\le e^{-k}.
```

We do **not** condition future trials on this final event. If the count ever drops below $32Nk$, the same loss holds at the end.

### Create a large column rank at every early step

For fixed $`i\lt t`$ expose all previous blocks, then only the assignments and signs on the $`B_0`$ side at step $i$. Let $A'$ be the unused part of $A$ before the step and $B'$ the unused part of $`B_0`$ after this partial reveal. If the fixed crossing list still has at least $32Nk$ edges between them, work modulo $`H_{i-1}`$. Their rank is at least $31Nk$. If the count is smaller the preceding loss event already applies.

For each $`v\in A'`$ let its star be the linear map on columns indexed by $B'$ sending $`e_w`$ to $`z_{vw}`$ modulo $`H_{i-1}`$. Choose $16k$ stars successively such that each has rank at least $8k$ modulo the images of **all** earlier chosen stars. Each star costs at most $N$ dimensions, so at every choice the joint remaining rank exceeds $14Nk$. At most $N$ stars span it, giving the required one. These choices precede the assignments on $A'$.

Now vary just the $16k$ chosen coordinates of $`a_i`$, holding all other coordinates at this step fixed. The map

```math
e_w\longmapsto B(a_i,e_w)\bmod H_{i-1},\qquad w\in B',
```

is a fixed offset plus the chosen linear combination of the stars. **At most one coefficient tuple gives rank below $4k$.** Subtract any two different tuples and project away the star images before their last differing index. The difference retains rank at least $8k$ there, impossible for two maps of rank below $4k$ by subadditivity. The bad probability is at most $`(1-p)^{16k}\le e^{-k/t}`$. This step allows all the assignments on $`B_0`$ to contribute to the offset. Only the unassigned columns in $B'$ are needed.

### Keep the later cross vectors independent

Upon completing block $i$ with the rank just obtained, mark $4k$ independent columns from $B'$ modulo $`H_{i-1}`$. Each is still available. Conditional on this history each is lost before the final block independently with probability at most $1/16$. By the same exponential moment estimate the probability of losing at least $2k$ of these columns is at most $`e^{k/4}2^{-2k}\le e^{-k}`$.

For $`i\lt j\le t`$, expose the history just before step $j$. If at least $2k$ of the marked columns are available, at least $k$ remain independent after additionally quotienting by the span of the earlier $`B(a_i,a_h)`$ with $`i\lt h\lt j`$. Indeed this costs fewer than $`t\le k`$ dimensions. Choose such a list before revealing $`a_j`$. Condition on the other coordinates at step $j$. Vanishing of $`B(a_i,a_j)`$ in this quotient specifies at most one tuple on the list, with probability at most $`(1-p)^k\le e^{-k/(16t)}`$, including when $j=t$. If too few columns are available, this is already charged to the final loss for the marks of $i$. Each conditional bound uses only its own history, without requiring success of any future event.

Summing one initial loss bound, at most $t-1$ rank failures, at most $t-1$ mark losses and $`\binom t2`$ cross tests proves (1). Empty blocks force dependence because $`t\ge2`$. A union bound gives (2). The proof uses randomness for existence alone.

## A limit on improving the simultaneous estimate

For $`8\le t\le N`$ choose $h$ hubs uniformly without replacement, $`1\le h\le N/2`$. Let $V$ consist of all arrays zero on every edge incident with a hub. Its codimension is $hN-h(h+1)/2$. If two blocks miss the hubs, their cross vector belongs to $V$ for **all signs**. For any fixed partition the two smallest blocks have at most $2N/t$ vertices together. The probability of missing them both is at least

```math
(1-4/t)^h\ge \exp(-8h/t).
```

The first inequality uses draws without replacement, the second uses $`\log(1-x)\ge-2x`$ for $`0\le x\le1/2`$. With $`\lceil(1+N\log t)\exp(8h/t)\rceil`$ independent hub sets, the expected number of missed partitions among at most $`t^N`$ ordered partitions is at most $`e^{-1}`$. Here a partition is missed if none of the sets avoids both smallest blocks. Thus some list defeats **all** signed partitions. For $h$ of order $`t\log N`$ within this range, polynomial lists can obstruct simultaneous transversality at codimension of order $`Nt\log N`$. Equation (2) suffices at the same order for polynomial lists with a suitable constant. This is sharpness for the subspace test. A nonzero intersection alone need not contain an edge, much less an exposed optimizing edge.

## Verification

[Anchors.lean](Anchors.lean) proves rank subadditivity for the difference and uniqueness of the low-rank coefficient tuple given the star rank witnesses. Use a linear projection along the span of the earlier images onto any complement for each witness. The selection, probabilistic argument and face application are human proofs. Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Anchors.lean"
```

The toolchain was Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. This is author evidence. Priority and independent review remain open.
