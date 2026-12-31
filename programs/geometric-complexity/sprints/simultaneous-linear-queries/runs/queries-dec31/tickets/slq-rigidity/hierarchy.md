# Paying for corrections inside a hierarchy of groups

**RIGIDITY · author extension of [the pair argument](rank.md).** A query may open a group of arbitrary width but use very few readings inside. Charging the entire group, as in (7), can exceed even quadratic cost. Instead attach an auxiliary linear map to each group, paying for only the directions on which its children are insufficiently independent. The maps are proof devices. They add no access to the actual decoder.

## Result and limitation

Use the uniform Boolean subgrid and the actual lists in the full real model. Organize the $`L=u^3`$ indices as leaves of a rooted tree of fixed height $h$, all at depth $h$. Allow unary nodes. A node is active when any of its leaves is selected. Let $`p_v`$ and $`p_{vw}`$ be the probabilities of activation and joint activation. Treat the root as always active. Suppose for **all incomparable** nodes $v,w$ with lowest common ancestor $t$,

```math
 p_{vw}p_t\le \kappa p_v p_w. \qquad (14)
```

For fixed $`\kappa\ge1`$,

```math
 \mathbb E |S_a|=\Omega_{h,\kappa}\left(u^{1+2^{-h}}\right).\space
 \qquad (15)
```

Height one gives the pair-frequency corollary again. Height two gives $`\Omega(u^{5/4})`$ even with unbounded ratios for leaves inside the same group. The latter falls short of the proposed lower milestones. There is **no** assumption that the row coefficients are bounded, uniform or chosen locally. The only extra premise is (14), for which there is no general reduction here.

For example, consider abstract random lists with $`u^{3/2}`$ disjoint groups of $`u^{3/2}`$ labels, for square $u$. Open $u$ random groups without replacement, choosing $`\lfloor u^{1/5}\rfloor`$ random distinct labels in each, independently between open groups. This two-stage law satisfies (14) with constant one by sampling without replacement. Yet co-use ratios within each group have order $`u^{1/2}`$ and charging full groups costs $`u^{5/2}`$. Independent draws of such lists on the Boolean queries realize (14) with constant two for large $u$ by a variance bound and union bound, since all positive probabilities are inverse polynomial. The theorem excludes this pattern. The example illustrates the cost comparison only.

## Weights

Use the dictionary map $F$ from [the pair proof](rank.md). Write $`Q_a`$ for an orthonormal column basis of its decoder coefficient space $`B_a`$. Set $`Q_a`$ empty for the zero query or if any selected leaf has $`p_i\lt u^{-6}`$. The omitted fraction is at most $`2^{-u}+u^{-3}`$. Delete these rare and unused leaves and empty branches, keeping the **original** event bounds for the remaining nodes and indexing $F$ by the remaining leaves. There are at most $`hu^3`$ nonroot nodes.

For a small constant $`\gamma\gt0`$ to be fixed depending only on $h$, let $`c_0=1`$, and choose constants $`c_d\ge1`$ with $`\kappa c_{d-1}/c_d^2\le\gamma`$. We may take these nondecreasing. Give a node at depth $d$ the weight

```math
 \alpha_v=c_d p_v u^{-2^{-d}} .
```

In particular $`\alpha_{\rm root}=1/u`$. For incomparable nodes as in (14),

```math
 \alpha_t p_{vw}\le\gamma\alpha_v\alpha_w. \qquad (16)
```

This follows because each child has half its parent's exponent and deeper nodes have still smaller exponents. The proof only uses (16), $`p_v/\alpha_v\le\sqrt u`$ off the root, $`u^{-7}\le\alpha_v\le c_h`$ off the root, and a small total leaf weight. Suppose toward contradiction that $`\sum_{i\ {\rm leaf}}\alpha_i\le u/8`$. This holds if the expected list size is at most $`u^{1+2^{-h}}/(8c_h)`$.

## Simultaneous choice of metrics

All matrices in this paragraph act on the coefficient coordinates. Matrices supported on one subtree are extended by zero. For any $`\rho\gt0`$ we construct positive semidefinite matrices $`G_v`$ for all nonroot nodes and a positive semidefinite $`M\preceq I`$. Put $`W=M+\rho I`$ and denote by $`W_t`$ its principal restriction to node $t$. For each node $t$ we want a weighted sum of metrics from its subtree. Use $`b_d=1-(h-d)/(4h)`$ for depths $`0\le d\le h`$.

