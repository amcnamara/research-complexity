# One assignment retaining the actual mixed functions

**Signed · author theorem.** The [corner identity](corners.md) settles the dimension statistic $u$. Here we get more than full rank on a few exceptional settings. Under the same conditional size premise, a single determinant assignment can carry the **actual observation on the whole bank product**, restricted to a data subspace of relative dimension tending to one. This concerns equivalence of representations of an already supplied scalar function. It does not make that function cheaper to compute.

## Statement

Use the hypotheses, notation and quantifiers of [(1)–(2)](corners.md). Fix any one reference before expanding the graph. Suppose $`l=\min(t,q)\ge3`$ and put $`k=\lfloor(l-1)/2\rfloor`$. There is an equivalent graph with at most

```math
                   6G+11e+6                                                        \qquad (7)
```

physical binary maxima, plus the marker helpers if needed. Here $G$ is the **original** cost. A bound of $K$ affine lines per backward slot modulo separate terms becomes at most $`K+r+s+N+1`$. For every maximum matching of the rows, and with arbitrary genuine incident choices, the following hold at the nominated reference.

* The union of eligible labels carries the complete centered identity (2). Every label with nonzero selected forward slope and nonzero selected backward response somewhere in the table is eligible.
* Every union $I$ from a particular legal assignment on that matching has $`u(I)=N`$.
* One such assignment has a data subspace $`\mathcal X`$ with

```math
 \begin{aligned}
       \mathop{\mathrm{codim}}\mathcal X&\le (G+2e)/(k+1),\\[0pt]
                 (\Pi Y_I)(w)X&=(\Pi M)(w)X
                  \quad(w\ \text{arbitrary},\ X\in\mathcal X).             \qquad (8)
 \end{aligned}
```

At balanced sizes and $`G=O(D\log D)`$ this costs $`O(D\log D)`$ too, with only $`O(n\log n)`$ data dimensions lost. In particular the scalar functions of **that aggregate itself** span a subspace of dimension at least $`N-O(n^3\log n)`$ inside the observed mixed sign space $W$. This follows by taking a basis of $`\mathcal X`$ at each destination. The entries of $`4\Pi M`$ are orthonormal, so these functions are independent. Actual signed coefficients and arbitrary free affine fan-out are essential to the model. No genericity of the supplied graph is needed.

## The graph identity

Start with the two evaluations and guard (3)–(4) of [the corner proof](corners.md). We change their wiring, keeping one graph fixed on all prices. Use the affine data coordinates $V X$ in (3) with $V$ invertible of maximum absolute row sum less than one, so $`B=\|VX\|_\infty\lt P`$ on the tests. Apply $`V^{-1}`$ to the gated data before the second evaluation. The shear still fixes $`z^*=z+M_o X`$. We choose $V$ below. The first copy still reads the original prices directly.

**Force signs only where the first copy is unused.** Partition the rows of the smaller bank into a neutral group of one row, a plus group of $k$ rows and a minus group of all remaining rows. Use the left bank in a tie. The sign of a destination means the group of its smaller-bank row. Let $`T_-`$ and $`T_0`$ be $P$ times the counts of changed bits in the minus and neutral groups. Form $`H_-=\min(H,2T_--P)`$.

Write the first copy in the usual triangular form with raw prices $`w_{\rm raw}`$, gap rows $`L_g`$ and strictly lower triangular coefficients $`N_{gj}^{\rm gate}`$. In this copy replace each gap by

```math
 \begin{aligned}
 b_g&= L_g w_{\rm raw}+\sum_{j\lt g}N_{gj}^{\rm gate} y_j
               +M_g\big([H-a_g|P|]_+-2[H_--a_g|P|]_+\big),\\[0pt]
 y_g&=[b_g]_+,\qquad 0\lt a_g\lt1/4 .                                    \qquad (9)
 \end{aligned}
```

Take distinct $`a_g`$. Use **separate** clips for each label, charged in (7), to prevent collecting all the original adjoints on one unselected slot. The symbols $`M_g`$ here denote positive real constants. On $`H\le0`$ nothing changes. On every real input the absolute change in each shifted term is at most $`3M_g[H]_+`$. By triangular induction and the unit Lipschitz constant of the positive part, the resulting first value $`f_1^*`$ satisfies $`|f_1^*-f|\le C_0[H]_+`$ for some finite $`C_0`$.

At $o$ all original gaps are bounded by a fixed multiple of $P$ throughout the box, by finiteness and homogeneity. Fix $`\kappa\gt0`$ so small that $`\kappa|b_g|\lt P/2`$ there for all $g$. At the exceptional settings $`\mathcal L`$ of the corner proof, $`H=P`$ and the two clips in (9) together have signed value $`(1-a_g)P`$ or $`-(1-a_g)P`$, negative exactly when a minus row changed. Choose $`M_g`$ successively so the induced sign at every such setting is strict with $`\kappa |b_g|\gt P`$. This is possible since all already fixed terms are bounded by constants times $P$ over the finite list of bounded boxes. In particular all $`b_g`$ have the designated common sign at every paired plus or minus corner. All choices so far are independent of $V$ within its open norm bound.

