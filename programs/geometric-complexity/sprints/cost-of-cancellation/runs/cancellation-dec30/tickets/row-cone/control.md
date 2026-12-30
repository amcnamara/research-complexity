# Every order in one exceptional support class

Here is a tractable control for [the minimal-face bound](faces.md). Use $`t,m=\Theta(n)`$ selectors and payload positions and $D=n(n+1)/2$. On a **single** polytope with the same paired prices and contrast readings we get

```math
 |J|=O(D\log D),\qquad e=O(D),\qquad |\mathcal C|=(m!)^t,\qquad r_\tau=k_\tau=t(m-1)\quad\text{for every }\tau .                    \qquad (30)
```

Every nonnegative choice in the full row cone has these ranks on the indicated price list. All profiles may use the same columns for common prefixes. With [one more box](box.md) we can force $`r_\tau=k_\tau=tm`$ there at the same asymptotic costs.

The target here is the hull of copies of a **cardinality polytope** and a list of extra points. It retains every order, prefix, tie and successive reading used in the count. It drops the requirement to display all binary products simultaneously. This is why (30) tests the rank argument without deciding exceptional width for $`C_n+H`$.

## 1. The target and its inexpensive components

Take $n=2M$, $M=t+m+2$. Use $M$ two-label groups, comprising the selectors, the payload groups, a spare group and the reference $r$. For each distinct group pair let $`V_{ab}`$ have the four alternating entries $+1,-1,-1,+1$ as in (24), in a fixed ordering of the two physical labels per group. Put $`E_{ab}=V_{ab}/4`$ and write $`C_{ab}(w)=w\cdot E_{ab}`$. Thus $`C(V_{ab})`$ is a unit coordinate. Define

```math
 \begin{aligned} U &= \mathrm{conv}\{(\mathbf 1_S,|S|^2): S\subseteq [m]\}, \qquad B=[0,1]^m\times[0,m^2],\\[0pt]
 k_i(x,b)&= b E_{ir}+\sum_{j=1}^m x_j E_{ij},\qquad K=\mathrm{conv}\bigcup_{i=1}^t k_i(U) . \end{aligned}                                                        \qquad (31)
```

The data edges $ir,ij$ are indexed by a selector and a reference or payload group. Here and below $i,j$ name groups from disjoint sets.

