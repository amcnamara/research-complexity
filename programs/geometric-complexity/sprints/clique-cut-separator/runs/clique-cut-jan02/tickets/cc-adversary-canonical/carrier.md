# The full table with one fixed quadratic part

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. There is a literal copy of the **entire signed promise** in positive canonical words whose loss polynomials on one section have identical constant and quadratic parts. Even restricted to that section **no two input words give the same polynomial**. This remains true after imposing the pair identities used in the proof. All varying fields can be incident to one vertex. Alternatively they can form disjoint four-cycles with constant singleton frequencies.

The two layouts preserve the complete shifted Hamming table, up to one explicit scalar, including at arbitrarily small positive decreases. Thus identifying inputs with equal section losses and allowing polynomial further cost still leaves the full problem. This strengthens the [canonical squares](../../reports/2027-01-02-canonical.md) of `d0926c5c4ef42eeb1013500c97093287f53984a5`, where distinct names could still have the same readings. It tests unrestricted shared products, with no charge to a specified remainder.

## Precise transfer

Use the [registered grid](../../../../MODEL.md#the-registered-test) at $r$ and $`d=\binom{3r}2`$. Let $\nu$ count ones in binary. Put
```math
      m=4+7\nu(r)+\nu(r^2),\quad T=dm,\quad
      R=2^{\lceil\log_2(16T)\rceil},\qquad S=8R+1 .
```
Write $`W_j`$ for the field width at size $j$. Use the source width $`b=W_r`$, or any $`b\le W_R/4`$ with $b$ positive. Work at sufficiently large sizes. The output uses size $`S=O(r^2\log r)`$ with its actual width. Every bit of this map is a constant, source bit or complemented source bit. For both layouts the second fields are zero, the first fields strictly positive and the total mass fixed. One may prescribe either of the following supports in advance by relabeling.

* A star of $32T$ edges. Each source bit occurs $`c=16m`$ times.
* A union of $32T$ vertex-disjoint four-cycles. Each source bit occurs $`c=64m`$ times. The singleton frequencies are constant across the image.

Each inclusion of a promised word and its converse hold. In particular **all** encodings of zero and every genuine mixture go to genuine arrays, and free corners go precisely to free corners within the image. The designated cuts are assignments of independent bits, realized by choosing the two signs of each axis oppositely, all markers and no fillers. Among their readings the only varying coefficients are slopes on a fixed list of extra axes. Each extra axis interacts with just two data axes. Every other cut has positive loss.

Let $p$ be the minimum number of inequalities for the source separator and $`p_{\rm im}`$ the cost testing only the two image lists in the larger cube. Write $H$ and $`H_{\rm im}`$ for their actual distances. Then
```math
 \begin{aligned}
 p_{\rm im}&=p, \qquad H_{\rm im}=cH,\\[0pt]
 \mathrm{rank}_+(H_{\rm im}-ce\mathbf 1)
            &=\mathrm{rank}_+(H-e\mathbf 1)
             \qquad\text{for every admissible }e\gt0 .                \qquad (17)
 \end{aligned}
```
Indeed the literal map takes the whole cube to the larger cube, and reading one copy of each bit is an affine left inverse on the image. One can send a source lift forward by affine projection, or intersect an image lift with the literal equalities and pull back. The larger cube already forces all source bounds. Even unbounded fibers cause no change. In the rank comparison the lists correspond bijectively, and rescaling a factor on one side preserves width. Both proofs keep one witness per word across all comparisons. Restriction to **canonical nonnegative source words alone** gives the same equalities for those lists, so novelty does not depend on retaining equivalent signed names.

## From a fixed marginal to one variable slope per changing edge

Start with the [precursor](../../reports/2027-01-02-canonical.md#the-physical-words) at size $R$. Write $B$ for its actual positive array on $3R$ labels. Its varying edges $`\mathcal E`$ are the edges of $4T$ disjoint squares, so $`|\mathcal E|=16T\le R`$. All vertex sums and the mass are fixed. On each changing edge the input-dependent block has value
```math
             z_e=2^{h_e}q_e,\qquad 0\le q_e\le 2^b-1,
```
where $`q_e`$ is one of the source unsigned fields or its digitwise complement. In particular $`B_e-z_e`$ and $`\sum_e z_e`$ are constant. Each source bit appears on $8m$ such edges.

Here are the precursor details used in that count and in the promise. Its polynomial for the smaller signed array $Y$ has terms
```math
      Y_{ij}\big(2(1-u-v+uv)+r(u+v-1)(x_i+x_j)+r(r-1)x_i x_j\big).
```
Expand $r(r-1)=r^2-r$ by signed powers. The four initial terms, six multiples of $r$ and final difference give $m$ terms per edge. Each of the two source fields of a term uses two copies of a square with endpoint choices $(s,0)$ and $(t,0)$ to realize its product $st$. The alternating edge signs cancel the row sums and read exactly the signed product. For negative entries use the complemented block and subtract its fixed cap on the corresponding crossed edges between copies. This keeps the row sums zero, reads the same product and leaves eight literal blocks per unsigned term. The scaled tight center, its kernel and the reverse implication are those of the [matching proof](../../reports/2027-01-02-matching.md#independent-physical-edges) at `04b9610cfb05ceb03bec7b2130abf69ba5695325`. In particular the precursor preserves all three classes. Below we give the reverse argument allowing even the extra pair axes, which includes the original argument with no pair axes.

For the **new** section take $3R$ data bits $x_i$, two controls $u,v$ and one axis $`w_e`$ for each changing edge. Set $`D=R(R-1)`$, $`\Theta=2^{W_R+1}`$ and
```math
 \begin{aligned}
 P_B&=\sum_{i\lt j} B_{ij}
            (2(1-u-v+uv)+R(u+v-1)(x_i+x_j)+Dx_ix_j),\\[0pt]
 Q_e&=x_i x_j+3w_e-2x_iw_e-2x_jw_e,\qquad e=\{i,j\},\\[0pt]
 \Phi_B&=P_B+D\sum_{e\in\mathcal E}
                 \big(B_e(w_e-x_ix_j)+\Theta Q_e\big).
 \end{aligned}                                                       \qquad (18)
```
These are unnormalized readings. The fixed vertex sums fix every coefficient of $`P_B`$ other than the data pairs. Equation (18) cancels the changing pair coefficients. Hence **only** the linear terms $`DB_e w_e`$ vary. The slopes recover $B$ and thus every source word. Even after setting $`w_e=x_i x_j`$, the resulting polynomial $`P_B`$ has all $`DB_{ij}`$ as data-pair coefficients. Thus agreement after this substitution would already imply identical words. Forgetting the entire inconsistent part does not identify any two.

The [pair penalty](fields.md#genuine-readings-with-the-same-quadratic-part) satisfies $`Q_e\ge|w_e-x_i x_j|`$ with zero exactly at consistency. As $`\Theta\gt B_e`$, inconsistent choices strictly increase the reading for the same data and controls. At consistency, one control reads $`D\sum B_{ij}x_ix_j`$, both give nonnegative terms and no controls give $D$ times the homogeneous cut loss of $B$. Thus the negative-reading test is exact in both directions. The earlier application of this same control formula to the signed input detects negative coordinates with one control and just the two offending labels. No rounding is involved.

## Genuineness in both directions

First suppose $B$ has a genuine decomposition. A mask $A$ of size $R$ contributes
$`Dg(u+v+\sum_{i\in A}x_i)`$ to $`P_B`$ at unit weight, by expanding $`g(j)=(j-1)(j-2)/2`$. This is a hit reading in size $S$ after filling the unused slots. Grouping coefficients in (18) gives
```math
       \Phi_B=P_B+D\sum_{e\in\mathcal E}
            \left((\Theta-B_e)Q_e+B_e(Q_e+w_e-x_ix_j)\right).
```
Each added summand is genuine on the section. Indeed
```math
 \begin{aligned}
 Q_e&=g(x_i+x_j+1-w_e)+w_e(1-x_i)+w_e(1-x_j),\\[0pt]
 Q_e+w_e-x_i x_j&=2w_e(1-x_i)+2w_e(1-x_j).
 \end{aligned}
```
A product of two literals is a hit reading using the two opposite literals. The physical realization below turns this representation into a genuine array.

Conversely suppose that $`\Phi_B`$ is a nonnegative sum of mask readings. Restrict to consistent choices, where it gives $`P_B`$. A positive atom reads $g(h)$ with
```math
          h=a+\alpha u+\beta v+\sum_i d_i x_i+
                                     \sum_{e\in\mathcal E} b_e x_i x_j .
```
Before restriction the last monomials were independent bits. All slopes are integers and the **unrestricted hit count** is nonnegative at every assignment. We use this last fact twice.

At empty data and nonempty controls the total is zero, as it is at any data singleton with exactly one control. Every atom must therefore have counts one or two at these assignments. Write $`l=a+\alpha`$, $`l'=a+\beta`$, $`l''=a+\alpha+\beta`$. Then $`a=l+l'-l''`$ is in $`\{0,1,2,3\}`$. Put $`b'=g(a)\in\{0,1\}`$.

The mixed coefficient at controls $u$ and data $x_i$ is $`\alpha d_i`$, since all pair bits vanish at a singleton. If $`l\ne l'`$ then $`d_i=0`$ for every $i$, since $`l+d_i,l'+d_i`$ are also counts one or two. If $l=l'$ and $\alpha$ is nonzero there are just two possibilities.

* At $a=0$ both control slopes are one and $`d_i\in\{0,1\}`$.
* At $a=3$ both control slopes are minus one and $`d_i\in\{0,-1\}`$.

Thus $`\alpha d_i`$ is zero or one and can be one only when $b'=1$. Let $J$ be the indices giving one and $`j=|J|`$.

**Pair bound.** At data $`\{i,j'\}\subseteq J`$ and just control $u$, the atom contributes at least one. In the first case the count is $`3+b_{\{i,j'\}}`$, with an absent slope interpreted as zero. A present slope is nonnegative by turning on just the independent pair bit in the unrestricted count. In the second case even having two such indices is impossible. Turn on both controls and these two data bits but leave **all** independent pair bits zero. The count would be $3-2-2=-1$. This argument allows arbitrary repetitions of signs, copies and markers. Substituting pair bits first and then assuming linear hit counts would lose the argument.

Let $M=2\sum B_{ij}$. Sum with the positive atom weights, denoting the weighted sums by angle brackets. For each atom let $p$ now denote the sum of its readings at all data pairs with control $u$ alone. From the constant, total mixed coefficient and these pair values of $`P_B`$ we get
```math
       \langle b'\rangle=M,\qquad
       \langle b'j\rangle=RM,\qquad
       2\langle p\rangle=R(R-1)M.
```
The pair bound gives $`2p\ge b'j(j-1)`$. Therefore
```math
       \left\langle b'(j-R)^2+
                            \left(2p-b'j(j-1)\right)\right\rangle=0.
```
Both terms vanish atom by atom. The active atoms have exactly $R$ indices in $J$, and every pair value attains its own lower bound because all excesses are nonnegative. Inactive atoms give zero on all these pairs. The pair values of the total are $`DB_{ij}`$. Dividing by $D$ recovers an actual clique mixture for $B$. No approximation, fixed support of the input law or decomposition oracle is used.

## Putting the slopes in actual unsigned fields

For either layout use $`3R+2+|\mathcal E|`$ axes with one physical endpoint per sign. Let $`C_S=\binom S2`$. An edge whose endpoints have selections $s,t$ reads
```math
                   1/C_S-(s+t)/(S-1)+st .
```
Write $U$ for the vector of variable unsigned blocks. It suffices to realize **differences** in (18). At two inputs, writing $\delta$ for the difference, this means
```math
        \mathrm{loss}(\delta U)=D\sum_{e\in\mathcal E}\delta z_e w_e,
                     \qquad \sum_{e\in\mathcal E}\delta z_e=0.       \qquad (19)
```

**Star.** Use a common filler. For each $e$ put $`(S-1)R^2 z_e`$ on its edge to endpoint $1-w_e$ and $`(S-1)Rz_e`$ on its edge to endpoint $w_e$. The two weights give slope $`(R^2-R)z_e`$ and a constant proportional to $`z_e`$ with the same proportionality for every $e$. This proves (19) and constant mass. Both multipliers are powers of two, so the two edges simply shift the block. One may also split the center among different fillers without changing the proof, for instance to use a matching.

**Four-cycles.** Use two disjoint squares per changing edge $e$. In one square take left choices $(1,0)$ and right choices $`(w_e,0)`$, using one marker, two fillers and the endpoint. In the other use new labels with the opposite endpoint $1-w_e$. Write $`L_e=2^{h_e}(2^b-1)`$. Use the following blocks, with the indicated multipliers.
```math
                \begin{pmatrix}z_e& L_e-z_e\\[0pt]
                              L_e-z_e& z_e\end{pmatrix},
                \qquad R^2\ \text{on the first},\quad
                       R\ \text{on the second}.
```
Every vertex sum is fixed. The differences cancel constant and linear parts of the edge readings, leaving $`\delta z_e(R^2w_e+R(1-w_e))`$. Summation proves (19). Each edge shifts or complements the source block exactly. The two layouts use two or eight copies respectively for each of the earlier $8m$ occurrences.

**Room and fixed corrections.** Reserve two neutral markers and $S+2$ neutral fillers for fixed constructions. The endpoint labels, these neutral labels and up to six extra labels per changing edge use at most
```math
       2(3R+2+|\mathcal E|)+2+(S+2)+6|\mathcal E|\le 3S .
```
Assign remaining labels as fillers. Take the sum $Z$ of all tight masks from [the marker and literal list](../../reports/2027-01-02-matching.md#the-tight-cuts-and-the-kernel), including every filler completion. All edges are positive in $Z$. Its zero cuts are exactly the designated choices. Indeed the one-marker patterns allow at most two selected fillers, and avoiding them forces every marker. Two markers then exclude all fillers. Each whole pair with and without one marker forces opposite choices.

Choose the all-zero source word as reference and use subscript zero for its evaluations. Let $`G_0`$ be a fixed signed integral sum of masks reading $`\Phi_{B_0}`$. Use the monomial expansion, taking the empty nonfiller pattern, a zero endpoint or two zero endpoints, completed with neutral fillers. Their readings are respectively one, the corresponding variable and the product. These masks avoid every variable edge. For each such edge $f$ take a tight mask $`I_f`$ containing that edge and no other variable edge. For an edge between marker and endpoint use those two labels. For marker and filler include them both. For an endpoint and filler add one neutral marker, and for two fillers do likewise. Complete only with neutral fillers. This covers the star and both squares, including any fixed complementary shifts.

Now use the actual array
```math
          2^{\lfloor W_S/2\rfloor} Z
                +G_0+U-U_0+\sum_f (U_0)_f I_f .                       \qquad (20)
```
Its readings are (18) by (19), since the last sum reads zero on the section. On the variable edges the last sum cancels the reference subtraction exactly, and $G_0$ is absent there. Thus the low blocks are precisely $U$ with **no borrow or carry** into the center. Every other entry is fixed. All these conclusions hold even at the cancellation endpoints and the zero word.

**Size estimates.** The perturbation of any entry or reading, and the weight in the genuine representation when it exists, are bounded by $`2^{W_R}`$ times a polynomial in $S$. For the representation use $`\sum B_{ij}/\binom R2`$ as the mass of any old decomposition. The tight center uses at most $`2^{3S}`$ masks. The registered formula gives $`W_j=(c_0+o(1))j^7`$ with $`c_0\gt0`$ by expanding the leading term from the height bound. Thus every entry is positive and fits, and all other cuts are strictly positive. When a genuine representation of (18) exists, subtract it from the perturbation. By the [kernel argument](../../reports/2027-01-02-matching.md#the-tight-cuts-and-the-kernel) this difference is in the span of tight masks. In an independent basis, an invertible integral row minor has absolute determinant at least one. Expanding a replaced column bounds the absolute coefficients by $`\binom{3S}2!\,2^{W_R}`$ times a polynomial in $S$, below the center weight. This proves genuineness of (20) and completes (17).

There is polynomial bit work to print the literal substitutions, even charging all output digits. Compute both centers by counting completions containing a given edge with binomial coefficients over patterns of size at most three. Use the explicit expansions for $G_0$, the individual masks $`I_f`$ and integer shifts of the specified lengths. Every coefficient used for generation fits $`O(W_S)`$ bits. The inverse and the generation use no unknown mixture weights or solving for a basis. The basis bound certifies existence alone.

## What is transferred

At consistency and with the two outer controls zero, the reading is $D$ times the homogeneous cut loss of $B$. On the inner designated cuts this is $`2D`$ times the signed-source polynomial of the precursor. Thus at a fixed source array the entire family of original readings is present with a common positive scale. For original mixtures of fixed positive mass, normalization only introduces another common positive factor. The signs, vanishing, ties, strict losses and common choice of a winner in these comparisons are preserved. This is a statement about the promise and the comparisons, with no upper claim for a different full objective family.

The [single-section reuse](../cc-parabola-overlap/section.md) at `72dd088bc2b1925942626cdeb4bd0d6a0f18fd4c` can identify every equal polynomial within the displayed section, with polynomial extra digit work, without removing a single comparison from (17). For another chosen family, one still has to account for the map to that family and its remaining tests. There is no lower bound here on the cost of choosing a different family. The [earlier folding](../cc-adversary-sharing/common.md) already pays for alternative signed names with linear overhead. The point of (17) is that an arbitrary simultaneous payment or obstruction on **one fixed interaction matrix**, with the stated physical bit layout and exact choices of positive scale, transfers in both directions to the entire source table. The rate of either cost remains open.

## Checks and sources

[Carrier.lean](Carrier.lean) checks the mixed coefficient cases at a singleton, the crucial pair bound with the two unrestricted counts, the global finite weighted equality forcing the clique size, and the affine identity for one star. The decomposition, interval of field sizes, physical construction and full reduction are by hand. [carrier.py](carrier.py) checks 108 admissible small mask patterns, 7,168 differences including inconsistent choices, 3,906 literal distance pairs and 95,232 joint physical readings at reduced sizes. It imports the [precursor cycle](../../reports/canonical_slice.py) at the stated revision. I also reran that file, including its 4,032 readings, and the [matching checks](../../reports/matching_slice.py). These are local controls. Use the [pinned commands](parity.md#provenance-and-checks) with `Carrier.lean` and `carrier.py`.

The penalty is classical and the [identities and source trail](fields.md#scope-and-checks) apply here. I searched the program and cumulative indexes for fixed interactions, product coordinates and preservation of nonnegative rank, and checked the offline title and citation records including the [Boros and Gruber preprint](https://arxiv.org/abs/1404.6538) and its repository DOI. Reference lists for the latter were empty. The [coverage limitations](parity.md#provenance-and-checks) apply. The new steps proposed here are the fixed-interaction carrier for the entire promise, its reverse pair argument and the literal physical realizations with equality of costs. Priority and independent verification remain open.