**Produce independent calibration columns.** Index the $e$ pairs by $`h=ab`$ with $`1\le a,b\le m`$. Let $`T_a,S_b`$ be the counts of changed left and right bits in those columns, times $P$. Put $`L_*=(m+1)^2`$ and define a linear marker reading

```math
        J_*=\sum_a (m+1)aT_a+\sum_b b S_b+2L_* T_-+4L_* T_0 .
```

The target integers are $`n_{h,+}=(m+1)a+b`$ and $`n_{h,-}=2L_*+(m+1)a+b`$. On $`\mathcal L`$ the ratio $`J_*/P`$ hits a target exactly at a paired corner of that input and sign. A neutral pair and either single cannot hit a target. Define for $`\sigma\in\{+1,-1\}`$

```math
 \begin{aligned}
     \omega_{h,\sigma}&=P/3-|J_*-n_{h,\sigma}P|,\\[0pt]
     U_{h,\sigma}&=\min\{\omega_{h,\sigma},\ \kappa\min_g \sigma b_g\},\\[0pt]
     L_{h,+}'&=\sum_g c_{hg}(y_g-b_g),\qquad
     L_{h,-}'=\sum_g c_{hg}y_g,\\[0pt]
     B_{h,\sigma}&=[U_{h,\sigma}-L'_{h,\sigma}]_+,\qquad
     B_*=\max(0,-R,\max_{h,\sigma}U_{h,\sigma}).
                                                                            \qquad (10)
 \end{aligned}
```

Use a positive $e$ by $G$ matrix $`C=(c_{hg})`$ with all square minors nonzero. For example take $`1/(x_h'+y_g')`$ for distinct positive row parameters and distinct positive column parameters. On any square subsystem a vanishing column combination yields a rational function with that many distinct zeros and numerator of smaller degree. Clearing denominators and evaluating at the poles forces all coefficients zero. The sums $`L'`$ use affine skips from the gaps and hinges already computed. There are no new maxima in those sums.

Add the same signal to **every** sheared address of the second copy,

```math
                   \lambda\left(\sum_{h,\sigma} B_{h,\sigma}-B_*\right),
                  \qquad \lambda\gt0.                                      \qquad (11)
```

At any real input at most one $`\omega`$ can be positive, because the targets are distinct integers. For $`P\le0`$ none can be positive. Each $`L'`$ is nonnegative and equals zero whenever its $U$ is positive, by the sign of every gap. Thus the sum of the $`B_{h,\sigma}`$ is $`\max(0,\max U_{h,\sigma})`$. When $`H\gt0`$ we have $`R\gt0`$ and (11) vanishes. The second copy then gives exactly $f$. At the reference (11) instead equals $`-2\lambda P`$ and has zero data derivative.

Use (4) with $`f_1^*`$ in place of $`f_1`$ and replace $`[H]_+`$ and $H$ in the output by $`C_*[H]_+`$ and $`C_*H`$ for $`C_*\gt C_0`$. The second value is strictly passed on $`H\gt0`$ by the bound for $`f_1^*`$. The unmodified first value is passed for $`H\le0`$, strictly for $`H\lt0`$. Hence the scalar identity holds on all prices. This is valid regardless of the behavior of the second copy in the unused region.

**Cost.** The original $`2G+3e+5`$ includes the two copies, data gates, guard and output. Add two maxima for $`|P|`$ and $`H_-`$, $`2G`$ for the distinct clips, $`2(G-1)`$ for the signed minima of gaps, $`6e`$ for the absolute values, minima and hinges in (10), and $`2e+1`$ for the baseline $`B_*`$. This proves (7). The dense matrix $C$ and both data changes of basis use free affine wires.

## Actual forward and backward slots

Write $`J_{\rm old}`$ for the original strict labels with nonzero data slope at the reference, and partition them by the sign **opposite** to the original strict sign into classes $`J_\sigma`$. All original slopes there are unchanged. At $o$ all $`U_{h,\sigma}`$ strictly pass $`\omega_{h,\sigma}`$ and are negative, and the baseline strictly passes $`-R`$. Each $`B_{h,\sigma}`$ has negative gap and selected forward row

```math
                    u_{B_{h,\sigma}}=\sum_{g\in J_\sigma} c_{hg}u_g .       \qquad (12)
```

