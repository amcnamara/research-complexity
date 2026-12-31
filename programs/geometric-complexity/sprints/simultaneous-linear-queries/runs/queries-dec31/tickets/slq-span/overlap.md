# The angle between readings that are selected together

**SPAN · author result.** A cheap scheme must put substantial weight on pairs of groups whose **spans** overlap after a common change of coordinates. This holds for every way of grouping the selected readings, even if group membership depends on the query. The bound below uses the entropy of the group labels and the actual angles between their spaces. As a corollary, a constant upper bound on joint-to-product ratios forces $`\Omega(u^{3/2})`$. The frequency corollary for individual readings also follows from [RIGIDITY, (6)–(7)](https://github.com/amcnamara/research-complexity/blob/bc6bd222944c6dd6aea8e0ddb52e36ccf52a8717/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-rigidity/rank.md), by a different argument that also permits local suppression. The contribution sought here is the weighted overlap test for an arbitrary finite collection of subspaces. Neither proof establishes an unrestricted power lower bound.

## Statement

Draw $a$ uniformly from the **whole** grid of [the brief](../../../../SPRINT.md). Put $`d=u(u-1)`$ and assume $`u\ge 12`$. Fix any finite collection of subspaces $`U_i`$ of the real matrix space, with $`d_i=\dim U_i`$. For each $a$ choose a set $`J_a`$ of labels such that

```math
 E_a=\{az^\top:z\in\mathbb R^u\}\ \subseteq\ \sum_{i\in J_a} U_i .
```

Let $`p_i=\Pr[i\in J_a]`$ and $`p_{ij}=\Pr[i,j\in J_a]`$. Drop unused labels and use natural logarithms. Write

```math
 s=\sum_i p_i d_i,\qquad H=\sum_i p_i d_i\log(2e/p_i).
```

For each query one may partition its list into arbitrary subsets and label each by the subset itself, taking $`U_i`$ to be its span. Subsets for different queries can overlap. Then $s$ is at most the worst list size. For singletons with $`L\le u^3`$ readings, $`H\le s\log(2eL/s)`$ by concavity, omitting zero readings. Larger collections are allowed without enlarging the physical store when their spaces come from the actual list this way.

There is a linear map $T$ of rank at least $`3d/4`$ killing matrices with equal rows, such that with $`P_i`$ the orthogonal projector onto $`T U_i`$ and $`c=8s/d`$,

```math
 \sum_i p_i P_i\preceq c I,\qquad\space
 \sum_i p_i\log(2e/p_i) P_i\preceq (8H/d) I.                       \qquad (3)
```

For **every** such $T$ define

```math
 O=\sum_{i\ne j}p_{ij}\,\mathrm{tr}(P_iP_j).
```

Then

```math
 \boxed{\displaystyle 1\le 144 H/d+6 O/u.}                       \qquad (4)
```

The trace is the sum of squared inner products across any orthonormal bases of the two image spaces. Ordered pairs are counted. If $`p_{ij}\le\beta p_i p_j`$ for distinct labels, (3) gives $`O\le\beta\,\mathrm{tr}((\sum_i p_i P_i)^2)\le 8\beta s^2/d`$, so

```math
 1\le 144 H/d+48\beta s^2/(du).                                   \qquad (5)
```

In particular, for singletons with $`s=o(u^2/\log u)`$ one must have $`O=\Omega(u)`$ even after balancing. If $`s=o(u^{3/2})`$, pairs with unbounded ratios must contribute. Large ratios on pairs of orthogonal spaces alone cannot do this. For singletons, or any grouping with $`H=o(u^2)`$, uniformly bounded ratios imply the proposed $`\Omega(u^{3/2})`$ threshold. The issue is to control $O$ for some grouping without assuming those ratios.

## 1. Balance the available subspaces after a common deletion

First quotient out the equal-row space, leaving dimension $d$. Write $`V_i`$ for the images and set $`w_i=p_i(1+(s/H)\log(2e/p_i))`$. The total weighted dimension is at most $2s$. Choose a subspace $B$ maximizing

```math
 \sum_i w_i\dim(V_i\cap B)-c\dim B,
```

taking largest dimension among ties. There are finitely many possible objective values. The maximum is nonnegative, so $`\dim B\le d/4`$. Pass to the quotient by $B$. Its image spaces $`W_i`$ obey, for every nonzero subspace $F$ there,

```math
 \sum_i w_i\dim(W_i\cap F)\lt c\dim F.                             \qquad (6)
```

Indeed lifting $F$ to its preimage gives a strictly worse objective than $B$, and the increment in each intersection dimension is exactly $`\dim(W_i\cap F)`$.

Use an orthonormal column basis $`Q_i`$ of each $`W_i`$, dropping zero images. Minimize over positive definite symmetric matrices $A$ on the quotient the function

```math
 \mathrm{tr}(A)-c\log\det A+\sum_i w_i\log\det(Q_i^\top A Q_i).
```

Here and below all minimizations are in finite dimension. To check existence along an escaping sequence, pass to convergent eigenbases with eigenvalues in increasing order. In the limiting basis choose pivot rows of each $`Q_i`$ greedily from **last to first**. The number in the first $k$ rows is then $`\dim(W_i\cap F_k)`$ for the first $k$ limiting axes, by rank-nullity on the remaining coordinates. The squared pivot minor stays bounded below by a positive constant. Cauchy–Binet bounds the corresponding log determinant below by a constant plus the sum of the pivot log eigenvalues. Write $`x_j`$ for the positive part of minus the log eigenvalue at $j$, appending a final zero. The resulting contribution from negative logs, including the term with coefficient $`-c`$, is

```math
 \sum_k (x_k-x_{k+1})\space
      \left(c k-\sum_i w_i\dim(W_i\cap F_k)\right).
```

This is at least a positive constant times $`x_1`$ by (6). The trace dominates the negative contribution from positive logs if the largest eigenvalue diverges. Thus no escaping sequence can have bounded objective above. At a minimum differentiate in all symmetric directions and multiply the equation on both sides by $`A^{1/2}`$. The result is $`A+\sum_i w_i P_i=c I`$, since the projector uses the columns of $`A^{1/2}Q_i`$. Take $T$ to be the two quotients followed by $`A^{1/2}`$. This proves (3).

## 2. Normalize the query maps without assuming good conditioning

Fix any $T$ as in (3), including the rank and equal-row conditions. Let $`M_j z=T(e_j z^\top)`$ for $`1\le j\le u`$. For an output subspace $B$ write $`M(B)=\sum_j M_j B`$. Minimize $`\dim M(B)-2\dim B`$ over $B$. Its value is at most zero, so $`\dim M(B)\le 2u`$. On an orthogonal complement $Z$ we have $`\dim M(F)\ge2\dim F`$ for every $`F\le Z`$, by testing $`B+F`$ in the minimum. Also $`r=\dim Z\ge (3d/4-2u)/u\ge u/2`$ by rank. Restrict the $`M_j`$ to $Z$.

Minimize over positive definite $X$ on $Z$

```math
 \log\det\left(I+\sum_j M_j X M_j^\top\right)-\log\det X .
```

For existence, order the eigenvalues $`b_k`$ of $X$ decreasingly and pass to a convergent sequence of eigenbases as above. Among the vectors $`M_j v_k`$ for limiting eigenvectors $`v_k`$, greedily choose independent columns, scanning $k$ in order. Each prefix through $k$ yields at least $`2k`$ columns. Stop after the eigenvalues above one, passing to a subsequence with this cutoff fixed. Complete the chosen columns by columns of the identity to a basis. The resulting minor is bounded away from zero before the eigenvalue factors. Cauchy–Binet on the concatenation of the identity and the scaled columns bounds the first log determinant below by a constant plus $`2\sum_k\max(0,\log b_k)`$, using the prefix counts. Subtraction of $`\log\det X`$ therefore leaves at least a constant plus $`\sum_k|\log b_k|`$.

At the minimum put

```math
 C=\left(I+\sum_j M_j X M_j^\top\right)^{-1/2},\qquad\space
 N_j=C M_j X^{1/2}.
```

The first equality below follows by differentiation and the second by multiplication.

```math
 \sum_j N_j^\top N_j=I_r,\qquad\space
 \sum_j N_j N_j^\top=I-C^2\preceq I,\qquad\space
 \mathrm{tr}(I-C^2)=r.                                           \qquad (7)
```

The contraction $C$ can be severe. Its cost on the selected readings will be measured using (3).

## 3. Compare the captured energy with the overlap

Center the independent coordinates of $a$ and divide by their common standard deviation, obtaining $`x_j`$ of mean zero, variance one, magnitude at most $`\sqrt3`$ and fourth moment at most three. Set $`Y=\sum_j x_j N_j`$ and $`A=YY^\top`$. The equal-row condition gives $`\mathrm{im}\,Y\subseteq C T E_a`$. By (7),

```math
 \mathbb E\,\mathrm{tr}(A)=r,\qquad\space
 \mathbb E\,\mathrm{tr}(A^2)\le 3r .                              \qquad (8)
```

For the second bound expand the fourth moment. The pairing traces from adjacent pairs, summed over indices, are $`\mathrm{tr}((\sum N_j N_j^\top)^2)`$ and $`\mathrm{tr}((\sum N_j^\top N_j)^2)`$, each at most $r$. The crossed terms $`\mathrm{tr}((N_i N_j^\top)^2)`$ are at most $`\|N_i N_j^\top\|_F^2`$, also summing to $r$. The correction on four equal indices is nonpositive.

Write $`G_0=\sum_{i\in J_a}P_i`$, $`G=C G_0 C`$. For every fixed scalar linear form $`h^\top x`$, symmetry and $`\cosh t\le e^{t^2/2}`$ give the tail bound $`2\exp(-v/(6\|h\|^2))`$ for its square above $v$, for nonzero $h$. On an event of probability $p$ bound the joint tail by the minimum of $p$ and that expression, then integrate. This costs at most $`6p\log(2e/p)\|h\|^2`$ including the indicator. Apply this entrywise to $`P_i C Y`$ on the event selecting $i$. It follows from (3) and (7) that

```math
 \mathbb E\,\mathrm{tr}(AG)\space
 \le 6\sum_i p_i\log(2e/p_i)\sum_j\|P_i C N_j\|_F^2\space
 \le (48H/d)r.                                                    \qquad (9)
```

Let $`m=\mathrm{tr}(G_0)`$, $`\delta=m-\mathrm{tr}(G)`$ and $`o=\mathrm{tr}(G_0^2)-m`$. We have $`\mathbb E o=O`$ by expanding the square, and $`\mathbb E\delta\le c r`$ by (3) applied against $`I-C^2`$. Also $`\mathrm{tr}(G^2)\le m+o`$ by contraction. With $P$ the projector on the range of $G$, we have $`PG=G`$, $`AP=A`$ by coverage and $`\mathrm{tr}(P)\le m`$. In particular

```math
 \mathrm{tr}((P-G)^2)\le o+2\delta,\qquad\space
 6\,\mathrm{tr}(A)\le 6\,\mathrm{tr}(AG)+\mathrm{tr}(A^2)+9(o+2\delta).\space
                                                                    \qquad (10)
```

The second inequality expands $`0\le\mathrm{tr}((A-3(P-G))^2)`$. Taking expectations and using (8)–(9) gives $`1\le96H/d+3O/r+6c`$, which implies (4). No independence of the selected labels or lower singular value bound was used.

## 4. Adverse test and first missing step

Use [CONSTRUCT's table](https://github.com/amcnamara/research-complexity/blob/25edad1cd6c1e951330dc872b752f1312f198a32/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-construct/construction.md), also found by [TENSOR](https://github.com/amcnamara/research-complexity/blob/e45cfb1a888ab3eb8c60c6a2328d052900ef5d57/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/proof.md). Use the fast branch and full tiles. All column tiles share the same address vector for a given row tile and leaf. Fix the leaf taking product three at every level. Its left form takes the low digit of row zero. The label with all $g$ components one has probability $`(1/t+O(1/K))^g`$ for $`K=u^4`$, and two distinct column tiles share the event. The ratio thus diverges.

Bundle all column tiles for the same leaf and address into a single label. Compare the previous leaf to the one changing just its final product to five. Its left form takes the sum of the two low digits of row zero. In each component, the first event has probability $`1/t+O(1/K)`$, the second $`2/t^2+O(1/K)`$, and the joint event $`1/t^2+O(1/K)`$ by counting residues modulo $`t^2`$. Both addresses are nonzero. Independence across the $g$ components makes the ratio $`((1+o(1))t/2)^g`$. Hence eliminating the obvious duplicate events still leaves large ratios. These rare pairs alone need not supply large weighted overlap.

At the other extreme use one label per row tile and entire local query, with space the span of all that tile's selected leaf matrices. Distinct tiles give independent labels and alternatives on the same tile are disjoint. But every nonzero full tile value requires at least $u$ dimensions and has probability $`K^{-tg}`$. The $`\lfloor u/(tg)\rfloor`$ full tiles already give $`H=\Omega(u^2\log K)`$. This regrouping pays too much. Neither test is a lower bound for all regroupings.

To remove the extra hypothesis it would suffice to show that for every putative $`o(u^{3/2})`$ scheme there is a regrouping with $`H=o(u^2)`$ and one balancing map satisfying (3) with $`O=o(u)`$. Only the total overlap matters. For example, pairs with ratios at most $`\eta u^3/s^2`$ contribute at most $`8\eta u^3/d`$ by (3). One can restrict the search for costly overlaps to the remaining pairs. The [joint loss example](loss.md) prevents charging them by adding the original query dimensions.

## Verification and comparison

[Overlap.lean](Overlap.lean) proves the second inequality of (10) directly for real symmetric matrices from the stated products and trace bounds, using nonnegativity of the trace of a symmetric square. It does not verify the minimizations, probability estimates or asymptotic applications. Both axiom reports give only `propext`, `Classical.choice` and `Quot.sound`. Run from the checkout root with the adjacent Mathlib build.

```sh
d=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-span
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Overlap.lean")
node graph/github_math.cjs "$d/overlap.md"
```

The projection comparison builds on RECURSE's [sign test (20)](https://github.com/amcnamara/research-complexity/blob/84256cd220b5ec5739d76f49bfd178853459c594/programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse/subspaces.md), read at `2bd7508b0fec6dd454d9c441a1be88bca1313bd2`. The new step here allows an arbitrary large-rank linear image by normalizing the query maps and charging the contraction on the selected groups. RIGIDITY's independent proof uses scaled decoder row spaces and group frequencies. The shared frequency implication should not be counted twice.

[Dvir and Hu, Theorems 1.4 and 3.8](https://arxiv.org/pdf/1412.0795#page=15) balance subspace projections using the convex hull of admissible indicators. Here the activation weights can involve dependent groups. We delete a common subspace and prove the needed one-sided estimate from (6). [Dvir, Garg, Oliveira and Solymosi, Theorem 1.4](https://arxiv.org/pdf/1610.08923#page=3) bounds the rank of a block design matrix with a row support cap, a well-spread collection of blocks per column and a pair intersection cap. Arbitrary lists give neither the spread nor the pair cap. Our estimate keeps a weighted overlap in the conclusion and uses no such blocks as an input. These are comparisons, not assumed external steps. Priority remains open.
