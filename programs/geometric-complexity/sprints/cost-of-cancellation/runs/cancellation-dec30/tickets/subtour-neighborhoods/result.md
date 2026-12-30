# What subtour neighborhoods cost after redesign

**Answer for [faces](../../../../../../OBLIGATIONS.md).** The proposed positive lower bound beyond $`O(N^2\log N)`$ fails. The [complementary lift](complement.md) gives a single exact identity

```math
 P_N+Q=\Pi_{\binom N2}
```

on **every** edge objective of the complete graph, with a positive lift of $`O(N^2\log N)`$ inequalities and a negative lift of $`O(N^5)`$. Here $`P_N`$ is the spanning-tree polytope, and $`\Pi`$ is the ordinary permutahedron. There is no approximation, randomness or choice of lift after seeing an objective. The special negative term of the earlier quadratic table has a different answer even at **one** allowed price.

| Requirement | Consequence |
|---|---|
| Numerical paired table at the unweighted centers with the prescribed $`N`$ segments | [Quadratic width](../paired-slack/trees.md), including every tree with every negative point |
| One entire one-leaf face with that prescribed term | At least $`\mathrm{xc}(P_{N-1})`$ positive inequalities |
| One entire one-leaf face with an arbitrary negative term | An exact **pair** for $`P_{N-1}`$ with no increase of either budget |
| All centers and neighborhoods after joint redesign | The displayed identity suffices, with all ties |

The cheap pair is the stopping condition of this probe. It does not give the same near-quadratic bound on the sum of the two budgets. It makes no claim for correlation polytopes.

## What the allowed tests expose

Let $`P_N+A\subseteq B`$ with $`A,B`$ nonempty polytopes. Take $`w_S`$ equal to one on edges internal to a vertex set $`S`$ with $`2\le |S|\le N-1`$, zero elsewhere. A tree scores at most $`|S|-1`$ and ties exactly if the induced graph on $`S`$ is connected. Write $`F`$ for the full maximizing face. The test asks for

```math
 F_B(w_S)=F_{P_N}(w_S)+F_A(w_S).                              \qquad (1)
```

Even scalar agreement $`h_B=h_{P_N}+h_A`$ on an arbitrary open ball about $`w_S`$ implies (1). In direction $`v`$ the right derivative of a polytope support at $`w_S`$ equals the support of its face there at $`v`$. In the finite vertex list all strict losers stay behind for sufficiently short positive steps. Taking every $`v`$ gives equality of the two face supports. Thus shrinking a positive radius, even separately at each size, cannot avoid this necessity. At the center alone, numerical equality supplies only inclusion of the winning sums in the positive face.

Take $`S`$ to omit one vertex $`\ell`$. Connectivity of $`S`$ leaves exactly one edge from $`\ell`$ to the core. The tree face is the product of the complete core tree polytope and the simplex of attachments. Deleting the attachment coordinates by $`\pi`$ in (1) gives

```math
 \pi F_B(w_S)=P_{N-1}+\pi F_A(w_S).
```

Taking the preimage of an exposed face uses a free equation at that term's own optimal value. Composing its output with a linear map costs no inequalities. This proves the third row of the table. In particular, up to the shift by one vertex, asking for these entire faces for all sizes is already equivalent in asymptotic lift budgets to asking for full paired identities for spanning trees. No ambient leaf objective outside the permitted family is required.

## The prescribed negative term

