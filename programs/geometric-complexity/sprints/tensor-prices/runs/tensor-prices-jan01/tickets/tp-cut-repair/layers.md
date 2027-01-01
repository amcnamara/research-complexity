# Almost every word can require a separate convex price test

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Use the [fixed-cone definition](guards.md#fixed-cone-requirement) at `529207bdf758af98c31ecf78b1581a59fb29e9a7`. In [the single-size test](separator.md#prices-requiring-separate-tests) at `90edaef9c8d7aaa0a7ea29ef51bb10fa92e41ab5` we needed $`\binom{3r}r`$ convex price regions. Allowing many sizes at once attains the universal upper count up to an exponentially small relative error. A single cone using **height as well** handles all those contacts at $O(D)$ extra cost.

## Which method is decided

For $`r\ge6`$, $k=3r$, $`d=\binom k2`$, let $X$ be the hull of legal mask prices. Fix a mixed input $P,C$. One test is any convex set of prices avoiding $`\mathrm{cone}(X)`$. Allow the test to account for a forbidden face as soon as some price in the test exposes a face of $P$ **meeting** it. This price need not occur in $C$, or expose the same or a larger face. Write $`\kappa`$ for the minimum number of tests accounting for every forbidden face. This permissive notion only counts necessary observations for such a method. Mere intersection with a face need not certify its removal.

For every input $`\kappa\le 2^k+d`$. The [actual losses](../../../../TRANSFER.md#1-the-actual-table) at `42d21d3fed56045ef4efbf2c895c204af2dab870` are nonnegative whenever all pair coordinates and all mode $01$ profiles are nonnegative. The other modes are sums of pairs or sums of singletons and pairs, and singletons are nonnegative on nonnegative arrays. Use the negative open halfspace of each listed form, taking the original contact price.

There is one input with minimum costs $a+b=B(n)+O(D)$ and a repair of total cost at most $B(n)+O(D)$ including the shared payment, for which

```math
   \kappa \ \ge\ \sum_{s=r}^{2r-1}\binom{3r}s
       \ \ge\ 2^{3r}-2(27/4)^r .                                      \qquad (10)
```

The tail bound follows by symmetry and weighting the binomial expansion by $`2^{-s}`$. Thus even counting one unit per test, the worst-case count relative to $`2^{3r}`$ is $`1+O((27/32)^r)`$. The conclusion concerns price tests. The exhibited repair itself is cheap.

## The price family

Write $m$ for mass, $`p_i`$ for singleton readings. Let $`S=\{r,\ldots,2r-1\}`$. For each set $V$ with size $`s\in S`$, let $`y_V`$ be the signed combination of the uniform means of masks with zero, one and two hits on $V$, with weights

```math
              -\eta,\qquad 1/2+2\eta,\qquad 1/2-\eta
```

respectively. These are auxiliary directions. Take one sufficiently small $`\eta\gt0`$. With $`t_s=k-s`$, the singleton readings inside and outside $V$ are $`A_s,B_s`$ respectively. The three pair readings, indexed by membership bits, are

```math
 \begin{aligned}
 A_s&=3/(2s),\qquad B_s=(2r-3)/(2t_s),\qquad 0\lt A_s\lt B_s\lt1,\\[0pt]
 c_{11,s}&=(1-2\eta)/(s(s-1)),\\[0pt]
 c_{10,s}&=c_{01,s}=(3r-5+4\eta)/(2st_s),\\[0pt]
 c_{00,s}&=((r-2)^2-2\eta)/(t_s(t_s-1)).
 \end{aligned}
```

These follow by counting pairs with each membership type conditional on the hit count. All pair values are between zero and one. At $`y_V`$ the only negative nonduplicate profile is

```math
                F_V=m-\sum_{i\in V}p_i+\sum_{i\lt j,\ i,j\in V}y_{ij},
                \qquad F_V(y_V)=-\eta.
```

In fact at $`\eta=0`$ the mean is relatively interior to the facet $`F_V=0`$ of $X$. The [single-size span argument](separator.md#prices-requiring-separate-tests) applies verbatim to different cardinalities because $`t_s\ge r+1`$. On one-hit masks the cross coefficients of any vanishing linear form depend only on the outside label. The outside pairs are then uniquely determined by pair span on $(r-1)$-subsets of $`t_s`$ labels. Two-hit masks force all cross coefficients equal and determine the inside pairs. Also a selected set tight on all those masks has at most two outside labels, must include every inside label by one-hit masks avoiding the selected outside labels, and cannot include any outside label by the two-hit masks. All other nonzero profiles are positive by the positive pair and singleton readings. This proves distinctness of the facets, including across sizes.

Any two different means at zero perturbation therefore have midpoint relatively interior to $X$. By finiteness all these midpoint and strict sign conclusions persist at small positive $`\eta`$. Fix closed coordinate boxes in $m=1$ around the perturbed prices, small enough that each box still violates its own sign and the midpoint of **any** two points in differently indexed boxes is genuine. The boxes can be taken disjoint. This also works with the explicit perturbation in the single-size proof, since its determinant and mask-weight bounds do not use equal cardinalities.

## One support function records the correct size

We build a body $G$ of cost $O(d)$ with the following property. If a nonzero price $y$ shares even one maximizing point of $G$ with $`y_V`$, then $`m(y)\gt0`$ and its normalization belongs to the box at $`y_V`$.

Use variables $`R,z_s`$ with exact values

```math
        R^*=\max_i(-p_i),\qquad z_s^*=(R^*+A_s m)_+,\qquad
        t_+=\max(0,t).
```

At $`y_V`$ the first value is $`-A_s`$. Define four linear forms $`B,C_{11},C_{10}=C_{01},C_{00}`$ of $`m,R,(z_s)`$ interpolating $`B_s,c_{11,s},c_{10,s},c_{00,s}`$ at their respective knots. Precisely, at $m=1$ use continuous piecewise linear interpolation against $R$ at the strictly ordered knots $`-A_s`$, with linear continuation on both sides. Write each as an affine function plus its slope jumps times $`(R+A_s)_+`$. Homogenize the affine part using $m$ and use $`z_s`$ for the hinges. Put $A=-R$.

For a small common $`\rho\gt0`$ take the following list $`\mathcal L`$ of linear forms, with both signs included at each threshold,

```math
           R+A_s m\pm\rho m,\qquad
           y_{ij}-C_{ab}\pm\rho m
             \quad(i\lt j,\ ab\in\{11,10,00\}).
```

Add the singleton comparisons $`L_i=(A+B)/2-p_i`$. Use also
$`\Phi(R,m)=\max_{s\in S}(-2A_sR-A_s^2m)`$.
Define $H(y)$ at the exact values of $R,z$ by

```math
          \nu R+\mu\sum_s z_s+\Phi(R,m)
                    +\sum_{L\in\mathcal L}L_+ + \sum_i (L_i)_+ .        \qquad (11)
```

Its epigraph costs $O(d)$ lift inequalities. Indeed relax to $`R\ge-p_i`$ and $`z_s\ge0,\ z_s\ge R+A_s m`$, with one epigraph variable per positive part and one for the maximum in $`\Phi`$. Choose $`\mu,\nu`$ so the expression in (11) is strictly increasing in each $`z_s`$ and in $R$ when the other arguments are fixed. For instance take each penalty larger than the sum of the absolute values of the corresponding coefficients over all branches of the maxima, including zero branches. This bounds the total possible decrease per unit increase of a variable. The feasible $R,z$ dominate their exact values coordinatewise, so the minimum is unique in all those variables and in the epigraph variables at equality. This is a finite sublinear function on all arrays. Its polyhedral epigraph is the support epigraph of a polytope $G$ with the same order of lift cost. Explicitly, require $`t-y^\top g`$ to be nonnegative throughout the epigraph, using nonnegative dual multipliers on the lift. This describes $G$, bounded by the finite values in both coordinate directions. Tight supporting planes of the epigraph supply its support at each price. Compare the [earlier support composition](../tp-cut-ever/same.md#paying-the-physical-and-joint-lifts) at `21ce4cddcb40f7688b855c9bd046dfeeaced3fc6`.

If $G$ has a common maximizing point at $`y_V,y`$, then $`H(y_V+y)=H(y_V)+H(y)`$. Adding their minimizing lifts gives a minimizing lift of the sum. Therefore every linear input of a positive part in (11) adds, and so does its positive part. Opposite strict signs are impossible. At $`y_V`$ the two thresholds corresponding to the correct size have opposite strict signs. This forces

```math
                    -\rho m\le R^*+A_s m\le \rho m
```

at $y$. Each pair similarly has $`|y_{ij}-C_{ab}|\le \rho m`$ for its correct type. The first bound gives $`m\ge0`$. If $m=0$, the exact $R,z$ vanish, so all pairs vanish as well. Otherwise normalize to one. By continuity of the finitely many interpolants at the knots, a sufficiently small common $`\rho`$ puts the whole array in the required box. This proves the common-point property, even for points lying on several maximizing faces.

## A cone selecting all the boxes

Here is one homogeneous cone $T$ of cost $O(d)$ in price and height. Take weights $`\lambda_s\ge0`$ summing to $m$, with

```math
         R=-\sum_s A_s\lambda_s,\qquad
         z_s=\sum_{j\in S}\lambda_j(A_s-A_j)_+ .
```

The linear forms $`A,B,C_{ab}`$ now give the corresponding weighted sums of knot values, even when several sizes contribute. Require $`A\le p_i\le B`$. In particular $`R\ge-p_i`$ and $`z_s\ge(R+A_s m)_+`$. Use $`\delta=\min_s(B_s-A_s)\gt0`$ and variables

```math
 \begin{aligned}
   0\le b_i\le m,\qquad &\sum_i b_i=\sum_s s\lambda_s,\\[0pt]
   p_i-A\ge\delta(m-b_i),\qquad & B-p_i\ge\delta b_i .
 \end{aligned}
```

For each pair and each of the four patterns $`a,b\in\{0,1\}`$ impose

```math
   |y_{ij}-C_{ab}|\le f_a(b_i)+f_b(b_j),\qquad
           f_0(x)=x,\quad f_1(x)=m-x .
```

Finally require the height to be at least

```math
       \nu R+\mu\sum_s z_s+\sum_s A_s^2\lambda_s
              +\sum_{L\in\mathcal L}L_+ +\sum_i(B-p_i)/2 .              \qquad (12)
```

Use epigraph variables for the positive parts. This dominates (11) with the displayed feasible $R,z$. Indeed, the excess of the square term over tangent $j$ is $`\sum_s\lambda_s(A_s-A_j)^2`$. Each last summand is the chord over $[A,B]$, with excess $`\min(p_i-A,B-p_i)/2`$. Thus $T$ lies above $H$. At mass zero the pair conditions force the zero array. At a nonzero graph contact normalize to mass one. The square excess forces a single size $s$, and each singleton is an endpoint. The two inequalities with $`\delta`$ force $`b_i=1`$ at $`p_i=A`$ and $`b_i=0`$ at $`p_i=B`$. Thus the marked set $V$ has size $s$. The matching pattern of each pair forces its specified entry, giving $`y_V`$. Conversely each such price lifts at equality. Every nonmatching pair condition is automatic there since the normalized levels are in $[0,1]$.

In particular every nonzero member of $T$ is strict against every legal winner of $G$ by the box property. The [strict-cone construction](separator.md#general-charge) gives $`G_1\subseteq G`$ of cost $O(d)$ with the same genuine support, and

```math
          t\gt h_{G_1}(y)\qquad ((y,t)\in T\setminus\{0\}).
```

Indeed impose the common positive fraction of the deficit to a fixed genuine winner on **all** of $T$. Here every nonzero generator is strict at that winner. This strictness will pay the whole prior body in the next step.

## Keeping the total cost near the optimum

Take an exact prior body $Q$ and an exact graph cone $`C_0`$ of combined cost at most $B(n)$ in pair coordinates, as in [the row equations](../tp-cut-ever/ever.md#same-size-geometric-criterion) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2`. Its contacts all have prices in $W$. Translate $Q$ to contain zero, adjusting its cone heights by the same linear form. Thus $`h_Q\ge0`$ everywhere. For $L$ sufficiently large,

```math
        Lt\gt h_Q(y)+Lh_{G_1}(y)
             \qquad ((y,t)\in T\setminus\{0\}).
```

First impose this on a finite nonzero generating list using the strictness just proved, then use subadditivity. Define the **supplied** body and cone by

```math
 \begin{aligned}
 P&=\mathrm{conv}\big((Q+LG_1)\cup LG\big),\\[0pt]
 C_a&=\{(y,t_0+Lt_g):(y,t_0)\in C_0,\ t_g\ge H(y)\},\\[0pt]
 C_b&=\{(y,Lt):(y,t)\in T\},\qquad C=C_a+C_b .
 \end{aligned}
```

Both summands lie above $`h_P`$. For the first this follows from $`h_P\le h_Q+LH`$ using $`h_Q\ge0`$. Moreover $`C_a`$ covers the genuine graph by equality of genuine supports for $`G_1,G`$. Any contact in $`C_a`$ forces a contact in $`C_0`$, hence a price in $W$. A nonzero contact in $`C_b`$ requires a contact on $T$ and its full face is $`L F_G(y_V)`$ at the corresponding price $`y_V`$ up to positive scaling of prices. The other branch $`Q+LG_1`$ is strictly below. Any genuine price winning at a point of this face would also have to maximize its $G$ component, excluded by the box property. At a bad contact for $C$, every maximizing point is tight in each contributor, and the second contributor must be nonzero. Thus the full bad face is contained in one of these faces, and each displayed face occurs. This verifies (3) simultaneously.

Now $`Q+LG_1`$ itself repairs $P$ and retains genuine support. It pays every word at every vertex after a single further dilation by the [full payment argument](guards.md#fixed-cone-requirement). The convex hull defining $P$ costs the sum of the two branch costs plus two inequalities, by taking scaled lifts with nonnegative weights summing to one. At zero weight, recession directions project to zero since the branch is bounded. Hence the total supplied price and the total repaired price including cone are each at most $B(n)+O(d)$. Conversely $`C_b`$ is strict against every genuine winner and covers each maximal excluded face, so the same strict-cone construction on the supplied $P$ gives $`B(n)\le a+b+O(d)`$ even for minimum lift costs.

To account for a displayed bad face, any nonzero price exposing a face meeting it must share a maximizer of $G$ with $`y_V`$. Its normalization lies in the specified box. If a single convex test accounted for two such faces, take a convex combination of its two prices giving equal mass contributions. Its normalization is a genuine midpoint, contradicting disjointness from the genuine cone. This proves (10). Even a fractional cover with at least unit weight required for every face has the same lower bound by summing over these faces.

## Verification and prior comparison

The single-size argument and its [source and index comparison](separator.md#comparisons-and-replay) concern a fixed singleton threshold. The varying-size interpolation, control of every alternative price by common maximization and two-branch assembly above are author deductions. Compare the [earlier threshold coverage](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#2-a-fixed-polynomial-list-of-threshold-vectors) at `18c5ee4c42549440eb9ad71603465ca2408e01bf`. Its thresholds select smaller word tests on legal moments. Here the auxiliary prices are outside the genuine cone. This comparison uses no external theorem about the cost of a cover. Priority and independent verification remain open.

[Layers.lean](Layers.lean) verifies single-knot forcing, the endpoint-to-bit implication, weak signs under addition of exact positive parts and strict branch selection. The four trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](layers.py) check 34 cardinalities over four sizes, 7,493 word classes, 1,240 two-level mixtures, the interpolation slopes, perturbations and tail counts. They do not enumerate all contacts. The geometric construction and cost arguments are hand proofs. By the [reviewed upper rate](../tp-check-joint/review.md) at `53f6538e615552d74da5c2851355bb1451fd9aff`, $`B(n)=2^{o(n)}`$. Consequently (10) excludes a polynomial number of convex price tests even relative to $n,a+b$. The construction and the count in (10) are independent of this rate. The universal cost of the height-based repair is still open.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
python3 -B "$d/layers.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Layers.lean")
```
