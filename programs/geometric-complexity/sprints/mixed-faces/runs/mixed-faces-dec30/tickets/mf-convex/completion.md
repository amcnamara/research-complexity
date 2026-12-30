# A sufficient product guarantee for a convex majorant

Continue with the [contact test and notation](proof.md). Let $`p,m\ge2`$. Suppose one signed graph of $N$ physical maxima accepts a flag matrix $`B\in[0,1]^{p\times m}`$ and a table $`Z\in\mathbb R^{m\times m}`$ of unit sum norm. Require the following simultaneous output guarantee for every such pair.

```math
 \text{For each binary row }B_j=q,\qquad T_j(B,Z)=q^\top Z. \qquad (8)
```

There is no condition on the values returned for other rows. Fractional rows may appear anywhere and independently. No guarantee about the table away from the unit sphere is needed.

**Conclusion.** There is a positively homogeneous convex $`G\ge h_P`$ on the entire projected price space, equal to $`h_P`$ near every prescribed test, at cost $`2N+O(D)`$ physical maxima. In particular (7) of the [lower bound](proof.md) gives $`2pm^2+O(D)`$ without any supplied graph. A cheaper solution of (8) in the unrestricted model would give the corresponding upper bound with the same factor two and additive overhead. Within the scalar block class (4), the relative interior of a facet of the unit sphere gives the lower bound $`p(m^2-1)`$ on $N$ by (5). Thus changing only the table normalization cannot remove the cubic cost there.

## 1. A convex target on the entire price space

Use bank singles $`\lambda^X,\lambda^Y`$ and write $`H=\|Z\|_1`$. At a fixed active label $j$ put $`x=\lambda^X+b_j^X`$ and $`y=\lambda^Y+b_j^Y`$. Define

```math
\begin{aligned}
 f &= \max_{\xi,\zeta\in\{0,1\}^m} (x^\top\xi+y^\top\zeta+\xi^\top Z\zeta),\\[0pt]
 C &= \sum_a[x_a]_+ + \sum_b[y_b]_+,\qquad
 u=\min_a|x_a|,\qquad v=\min_b|y_b|,\\[0pt]
 J &= C-(u+v)/2+4H,\qquad G_j=a_j+\max(J,f).
\end{aligned}\qquad (9)
```

Here $`C-H\le f\le C+H`$. The expression $`\sum_a[x_a]_+-u/2`$ is the maximum score over choices with one bit set to $`1/2`$ and all others binary. Indeed relaxing just coordinate $a$ loses exactly $`|x_a|/2`$ and one may choose it. The same holds on the other bank, so $J$ is convex and positively homogeneous. This proves these properties for $`G_j`$. Evaluating $f$ in general is unnecessary.

To cover zero or multiple active labels put $`t=\max_{i\lt j}t_{ij}`$, $`k=\binom p2`$ and $`P_j=a_j+\sum_a[(b_j^X)_a]_++\sum_b[(b_j^Y)_b]_+`$. Set

```math
 G_0=
 \sum_{B\in\{X,Y\},a}[\lambda^B_a]_+ + \sum_{a,b}[Z_{ab}]_+
 + k[t]_+ + \sum_j [P_j+\min(t,0)/2]_+ . \qquad (10)
```

Expanding the last sum over subsets of selectors of size $r$, the pair allowance including $`k[t]_+`$ is $`(r/2)t+(k-r/2)[t]_+`$. Both coefficients are nonnegative since $`p\ge2`$. Thus $`G_0`$ is a maximum of positively homogeneous convex functions. For $`t\ge0`$, all pair rewards together cost at most $`kt`$. For $`t\lt0`$ and $`r=0`$ or $`r\ge2`$, the actual pair reward is at most $`\binom r2 t\le rt/2`$. The remaining positive parts in (10) bound every contribution of the active subset from above.

