# A width tradeoff using the joint space across cuts

**INTERSECT · arbitrary supports, real coefficients.** Use [the two residual families and the test decoder](local.md) at `73442bdda74d19e8b278e93b913483e988f17bb7`. The [overlap bound](overlap.md) charges the dimension of the sum. Here we charge just the part which cannot be written as two pieces confined to opposite sides of a cut.

Let $`K=\sum_j K_j\subseteq\mathbb R^b`$. Take any tree with $b$ leaves indexed by the physical inequalities and with internal degree three. An edge splits the coordinates into $S$ and $`\bar S`$. Define

```math
 \begin{aligned}
  \kappa_K(S)&=\dim K-\dim(K\cap\mathbb R^S)-\dim(K\cap\mathbb R^{\bar S}),\\[0pt]
  w(K)&=\min_{\rm trees}\max_{\rm edges}\kappa_K(S).                    \qquad (18)
 \end{aligned}
```

Use zero width for a singleton. This is the branchwidth convention without an extra one, as in [Kashyap, equation (4) and the branchwidth discussion](https://arxiv.org/pdf/0711.1383#page=17), here applied to a real subspace. In particular the cut charge is the dimension of a quotient in **one joint space**. Adding individual cut charges over labels can overcount.

**Theorem.** Under the exact relation test with one section, for $`d=m^2`$,

```math
                b\ge \frac{e\,p d}{256(1+w(K))^{1/4}} .                \qquad (19)
```

This gives $`\omega(pm^{3/2})`$ if $`w(K)=o(m^2)`$, and cubic order at balance for bounded branchwidth. There is no branchwidth assumption on the statement of (19). It gives no strict asymptotic improvement when the width parameter in the denominator is quadratic or larger. In particular, a space of very large total dimension decomposed into independent small coordinate blocks does not suffice. If the blocks have size at most $s$, group the leaves by blocks so each cut splits at most one block and use $`w(K)\le s`$. Adding $f$ arbitrary dimensions to such a space increases each cut charge by at most $f$.

## A contraction for an arbitrary family of mixed forms

Let $`\mathcal A`$ be a $k$-dimensional real linear space of $`m\times m`$ matrices, $`k\ge1`$, and put $`R=\lceil\sqrt k\rceil`$. There is a choice of side such that evaluating every matrix on the same $R$ vectors on that side has rank at least $`k/2`$ as a linear map out of $`\mathcal A`$. Evaluations on the left mean $`A\mapsto (x_t^\top A)_{t=1}^R`$, with the transpose convention on the right.

On the left choose vectors successively to maximize the rank increment on the current kernel, stopping once at least $`k/2`$ has been reached. If each increment is at least $`\sqrt k`$, this takes at most $R$ steps. Otherwise let $`\mathcal B`$ be the kernel just before an increment of size $`r\lt\sqrt k`$, achieved by $x$. If this step suffices, stop. In the other case $`\mathcal C=\{A\in\mathcal B:x^\top A=0\}`$ has dimension greater than $`k/2`$.

Every row of every matrix of $`\mathcal C`$ lies in

```math
                     U=\{x^\top A:A\in\mathcal B\},\qquad \dim U=r.
```

Indeed take $`A_1,\ldots,A_r`$ representing a basis at $x$. If $`u^\top A\notin U`$ for $`A\in\mathcal C`$, the evaluations of this list and $A$ at $`x+t u`$ have an $`(r+1)`$-minor with nonzero linear coefficient. Its linear term takes the perturbed last row and unperturbed first rows, since $`x^\top A=0`$. For some real $t$ this contradicts maximality. Choose $r$ right coordinate vectors separating $U$ by pivots. Right evaluation is now injective on $`\mathcal C`$ and so has rank greater than $`k/2`$ on $`\mathcal A`$. Pad with zeros to reach $R$. This proof only needs one change of side.

## Cost of a mixed rank, without requiring a full square of outputs

On uniform binary words suppose a vector-valued function $`f=\sum_i v_i z_i`$ is affine on each bank separately. Let $k$ be the rank of its mixed coefficient map, taking the matrix units to the four-term differences at the unit words and zero. Write $`p_i=\Pr[z_i\ne0]`$. Then

```math
                    k^{3/4}\le48\sum_i\sqrt{p_i}.                       \qquad (20)
```

For $`k\gt0`$ apply the contraction just proved to the $k$-dimensional space of scalar mixed forms obtained by taking linear functionals of $f$. Orient accordingly. Take $R$ independent quadruples of uniform words and sum the mixed differences of $f$. Given the left words and the primed right words, this sum is affine in the unprimed right words. Its expected linear rank is at least $`k/4`$. In fact a minor of size at least $`k/2`$ is nonzero as a polynomial by the contraction, substituting the chosen vectors and zeros for the primed left words. The [Boolean multiplicity estimate](local.md) gives half that rank in expectation. Transpose if the chosen contraction is on the right. The real specialization is used only to witness a nonzero polynomial.

The result lies in the span of the directions whose slots are nonzero at least once among the $`4R`$ inputs. The probability of this event for $i$ is at most $`u_i=4R p_i`$. Include the items with $`u_i\gt1/2`$ permanently, at cost one each, and apply [support estimate (6)](local.md) to the others. The cost of each is at most $`4\sqrt{u_i}`$, since $`t\log_2(2e/t)\le4\sqrt t`$ for $`0\le t\le1/2`$ by differentiation and continuity. Hence

```math
      k/4\le 8\sqrt R\sum_i\sqrt{p_i}
                 \le12 k^{1/4}\sum_i\sqrt{p_i}.
```

This proves (20), also trivial at zero. We will use $`\sqrt{p_i}\le h_{ij}`$. The proof allows arbitrary real scalar values and arbitrary output dimension.

## From partial readings to the tree charge

Fix one test and label $j$, suppress $j$ on its column function $z$, and pad $V$ by zero on unavailable coordinates, so $`V:\mathbb R^b\to\mathbb R^d`$. Write $`V_S`$ for the same map zeroed off $S$. Let $`H`$ be **any** space with $`K_j\subseteq H\subseteq\ker V`$, for instance $K$. Then

```math
          V_S|_H=-V_{\bar S}|_H,\qquad
          \dim V_S H\le\kappa_H(S).                                   \qquad (21)
```

Both pieces supported on one side alone are in the kernel of the restricted map. Thus we may even use the actual maximum $`w=\max_e\dim V_{S_e}H`$ on any given tree.

Put leaf weight $`h_{ij}`$ on each available slot and zero on the others, with total $t$. For any component of a tree after cutting edges, let $P$ be its leaves and $`t_P`$ their weight. Define $`N_P`$ by applying $`V_P`$ to the mixed differences of $z$ at unit words and zero. These maps sum to the identity by (1), regardless of the orientation of the chosen test. In the quotient by $`V_P H`$, the function $`V_P z`$ is separately affine because (2) and its reverse lie in $H$. Therefore by (20),

```math
                 \mathrm{rank}\,N_P\le \dim V_P H+(48t_P)^{4/3}.       \qquad (22)
```

If the component has $a_P$ incident cut edges, $`\dim V_P H\le a_P w`$. Indeed the complementary leaves partition into the branches leaving across those edges. Their partial maps on $H$ sum to $`-V_P|_H`$. Use (21) and subadditivity. This step counts an edge at most twice across the entire partition.

Subdivide an edge for a root and use the resulting binary tree. With $`u=(1+w)^{3/4}\ge1`$, split off a deepest remaining subtree of leaf weight at least $u$ whenever the remaining weight exceeds $`2u`$. Each removed component has weight between $u$ and $`2u`$, because a single original leaf costs at most one, and otherwise the two remaining child branches each cost less than $u$. Nodes left with no original leaves have weight zero. There are at most $`t/u`$ cuts. Summing (22) gives

```math
 \begin{aligned}
     d &\le 2w t/u + 48^{4/3}(2u)^{1/3}t\\[0pt]
       &\le 256(1+w)^{1/4}t .                                         \qquad (23)
 \end{aligned}
```

This works even with the best tree chosen separately at each label and test. Taking a minimizing tree in (18) for $K$ gives the uniform parameter in (19). For every slot the probability of availability at an independent uniform test is at most $`e^{-s_i}`$ with $`s_i=\sum_j h_{ij}`$, so the expected sum of $t$ over labels is at most $`\sum_i s_i e^{-s_i}\le b/e`$. This proves (19).

**Consequence for enlarging the kernel.** At a qualifying label of (3), even if additional directions are freely put into $H$ while preserving $`K_j\subseteq H\subseteq\ker V`$, every tree has an edge on which the two sides cancel in $`\Omega_C(m^2)`$ independent mixed directions by (23). In particular one may take the common sum, the full common null space, or the entire kernel of this test. This conclusion uses neither the dimension sum across labels nor a decomposition into preassigned label groups.
