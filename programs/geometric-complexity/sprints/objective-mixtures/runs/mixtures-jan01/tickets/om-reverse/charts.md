# How many fixed target winners could certify equality?

**Barrier for [transfer](../../../../../../OBLIGATIONS.md).** Even with containment and the complete maximizing face at every tested nonzero direction, a certificate relying only on families with a common target winner needs at least $`2^m/D_m`$ such families, where $`D_m=m+\binom m2`$. This is a lower bound on the number of families in this inference. An inequality in a common lift may serve many families. The [original cone](cone.md) is covered by the zero word alone.

## Statement

Let $`m\ge4`$, $`C=C_m`$, $Q$ any nonempty polytope in the moment space, and $`R=C+Q`$. Consider a finite set $W$ of target words. A *chart* here means any set of nonzero directions in which one fixed $`p(w)`$ wins on $C$. Grant every direction of this kind for every $`w\in W`$, with ties. This includes charts with one fixed maximizing target point, since any word in a fixed convex decomposition with positive coefficient then wins throughout. The negative winner may change arbitrarily.

The observations on a candidate outer polytope are containment of $R$ and equality of all these exposed faces with those of $R$. In particular they include every true sum $`p(x)+q`$, its actual loss and every overlap between the tested faces. We ask whether **these observations alone** force equality. All claims apply anew for each choice of $Q$ and $W$, even if the charts were chosen after seeing $Q$.

For each word $c$, let $`f_c`$ be the affine slack with values

```math
 f_c(p(x))=g(\lvert x\triangle c\rvert),\qquad g(j)=(j-1)(j-2)/2 .
```

Write $`f_c(y)=\beta_c-u_c(y)`$. Its zero set on $C$ is a simplex facet, so $`h_C(u_c)=\beta_c`$. Call $c$ missed if no $`w\in W`$ is at distance one or two from it. Let $N$ count missed centers.

1. We have $`N\ge 2^m-D_m\lvert W\rvert`$. At every missed center the excess $`h_{\rm outer}(u_c)-h_R(u_c)`$ can range **independently** over an interval starting at zero while retaining all observations. A single positive excess can leave all the other center faces exactly unchanged.
2. More generally fix an integer $`3\le d\le m`$ and keep centers at distance either zero or at least $d$ from every member of $W$. Each of these intervals contains $`[0,(d-1)/(6m)]`$. Each designated extra point, before taking the convex hull, can stay strictly below support in each tested direction $u$ by at least

```math
 \frac{d-1}{6m^3}\left(h_C(u)+h_C(-u)\right).
```

3. For at most polynomially many charts in $n$ and $`m\ge n^\epsilon`$ with fixed $`\epsilon\gt0`$, at least $`(1-o(1))2^m`$ centers admit independent excesses of at least $`1/48`$ in the displayed clique normalization. This does not assert a constant gap for unit normals or relative to the width of $Q$.

The statement is about ambiguity of an outer image. It does not compare the minimum costs of the two problems in the reverse direction.

## Proof

**Incidences.** Complementing bits of $c$ is an affine involution on moment coordinates by expanding each complemented product. In those coordinates $`f_c`$ is one minus the sum of singles plus the sum of distinct pair coordinates. The empty, singleton and doubleton words form an affine basis by the pair pivots and then the single pivots. Exactly the latter two layers have zero slack. This proves the facet claim and gives exactly $`D_m`$ centers incident to any one winner. Taking the union proves the count. The same normal exposes a facet of $R$, since its face contains a translate of this target facet.

**A point beyond one facet.** In the coordinates centered at a retained $c$, abbreviate $`p(c\triangle I)`$ by $`p_I`$. Put

```math
 M=m+\binom m2/m,\qquad \alpha=(d-1)/4,\qquad z_c=\frac{\sum_i p_{\{i\}}+m^{-1}\sum_{i\lt j}p_{\{i,j\}}-\alpha p_\varnothing}{M-\alpha}.
```

The coefficients sum to one and $`M-\alpha\gt0`$. This point has $`f_c(z_c)=-\alpha/(M-\alpha)`$. The same formula with $`\alpha=0`$ gives a relative interior point $`b_c`$ of the facet.

**Why the charts cannot see it.** For a tested $u$ write $`s(y)=h_C(u)-u(y)`$, $`s_0=s(p_\varnothing)`$, and let $`A_I,B_I`$ be the sums of the singleton and doubleton slacks within $I$. Use $`A,B`$ for their full sums and $`P=A+B/m`$. For $`k=\lvert I\rvert`$, quadratic interpolation gives

```math
 s(p_I)=g(k)s_0+(2-k)A_I+B_I . \qquad (1)
```

Indeed expand in the complemented bits. Each linear coefficient appears once in $`A_I`$ and $`k-1`$ times in $`B_I`$, and each quadratic coefficient appears once in $`B_I`$. The constant has total coefficient $`g(k)+(2-k)k+\binom k2=1`$.

Take $`I=w\triangle c`$ for a chart winner. If $`k=0`$ then $`s_0=0`$. Otherwise $`k\ge d`$, and (1) with left side zero gives