The polytope $U$ is a projection of the cardinality indicating polytope, retaining the linear functional of its one-hot output with values $`s^2`$. It has an $`O(m\log m)`$ lift. Start at the simplex of the $m+1$ sorted binary vectors with their squared sizes. Undo a sorting network on the first $m$ coordinates. Each comparator allows the two previous entries in the interval between the ordered outputs, preserving their sum, at two inequalities and an equation. Such a pair is a convex combination of the two placements of the outputs. Thus every reverse step stays in $U$ and every original binary vector is attainable by replaying its sort backwards. This uses [Kaibel and Pashkovich, Proposition 5 and the sorting bound following it](https://arxiv.org/pdf/1011.3597#page=8), with the extra coordinate carried unchanged. Compare [Pashkovich, Theorem 9](https://arxiv.org/pdf/0912.3446#page=11) on the larger symmetric lift requirement for the unprojected display.

Choose one preimage of each generator of $U$ and record its vector $z(x,b)$ of nonnegative slacks, augmented by one constant entry. Every affine function nonnegative on $U$ can be paid by a nonnegative combination of these same entries by linear programming duality, using the constant for the minimum. Crucially, **each copy uses the same vector-valued map**. No support oracle is assumed. These polytopes, their finite convex hulls and the boxes below have ordinary polynomial size lifts. A finite convex hull can use a simplex of weights and bounded component lifts scaled by those weights.

## 2. Prices at which labels can safely be used

Let $L$ be the integer array on group pairs supported on the path that lists all selectors, the spare, all payload groups and then $r$. Number its edges in order from one through $h=M-1$ and use those numbers as weights. All data edges have weight zero. Write $`e_*`$ for the last path edge and take

```math
 \lambda(w)=C_{e_*}(w)/h,\qquad a(w)=\text{mean of the single prices},\qquad c=1/32 .
```

Form a nonnegative function $d(w)$ as the maximum of zero and the following list of linear readings, with both signs wherever indicated. Here $f$ indexes physical label pairs, $e$ indexes group pairs and the grouping is fixed.

```math
  w_f+a \quad(f\ \mathrm{internal}),\qquad \pm w_f-a/2 \quad(f\ \mathrm{cross}),\qquad -\lambda,\qquad \pm(C_e-\lambda L_e)-c\lambda .                       \qquad (32)
```

Call a price selected if $`\lambda\gt0`$ and $`d\le c\lambda`$. Then $`\|C-\lambda L\|_\infty\le 2c\lambda`$. In particular the data prices are small. At an unselected price every data price has magnitude at most $2d$, by (32).

**Separation.** For a selected $v$ and a permutation $g$ of the physical labels, either $g$ acts as the identity or simultaneous reversal of every group, or

```math
                               d(gv)\gt c\lambda(v).                  \qquad (33)
```

Indeed put $`\lambda=\lambda(v)`$. Some cross price has magnitude at least $`h\lambda`$, so $`a/2\ge(h-c)\lambda`$. Moving any internal pair to a cross pair forces $`d(gv)\ge a/2-c\lambda\gt c\lambda`$. Otherwise $g$ preserves the grouping and acts by a signed permutation $`\rho`$ on contrasts.

Suppose $`d(gv)\le c\lambda`$ and put $`\lambda'=\lambda(gv)`$. Then $`-c\lambda\le\lambda'\le(1+2c/h)\lambda`$ by (32) and the maximum contrast magnitude at $v$. Consequently

```math
        \|\lambda\rho L-\lambda'L\|_\infty \le 2c\lambda +c\lambda+c\lambda'\le 5c\lambda .
```

Taking norms gives $`h\big|\lambda-|\lambda'|\big|\le5c\lambda`$. The lower bound on $`\lambda'`$ now forces $`\lambda'\gt0`$. It follows that $`\|\rho L-L\|_\infty\le10c\lt1`$. Integrality gives equality of the arrays. The distinctly weighted path fixes every group since there are at least three vertices. The signs must agree along the path, leaving only global reversal. Conversely global reversal preserves (32), selection, and every contrast. In particular all selected representatives of the same orbit have the same contrasts.

## 3. One system on all prices

Set $`N=m^2+m`$. For every nonzero linear form in (32) include its coefficient vector multiplied by $10N$ as an extra point. Call these points guards. Let $P$ be the convex hull of $K$ and all guards. There are $O(D)$ of them and $`0\in K`$, so

```math
                    h_P(w)=\max\{h_K(w),10N d(w)\}.
```

Use one copy of the entries $z$ from section 1 per **physical label** as the good slots, permuted by the full label group. For each column $`k_i(x,b)`$ select one label in selector group $i$ and put $z(x,b)$ there, zeros elsewhere. For all guard columns use zero good entries.

At each selected price $v$, for each selector $i$, give **both** labels in group $i$ the row coefficients paying

```math
                      h_K(v)-v\cdot k_i(x,b).                        \qquad (34)
```

These functions are nonnegative on $U$. Choose the same coefficients for identical contrasts. Other labels receive zeros. Extend equivariantly to every translate of a selected price and take zeros on the remaining orbits. This is well defined by (33) and the use of both labels. The good cost is $`n\,O(m\log m)`$.

On a selected price the remaining payment for every component of $K$ is the constant $`h_P-h_K`$. For an unselected $w$, write $`G_i(w,x,b)`$ for the good payment on component $i$. If $w=gv$ for a selected $v$, this payment is zero or **one whole affine function** (34) from some component, evaluated at the same $(x,b)$. All data coefficients at $v$ have magnitude at most $`2c\lambda(v)\le2d(w)`$ by (33). Thus $`|G_i(w,x,b)|\le4Nd(w)`$ on all of $B$, including points outside $U$. The same bound holds for the other orbits where the payment is zero. Also $`|w\cdot k_i(x,b)|\le2Nd(w)`$ on $B$. It follows that

```math
            h_P(w)-w\cdot k_i(x,b)-G_i(w,x,b)\ge 4Nd(w) \quad ((x,b)\in B).                          \qquad (35)
```

For each component use one exceptional constant and the $2(m+1)$ ordinary endpoint slacks of $B$. They pay any affine function nonnegative throughout $B$, by taking its minimum and the signed coordinate increments. Use only the constant on selected prices. A guard has its own exceptional slot paying its slack at every price. This accounts for $t(2m+3)+O(D)$ exceptional slots in total. Guard slots are zero on core columns and component slots zero outside their component. The same fixed decomposition for every visible point extends the table by convex combination, including one fixed choice for the shared origin. No inequality is copied per price or permutation. Real coefficients, free equations, arbitrary sharing and unbounded auxiliary fibers are allowed.

## 4. A full class, actual translations and forced ranks

Take the parent paired primary prices $q(p)$ with strictly positive small $`p_\ell`$, a base and positive axis steps as in [the four-row test](faces.md). All have $`d=\lambda=0`$. At all their translates the good coefficient functions are zero. Indeed if one lay on a selected orbit, (33) applied back to the primary price would make that price selected too. Thus no distance is deleted. Every point of $K$ ties for the primary maximum of $P$.

For every independent collection $`\pi`$ of ranks on the $m$ labels for each selector use

```math
 u_\pi=q(p^0)+\epsilon\sum_e L_e V_e +\delta\sum_i\left(V_{ir}-\sum_j (2\pi_i(j)-1)V_{ij}\right).    \qquad (36)
```

Choose $`\epsilon\gt0`$ small enough that the marker preserves the signs of the primary prices. Take $`\delta\gt0`$ small enough that all signs are still preserved and $`(2m-1)\delta\lt c\epsilon`$. These choices can be common to all profiles. Every reading in (32) is strictly negative, so $d=0$ and these prices are selected with $`\lambda=\epsilon`$. The guard points strictly lose. The score on $`k_i(\mathbf 1_S,|S|^2)`$ is

```math
                  \delta\left(|S|^2-\sum_{j\in S}(2\pi_i(j)-1)\right).
```

Its maximum is zero, exactly at all prefixes, by the sum of the first odd numbers. Therefore $`h_P=h_K=0`$ there. Only the guard slots are active among the exceptional rows. All $`(m!)^t`$ profiles have one exceptional support and distinct winning faces.

To include a nontrivial addition take $`H=[-1,1]^D+[-1,1](e_a-e_b)`$ for two distinct single coordinates. Here $`e_a,e_b`$ are single-coordinate units. The box uses the fixed sign vertex throughout the primaries and children. The whole last segment ties. Pay its slack and the box slack by the ordinary $2D+2$ exceptional slots. Their row supports are fixed on the children too. For each $`\tau`$ use any **one** maximizing point of $H$ at $`u_\tau`$ throughout its panel. One may use the very same point for all profiles, so even overlapping prefix columns remain literally shared. These are actual optimizing translations, and every such choice preserves the calculation.

On the price list consisting of the primary translates and all children, all feasible representations give the same exceptional entries on these panel columns. At primary translates they pay the full slack. At children they pay zero by the common support and tightness at the reference. These statements also kill all of (22) on the list. For a combination of jumps the exceptional change is price-linear exactly when its full slack change vanishes on the children. Indeed the two agree on the primary translates, whose span contains each $`V_e`$ by the mixed price formula in (24), hence contains (36). Conversely full slack changes are always linear. At the step adding $j$ on selector $i$ in reference $`\tau`$, the full changes read $`2\delta(\pi_i(j)-\tau_i(j))`$. The affine dimension of all the rank arrays is $t(m-1)$. Each row has fixed sum, and individual adjacent swaps in each selector span the entire zero-sum space in that row. This proves (30), even after simultaneous optimization. No marker or address coordinates of the binary target were assumed in this control.

Finally the [five-slot box proof](box.md) uses the target only to give positive widths, a tied primary face, and independent contrast readings. All hold for $P+H$. In (29) the old within coefficients are zero, and here $`V_{ij}`$ itself isolates the jump of payload $j$ at selector $i$ by (31). Thus the extra box gives rank $tm$ on all the same panels at $O(D)$ additional cost, with the same single support class.

[Exact checks](control.py) cover the whole signed group action on each of two child prices and two boundary prices with five groups, plus all individual label transpositions there. They test (33) and (35) with the actual transported prices. For two selectors and three payload groups they compare all prefixes of all reference panels against every order. The scalar comparisons in (33) and (35) and the adjacent rank calculation use `positiveScale`, `residual` and `swap` in [Cone.lean](Cone.lean).

## 5. Limits

The control attains the leading order of the parent count in one class. It gives no universal low-rank selection even at linear exceptional cost for this family. Redesign changes the answer. The ordinary hull lift of the same body costs $`O(D\log D)`$ total, and designating the whole slack exceptional gives zero nonlinear rank at that larger exceptional budget. For the last box alone the repair in [section 5](box.md#5-how-far-this-reaches) has linear cost. No conclusion here excludes a cheaper redesign or supplies a small system on the full binary image. The missing constraint is compatibility of all these readings with the **other** binary coordinates and faces on one lift.
