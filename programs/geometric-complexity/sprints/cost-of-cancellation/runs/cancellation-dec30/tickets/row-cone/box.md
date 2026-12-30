# A box whose assigned good columns are forced

Start with **any** system (6) on $`X=C_n+H`$ as in [the minimal-face test](faces.md), with $`|J|=o(n^3)`$. For all sufficiently large $n$, there is an additional box and an all-price system on the new sum with the following properties.

* It costs $`\binom n2`$ extra good slots and $`4\binom n2`$ extra exceptional slots. The addition itself needs $`2\binom n2`$ inequalities.
* On the indicated parent tests the partition of the child prices by exceptional support is unchanged. Every actual optimizing translate used in each panel works.
* On **every** panel the rank is exactly $tm$, even modulo the sum of all signed minimal-face transfers over the common primary face. This remains true measuring rank on just the primary translates. The representations can be chosen after all the tests are known.

This is a relative obstruction. A hypothetical family with $`e=o(D\log D)`$ would stay in that regime with maximal forced rank on these tests. Existence of such a family for the binary image is open.

## 1. Price equations for the new columns

For each unordered pair $f$ let $`e_f`$ be its unit vector. Let $s$ be $1/n$ on singles and zero elsewhere and put $`d_f=e_f+s`$. Write

```math
 A_f(x)=h_X(e_f)-x_f,\qquad B_f(x)=h_X(-e_f)+x_f,\qquad U_f=A_f(x)+B_f(x).
```

The widths are positive and independent of $x$. Set $`Z=\sum_f[-U_f/2,U_f/2]d_f`$. On a visible sum $`y=x+\sum_f b_f U_f d_f/2`$ with $`|b_f|\le1`$, fix one decomposition once. Keep the original column for $x$ and add five entries per pair, suppressing $f$,

```math
 A^\pm=(1\mp b)A/2,\qquad B^\pm=(1\mp b)B/2,\qquad T^-=(1+b)U/2 .
```

Only $`A^-`$ is designated good among these. Write $`u_f(w)=w\cdot d_f`$. Choose a label-invariant, degree-zero function $`0\lt\phi(w)\lt1`$ off zero as in section 2. At ordinary prices retain the old rows and use the following new contribution per pair, taking zero at zero,

```math
   [u_f]_+(A^++B^+)+[-u_f]_+ \big(\phi(w)(A^-+B^-)+(1-\phi(w))T^-\big).                     \qquad (25)
```

It pays exactly the box slack. At the **two signed unit rays** for pair $f$, suppress all old rows and all other pairs. Use, at unit scale,

```math
 \begin{aligned} e_f &:\quad A^-+2A^++B^+, \\[0pt]
 -e_f &:\quad B^++A^-+2B^- . \end{aligned}                                                        \qquad (26)
```

Scale positively along the rays. Indeed $`e_f\cdot d_g`$ is one for $f=g$ and zero otherwise. The two slacks are $A+(1-b)U/2$ and $B+(1+b)U/2$. See `products` in [Cone.lean](Cone.lean). Suppressing old coefficients on this invariant set and using the same rule for each pair preserves good equivariance. No invariance of $X$ or of the widths is needed.

These are formulas for witnesses. A finite lift follows by imposing the slack equalities on the visible point and the nonnegative slot variables. A basis of their augmented affine coefficient rows suffices. Their projection lies in $X+Z$ by all supporting inequalities and contains it by the witnesses. This costs one inequality per slot, with free equations. It requires neither bilinear constraints nor bounded old fibers. All coefficient claims here concern real size, without an algorithm or a bound on the description length of an arbitrary original system.

## 2. Separating the new within-group vector

Use the price grid of [equation (24)](faces.md), choosing the positive axis steps to give distinct values of the **sum of all pair prices** across the grid. Each axis changes this sum with positive slope. Put $`L=\lfloor M/2\rfloor`$ and $`\gamma=2M/n`$. At $q(p)$ all the $`u_f`$ on internal pairs are $`-2+\gamma\lt0`$. All others are positive, including pairs touching an unused label. This holds also with the corresponding groupings on every translate. The new within coefficient is $`\alpha(p)=(2-\gamma)\phi(q(p))`$.

Let $S$ be the span in $`\mathbb R^L`$ of the old vectors of within-coefficient differences between the $L$ steps and the base. Choose $`\phi`$ so that

```math
    \Delta\alpha=(\alpha(p^h)-\alpha(p^0))_{h=1}^L \ \notin\ S+\mathbb R e_\ell\quad\text{for each distance }\ell .    \qquad (27)
```

