# A shared first comparison cannot replace many independent table directions

**Physical restriction bound.** Use the [same interface](tiles.md), now allowing arbitrary separate preprocessing of each input. Write $p$ for the number of rows, $`m\ge2`$ for their length, and $`d=m^2`$. Use $k$ of the rows, $`1\le k\le p`$. Fix all other flags arbitrarily. For each selected row let it move on the union of the segments from zero to the $m$ unit vectors, independently of the other rows. Denote this compact connected product by $E$. These probes alone suffice for the following test.

Take a relatively open ball in the interior of any table orthant of sum norm one where all pure table signals are affine. Such a ball exists by finite piecewise affinity. Let $V$ be its direction space of dimension $`d-1`$ and choose a center $`Z_0`$. Write a binary maximum as an affine bypass and a hinge on the difference. The first mixed gaps on this ball are then of the form

```math
 f_i(B)+v_i(Z-Z_0),\qquad v_i\in V^* .
```

On the flag side $`f_i`$ may be any available continuous piecewise affine functions. Let $r$ be the rank of the $`v_i`$ **only for gaps vanishing somewhere on $E$ at $`Z_0`$**. If $`N_2`$ is the number of physical second-layer comparisons, then

```math
 \boxed{\displaystyle N_2\ \ge\ k(m^2-1-r).} \qquad (9)
```

Thus with $`k=p`$, one shared first-layer comparison, even with unrestricted access from every second-layer gap, leaves at least $`p(m^2-2)`$ second-layer comparisons. This remains true for arbitrarily many first comparisons whose relevant directions span one line. At $`p=m`$ any subcubic graph needs $`r=m^2-o(m^2)`$ for every such full probe. The improved [two-layer upper bound](routing.md) pays for access to the table across many independent first directions. Equation (9) by itself gives no superquadratic lower bound when this rank is large.

## 1. Proof

Intersect $V$ with the kernels of all the selected $`v_i`$ and call the resulting space $U$. In a sufficiently small relative ball in $`Z_0+U`$, each first-layer activation is a pure flag function plus an affine table term on $E$. For the selected gaps the table variation vanishes. Every other gap at $`Z_0`$ has fixed strict sign throughout $E$ by connectedness, with a uniform margin by compactness. A common smaller ball thus keeps that sign. This treats simultaneous ties by selecting every tying gap. If $`\dim U=0`$ there is nothing to prove.

After substitution the second gaps have the form $`\psi_s(B)+w_s(Z-Z_0)`$, with one scalar continuous flag function per physical hinge. All remaining paths to the outputs are affine combinations of these hinges plus pure flag and affine table terms. Drop $`w_s=0`$ terms into the flag part. Group the rest by the lines of their restrictions to $U$, counting each gate once. The following argument specializes the [continuous signal bound (13)](../mf-convex/directions.md) at `0278262bb61fd49291925b40d39db9058f33589e`.

Fix a selected row $j$, one column $b$ of its answer, and fix this row at $`q=0`$ or $`e_a`$. At every fixed background in the other rows the required output is affine in the table on the ball. For any one line, the partial sum of its hinges in this output must already be affine there. Indeed a genuine interior break of the univariate piecewise affine sum gives a whole table hyperplane section whose slope changes. A relative open part avoids all the finitely many nonparallel sections from other lines. The resulting break in the output would contradict affinity. In dimension one there is only one line. Coincident breaks within a line have been combined with their signs.

This affine table slope of the line's partial sum is independent of the background. It takes values in a finite set of sums of fixed slope vectors. It is continuous as a function of background because one can recover it from values at fixed affinely independent points in the ball. The background is connected. This reasoning also includes flag inputs on the boundary or at a kink.

For each line $L$ let $`J_L`$ be the selected rows where some output column has a different slope for $`q=0`$ and some $`q=e_a`$ within this group. Let $`s_L`$ be its number of gates. For each row in $`J_L`$ choose a witnessing unit vector and consider the cube varying each of these rows along the corresponding segment, setting the other selected rows to zero. The $`s_L`$ scalar flags $`\psi_s`$ for the group must separate each pair of opposite faces of this cube. Equal flags across such a pair would give identical functions of the table for the group, contrary to the unequal slopes just proved.

By [Borsuk–Ulam, Theorem 2.1.1 (BU1a)](https://www.maths.ed.ac.uk/~v1ranick/papers/matousek1x.pdf#page=34), $`s_L\ge|J_L|`$. In fact for $`a'=|J_L|\ge1`$ parameterize the boundary by $`\theta\mapsto(\mathbf1+\theta/\|\theta\|_\infty)/2`$ from the unit sphere in $`\mathbb R^{a'}`$. Antipodal points lie on opposite faces in at least one coordinate. Mapping to fewer than $`a'`$ scalars would identify some such pair, padding by zeros if needed.

For every $j$, the total changes in the prescribed slopes as $`a,b`$ vary are the coordinate functionals $`Z\mapsto Z_{ab}`$ restricted to $U$, spanning $`U^*`$. Each line contributes at most its own one-dimensional direction. Thus $j$ belongs to at least $`\dim U`$ of the $`J_L`$. Summation gives $`k\dim U\le\sum_L|J_L|\le\sum_L s_L\le N_2`$, proving (9). No charge per outgoing edge was used.

## 2. Stress test with both signs and ties

The leading cost in this example is attainable. Use one common mixed hinge

```math
 G=[B_{21}-1/2+Z_{11}]_+,\qquad
 W_{ja}=4(2B_{ja}-1)+G+Z_{mm}/4
```

for $`p\ge2`$. Use second-layer gates for $`[W_{ja}]_+`$ and $`[W_{ja}+Z_{ab}]_+`$, and return

```math
 T_{jb}=\sum_a ([W_{ja}+Z_{ab}]_+-[W_{ja}]_+).
```

This circuit has exactly $`1+pm+pm^2`$ maxima. Every second-layer gap sees the shared hinge, and the differences of direct table inputs include all coordinate directions. On the entire unit box $`0\le G\le3/2`$, so a binary flag makes the two arguments strictly positive for one and strictly negative for zero. The desired difference is respectively $`Z_{ab}`$ or zero, including as the common first hinge switches. This gives (1) for all intact rows without any promise about any other row. With a nuisance row at half flags and $`Z_{11}=Z_{mm}=0`$, simultaneous first and second ties occur at all zero shifted entries there. Perturbations of either sign, including through this configuration, preserve the claimed outputs. This tests why charging the shared term once per receiving direction would overcount it.

Run `python3 -B fanout.py` here. [The exhaustive test](fanout.py) takes $`p=m=2`$, each flag independently in $`\{0,1/2,1\}`$, and the entire quarter-grid on the unit sum-norm sphere. It checks 27,648 intact output entries. It records 2,754 inputs tying the common first hinge and 2,592 joint tie incidences. These last two diagnostics are separate from the physical count. Equation (9) and the unrestricted-sign example are hand arguments.