In [the paired table](../paired-slack/trees.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` put $`Z=D^\top[-1,1]^N`$, where

```math
 (Dw)_i=N\sum_{j\ne i}w_{ij}-\sum_e w_e.
```

For $`s=|S|`$ these readings are $`(s-1)(N\mathbf1_{i\in S}-s/2)`$. Every sign is strict. Therefore $`F_Z(w_S)`$ is a point. With $`A=Z`$, the last projection is a translate of $`P_{N-1}`$. The positive cost in (1) is at least the **ordinary** extension complexity of $`P_{N-1}`$, even for a containing outer pair. This applies to any summand whose projected maximizing face is a point there. The earlier bound on the numerical table is compatible with this because its factorization does not exclude additional positive winners.

### Arbitrary polytopes in the weighted-degree image

More generally let $`A`$ lie in a fixed translate of the image of the transpose of the weighted-degree map. Thus $`a_{ij}=c_{ij}+d_i+d_j`$ for each $`a\in A`$, with $`c`$ fixed and $`d`$ variable. Even a positive-dimensional $`F_A(w_S)`$ in this class gives the same ordinary lower bound.

Inside (1) maximize the coordinate on edge $`o\ell`$ for a fixed core vertex $`o`$. All tree winners then have that attachment. On a sum output $`z=p+a`$ of this refined face put $`v=z-c`$ and use the core readings

```math
 r_{ij}=v_{ij}-v_{i\ell}-v_{j\ell}+\mathbf1_{i=o}+\mathbf1_{j=o}
        =p_{ij}-2d_\ell .
```

Write $`E_S`$ for all core edges. Add $`(s-1-r(E_S))/|E_S|`$ to each reading. This affine map returns exactly the core tree vector. Every core tree occurs because the negative refined face is nonempty and a full sum face allows every combination of its two winning terms. This argument uses two positive face equations and an affine projection. It also works when just the surviving negative face lies in the specified translate.

### Several forced leaves and the price domain

The earlier three-leaf argument uses a price $`u`$ of one on an attachment from each of three leaves to distinct core vertices, minus one on all other edges meeting a leaf, and zero within the core. This is not an unweighted center. For $`N\ge6`$ choose the center $`w_S`$ of the core omitting precisely these three leaves. On the tree face at $`w_S`$, the maximum of $`u`$ is three, attained by every core tree with those attachments. The two prices attain their separate maxima simultaneously on the target. Hence **every** price $`w_S+\epsilon u`$ with $`\epsilon\gt0`$ exposes exactly that refined target face. Taking $`\epsilon\|u\|`$ smaller than the prescribed radius places the test inside the ball for any norm.

For centers with (1) but no neighborhood hypothesis, take the $`u`$-face **inside** both sides of (1). This works because a face of a sum is the sum of the corresponding faces. Further exposed refinements work the same way. These operations do not assume that an arbitrary negative polytope implements the lexicographic tie break at the same ambient step size as the tree polytope. A claim about the isolated price $`u`$ on the outer pair would require its own justification.

## The first missing transfer

The projection of (1) retains the projected negative summand. To invoke an ordinary bound one needs an ordinary lift of the tree polytope, for example an affordable affine recovery eliminating that summand. A small lift for the latter by itself does not provide this recovery. Likewise the numerical matrix has the sum of two deficits, whereas the ordinary theorem uses the unchanged tree deficit. A column paired with one negative point cannot silently replace that point by a row optimizer. Compare [the segment shift and price translation](../comparison-scope/layer.md) at `82b8e1093f967fcc432a0040fd266a687dd0bd5a`. Its translated price is a valid test of a full identity but need not lie in a specified short neighborhood.

A common addition $`H`$ preserves supports in the difference and adds $`F_H(w)`$ to each winning face. It preserves both equality and inequality of the two compared faces since support functions of nonempty polytopes cancel. **Lift costs can change after redesign.** Start from the exact pair $`(P_N+Z,Z)`$ and add the complementary $`Q`$ to both sides. The new positive polytope is $`\Pi_{\binom N2}+Z`$, with the permutahedron lift plus $`2N`$ inequalities. The negative lift costs at most $`\mathrm{xc}(Q)+2N`$. Thus even retaining the old segments as a common factor is compatible with a cheap positive description. Removing the new common term would restore the old ordinary obstruction. Nothing licenses removal at no increase in the optimal positive budget.

For a concrete tie, take four vertices and omit vertex three using labels starting at zero. On the three core edges the projected winners in the exact identity are the hulls of the permutations of $`(1,1,0)`$ for the trees, $`(5,4,4)`$ for $`Q`$, and $`(6,5,4)`$ for the positive permutahedron. Indeed the three core levels come first. The greedy tree takes the first two, and every ordering within the block is allowed. To see that these readings exhaust the negative face, refine the price by any infinitesimal generic tie break. Every vertex of that face is exposed in this way. The positive hexagon is the sum of two triangles. Subtracting the unrelated negative reading $`(4,4,5)`$ from $`(6,5,4)`$ gives $`(2,1,-1)`$, which is not a tree reading. Whole-face equality does not promise arbitrary pointwise subtraction.

## Conditional numerical comparison

For $`n=N-1`$, the ordinary transfer for the prescribed term allows the following two comparisons from **one line of work**.

* [Pelleriti and Pokutta, arXiv v2, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2612.14834v2#page=2) give more than $`n^3/(10^{90}(\ln n)^7)`$ inequalities for $`\ln n\ge10^4`$.
* [The Hexagon edition, Theorems 4–6 and Corollary 3](https://hexagonmath.org/pdf/2612.04008v1#page=3) gives more than $`n^3/(10^{430}(\ln n)^3)`$ when $`\ln\ln n\ge500000`$.

These are preprint inputs for the **fixed-term** asymptotic estimate only. The unrestricted ordinary statements permit arbitrary real affine projections and unbounded extensions with equations free. Their associated layer tests keep all trees and unmodified subtour slacks at any single integral size between $`n/16`$ and $`n/8`$, allowing deletion of rows tight at up to a quarter of that size in prescribed trees. Our primary leaf row is outside that layer. It supplies the entire ordinary polytope on the smaller graph, where those internal layers are available. I checked the statements and hypotheses, without auditing their proofs or reported formalizations.

## Physical maxima are a separate account

With signed affine gates, one comparator needs one physical binary maximum, since the minimum is the sum minus that maximum. This gives a scalar graph of $`C`$ maxima for the positive support using the same size of sorting network as in [the lift](complement.md#lift-sizes). Separately [Hertrich and Sering, v5, Algorithm 1 and Proposition 4](https://arxiv.org/pdf/2102.06635v5#page=10), [journal](https://doi.org/10.1007/s10107-024-02096-x), give an established scalar minimum spanning tree computation. Negate prices and output for the maximum convention. At size $`j`$ the minimum over $`j-1`$ entries costs $`j-2`$ binary maxima, shared by all $`\binom{j-1}2`$ binary updates. Their total count through size two is

```math
 G=\sum_{j=3}^N\left(j-2+\binom{j-1}2\right)
   =\binom{N-1}2+\binom N3 .
```

One can output both scalar supports via $`h_Q=h_{\Pi}-h_{P_N}`$ at cost $`C+G`$ total, reusing the positive output. The difference alone can use $`G`$ by discarding the sorter. The prescribed segment term separately uses at most $`N`$ maxima for absolute values. These are upper counts on supplied graphs. No cost is multiplied by the number of ties or refinements. Under arbitrary redesign there is no scalar lower bound here from the size of either supplied graph. The proof preserving all faces is the polytope identity.

## Checks and status

[The main replay and Lean commands](complement.md#author-checks) cover the fractional test and the four-vertex tie. At six vertices [the replay](replay.py) finds 324 primary winners out of 1,296 trees on the three-vertex core test and three refined winners at each of three perturbation scales. From this directory run `python3 -B leaf.py` to check the single-leaf projection with a fixed translation. [That replay](leaf.py) checks zero and all basis vectors in degree space, every attachment and every core tree at four and six vertices, 45 and 4,375 checks. These are finite author tests. The affine recovery, arbitrary-size geometric deductions and resource counts are human proofs. Independent verification is open.

The search covered the published project records, semantic search, the local academic graph and primary sources for matroid summands, generalized permutahedra, complementary formulations, spanning-tree slack and signed scalar computation. Important local locators include `page:8c855c2393495e187625e0b3:15` for the known scale-one summand and `page:162e561bd549d16e0c607ae0:10` for the scalar comparison. I checked the preprint and journal citation records where identifiable. The index used arXiv 316 with updates through 29 December 2026, S2AG CS dated 10 November 2026 with citing years from 2020, Crossref-to-arXiv data from July 2026 and selected later citation pulls. Coverage is uneven. The arXiv near-cubic record had no resolved S2AG corpus ID and its local PDF and citation refreshes were pending at inspection. I used the two linked primary versions directly. Priority for the complementary lift count remains open.

A distinct next test would bound the cost when **both** sides must be near-quadratic. The present separation compares one small positive side with a polynomial negative allowance. It leaves that stronger simultaneous budget unresolved.