Indeed the data derivative of $`L'`$ is the indicated sum, while the marker has no data derivative. A tie persisting on the open subbox has zero slope. The second copy again has no nonzero data slopes at the reference. The data gates, denoted $`D_i`$, have forward rows minus the rows of $V$.

On $`\mathcal L`$ the first output has zero reverse incidence. At a paired corner of sign $`\sigma`$ and input $h$, exactly one $`B_{h,\sigma}`$ is active, with $`U_{h,\sigma}=P/3`$ strictly from the marker. Its incoming difference vector is $`\lambda\mathbf1`$ because of the common address shift. Its baseline contribution cancels the derivative through $U$. The explicit coefficients on $`y_g`$ are $`-\lambda c_{hg}\mathbf1`$ at each $g$. For positive forced gaps their propagation to earlier signals is canceled by the direct gap term in $`L'_{h,+}`$. For negative forced gaps it is stopped by the hinge. Descending induction therefore gives these incoming differences at all first-copy hinges. At singles and neutral pairs there is no such incidence. On the complement of $`\mathcal L`$ the second copy is silent.

Thus at a destination of sign $`\sigma`$, with rows indexed by the input choices $h$, the full matrix of calibration columns is as follows.

* The data gates give $`D_p V^{-1}`$ where $`D_p`$ is diagonal with the signs from (6). At neutral destinations only these columns occur.
* The old labels of $`J_\sigma`$ give $`-\lambda C_{:,J_\sigma}`$. The gates $`B_{h,\sigma}`$ give $`\lambda I_e`$ after omitting any zero forward rows. The opposite class gives zero.

This computation includes the subtraction of both single corners. The data-gate formula follows from (5) after the basis change. The other displayed columns vanish at both singles and on the reference selected slot.

The additional helpers do not conceal terms. The minima of gaps have zero incoming difference at the tests since the only transmitted $U$ strictly chooses its marker. On $`\mathcal L`$ the reverse signals to the shifts (9) vanish by the same cancellation or blockage just proved. Outside $`\mathcal L`$ those clips are strictly inactive. Their **unselected** slots can carry a multiple of the original adjoint at one label each, but their selected slots vanish. The output and guard have the same strict branch and zero incoming differences as before. Every comparison in the baseline has zero data slope at the reference, using a tree on the $U$ signals first, followed by the other two choices. These arguments work at all genuinely incident words, including open ties. They prove the claimed line count as in [the cover argument](corners.md#covers-cost-and-quantifiers). Outside the exceptional settings each changed row is zero or an original row up to a fixed scalar. On those settings one may pay one point per row per setting.

## A common choice of data coordinates and a single assignment

Consider any subset of the nondata columns of one sign class whose forward rows are independent. Its calibration columns are independent too, since every subset of at most $e$ columns of $`[-C,I_e]`$ is independent by expansion along the unit columns. Complete a subset of size $j$ by the first $`e-j`$ data gates. The forward determinant is nonzero for generic $V$, since the first rows of $V$ can complete any independent list. The calibration determinant is also nonzero for generic $V$, since the first columns of $`V^{-1}`$ can complete any list after the fixed invertible sign change. Clearing determinant denominators yields nonzero polynomial conditions. There are only finitely many lists, destinations and possible reference slopes, all independent of $V$. Their product is a nonzero polynomial and cannot vanish throughout the open norm bound. Choose one $V$ satisfying all requirements. The nonzero calibration determinant supplies the matching of columns to inputs by expansion.

In particular every contributing old label and every nonzero row of (12) is eligible. With all the data gates these labels account for (2), including the cancellation within each class. At the neutral destination of a full matching all data gates are compulsory. For **any** assigned union the paired-corner matrices therefore give the signed units of (6) plus terms linear in $`\lambda`$. For $`\lambda=0`$ these $N$ vectors are independent. Choose $`\lambda`$ positive and sufficiently small to keep them independent simultaneously over all finitely many unions and reference slopes. No legal assignment determinant is lost since this only rescales its nondata columns. This proves the full dimension statement.

Finally, in each sign class take a maximal independent list of remaining forward rows, remove it and repeat $k$ times, using empty lists if needed. Use one of its $k$ or more matched destinations for each list and complete by data gates as above. At all other matched destinations use the full data basis. If the remaining rank in a class is $b$, the $k$ lists each had size at least $b$, and at least $b$ labels remain. Thus the sum of the two residual ranks is at most $`(G+2e)/(k+1)`$. Take $`\mathcal X`$ orthogonal to both residual row spans. Every omitted term vanishes on $`\mathcal X`$ or has identically zero selected response. This proves (8) with exactly one assignment per matched destination, with the same table throughout.

This is a statement about redesign with bounded multiplicative overhead. It allows a constant fraction of the new graph to perform work outside the calibration corners. It says nothing about exact minimizers, the best assignment for forcing a deficit, or simultaneous changes of reference in a single graph.
