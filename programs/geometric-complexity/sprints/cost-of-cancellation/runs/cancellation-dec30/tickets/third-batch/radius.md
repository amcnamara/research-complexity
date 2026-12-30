# An explicit continuous price box without a height premise

**Further candidate for signed.** The [rank theorem](rank.md) only needs a finite **continuous** input box whose logarithmic radius is polynomial in the stated regimes. The protocol can still choose arbitrary real observation directions, including ones with unbounded condition numbers. This strengthens the compactness argument in [the joint restriction](repack.md). The distinction from the [integer test](precision.md) matters. A real subspace need not have any nonzero integer point.

Use the finite conditions of [the theorem](rank.md#a-finite-sufficient-condition). Write $`D=D_n`$, $`z=m-L`$, and

```math
\begin{aligned}
L_*&=(8D)^{(n+2)D},\qquad P=4096(n+1)^4,\\[0pt]
U&=1+4(1+nB)^3(16D+1),\\[0pt]
V_*&=(2DL_*+1)P+L_*,\\[0pt]
R_*&=256z^2 b_*^2(z^2+1),\qquad
R_{\rm real}=U^{(p+1)(d+1)} V_*^p R_* .
\end{aligned}
```

If all hypotheses on executions, budgets and unit accuracy hold on the real cube of radius $`R_{\rm real}`$, then under the rank deficit $`b_*\ge(3/2)^z`$. In particular, the contradiction for polynomial budgets already occurs there. This is a bound on magnitudes. The coordinates witnessing failure can still require arbitrary precision.

Equivalently, on the real unit cube it suffices to require uniform absolute error at most $`1/R_{\rm real}`$. Feed a radius-box price divided by $`R_{\rm real}`$ to the unit-cube protocol and multiply its answer by that radius. Positive homogeneity gives unit error. This rescales the raw columns by the same nonzero factor in every formal reading and leaves the maximum columns unchanged, so the incremental ranks agree. The same transformation in reverse gives the converse. This argument gives no fixed positive error guarantee on the unit cube as the dimension grows.

The key estimate is a right inverse of infinity operator norm at most $`L_*`$ for **one complete set** of chosen child readings, including the last single-block extraction. We select the children in a different order from [the first proof](repack.md#restrict-first-then-choose-the-child-maps). The following proof supplies quantitative margins for the [independent sums argument](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md#internal-and-cross-sums). No probability or general position hypothesis on the protocol is used.

## Reselecting columns after a quotient

Use Euclidean norms until the final inverse estimate. Identify linear functionals with their representing vectors. A list of columns has lower bound $`\mu`$ if its synthesis matrix sends every coefficient vector $x$ to a vector of norm at least $`\mu\lVert x\rVert_2`$. Deleting columns preserves the lower bound. Quotients are orthogonal projections to complements.

Two elementary singular value facts will be used.

1. From at most $D$ columns with at least $q$ singular values at least $`\mu\gt0`$, select $q$ actual columns with lower bound $`\mu/D`$. Project onto the span of $q$ leading left singular vectors and use orthonormal coordinates. Choose a square submatrix $S$ of largest absolute determinant there. The projected matrix is $`SC`$ with each entry of $C$ of magnitude at most one by column replacement. Hence $`\lVert C\rVert_2\le D`$. For every $y$ the norm of $`C^\top S^\top y`$ is at least $`\mu\lVert y\rVert_2`$, which proves the bound on $`S^\top`$ and thus on $S$. Undoing the projection cannot decrease norms.
2. A list of $q$ columns with lower bound $`\mu`$ still has at least $`q-h`$ singular values at least $`\mu`$ after quotienting by a space of dimension at most $h$. The coefficient vectors whose images are already perpendicular to that space have dimension at least $`q-h`$. On them the lower bound remains. An intersection with the small right singular subspace proves the assertion. Apply part 1 to reselect actual columns if $`q\gt h`$.

In particular, on any nonzero subspace of at most $D$ price coordinates, the coordinate functionals have all nonzero singular values one, since analysis is the isometric inclusion. Select as many independent coordinate readings as the dimension, with lower bound $`1/D`$.

The determinant observation is classical. See [Mikhalev and Oseledets, arXiv:1502.07838v4, equation (1)](https://arxiv.org/pdf/1502.07838v4#page=3), 27 November 2017, [journal DOI](https://doi.org/10.1016/j.laa.2017.10.014), for the transposed row bound. It is also used to normalize bases in the earlier [qualitative argument](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/blocks.md#uniform-inverse-check). Here we reselect actual columns after each change of quotient to keep the estimates quantitative. I checked the preprint directly. In the [same local snapshots](comparison.md#sources-and-attribution), both identifiers led to 56 S2AG citations and no S2AG references. The PDF and an additional citation record were requested through the shared queue after a full-text miss. Priority is open.

## A quantitative local grouping

On $`b\le n`$ labels take symmetric vectors $`z_{vw}=z_{wv}`$ on distinct pairs, diagonal zero. These are the coordinate readings on the current space. Put

```math
B(f,g)=\sum_{v,w} f_v g_w z_{vw},\qquad
M=256t\lceil\log_2(8t)\rceil,\qquad p_0=1/(32t).
```

Suppose $`d_0\ge16bM`$ of the edge columns have lower bound $`1/D`$. We seek $t$ disjoint groups with indicators $`a_i`$. Order the child readings by first index $i$, then second index $`h\ge i`$. They are $`B(a_i,a_i)/2`$ and $`B(a_i,a_h)`$ for $`h\gt i`$. Each shall have distance at least $`(8D)^{-(t+1)}`$ to the span of earlier ones.

After $k$ groups let $`H_i`$ be spanned by $`B(a_j,e_v)`$ for $`j\le i`$ and **all** labels $v$. Let $U_0$ be the unused labels. Maintain actual lists with lower bound $`\mu_k=(8D)^{-(k+1)}`$ as follows.

* Keep $`d\ge d_0/2`$ unused edge columns modulo $`H_k`$.
* For each $`i\le k`$ keep $`q_i\ge M`$ columns $`B(a_i,e_v)`$ on unused labels modulo $`H_{i-1}`$.

The first list is available initially. Suppose $`k\lt t`$ and abbreviate $`\mu=\mu_k`$. Some unused anchor $v$ has at least $`R\ge d/b\ge8M`$ incident columns in the first list. Quotient further by the entire anchor star of dimension at most $b$. By the two facts above, an unused edge $`wz`$ has distance at least $`\mu/D`$ from the star plus $`H_k`$. It avoids $v$.

Draw independent bits $`\xi`$ of mean $`p_0`$ on the remaining unused labels. Test every one of the eight candidates $`f=\xi+\alpha e_v+\beta e_w+\gamma e_z`$ for binary toggles. When bounding surviving lists, discard the support of $`\xi`$ and all three special labels. In the following tests all lists are chosen before the draw.

1. Deleting special labels loses at most $`3b`$ edge columns. Further expected losses are at most $`2p_0 d`$. More than $`8p_0 d`$ such losses have probability at most $`1/4`$.
2. In each old column list and the anchor list of size $q$ the special losses are at most three. For the additional losses $X$ we have $`\mathbb E 2^X\le(1+p_0)^q`$. Thus $`\Pr(X\gt8p_0q)\le e^{-4p_0q}`$. There are at most $t$ lists.
3. For old $i$ project the old columns further off the span of the existing readings with first index $i$, of dimension at most $t$. Omit the three special labels. Reselect at least $`q_i-3-t\ge M/2`$ columns with lower bound $`\mu/D`$. For each toggle triple, condition on all other random bits. Two different tuples of bits in this selected list change the projected $`B(a_i,f)`$ by norm at least $`\mu/D`$. At most one tuple gives norm strictly less than $`\mu/(2D)`$. This event has probability at most $`(1-p_0)^{M/2}`$. This test uses the columns before discarding the random support.

The total failure probability is at most

```math
1/4+t e^{-4p_0 M}+8t e^{-p_0 M/2}\lt1 .
```

Indeed $`p_0M=8\lceil\log_2(8t)\rceil`$. Fix a successful draw. Modulo $`H_k`$ and the whole anchor star the diagonal $`B(f,f)`$ is independent of $`\alpha`$. Its mixed difference in $`\beta,\gamma`$ is $`2z_{wz}`$ in that quotient, of norm at least $`2\mu/D`$. Some choice therefore has diagonal norm at least $`\mu/(2D)`$. This gives a nonempty group and distance at least $`\mu/(4D)`$ for the internal sum after halving.

On the surviving anchor sublist of size $`R'\ge(1-8p_0)R-3`$, the two candidate column maps for $`\alpha=0,1`$ modulo $`H_k`$ differ by a map with lower bound $`\mu`$. One has at least $`\lceil R'/2\rceil`$ singular values at least $`\mu/2`$. Otherwise their right subspaces of singular values strictly smaller than $`\mu/2`$ have a common unit vector, contradicting the triangle inequality. Reselect that many actual columns with lower bound $`\mu/(2D)`$. Their number is at least $`2M`$. The earlier tests cover either toggle.

After enlarging $`H_k`$ by at most $b$ dimensions, reselect the surviving edge list by the two facts. We have

```math
d'\ge(1-8p_0)d-4b,\qquad q_i'\ge(1-8p_0)q_i-3
```

for the old lists, all with lower bound at least $`\mu_{k+1}`$. The old column quotients do not change. Over at most $t$ steps the counts are at least $`3d_0/4-4bt\ge d_0/2`$ and $`3(2M)/4-3t\ge M`$. This closes the induction.

For the asserted order of child readings, every reading with smaller first index than $i$ lies in $`H_{i-1}`$, even if constructed later. The diagonal estimate and test 3 therefore give the successive distances claimed. The separation test supplies the quantitative bound.

## Use a basis of the whole residual at every step

At a nonfinal batch let $V$ be the simultaneous data-pair subspace of [the restriction proof](repack.md). The ambient dimension $`jD_N`$ is at most $D$. Take $W$ to be the common kernel in $V$ of the readings selected thus far. While $`\dim W\gt jT`$, choose the well-conditioned coordinate basis on $W$ given above. Some parent contains more than $T$ of those basis edges. The [bucket expectation](repack.md#restrict-first-then-choose-the-child-maps) retains at least $`16rM(t)`$ of them on $r$ representatives. They inherit the lower bound $`1/D`$ **on $W$ itself**. Apply the local grouping and append the child's readings. No individual parent projection is inverted.

This gives the required $k$ children since each step lowers the residual dimension by $`D_t`$. One parent can supply at most $J$ children, by independence on that parent's coordinates. Flags and switches depend only on the eventual list per parent, so interleaving does not affect the common center. At the last read intersect the whole kernel with zero variations on the singles and first-bit pairs of **every** parent. The bound $`c_p\gt j_p A_p`$ leaves more than $`16j_p(N_p-1)M(m)`$ dimensions. A well-conditioned coordinate basis therefore has one parent with enough edges for the local grouping on $`N_p-1`$ labels directly. The [last center](rank.md#following-one-transcript) works, and these restricted variations give zero variable price on the distinguished bit.

In the original space $V$, the distance of a newly appended reading to the span of all preceding readings equals its distance after projecting off prior children to $W$ and projecting off earlier rows of the same child there. Thus every row in the resulting order has distance at least $`\theta=(8D)^{-(n+1)}`$. For $`s\le D`$ rows the product of the nonzero singular values is the row volume, at least $`\theta^s`$ by Gram-Schmidt. The operator norm is at most $D$ by the Frobenius bound on the underlying zero-one readings. The smallest singular value is therefore at least $`\theta^s/D^{s-1}`$. The minimum Euclidean norm inverse has infinity operator norm at most $`\sqrt{s}D^{s-1}\theta^{-s}\le L_*`$. The same estimate applies to the last read.

For outgoing radius $`R\ge1`$ take multiplier $`(2DL_*+1)R`$ at each read. The common gap, bounded inverse and [center bound](precision.md#integral-coordinates-on-a-single-transcript) give incoming radius $`V_*R`$. The same ordinary register and padding bound $`UR`$ works on continuous boxes. The terminal probes fit $`R_*`$. Multiplying these bounds backwards proves the claim with no height assumption on the raw rows and no limit over transcripts.