This is possible since $`\dim S\le T=o(n)`$, hence eventually $`T+1\lt L`$. The admissible differences contain an open neighborhood of zero. A finite union of proper subspaces cannot cover it. For example use value $1/2$ at the base and $`1/2+\eta^h`$ at step $h$ with small positive rational $`\eta`$. A nonzero linear functional killing any one subspace gives a nonzero polynomial with finitely many forbidden choices. The distinct pair-price sums, normalized by the maximum absolute single price, separate the chosen label orbits of rays. Set the other values to $1/2$. Since (27) holds, adding the new orbit creates **no further deleted distance** under the rule in [the proof of (23)](faces.md).

One may even specify a grid as above inside each rational open subbox of the parameter range, avoiding the finitely many earlier normalized sums at each stage. The same rule on the countable union works on a grid in every open region of constant maximizing face. The finite version suffices here. The claim concerns these grids and any larger tests containing one of them. It does not require (27) on every possible choice of steps.

## 3. Why every representation has the same signal

At any point $y$ on the primary maximizing face, the signs uniquely fix $`b_f`$ to $+1$ off the internal pairs and $-1$ on them. Every decomposition must use that box point, so the old visible component $x$ is unique. On each original cross pair, the primary price forces $`A^+=B^+=0`$ in **every** nonnegative representation by (25). Now the positive unit price in (26) forces

```math
                     A^- = s_y(e_f)=A_f(x).                           \qquad (28)
```

Here $`s_y`$ denotes the new slack function. At internal pairs the primary row already forces $`A^-=0`$. The new good entries thus have zero change under every signed minimal-face transfer, since they are fixed for all feasible representations. The same conclusion follows by applying the two zero restrictions and the unit equation to the homogeneous kernel. See `pin` in [Cone.lean](Cone.lean). We do **not** require the old factors to keep paying the old slack separately or the other new entries to be unique.

Take a signed sum of panel jumps whose exceptional image is zero in the further quotient of (22), even allowing transfers from anywhere on the primary face. Move the transfers to the good side as in [the proof of (23)](faces.md). The corrected good change is price-linear, say $`-w\cdot v`$. Denote the change of the old visible points by $`\Delta x`$. In the contrast of any two groups all four pairs are original cross pairs, so (28) makes the new $`Z_o`$ in (24) equal to $`-V\cdot\Delta x`$. Consequently

```math
         (2+p_\ell)V\cdot v=\sum_{o\ \mathrm{old}} a_o(p)Z_o-\alpha(p)V\cdot\Delta x .           \qquad (29)
```

Subtract the base from each step. The left vector lies in $`\mathbb R e_\ell`$ and the old sum lies in $S$. By (27) we have $`V\cdot\Delta x=0`$, for **every** group pair. This separation is `separate` in [Cone.lean](Cone.lean). Only the primary translates enter this reasoning. The unit prices enforce the identities of the columns before the rank is measured.

## 4. Recovering every jump

Use the parent [prefix prices and chains](../exceptional-width/width.md#3-keep-independent-orders-on-this-graph), with later steps small enough to keep all the box signs unchanged. For each profile $`\tau`$ choose any one true maximizer of $H$ at $`u_\tau`$. Use it and the unique box maximizer throughout the panel. All these sums maximize the primary prices and $`u_\tau`$. Conversely a maximizer of $H+Z$ there has just such a decomposition. The extra exceptional support is fixed on all child prices by the strict signs and the strict bounds on $`\phi`$. On those prices the old coefficients are untouched.

Index a jump by selector $i$ and the newly added label $`j\in B_i`$. In a combination of jumps, the corresponding coefficient is exactly

```math
                 (V_{ir}+V_{jr}+V_{ij})\cdot\Delta x/4 ,
```

where $r$ is the reference group. Indeed this reads the change of the selector times that payload bit by [equation (17)](../exceptional-width/width.md#3-keep-independent-orders-on-this-graph). All constants and the actual translating point cancel. The product jumps just once in its own chain and stays zero on the others. All these coefficients vanish by (29), proving full rank.

[Exact checks](box.py) test the split including interior box points and both probes, the necessity of the positive probe in the displayed local equations, (27) for a sample two-dimensional old span and every mixed row for two grids including an unused label.

## 5. How far this reaches

In [the earlier split](../exceptional-width/split.md) two identical coefficient functions permitted a free repair. Here (28) survives every simultaneous reassignment and every absorption in the fixed cone. Width of the **added** exceptional part is still only $O(D)$. This shows why even computing all the minimal faces will not by itself rule out the high rank in (23).

The same sum has a cheap alternative. Retain the old row functions everywhere, including the unit rays, and use the two ordinary box products per pair. Their column changes are price-linear, and they can also both be designated good. Even (25) everywhere permits assigning $`A^-=0`$ and $`B^-=T^-`$ on all columns, restoring the whole negative side to the exceptional part. These are changes of the coefficient system at the unit rays. The new slots in this example also come in full coefficient orbits if one changes designations. Neither operation is an optimization of columns with the designated lists fixed. No lower bound on the best redesign, or on the cost of both terms in a cancellation identity, follows from (28).
