# Fixed panels before the row functions

The box obstruction depends on a particular row system. There is also a statement with a different order of quantifiers. For either the [tractable target](control.md) $P$ or the actual binary image $`C_n`$, take **any** polytopal addition $H$. The following price tests can be chosen after $H$ and **before** the coefficient functions or the representations. In particular they apply to every redesign of the positive lift for that sum. For a new addition one may choose the price steps afresh.

For the control take $t,m$ from (31). For $`C_n`$ one can take $t,m=(1/4-o(1))n$ each. Use the full family of $`(m!)^t`$ orders, with no missing payload entries. For any [system (6)](../exceptional-width/count.md) with $`|J|=o(n^3)`$, write $T$ for the number of good slots supported on one given pair. Put

```math
 b_P=2tT,\qquad b_C=2(t+1)T,\qquad b=b_P\ \text{or}\ b_C \ \text{respectively}.
```

In particular $b=o(tm)$. For a class $`\mathcal C`$ of equal exceptional support, let $`r_\tau`$ use the quotient in [equation (22)](faces.md), allowing the sum of the transfer spaces over all panels in this class. Then

```math
 \begin{aligned} \dim\mathop{\mathrm{aff}}\nolimits\{(\pi_i(j))_{ij}:\pi\in\mathcal C\} &\le r_\tau+b \qquad(\tau\in\mathcal C),\\[0pt]
 \#\{\tau:r_\tau\le k\}&\le 2^e m^{k+b}. \end{aligned}                                                        \qquad (37)
```

Thus for $`e=o(D\log D)`$ the rank after **all** signed transfers is $(1-o(1))tm$ for all but a vanishing fraction of reference profiles. For example, set $`\eta=1/\sqrt{\log_2 m}`$ and $`k=tm-b-e/\log_2 m-3\eta tm`$. Dividing the bound by $`(m!)^t`$ gives a fraction at most $`2^{-3\eta tm\log_2 m+O(tm)}`$. This is uniform at fixed size bounds. The exceptional set of profiles can depend on the coefficient functions. The statement does not pick one exceptional support before seeing them.

For the control, (30) supplies an actual small system. In fact we have the sharp **order of the minimum exceptional width** over all additions and all systems in this model with subcubic good cost. Since $`r_\tau\le e`$ by the number of exceptional generators, (37) gives

```math
        e\ge\frac{t\log_2(m!)-b_P\log_2 m}{1+\log_2 m}=(1-o(1))tm.
```

Together with (30) this gives $`\Theta(D)`$. Thus both the large rank requirement and the small upper bound for width hold for the same target. For the binary image the existence of even one such small system is unknown. Conversely, a bound $`r_\tau=o(D)`$ on just one representative per support class, in **some** feasible system at the stated good budget, would force $`e=\Omega(D\log D)`$ there. For this implication using the maximum rank of any feasible selection in place of $`r_\tau`$ is unnecessary.

## Construction of the panels

Use a primary grid with positive small parameters and the same maximizing face of $H$ throughout, chosen as in [the minimal-face proof](faces.md). Include all label translates. The child prices are real positive perturbations of the base. Choose all steps simultaneously small enough to preserve earlier strict inequalities on vertices, also for $H$. Every panel can then use any one actual maximizer of $H$ at its reference child as a common translate. Only the directions and the original columns will be needed to prove the bound. The column representations can be arbitrary.

**Control.** Use (36). The marker remains the same for all profiles. For an arbitrary addition, the primary and then the marker may be optimized first by taking sufficiently small steps. The control's inequalities (32) still hold strictly at each child. The order-dependent part of the difference from the reference is

```math
                  -2\delta\sum_{ij}(\pi_i(j)-\tau_i(j))V_{ij}.
```

**Binary target.** Use the parent two-label groups with one reference $r$. All group pairs are available to the **designer of the tests**. Allocate one group per address or threshold digit. For example take $`t=m=\lfloor(M-1-2\lceil\log_2(M+1)\rceil)/2\rfloor`$ for $`M=\lfloor n/2\rfloor`$. Use the [address and order prices (18)](../exceptional-width/width.md#3-keep-independent-orders-on-this-graph) with every payload available to every selector. On the primary face the affine bit and product readings (17) are valid on all paired target words. The address price $`\sum_i y_i(1-2d_i)`$ with Hamming distances $`d_i`$ first retains just the matching selector, including the choice of address. At payload size $s$ and represented threshold $h$ the final score is $`-h^2+2hs-\sum_{j\ \mathrm{active}}(2\pi_i(j)-1)`$. It is at most $`-(h-s)^2`$ and retains exactly the prefixes with threshold equal to length. Spare bits can be fixed identically. The difference of child prices is

```math
           -\frac{\delta}{2}\sum_{ij}(\pi_i(j)-\tau_i(j))(V_{ij}+V_{jr}).
```

Indeed the term $`V_{ir}`$ in the selector-payload product cancels because the ranks have the same sum for every selector. In both cases successive changes of the full slacks for the reference panel, against the class, form exactly the matrix with entries $`2\delta(\pi_i(j)-\tau_i(j))`$. Support values and translating points cancel in each jump. The chosen price list includes every child.

## Why only the varying edges matter

After seeing the system, mark the at most $T$ distances specified by the within-coefficient difference span in [the proof of (24)](faces.md). Each group has at most $2T$ other groups at marked distances. In the two child-price differences above, collect the coefficient of each marked contrast as a vector on the class. Their span $U$ has dimension at most $b$. This counts at most $2tT$ selector-payload edges, plus at most $2T$ reference-payload edges for the binary image. No marker, address or threshold term needs to avoid a marked distance.

Take a combination of jumps in the kernel of the quotient map defining $`r_\tau`$. As for (23), use the signed transfers to make its corrected good change price-linear. The corrected exceptional change is still zero on all the class prices. In particular the corrected good change vanishes at $`u_\tau`$ since the reference jumps there are all tied. This remains true for transfers from other panels of the class. By (24) the linear reading vanishes on all unmarked contrasts. Consequently its values on the children of the class, calculated relative to $`u_\tau`$, lie in $U$.

Thus the kernel maps into $U$ under the matrix of full slack changes. The latter has rank at most $`r_\tau+\dim U`$ by rank-nullity, as checked in `rankTransfer` in [Cone.lean](Cone.lean). Its rank is the affine dimension in (37). Counting rows by pivot coordinates gives the bound for every class containing a reference with $`r_\tau\le k`$. There are at most $`2^e`$ such classes. This charges each slot once across all observations.

## What this distinguishes

The [parent test (12)](../exceptional-width/width.md) uses a dense graph chosen from the system and gives no additive $b$ loss on that graph. Here the complete panel is independent of that choice, at a lower-order loss in the dimension. In particular **even allowing a redesign** cannot guarantee small nonlinear rank on these tests in the tractable example when $`|J|=o(n^3)`$ and $`e=o(D\log D)`$. The choice of a large class, the quotient and the marked distances can all adapt to the new rows. This leaves open an argument that uses additional constraints specific to the binary target. A small presentation of the control by itself says nothing about a small presentation for $`C_n`$ after any addition.
