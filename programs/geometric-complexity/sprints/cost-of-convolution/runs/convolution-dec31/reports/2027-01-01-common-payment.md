# One common paying inequality even with every negative winner

**Supervisor adverse test · convolution-dec31 · 1 January 2027.** At each of the two-part prices retain **all** points of the negative winning face. On the tested columns, a single physical positive inequality can still pay the entire support deficit for every label. This holds in a paid modification of **any supplied exact pair**. There is one choice of certificates and one simultaneous choice of preimages. This does not quantify over every certificate.

The [previous obstruction](2027-01-01-witness-vertices.md) at `5d38de6a` handled one selected vertex and every certificate. The [full-face comparison](../tickets/cv-winning-faces/projection.md) at `85238a8c` then excluded one fixed interval direction even on the displayed list. The [row audit](../tickets/cv-winning-faces/rows.md) at `2cdbfb68` shows that feasible correction can be much harder than paying a deficit, and that one redundant row can pay at **one** supplied facet. Here the surcharge across **all** the tested facets is $`O(D\log D)`$ total, or $`O(D)`$ on the second part. The lift can change many visible coordinates as a single mixing weight changes.

## Scope

Use exactly the [finite price condition and notation](2027-01-01-witness-vertices.md#a-sufficient-condition-on-a-finite-set-of-prices). Start from $`R=C+Q`$ valid at every signed real objective and all ties. Both affine lifts are charged, with $`b,a`$ inequalities respectively, free equations, arbitrary real data, possibly unbounded fibers and compact images. Allow full redesign. Take the vertex list $`X`$, including a common winner $`y`$. Each test $`f`$ has $`u_f(v)=-1`$, $`s_f(x)=u_f(y-x)\ge0`$, and
```math
 x-y=s_f(x)v+k_x+\sum_i\lambda_i(x)(d_i-c_{fi}v),\qquad
 0\le\lambda_i(x)\le1,\quad u_f(k_x)=0,\quad u_f(d_i)=-c_{fi}.
```
Here $`k_x`$ is common to all tests, each integer $`c_{fi}`$ lies in $`[a_i,b_i]`$, and $`v,d_i`$ are linearly independent for each $`i`$. In particular the [algebra of the two-part restriction](2027-01-01-witness-vertices.md#checking-the-condition-on-the-two-part-face) supplies these hypotheses for one fixed layout and initial edge, every marked endpoint choice, every order array and subset label. Take one price per label, with the specified restriction. The columns here are the vertices of the displayed two-part face. No claim on additional target columns is required.

Choose $`L\gt\max_{f,x}s_f(x)`$ positive and $`U\ge1`$ at least $`L/s_f(x)`$ for the finitely many strictly positive entries. Put $`p_i=\lceil\log_2(b_i-a_i+2)\rceil`$. All estimates concern real inequalities. Only the given local slack data are used.

## Two sections of a common addition

Take $`M\gt 2U`$. For $`0\le j\lt 2^{p_i}`$ integer put
```math
 P_{ij}=M\left(jd_i-(b_i j-j^2/2)v\right),\qquad
 T_{ij}=P_{ij}+U(d_i-(b_i-j)v).
```

Let $`A_i`$ be the hull of the first list, $`B_i`$ the hull of both lists. For $`h=b_i-c_{fi}`$, the loss of $`P_{ij}`$ against $`P_{ih}`$ is $`M(h-j)^2/2`$. That of $`T_{ij}`$ is $`M(h-j)^2/2-U(h-j)`$. Both are strictly positive for $`j\ne h`$. Hence the first hull has a unique winner while the second exposes the whole segment between $`P_{ih}`$ and $`T_{ih}`$. Its support value is identical.

Let $`K`$ be a simplex in the span of the $`k_x`$ containing zero and every $`(L/s_f(x))k_x`$ with positive denominator. Such a simplex exists by finiteness, costing at most $`D+1`$ inequalities. It lies in the kernel of every $`u_f`$. Put
```math
       Z_0=\sum_i A_i,\qquad Z_1=Lv+K+\sum_i B_i,\qquad
       Z=\mathrm{conv}(Z_0\cup Z_1).
```
At test $`f`$ write $`z_f=\sum_iP_{i,b_i-c_{fi}}`$ and $`H_f=u_f(z_f)`$. Then
```math
 Z^{u_f}=\{z_f\},\qquad h_{Z_1}(u_f)=H_f-L,\qquad
 z_f+\frac L{s_f(x)}(x-y)\in Z_1^{u_f}\quad(s_f(x)\gt0).
```
The last inclusion uses the displayed decomposition and segment parameters $`(L/s_f(x))\lambda_i(x)\in[0,U]`$. These are claims about specified support tests, with no assertion of a small starting pair.

## Actual rows and certificates

Use the pairs $`Q'=Q+Z`$ and $`R'=R+Z`$. This preserves the exact sum on the full price space. In particular $`Q'^{u_f}=Q^{u_f}+z_f`$. The entire old winning face is retained, without selecting among its vertices.

For $`Z`$ use the bounded convex hull lift with weight $`t`$ on $`Z_1`$ and $`1-t`$ on $`Z_0`$. Use both inequalities $`t\ge0`$, $`1-t\ge0`$. Scale the right sides and output constants of the two bounded lifts by their weights. At weight zero their homogeneous variables vanish by boundedness, and at positive weight division recovers their usual feasibility. Both individual point lists are affine images of consecutive parabola points, costing $`2p_i`$ each by [the reflection argument](2027-01-01-witness-vertices.md#a-sufficient-condition-on-a-finite-set-of-prices). The same bounded convex hull rule costs two additional inequalities for each $`B_i`$. Thus $`Z`$ costs at most
```math
              D+3+\sum_i(6p_i+2)
```
on **each** side. Add twice this quantity to $`a+b`$. The bounds in the opening paragraph follow from the slot counts there. The lower weight row is explicitly counted even if redundant.

Take supporting certificates on the old positive lift, on $`Z_0`$ and on $`Z_1`$, using the last two homogeneously on the scaled lifts. These exist by ordinary polyhedral duality. If the two scaled outputs are $`z_0,z_1`$, the summand certificate is
```math
 (1-t)H_f-u_f(z_0)+t(H_f-L)-u_f(z_1)+Lt
              =H_f-u_f(z_0+z_1).
```
The final term is the same physical row $`t\ge0`$ with multiplier $`L`$ in every certificate.

For each $`q\in Q^{u_f}`$ and $`x\in X`$ choose the following positive preimages of $`x+q+z_f`$.

* When $`s_f(x)=0`$ use the old output $`x+q`$, the point $`z_f`$ and $`t=0`$.
* Otherwise take the old output $`y+q`$, weight $`t=s_f(x)/L`$ and component points $`z_f`$ and $`z_f+(L/s_f(x))(x-y)`$ before scaling. The weighted sum of the two points is $`z_f+x-y`$.

All three individual support deficits vanish, so every active row except the lower weight row has zero slack. These choices work at all the indicated columns, with no need to use the same destination on different words. For a repeated negative point the choices are consistent. A point in $`Q'`$ winning at two labels must have its $`Z`$ component equal to both unique winners. Each component of $`Z_0`$ must then be the same at both tests by uniqueness at either price. The parabola indices agree by linear independence, hence the $`c_{fi}`$ and normalized deficits agree. Use the same preimages at repeated pairs. The table, as in [the parent model](../tickets/cv-target-rows/rows.md#exact-model), is indexed by the pair of points. It can be extended arbitrarily elsewhere.

Consequently, on any retained family, all jointly active rows of these certificates have rank at most one on differences of their own columns, **including every winning translate**. This permits other certificates, nonpaying rows that constrain feasibility, and variation at columns of unrelated tests. Moving back to $`t=0`$ generally requires redistributing the scaled components, so the actual visible changes need not be parallel. The full-face displacement lower bound survives. Requiring many **paying** rows in every family of certificates on this list would already exclude every polynomial starting budget if asserted for all polynomial budgets. Neither that exclusion nor a stronger unrestricted size bound has been obtained.

## Checks

[CommonPayment.lean](CommonPayment.lean) checks strict loss for an off-center integer, the weighted column equation and the certificate identity. The hull geometry and family quantifiers are hand arguments. The earlier box and binary controls in [the row audit](../tickets/cv-winning-faces/rows.md) address the inference to movement. The [integer replay](common_payment.py) checks both signs of the integer offset, the losing-column equations and the common row on translated columns of a small pyramid with a nontrivial negative box. No independent review or priority claim.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/common_payment.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/CommonPayment.lean")
```