Take $`G=\max_{0\le j\le p}G_j`$. By (9) all single-selector scores are covered, so $`G\ge h_P`$. At any unit test, $`t=-2`$, every $`P_j=1`$ and $`G_0=0`$. For every label one bank has all absolute fields one, the other all zero and $`H=0`$. Thus $`a_j+f=1`$ and $`a_j+J=1/2`$. All extra alternatives lose strictly and continue to lose in an open neighborhood. There $G$ is the maximum over the single-selector scores and hence equals $`h_P`$, including every tie. Homogeneity gives the same result on all positive test rays. Being a finite maximum of linear functions, $G$ is the support of an outer polytope with the same entire test faces. Equality of supports locally gives equality of the one-sided derivatives in every direction, which determine the support of the exposed face.

This outer function is different from the global support. For a single unit positive mixed entry and every other price zero, $`G=4`$ whereas $`h_P=1`$. Thus this is a construction for the intermediate question. It supplies no all-price identity for $P$.

## 2. How to evaluate (9) without an exact support graph

Use two copies of the product graph. In the first copy feed all rows $`(\min(H,[x_a]_+))_a`$ simultaneously with table $Z$. In the second copy feed the corresponding rows from $y$ with $`Z^\top`$. Replace every constant bias in both copies by that constant times $H$. For $`H\gt0`$ this evaluates the normalized graph on the inputs divided by $H$, with the answers multiplied by $H$, by induction through the graph. At zero all these inputs and outputs vanish. Write the resulting rows as $`L_j`$ and $`R_j`$. Form

```math
\begin{aligned}
 F_X&=\sum_a[x_a]_+ +\sum_b[y_b+(L_j)_b]_+,&
 F_Y&=\sum_b[y_b]_+ +\sum_a[x_a+(R_j)_a]_+,\\[0pt]
 U_X&=\min(F_X,C-H+[u-H]_+),&
 U_Y&=\min(F_Y,C-H+[v-H]_+).
\end{aligned}
```

If $`u\gt H`$, the signs of $x$ determine the maximizing first word for every second word. Each mixed row contribution has absolute value at most $H$. All first flags at this label encode exactly those signs at height $H$, so (8) gives $`F_X=f`$, independently of all other labels. The same conclusion holds at zero height by direct evaluation. If $`u\le H`$, the cap makes $`U_X\le C-H\le f`$, even for arbitrarily bad outputs of the product routine there. Hence $`U_X\le f`$ always, with equality if $`u\gt3H`$ since the cap then exceeds $`C+H`$. The same argument applies to $`U_Y`$ with $v$.

If neither field margin exceeds $`3H`$, we have $`J\ge C+H\ge f`$. Thus in all cases

```math
 \max(J,U_X,U_Y)=\max(J,f). \qquad (11)
```

The left side gives a signed computation and the right side certifies convexity. All selectors, fields, flags, absolute values, caps, norms, positive parts and the final maxima outside the two copies cost $`O(p^2+pm+m^2)=O(D)`$. No supplied computation of support is used. At $`p=m`$ the target little-oh for the scalar graph would follow from the same little-oh for (8). The converse for a general graph remains open. The extraction in [§2](proof.md) requires its specified readout and flag coverage.

## 3. Checks and scope

[Guards.lean](Guards.lean) verifies the cap inequalities, the guard estimate, (11) conditional on the accuracy and absolute bounds, and the algebra of the selector pair coefficients. The four printed axiom lists each contain only `propext`, `Classical.choice` and `Quot.sound`. Construction of the product maps, convexity and contact are hand proofs.

[majorant.py](majorant.py) evaluates the graph with (7) and compares with the maximum of enumerated support and the two explicit kinds of convex upper terms. It repeats the circuit evaluation with both signs of a large error on rows having fractional flags, leaving binary rows unchanged. Exact integer checks with doubled values covered $`(p,m)=(2,2),(3,2),(2,3)`$, including 1,664 centers and nearby perturbations, 3,072 additional prices and 3,069 sums. They include zero height, equality in the two margin thresholds, subadditivity and scaling. Run `python3 -B majorant.py` in this directory and use the [Lean command](proof.md) from the repository root with `Guards.lean` in place of `Pricing.lean`.