First treat $M$ as given. For leaf $i$ let $`G_i`$ have its only nonzero entry

```math
 (G_i)_{ii}=1+\alpha_i/W_{ii}.
```

At an internal node $t$ of depth $d$ set

```math
 D_t=\sum_{v\ {\rm strictly\ below}\ t}G_v/\alpha_v,\qquad\space
 K_t=W_t^{1/2}D_t W_t^{1/2}.
```

For nonroot $t$ add the correction

```math
 G_t=\alpha_t W_t^{-1/2}(b_d I-K_t)_+ W_t^{-1/2}. \qquad (17)
```

Positive part is spectral. The corrected matrix $`W_t^{1/2}(D_t+G_t/\alpha_t)W_t^{1/2}`$ then has eigenvalues at least $`b_d`$. The same lower bound holds at a leaf by its formula, with the strict descendant sum zero. At the root no correction is made.

Put $`G=\sum_{v\ne{\rm root}}G_v\succeq I`$. Choose $M$ to satisfy

```math
 M=\mathbb E Z_a,\qquad Z_a=Q_a(Q_a^\top GQ_a)^{-1}Q_a^\top ,\space
 \qquad 0\preceq Z_a\preceq I . \qquad (18)
```

Set $`Z_a=0`$ on empty spaces. Such a choice exists by the Brouwer fixed point theorem. The formulas give a continuous self-map of the compact convex interval $`0\preceq M\preceq I`$ because the ridge $`\rho I`$ keeps inverses of $W_t$ defined, the positive part is continuous and $`G\succeq I`$. No limit of inverses is assumed.

## How many corrections are paid?

Stack $`G_v^{1/2}`$ vertically for nonroot nodes to make $R$, so $`R^\top R=G`$. Then $`P_a=R Z_a R^\top`$ is an orthogonal projector of rank at most $u$. Its block $`(v,w)`$ is zero unless both nodes are active.

Let $`r_t`$ count eigenvalues of $`K_t`$ below $`b_d`$ at an internal node. To compare its child blocks use the isospectral matrix $`D_t^{1/2}W_tD_t^{1/2}`$. Here $`D_t`$ is block diagonal on the children. By the previous step every diagonal block has eigenvalues at least $`b_{d+1}`$. On each of the $`r_t`$ orthonormal low eigenvectors, the off-diagonal part must therefore have norm at least $`1/(4h)`$. This prices their number by its squared Frobenius norm.

For distinct children $i,j$ write $`D[i],D[j]`$ for the two diagonal blocks of $`D_t`$. The ridge contributes nothing across them. Expanding the trace and applying Cauchy–Schwarz on the joint event gives

```math
 \begin{aligned}
 \|D[i]^{1/2}M_{ij}D[j]^{1/2}\|_F^2\space
 &=\sum_{v\preceq i,\ w\preceq j}\space
   \frac{\|\mathbb E(P_a)_{vw}\|_F^2}{\alpha_v\alpha_w}\\[0pt]
 &\le\frac{\gamma}{\alpha_t}\space
   \sum_{v\preceq i,\ w\preceq j}\mathbb E\|(P_a)_{vw}\|_F^2 ,\space
 \end{aligned}
```

where $`v\preceq i`$ includes the child itself and all its descendants. Each ordered pair of incomparable nodes occurs once, at its lowest common ancestor. Hence

```math
 \sum_{t\ {\rm internal}}\alpha_t r_t\space
 \le 16h^2\gamma\,\mathbb E\|P_a\|_F^2\le 16h^2\gamma u . \qquad (19)
```

This includes the root, so $`r_{\rm root}\le16h^2\gamma u^2`$. By (17), $`\mathrm{tr}(G_t M)\le\mathrm{tr}(G_t W)\le\alpha_t r_t`$ for internal nonroot nodes. Similarly at leaf $i$ the excess over the identity costs at most $`\alpha_i`$. Taking the trace in (18) after multiplication by $G$ gives

