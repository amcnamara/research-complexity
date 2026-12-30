# A common graph tested from every reference

**Author obstruction for the signed obligation.** Choose the reference after the whole graph. Let the comparison probes range over the single open family in Section 2. It contains simultaneous independent dense changes in every paired table, with both private lists crowded. It sees every interior selector edge and, more generally, full neighborhoods of representatives of all interior faces of dimension below $r$ in (3). One graph using $`O_A(D\log D)`$ physical binary maxima gives the exact scalar there. For every reference the row rank of switched coefficients on nonzero mixed baseline slopes is at most $`(1+o(1))L`$. The corresponding lower bound is $`(1-o(1))L`$. These are the original equal long partners.

The reference may even lie outside the tested family. In addition, **any** supplied graph correct on all prices can be redesigned to have this rank bound from all references on the common probes with $`O_A(D\log D)`$ **additional** maxima and no loss of correctness. The two cost statements are separate. The inexpensive graph alone fails on some prices. Section 6 compares the result with the previous concentration at prescribed baselines.

## 1. Chart and accounting

Use the same [paired projection and tagged price chart](../consistent-lengths/collisions.md#1-one-objective-space) at `39e7b003d02bd383d19466fd383fd2566da6a902`, with the earlier [item and length formulas](../paired-chains/control.md) at `b0756cfbadd5e33e413c54979c9e52bd39c4b310`. Use binary logs, $`D=n(n+1)/2`$, $`\ell=\lceil\log n\rceil`$, $`B=\ell`$ payload blocks including the first block with no earlier selector, $`E=\Theta_A(\ell^3)`$ matched pairs per block, $`z=\Theta_A(n/\ell^4)`$ labels per chain, $`m=2Ez`$ data labels per block and $`k_s=(s-1)m`$ modes with payload $s$. Put

```math
 \begin{aligned}
 p&=\lfloor z/\ell\rfloor,\quad M=\sum_{s=2}^B k_s,\quad
 T=Ep^2,\quad L=(B-1)T=\Theta_A(D/\ell^6),\\[0pt]
 MT&=\Theta_A(D^{3/2}/\ell^6),\quad MEp=\Theta_A(D/\ell),\qquad
 r=\lfloor\sqrt p/\ell^8\rfloor=\Theta_A(D^{1/4}/\ell^{21/2}).
 \end{aligned}                                                       \qquad (3)
```

Both partners in every pair have $p$ positive lengths. Work for sufficiently large $n$ so $`1\le r\lt p`$. Write $`X_{\alpha e i},Y_{\alpha e j}`$ for the two private scores normalized to zero at length zero. Let $`a_\alpha`$ include every zero-length contribution. The entries $`C_{seij}`$ are double prefix sums of the individual threshold-product prices. They are independent by successive differences, with row and column zero identically zero. Keep all those products. On the full projected chart the target is

```math
 F=\max\left(e_0,e_1,\max_{\alpha\to s}\left\{a_\alpha+
 \sum_{e=1}^E\max_{0\le i,j\le p}(X_{\alpha e i}+Y_{\alpha e j}+C_{seij})
 \right\}\right).                                                   \qquad (4)
```

The same selector supplies both scores in **every** pair. Each table serves all modes with that payload. No extra observation is supplied. The raw private calculations, including item ties, cost $`O_A(D\log D)`$ by [the sorted private calculation](../paired-chains/control.md#2-the-graph-and-its-split). They have identically zero mixed slopes. We count binary maxima in a fixed signed real affine DAG, with unrestricted reconvergence, bypasses and depth. All gates are charged once in every order.

## 2. A certificate with a strict interior

Set $`H=\max(0,\max X,\max Y)/10`$ on all positive private scores, $`\lambda=1/\ell`$ and $`h=\lambda H`$. For each positive list $x$ let $`d_i=\max_l x_l-x_i`$ over positive lengths. Mark the index with

```math
 b_i=\min(H,[2H-d_i/\lambda]_+).
```

A deficit below $h$ gets $H$, and one above $`2h`$ gets zero. Sort on the flag, breaking ties by original index. Take the first $r$ positions, even when some are unmarked. This is a private calculation. Use the [scaled record operations](reads.md#2-operations-on-lists) on a flag and an index in units of $H$. Carry the private score clipped to $`[-12H,12H]`$. We will only require correct reads with $`|x_i|\lt12H`$ and all flags exact. For example the priority key can be $`(p+1)b_i-iH`$, sorted decreasingly. This costs $`O(MEp\ell^2)`$ maxima.

Make all $`r^2`$ requests from the two chosen lists for each mode and pair. A table has $`q=k_s r^2=O_A(p^2/\ell^{11})`$ requests since $`k_s=O(n)=O_A(p\ell^5)`$. The address $`(i-1)p+j`$ in units of $H$ is affine in the two index fields and $H$. Use [the batched read](reads.md) once for the whole table. Return to the requesting mode. Write $P$ for the best **positive-positive** score over its retrieved square, locally suppressing the indices $`\alpha,e,s`$. For that same pair form upper bounds on scores using each particular positive row or column,

```math
 U_i=X_i+\max_{j\gt0}Y_j+\max_{j\gt0} C_{ij},\qquad
 U'_j=Y_j+\max_{i\gt0}X_i+\max_{i\gt0} C_{ij}.
```

Use $U$ or $`U'`$ as appropriate for each positive list. Compute a scalar $`\Delta`$ by taking the minimum of all of the following quantities over their indicated indices,

```math
 \begin{aligned}
 &h,\quad H-\max_{s,e,i,j}|C_{seij}|,\quad 12H-\max_{x,i}|x_i|,\\[0pt]
 &(r+1/2)H-\sum_i b_i \qquad\text{for each list},\\[0pt]
 &\max\left(h-d_i,\min(d_i-2h,P-U_i)\right)
                    \qquad\text{for each positive length in each list}.
 \end{aligned}                                                       \qquad (5)
```

If $`\Delta\gt0`$, the last line by itself implies each deficit is below $h$ or above $`2h`$. The quota then gives at most $r$ marked indices on each list. This certifies the discrete addresses and all bounds **before** relying on $P$. The reads and carried scores are exact. Every omitted cell has an unmarked index and is strictly worse than $P$ by (5). This argument covers simultaneous ties among the retrieved alternatives. The certificate also works when a border or an endpoint wins.

Let $J$ be the border-only value of (4), using $`\max(0,\max X,\max Y)`$ within each pair. Form $`g_0`$ by including $P$ in each of these pair maxima. Put

```math
 \begin{aligned}
 V&=J+200 E[\Delta]_+/\lambda,\qquad g=\max(J,\min(g_0,V)),\\[0pt]
 \mathcal U&=\{w:\Delta(w)\gt h(w)/10\}.
 \end{aligned}                                                       \qquad (6)
```

The graph is continuous and homogeneous everywhere. When $`\Delta\le0`$, it gives $J$. When $`\Delta\gt0`$, $`g_0=F`$ and $`J\le g\le F`$. On $`\mathcal U`$, every pair gains at most $`11H`$ over its border value, since each positive score is at most $`10H`$ and $`|C_{ij}|\lt H`$. Thus $`V\gt F`$ strictly. The graph gives $F$ throughout this open set. The probe domain in (6) is fixed by the stated score tests. Wherever the flags and bounds in (5) hold, it can equivalently be tested with the ordinary restricted square maximum, independently of the particular read implementation.

## 3. Which prices does this cover?

The family permits a full box of independent changes. For each list choose **any** $r$ marked positions. For illustration take $`H=1`$ by giving each list best score 10. Make the deficits on the marked positions less than $`h/100`$ and every other deficit $`3h`$. Allow every cell in every table independently in $`(-h/10,h/10)`$. The retrieved square scores are within $`0.12h`$ of the sum of private maxima, and each unmarked row or column loses by more than $`2h`$. Consequently (6) holds, even with every mode competing. Small independent perturbations of all the private scores and offsets are also allowed. Private scores are realized by successive changes of the anchor prices. All modes may prefer different squares and may share overlapping squares.

There is more freedom on the cells outside the union of requested squares. They may take arbitrary independent values in $`(-0.95H,h/10)`$. Since $`q=o(p^2)`$, one can for example give opposite corners of an unused two-by-two submatrix prices near $`-0.9H`$ and the other two near zero. Such a submatrix exists by taking two rows with $`o(p)`$ used columns each. This keeps a mixed difference of order $H$ even after additive row and column shifts. All $p$ positive scores on **each** side can simultaneously be within $`4H/\ell`$ of best. All $r$ marked positions on each side can tie for first. This is a crowded interior test, including the transition between different selectors with nonunique choices of lengths.

**Translation of whole families.** Consider any bounded set of prices whose winning words all use modes and only positive lengths. For each mode and pair, suppose the set of first lengths occurring among all its winning words over the family has size at most $r$, and likewise on the second side. There is one translation of the family into $`\mathcal U`$, keeping its scalar values, entire winning sets and all scores of words using the selected positive positions. Fill the two sets out to size $r$ independently even on losing modes. Choose a large common number $R$. Add $`10R`$ at every positive length, less $`3\lambda R`$ at all unselected indices, and subtract $`20ER`$ from every mode offset. This is one translation of raw prices by successive anchor differences. It leaves items and every mixed price alone. No word gains. All previous winners retain their scores, including arbitrary ties. The new scale is $`R+O(1)`$. The selected deficits are $`O(1)`$ and the unselected deficits are $`3\lambda R+O(1)`$, uniformly for fixed $n$ as $R$ grows. The upper tests in (5) hold with slack $`3\lambda R+O(1)`$ on unselected indices. Thus all the translated prices are in the open set (6). If desired one can further lower unused entries as above. The translation is used to exhibit coverage. The graph receives the actual tested prices and no description of the translation.

In particular at a single exposed face of affine dimension $`d\lt r`$ with only interior mode winners the hypothesis holds. Indeed projecting to a given mode's selector-anchor coordinates on one chain gives the occurring prefix vectors. Distinct positive prefixes are linearly independent by successive differences. At most $`d+1`$ occur. Apply this at each mode and pair. The translated exposing price is still in the relative interior of the same normal cone. A small **full-dimensional** neighborhood of it lies in $`\mathcal U`$ and realizes the adjacent refinements, since all nonwinners at the center have strict gaps. This covers every such vertex and edge. It also covers high-dimensional faces whenever the per-list condition holds, including simultaneous ties of all modes with $`r^2`$ choices on every pair. One may realize the length tests arbitrarily near the [tagged chart](../paired-chains/control.md#1-the-price-space-and-the-test) by a common small scale and the same private section. The general face translation itself is on the raw projected prices.

**A failure with many unresolved groups.** In one mode give every positive length score 10 on both sides in every pair, and every interior table entry price $`1/2`$. Make this mode win by the offsets. Here $`r\lt p`$, so (5) fails the quota and $`g=J`$ while each winning pair gains $`10+1/2`$ over its border. The loss persists with independent small perturbations and with another nearly tied selector. No designated missed cell is required. In particular (6) does not contain every point of the covered normal cones.

## 4. All charges, including those outside the reads

The sorting, private score generation, mode and pair reductions, the row and column maxima in (5), every certificate comparison and the entire read calculation give total work

```math
 O_A(D\log D+MEp\ell^2+L\ell^2+MEr^2)=O_A(D\log D).                 \qquad (7)
```

The table maxima for the upper estimates are computed once per row or column and then reused. Each private flag is computed once. The certificate computations that use $P$ do not affect the addresses. In particular there is no invocation of a maximization oracle in (7). Off the certificate all wires still have well-defined affine and hinge values. Physical charges do not depend on the order chosen to evaluate the graph.

For an exact projected graph $f$ with $G$ physical maxima, form

```math
        g+\left[f-g-[\Delta-h/10]_+\right]_+ .                        \qquad (8)
```

This equals $f$ everywhere. On $`\mathcal U`$ the last gap is strictly negative, as $`f=g`$ there. Elsewhere the inner hinge is zero and $`f\ge g`$. One copy of $f$ and the whole of (7) cost $`G+O_A(D\log D)`$. We use the absence of any adjoint through $f$ on the common probes. Its physical gates remain in this bill. This is a statement about preserving an arbitrary supplied graph. It makes no small-size assumption or conclusion about $G$.

## 5. Maximum rank with the adversary moving last

Fix the final graph. Normalize each paid comparison to one hinge with gap $`s_i`$, put $`s=Uw+Nh+c`$, $`h=[s]_+`$ here in vector notation and let the output have hinge coefficients $o$. The matrix $N$ is strictly lower triangular. At **any** reference take bits $t$ and let $`S_i`$ be the row of the gap derivative in the $L$ mixed coordinates. Use a coherent fixed slot at persistent ties. At an execution $w$ with bits $u$ take the signed adjoint

```math
 A=o+N^\top\mathrm{diag}(u)A,\qquad z_i^t(w)=(u_i-t_i)A_i .
```

For any common list of pairs of generic probe prices in $`\mathcal U`$, form the matrix $Z$ with rows $`z^t(w^+)-z^t(w^-)`$ and retain only $`S_i\ne0`$. Individual probe changes from the reference are also considered below. As in [consistent-lengths, (3)](../consistent-lengths/collisions.md#4-charge-after-cancellation), the actual change of mixed derivative is

```math
                 ZS=\nabla_C F(w^+)-\nabla_C F(w^-)                  \qquad (9)
```

row by row. Indeed for one probe the hinge derivative change on a mixed direction $x$ solves $`R=\mathrm{diag}(u-t)Sx+\mathrm{diag}(u)NR`$. Contract with the adjoint and difference two executions. This is after simultaneous addition of the contributions of all paths, with no absolute values or counting of repeated uses. The same calculation holds for every formal baseline linearization used consistently, even if one only asks about probe differences at a baseline tie.

For either (6) or (8) and **every** reference,

```math
 \mathrm{rank}\,Z\le L+O_A(L/\ell).                                  \qquad (10)
```

In fact we bound the number of columns capable of being nonzero.

* Purely private gaps have identically zero mixed slope at all references. This includes the large address directories and the item calculations, even if the reference has fractional flags or fails every certificate.
* On every covered probe the adjoints of the entire added copy of $f$ in (8) are zero by strict rejection. The same holds for the part of (5) feeding the certificate because $`V\gt F`$ and the correction is off. Where a signal also feeds the actual score calculation, retain its full net adjoint. It is counted in that calculation. The last hinge in (8) has a constant switched coefficient on these probes, so it drops out on differencing.
* The remaining mixed comparisons are [the reads, (2)](reads.md), the reduction of the requested squares and pairs, the mode maxima, and a constant number of output comparisons. Thus they number at most $`L+O_A(L/\ell+MEr^2+ME+M)`$, which gives (10). Constantly many additional columns or a single common row offset do not affect this bound if the rows are individual switches from the chosen reference.

These exclusions follow the adjoints to their generators. They hold for arbitrary fan-out without counting an intermediate once per returned signal. There is no requirement that the reference be in a particular winning cone, that it pass (5), or that it be announced before the redesign.

**Sharpness on the common family.** Use all the positive length tuples from Section 3, with arbitrary single winning selector. Compare two probes in which just one pair's winning cell changes. Their mixed gradients differ by the corresponding difference of coordinate vectors. For each table these span dimension $`p^2-1`$, independently across tables. This is already a finite family of open conditions, fixed before choosing the reference. Thus on a sufficiently rich common list, for every reference,

```math
 L-(B-1)E\le\mathrm{rank}(ZS)\le\mathrm{rank}\,Z\le L+O_A(L/\ell).    \qquad (11)
```

The first inequality also holds for any graph agreeing on the open probe neighborhoods. It measures the **net** contribution. The proof works with references and probes simultaneously restricted to crowded interior regions, and also with unrestricted references. For ordinary gradients choose probe points off all proper branch hyperplanes after fixing the graph. Choices on identical local affine branches give the same derivative. The certified equalities of the scalar itself include all ties.

## 6. What the adaptive reference does defeat

For comparison, in the direct exact graph take a binary maximum tree over the $`p^2`$ positive cells of each mode and pair. Compare its result with the border and use (4). Every gap inside that tree has nonzero mixed slope at a generic reference, since its two disjoint subtrees select different cells. For a probe where this mode wins in the interior the terminal signed load on its tree is one. For a losing mode it is zero.

Use two probes with the same winning mode varying just one pair, as in Section 5. Hold fixed the other trees' winning cells. Their reverse loads inside those trees are the same since a unique winning leaf determines the entire loaded path. The internal switched differences therefore vanish there, including different choices in unloaded subtrees. On the varying tree apply (9) to that tree alone. The local rank is at least $`p^2-1`$. These submatrices have disjoint rows and columns over the $ME$ choices and the opposite blocks are zero. Hence

```math
              \mathrm{rank}\,Z\ge ME(p^2-1)=(1-o(1))MT.               \qquad (12)
```

This is a comparison on two actual graphs, independent of scheduling. The direct graph with these disjoint trees really pays that order. In contrast, [paired-chains, ordered cut (6)](../paired-chains/orders.md) uses a particular partial sum in a nonnegative split and can disappear on regrouping or serialization.

Even after the direct graph is wrapped by the parent's [prescribed clipping (11)–(13)](../consistent-lengths/baselines.md#1-a-local-change-of-the-mixed-prices), the adversary can recover (12). Take a wall where two different modes with unique interior tuples tie above all other modes and endpoints, in the open set of Section 3. This can be arranged with strict private preferences among marked indices, a small dense table and offsets adjusted to tie. Vary the table in an open box and compensate one offset. Avoid zero residual $`t_s`$ at each of the finitely many prescribed centers (in the parent's notation). Indeed the table would have to be on the line through that fixed center's table, which an open box avoids. At the wall each clamp must pass strictly, since otherwise the parent's (12) forces a unique word. The same holds nearby on both sides. Choose the reference there after seeing the centers. The inner slopes are now the direct ones. On each strict probe, any active clipping preserves the winning word in the inner graph by the same margin argument. One can avoid zero residual on the finitely many probes as well. The affine correction has no path through the inner graph. Thus the same internal minor survives. The [endpoint variant](../consistent-lengths/baselines.md#4-one-set-of-labels-for-all-the-standard-endpoint-references) passes the table through on these interior winners and sends unit load to the inner graph. This explains why that earlier protection alone was insufficient.

**Scope of the obstruction.** The new control shrinks (12) to (11) on a common open family from *every* reference, including after an all-price redesign (8). It does not shrink the rank proved using **arbitrary probes outside** that family. A bound that ties the probe locations to uncovered parts of the very same cone might require different work. The issue is where the adjoints have to be generated, beyond which winning words or adjacency types are observed.