```math
 (d-1)s_0\le(k-1)s_0\le 2A_I\le 2A.
```

Hence $`\alpha s_0\le A/2`$. Also $`P\gt0`$, since zero would force $`s_0=0`$ and zero slack on the whole affine basis, impossible for $`u\ne0`$. It follows that

```math
 s(z_c)=\frac{P-\alpha s_0}{M-\alpha}\ge\frac{P}{2M}\ge\frac{P}{3m}.
```

For any word, (1) bounds its slack by $`m^2s_0/2+2A+B`$. Multiplication by $`d-1`$ gives at most $`2m^2P`$, since $`(d-1)s_0\le2A`$, $`2(d-1)\le m^2`$ and $`d\le m`$. The largest word slack is $`h_C(u)+h_C(-u)`$, proving the stated margin. The bound holds on the entire segment from $`b_c`$ to $`z_c`$ by affinity.

**Why the violations are independent.** At a different center $`c'`$ with $`j=\lvert c'\triangle c\rvert\ge1`$, the sum of $`f_{c'}`$ over the singletons around $c$ is

```math
 jg(j-1)+(m-j)g(j+1) = (m-3)g(j)+1+\frac{(j-1)(m-j)+(m-4)(j-1)}2 .
```

Since $`\alpha\le m-3`$, the numerator of $`f_{c'}(z_c)`$ is at least one even before the nonnegative doubleton sum. Thus $`b_c`$ and $`z_c`$ both lose strictly at every other center normal. This also proves distinctness of the facets for $`m\ge4`$.

For each retained center take any $`q_c\in Q^{u_c}`$, which exists by compactness. Include in the hull with $R$ the point

```math
 (1-t_c)b_c+t_c z_c+q_c,\qquad 0\le t_c\le1 .
```

At a tested direction $u$, each designated point has the target slack plus $`h_Q(u)-u(q_c)\ge0`$. Thus all designated points lose strictly there, regardless of which negative vertices win or tie. The excess at $`u_c`$ is exactly $`t_c\alpha/(M-\alpha)`$, independently for all centers. No new optimizer appears at another center with zero excess, since points with $`t_c=0`$ are already in $R$. The endpoint is at least $`(d-1)/(6m)`$. Take $`d=3`$ for all missed centers.

**Scale.** Put $`d=\lfloor m/4\rfloor+1`$ for large $m$. Each winner removes at most $`\sum_{i\le m/4}\binom mi\le 3^{m/4}(4/3)^m`$ centers by weighting with $`3^{-i}`$. The base is strictly less than two. A polynomial in $n$ is at most polynomial in $m$ here. The fraction removed tends to zero, and $`(d-1)/(6m)\ge1/48`$ for $`m\ge8`$.

## What is paid

If the original real lifts have $`a,b`$ inequalities for $`Q,R`$, respectively, a false positive with one extra point has total cost at most $`a+b+2`$ by the scaling argument in [the cone audit](cone.md). For $`l\ge1`$ extra points the bound is $`a+b+l+1`$ using one nonnegative weight per point and a nonnegative old scale summing to one. The negative body is fixed. These bounds allow unbounded lift fibers. On the original columns every joint factorization stays unchanged because the entire tested slack table stays unchanged. To include $l$ individual new points as columns requires at most $l$ additional factors, one for each column of nonnegative losses. No disjointness of old factor supports is assumed. The independent interval claim does not promise that an exponential list of points is cheap.

In particular a polynomial list of explicitly charged fixed-winner charts cannot suffice by contact data alone. A single formulation can encode exponentially many projected inequalities. The number of charts by itself gives no inequality lower bound on $`B(n)`$ or $`V(C_m)`$.

## Scope and checks

At checkout `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`, [facet exits](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-translate/exits.md#what-disappears-at-a-facet) use a small outward perturbation after fixing the presentation and count lists of negative indices. The [earlier simplex calculation](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-lattice/volume.md) also uses switched layers. The facet is classical, from [Padberg](https://doi.org/10.1007/BF01589101) as displayed in [Letchford (4.10)](https://leeds-faculty.colorado.edu/glover/532-en_maevex_6020_panopto_datasheet_0.pdf#page=112) at parameter one. The count is a facet hitting argument in the terminology of [Aprile, p. 2](https://arxiv.org/pdf/2106.12453#page=2). Here it is the **target** winner that is fixed. The estimate gives simultaneous, quantitative, independently variable excesses for arbitrary $Q$. No priority claim.

[Shell.lean](Shell.lean) checks the missing-center count and distance alternative, the algebra of (1) with ordered pair sums, the winner inequality, retained slack, scale estimate and other-center comparison. All seven declarations report only `propext`, `Classical.choice` and `Quot.sound`. The interpretation of the sums, affine geometry, asymptotics and lift accounting are hand arguments. [shell.py](shell.py) checks 2,184 exact comparisons in the original coordinates for $`4\le m\le12`$ at both endpoints, two centers, every distance and every allowed $d$. No independent review.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-reverse
python3 -B "$t/shell.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Shell.lean"
)
```
