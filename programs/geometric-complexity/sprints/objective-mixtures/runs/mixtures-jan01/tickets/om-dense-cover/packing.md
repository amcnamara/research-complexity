# Many segments must survive the same adverse grouping

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author theorem for [the fixed-core edge prices](order.md#1-prices-and-contacts). Let $R$ be any edge polytope on $N$ labels. Count lift inequalities and actual contacts. Write $`p=\binom N2`$ and call a vertex of a closed optimizer cell **new** if it is not an original triple price. Suppose

```math
                 \mathrm{xc}(R),H(R)\le C N^2\log N .                 \qquad (1)
```

* Mark pairs of distinct physical triangles. Suppose the positive edges of each new vertex contain all the edges of some marked pair. At least $`N^4\exp(-O_C(\sqrt{\ln N}))`$ pairs must be marked. This includes arbitrary supports and representations, even when there are far more vertices than marks.
* For physical triples $e,f$ count an edge direction of $R$ if it is in a winning face at a new vertex with a law giving both triples positive mass, has opposite strict evaluations on them, and the edge also wins at a price with all physical pair frequencies positive and mutually distinct. For at least $`N^4\exp(-O_C(\sqrt{\ln N}))`$ pairs, these directions cannot be covered even by $`\lfloor\exp(\exp(\sqrt{\ln N}))\rfloor`$ subspaces each of codimension at least $`\lceil N^2\exp(-\sqrt{\ln N})\rceil`$.
* If all global cell vertices use at most two triples, these are actual crossings **on each of that many different segments**. On each such segment, either some breakpoint has a winning face of dimension greater than $`p-\lceil N^2\exp(-\sqrt{\ln N})\rceil`$, or there are more breakpoints than the displayed number of subspaces.

The second assertion does not assume two-atom representations. With larger supports the common price may be away from the segment. We prove the first assertion and a more general bound using many simultaneous applications of [the pure-cell theorem](cells.md) at `b7b337514f2f8791a749fa90eebc3f0a92d84481`. **Adding individual lower bounds would not suffice.** We use a common system of slack columns with one scale per block. Then we apply [the conditional vertex argument](local.md) at `4d579fd7cc2a31a412c7aaa531abd344ad4290df` to prove the direction assertion.

## 1. Many blocks on one price face

Use a graph on the labels consisting of $B$ edge-disjoint complete tripartite blocks, each with $k$ labels per part. Require that every triangle of the graph is in a block. Vertices of the graph can be shared. Zeroing all other edge frequencies defines a face of the physical price hull. Its laws use exactly the permitted list of atoms. We may equally work inside a larger tripartite hull containing these triangles.

Assume that on this face the optimizer cells have only pure vertices. Then for all sufficiently large $k$ and an absolute $`c\gt0`$,

```math
               \max\{1+\mathrm{xc}(R),H(R)\}\ge c B k^3.             \qquad (2)
```

Indeed write $h$ for the support, $`h_e`$ for the pure heights and $`W(\lambda),h[\lambda]`$ for the price and the sum of heights with weights $`\lambda`$. By [pure interpolation](cells.md#1-what-a-pure-subdivision-buys), $`h(W)`$ is the minimum of $`h[\lambda]`$ over representations of $W$. This is homogeneous in the mass. In every representation, the price within each block is determined by restricting to its own edges. Thus for any sum of prices from the individual blocks,

```math
                 h\left(\sum_j W_j\right)=\sum_j h(W_j).             \qquad (3)
```

In particular one common point of $R$ realizes **any** choices of one support test in each block. A winner on the sum has zero deficit on each summand. The proof concerns the additive support in (3), with no assumption of a product lift.

In each block run [the discrepancy argument](cells.md#2-a-discrepancy-on-eight-triples) with $`L=131072`$. Take $k$ large enough to retain at least $`k/2`$ test labels per side even after the entire argument. If a block reaches zero discrepancy, it has one test law, positive on all its remaining triangles, such that every winner attains all those pure heights. If at least half the blocks do so, (3) gives one point winning on at least $`B(k/2)^3/2`$ distinct pure triples. Label each physical label by its own free bit. This proves (2) in this case.

## 2. A fixed divisor for each remaining block

For the other blocks we change the tests in [the chain proof](cells.md#3-a-chain-with-large-total-drop). In one block use its notation. $J$ consists of three fixed even corners per step. $`t_0`$ is the initial triple. $`M\gt0`$ bounds the residual pure heights after the edge reading $`\phi`$ on the remaining banks. The $`2L`$ steps have signed drops $`d_i`$. Define

```math
                 D_*=\max_{0\le j\le2L}\sum_{i=1}^j d_i
                        \ge (3L/4-1)M .
```

The chain estimate works unchanged at this constant $L$. Use the best prefix on $`J+t_0`$ and the old definition $`r_q(t)=q\cdot W(J+t)-h[J]-\phi(W(t))`$. For every $`q\in R`$,

```math
              r_q(t)\le M,\qquad r_q(t_0)\le M-D_*                   \qquad (4)
```

on the remaining bank triples. For **any** unit law $`\mu`$ there, take the test $`W(J+t_0+\mu)`$. We claim

```math
       h(W(J+t_0+\mu))\ge h[J]+\phi(W(t_0+\mu))-2M-D_* .             \qquad (5)
```

To prove this, start with any pure decomposition. Remove the steps in reverse order. At step $i$ all labels fresh at that step are incident only with edges of that box after later steps have been removed. The [seven-corner calculation](cells.md#4-when-the-starting-triple-is-absent-every-step-is-forced) puts mass $`z_i`$ on each odd corner and $`1-z_i`$ on each even corner other than the input, for $`0\le z_i\le1`$. Replace these seven corners by the three fixed even atoms and $`z_i`$ units of input, and set the fixed atoms aside. The increase in pure height sum is $`z_i d_i`$. The old price has been restored. The input just put back was an odd output of the preceding step, so $`z_{i-1}\ge z_i`$ for $`i\gt1`$. This argument permits the output to share two labels with that preceding input.

Consequently the sum of the increases is at most $`D_*`$. Indeed, setting $`z_{2L+1}=0`$, it is a sum of prefix drops with weights $`z_j-z_{j+1}`$ of total at most one. The final old decomposition represents $`t_0+\mu`$ on the remaining banks and loses at most $`2M`$ relative to $`\phi`$. This proves (5) by pure interpolation. It does not assume that a law originally given as mixed corners is the only one with its price.

Take a winner $q$ of this test. Equations (4) and (5) give

```math
 \begin{aligned}
   r_q(t_0)+\mathbb E_\mu r_q &\ge -2M-D_* ,\\[0pt]
   \mathbb E_\mu r_q &\ge -3M,\qquad \mathbb E_\mu |r_q|\le5M ,\\[0pt]
   D_*\le M-r_q(t_0)&\le D_*+4M .
 \end{aligned}                                                       \qquad (6)
```

The absolute bound uses $`|r_q|\le2M-r_q`$. The important change is that $`D_*`$ works for the whole block, independently of the chosen column.

## 3. A single nonnegative table across all blocks

For each positive-discrepancy block retain $`n=\lfloor k/2\rfloor`$ test labels per side, in addition to the two reserved triples. Give these labels independent binary colors **separately for each block**. For each block take the unit law $`\mu_x`$ on the [twelve comparison atoms per test row](cells.md#5-a-slack-table-close-in-mean-to-monochromatic-triples) for that coloring. By (3), for each tuple of colorings choose one $`q_x`$ winning the new test of section 2 in every such block. All these are physical triple laws after normalization. Independent colors at different occurrences of a shared label only index the laws. No word or labeling for the contact count is being assigned inconsistent colors.

Index the rows by a block and one of its test triples. With that block's parameters use

```math
                       S(t,x)=\frac{M-r_{q_x}(t)}{D_*}.
```

Every row is a fixed nonnegative affine function of the **same** $`q_x`$, so the ordinary [lift slack argument](cells.md#5-a-slack-table-close-in-mean-to-monochromatic-triples) gives nonnegative rank at most $`1+\mathrm{xc}(R)`$, using one preimage per column. It works for unbounded fibers. On monochromatic rows the list bounds $`|r_{q_x}(t)-r_{q_x}(t_0)|`$ by the sum of its absolute readings. On mixed rows it bounds $`|r_{q_x}(t)|`$. Thus the mean absolute error relative to monochromatic incidence in each block and each column is at most

```math
                    \frac{4M+12\cdot5M}{D_*}
                          \le\frac{64}{3L/4-1}\lt1/1024 .
```

[The union of rectangles proof](cells.md#6-why-mean-error-suffices) applies on the disjoint union of the **color variables** of the blocks. For clarity, each good row of a retained product still contains three distinct variables, at most $`l^3`$ good rows use $l$ variables in total, and a forest on them has independent uniform disagreement bits under the uniform column distribution. Consequently the selected rectangle has at most a universal constant times the number of columns in entries, and contains at least $`3/8`$ of the product mass. The same retained mass and one error charge on the union give rank at least a constant times the total row count. When more than half the blocks reach this case, this proves (2).

## 4. How many triangle pairs can interrupt the tests

Work on three banks of $u$ labels. This can be a restriction to a price face of the original hull or the tripartite restriction of a projected body. We give a quantitative statement for a list of marks. Each mark is a list of $r$ triples in these banks, each introducing at least one new label in list order, including the first. Its length may vary, with $`3r\le u/2`$. A pair of distinct triangles always qualifies with $`r=2`$. Require that at every new vertex of the tripartite cells some mark has all its triangles present in the graph of positive edge frequencies. It suffices that they occur in any one representation, which could also include many other triangles.

Let $`k\le u/6`$ be sufficiently large, and set $`d=\lfloor u/(3k)\rfloor`$. There is a collection of $B$ blocks with the properties of section 1 and

```math
              B\ge d^2\exp(-C_0\sqrt{\ln d})                         \qquad (7)
```

for an absolute constant $`C_0`$. Here are the details of the standard progression construction. For large $d$ take $`l=\lfloor\sqrt{\ln d}\rfloor`$ and $`b=\lfloor d^{1/l}/2\rfloor`$. Use digit vectors of length $l$ with entries below $b$, in base $`2b`$. A class of constant squared norm contains at least $`b^l/(1+lb^2)`$ such integers. There are no carries in a sum of two. A vector midway between two distinct vectors of the class has strictly smaller squared norm, so there is no proper three-term progression. After adding one this gives $`A\subseteq[1,d]`$ of size at least $`d\exp(-C_0\sqrt{\ln d})`$ since $`b\ge d^{1/l}/4`$. Increase the constant for bounded $d$.

Use $`3d`$ positions per bank. Put in the triangles

```math
             (x,x+a,x+2a)\qquad (1\le x\le d,\ a\in A).
```

Any two coordinates determine a triangle. Any triangle in the edge union has its successive differences and half its long difference in $A$, so the differences agree. Hence it is a listed triangle. Replace each position by $k$ labels and each listed triangle by the whole tripartite block there. Edge disjointness and the asserted triangle property follow. In particular each pair of labels has at most $k$ possible completions. Unused labels are isolated.

Permute labels independently within each bank. The probability that a given mark survives in the graph is at most $`(2k/u)^r`$. Reveal each successive triangle one label at a time, leaving an unseen label to last. Conditional on all previous images it is uniform among at least $`u/2`$ places, with at most $k$ completions. This also covers pairs sharing two labels. There is a choice with at most $`\sum_{\rm marks}(2k/u)^r`$ surviving marks. For each, remove a block containing one of its triangles. The remaining blocks still satisfy section 1 and no mark survives.

On their price face there is no new vertex. Indeed a cell restricted to this face is a face of the old cell, and the graph of positive edges of every price here is contained in the remaining graph. By (2),

```math
     \max\{1+\mathrm{xc}(R),H(R)\}\ge
              c k^3\left(B-\sum_{\rm marks}(2k/u)^r\right) .          \qquad (8)
```

In the projected application use its own cost and count on the left. The full body case follows by taking three banks of $`\lfloor N/3\rfloor`$ labels. Marks outside those banks or not crossing them cannot occur on the restricted face.

More generally let $`t=\sqrt{\ln N}`$ and allow $`N\exp(-5t)\le u\le N/3`$, even if the costs in (1) are still measured at $N$. With $`k=\lceil\exp((C_0+16)t)\rceil`$ we have $`B k^3\gg N^2\log N`$ in the sense of a ratio tending to infinity. Indeed $`d\ge u/(6k)`$ eventually. Thus (1) and (8) force

```math
       \sum_{\rm marks}(2k/u)^r\ge B/2,\qquad
       \#\{\text{marks}\}\ge N^{4}\exp(-O(t))\quad(r=2).             \qquad (9)
```

This proves the first assertion, allowing arbitrary additional cell vertices. For any fixed $`r\ge2`$, if all marks have that length the count is at least $`N^{r+2}\exp(-O_r(t))`$. For example every representation involving at least $`3r`$ labels has $r$ triangles that can be ordered as required, by taking another unused label each time. The bound is on the number of distinct lists needed to cover all such new vertices when there are no other new vertices.

## 5. Genuine crossings that vanish throughout a tight list

Call a physical pair of triangles small if its directions as specified in the introduction admit the stated cover. Fix one such cover for each small pair. Take

```math
  u=\lfloor N e^{-4t}\rfloor,\quad m=3u,\quad
  M_0=\lceil N^6\exp(\exp(t))\rceil,\quad L_0=\lceil2m\ln(64 M_0 N^3)\rceil .
```

There are at most $`M_0`$ spaces in the combined covers. For large $N$,

```math
          2NL_0+1\le\lceil N^2 e^{-t}\rceil,\qquad
                         N/(2m)\ge10^5\ln(32N) .
```

Apply [the simultaneous estimate](local.md#4-the-simultaneous-bound) to choose **one** placement on $m$ bits with at least two copies of each sign so that every listed space meets the annihilator of the full tight list only in zero. Take a generic positive tight law and its winning face $F$. Choose three banks of $u$ bits and any orientations. Project $F$ to one representative per bit in the chosen orientations, giving $S$. As in [the conditioning argument](local.md#2-reading-the-conditioned-cells), $`\mathrm{xc}(S)\le\mathrm{xc}(R)`$ and $`H(S)\le H(R)`$ by a face equation and by substituting the new labels into the old bits. Thus (8)–(9) apply to its tripartite cells.

For **each** new tripartite vertex of these cells, [the exposed price face and crossing argument](local.md#3-an-actual-crossing-edge-with-both-contacts) gives a global new vertex $y$ projecting to it after normalizing the bank mass, and a genuine edge of $R$ with the following properties.

* Its direction vanishes on all tight triples of this placement.
* Two bank atoms in a representation of $y$ have opposite strict evaluations on the direction. The two projected bit triangles are distinct, since different representatives of the same projected triangle have the same evaluation.
* The edge lies in both the winning face at $y$ and a winning face at positive pairwise distinct frequencies.

The physical pair cannot be small. Its two projected triples have positive edges at the new tripartite vertex. Mark the projected pairs obtained this way. Every physical pair in use has just one projected pair for this fixed placement and orientation. Since all the new vertices are covered, (9) gives at least the claimed number of **different physical pairs** failing the cover test. The assertion is uniform in the individual covers chosen before this placement.

When all global cell vertices use at most two atoms, take a minimum-size representation of $y$. Both atoms must be the indicated bank atoms. The segment is a price edge and the sign change gives a genuine breakpoint. The space of differences of the winners at one breakpoint covers every edge direction there. The last assertion follows by taking one such space per breakpoint.

The [inexpensive curve](curve.md) supplies full aggregate span on every segment. It does not meet this result, since its crossings have only polynomially many one-dimensional spaces per segment. The argument leaves unrestricted lifts with many very high dimensional contacts or many changes of direction open. It gives no price for reusing the same inequalities at that many different crossings, and no joint upper bound.