```math
 \mathbb E\mathrm{tr}(Z_a)\space
 =\mathbb E\dim B_a^{\rm kept}-\mathrm{tr}((G-I)M)\space
 \ge (1-2^{-u}-u^{-3})u-u/8-16h^2\gamma u\space
 \ge 3u/4                                                        \qquad (20)
```

for small enough $`\gamma`$ and large $u$. The kept spaces are the ones with bases $`Q_a`$.

## One fixed target projection

Keep $u$ fixed and let $`\rho`$ decrease to zero. Set $`D=D_{\rm root}`$ and let $J$ project onto the eigenvectors of $`D^{1/2}WD^{1/2}`$ below $`b_0`$. The spaces

```math
 H_\rho=\mathrm{im}(FD^{-1/2}J)+\mathbf1\otimes V
```

have dimensions at most $`16h^2\gamma u^2+u`$. Pass to a subsequence of constant dimension with convergent orthogonal projectors, with limiting space $H$. Take $`\gamma`$ sufficiently small to apply [the target argument (10)–(11)](rank.md#protecting-the-target-from-a-fixed-discarded-space) to **this fixed limit**. Write $T$ for its output projection followed by its output basis change, $`\Pi`$ for the final orthogonal projection off $`(I\otimes T)H`$, and $`C=\Pi(I\otimes T)F`$. The kernel of $T$ has dimension at most $`u/8`$.

On good queries $`C Q_a`$ has image in $`\Pi(x\otimes V')`$ and, on nonempty kept spaces, rank at least $`7u/8`$. Indeed $`x=2a-\mathbf1`$ and the projection on the sign space retains half its squared norm. Since this is a fixed finite family, let $`\sigma\gt0`$ be the least positive singular value over these maps. From (18), $`Z_a`$ acts in the kept space and is at most the identity. At most $`u/8`$ of its trace on good queries can be in the kernel of $C$ within that space. By (20) and the exception probability in (11),

```math
 A=\mathrm{tr}(CMC^\top)\ge\space
 \sigma^2(3u/4-u/8-u^{-20}u)\gt0 .                                  \qquad (21)
```

This bound is uniform in the subsequence. Since $`D\succeq I/c_h`$ by the leaves, $`FD^{-1/2}J`$ is bounded and has image in $`H_\rho`$, so $`CD^{-1/2}J\to0`$. Thus for $`B=\mathrm{tr}(CD^{-1}C^\top)`$,

```math
 A+\rho\|C\|_F^2\space
 =\mathrm{tr}(CWC^\top)\ge b_0 B-o(1).                             \qquad (22)
```

## Charging active nodes

Decompose $`C=\sum_{v\ne{\rm root}} C_v G_v^{1/2}`$ with $`C_v=CD^{-1}G_v^{1/2}/\alpha_v`$. Then $`\sum_v\alpha_v\|C_v\|_F^2=B`$. Concatenate the $`C_v`$ horizontally to form $`\widehat C`$. We have $`C Z_a C^\top=\widehat C P_a\widehat C^\top`$, and $`\widehat C P_a`$ has the same image as $`C Q_a`$. The upper energy argument after [equation (12)](rank.md#contradictory-energy-estimates) now gives

```math
 A\le \sum_{v\ne{\rm root}}\left(\space
 \frac{100\log u}{u}p_v+u^{-20}+4u^{-24}\right)\|C_v\|_F^2\space
 \le B/4
```

for large $u$, by the bounds on the weights. This contradicts (21)–(22) as $`\rho\to0`$, since $`b_0=3/4`$. The rank argument has therefore charged only active corrections. No group contributes its full size unless the spectrum warrants it.

## Remaining obstruction

The hypotheses concern every pair across different child branches, not just siblings. A high conditional correlation can remain across a boundary even when all sibling events are independent. Duplicating a label in different groups can also create new rare events. Without (16) or another bound on the actual cross-block sum leading to (19), this does not give a new unconditional exponent. Compare SPAN's [angular test](../slq-span/overlap.md) at `6093dd4e21a391ca2f9ad4b9417ddcefbf20f89e`, which weights overlaps on the target side and shares the single-level frequency corollary. The new test here works on scaled decoder coefficient spaces and passes only deficient directions up the tree. The proof is a hand derivation. Priority is open.
