# Which contacts must a refit exclude?

DUAL · [slack](../../../../../../OBLIGATIONS.md) · Fixed SWITCH $H$, [direct mixtures](../../../../MODEL.md), $`r\ge3`$. Author deductions. Use the [price and sign conventions](payment.md) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23`. In particular $`w^\top a_x`$ is the word loss, $`T_z=h_H(w)-w^\top z`$, and $`b_*`$ is the minimum joint width over $`\gamma\ge1`$.

**Two tests.** One cone in pair coordinates and a height gives the exact unrestricted width. Even giving away the original support inequalities, any polynomial collection of independent cones meeting this test needs at least one with $`\Omega(d^3\log d)`$ inequalities in its lift. Alternatively, in any given negative lift the remaining polynomial-width test is a list of implications among zero coordinates of one new cone. The latter test uses only finitely many supports and has additive cost within five times the size of the given lift. Whether a polynomial cone meets it is open.

## 1. An exact contact condition

Write $`h=h_H`$. Here $`(w,h(w))`$ ranges over the direct price simplex mapped into pair coordinates. Other vectors below occur only in geometric tests on dual cones, without adding any objective rows. Use homogeneous polyhedral cones and charge the number of inequalities of a homogeneous lift, with all equations free.

The minimum such cost of a cone $P$ in pair coordinates $y$ and height $t$ is exactly $`b_*`$ under the three requirements

```math
  (w,h(w))\in P,\qquad P\subseteq\{(y,t):t\ge h(y)\},\qquad
  (y,h(y))\in P\ \Longrightarrow\quad
  y^\top a_x\ge0\ \text{for every direct word }x.                     \qquad (1)
```

To see one inequality, take any joint column vectors $`f(x,z)`$ at scale $`\gamma`$ and project the system

```math
   c\ge0,\qquad
   c^\top f(x,z)=y^\top a_x+\gamma(t-y^\top z)
                   \quad\text{for all words and vertices}.
```

The mixture factors work on the supplied graph. The zero word forces the second requirement. At any contact, take a maximizing vertex to get the third. All columns of each dictionary are included in the equations. Redundancy, unbounded fibers, changing optimizers and arbitrary corrections of the multipliers preserving nonnegativity are allowed.

Conversely choose a finite conic generating set of $P$, including both signs of any lineality basis. At each generator and vertex $z$, $`t-y^\top z\ge0`$. If zero, every word loss is nonnegative by (1). Otherwise some sufficiently large finite multiplier makes $`y^\top a_x+\gamma(t-y^\top z)\ge0`$ for all words there. Take one $`\gamma\ge1`$ over the finite list. The inequalities now hold throughout $P$. By homogeneous cone duality on its lift, the function for each $`(x,z)`$ is a nonnegative sum of the inequality slacks modulo free equations. The coefficients are fixed columns, and slacks at any preimages of the actual graph supply the common row factors. This direction takes no limit over positive gaps.

This comparison needs no external residual premise. It is a homogeneous version of the [outer sandwich](../om-outer/outer.md#1-the-exact-outer-price) at `0ecf345819d40e0e27b8e8cfbecd9f173be4bd2f` with the common dilation eliminated by testing contacts. The [supervisor's shrink test](../../reports/2027-01-01-facet-shrink.md) at `24cfbd204aaf82581923ec9ffea2e5de8a640bff` fixes a candidate **outer** polytope and allows another physical body inside. Here the physical body itself is fixed.

## 2. A new inequality beyond each edge

Give the entire epigraph $`t\ge h(y)`$ for free. Let $`P_1,\ldots,P_s`$ be homogeneous polyhedral cones in the same $`(y,t)`$ coordinates. Each gets its own lift, sharing only $`(y,t)`$. Require their intersection with the epigraph to satisfy (1). Let $`b_i`$ be their respective lift sizes. Define

```math
 N=\frac{(C/3)^E}{2(d-1)!\, C\,2^d B_0^{d-2}},
 \qquad E=(d-2)(d-1)(2d-3)/6,
```

with $`B_0,C`$ as in the [boundary volume count](volume.md#4-typical-prefixes-and-the-final-volume) at `700ee43c77b819e7151c358449b89f45ed569bf9`. Assume its actual regional premise. For sufficiently large sizes,

```math
       \sum_i b_i\ge(3/2)^{r-2}
       \qquad\text{or}\qquad
       \sum_i 2^{b_i}\ge N .                                         \qquad (2)
```

Thus even with that free epigraph, for polynomial $s$ one cone costs $`\Omega(d^3\log d)`$ by itself. This also applies to a polynomial cover of the joint columns with independent nonnegative dictionaries, even allowing a separate positive dilation per block. For each block take just its own equations from section 1. A negative sign at a contact violates an equation's nonnegative left side in whichever block contains that word with a winning vertex.

**Proof.** Use the family of words indexed by $V$ in [the last paragraph of the tight hyperplane argument](payment.md#5-why-a-separate-payment-costs-exponentially-much). These have two specified labels and any subset of $r-2$ further labels. Every one of their tight hyperplanes has the same volume estimate as the two-label case. Indeed the tight masks span the corresponding hyperplane, the same three nonzero coefficients occur, and the simplex determinant, pivot count and contraction estimates use only those properties and the common bound on the normal.

Project the intersection of the **extra** cones to $y$, giving $Y$. Its homogeneous lift costs at most $`\sum_i b_i`$. It contains every actual $w$. If all those word signs are nonnegative on $Y$, the corresponding homogeneous inequalities have fixed nonnegative multipliers. Their evaluations on mixtures factor at that total width. The padded subset restriction in the tight hyperplane argument forces the first alternative of (2).

Otherwise fix a word with slope $a$ and some point of $Y$ with strictly negative pairing against $a$. Use the tight mixtures in $`W=a^\perp`$. At generic points there are at least $N$ distinct winning edges by the volume estimate. For any one of them take a point $w$ in the relative interior of the tight mixture image where the edge wins. Avoid all additional proper hyperplanes from the finite facet lists below, restricted to this open patch. This is possible because the count used positive-volume regions, and rescaling in the cone over the mixtures does not change a winning face. Write the edge as $`[z,z+c a]`$, $`c\gt0`$, with $z$ the boundary-only winner.

Each extra cone contains the actual graph and is full dimensional. The pair coordinates span by the exchange calculation. Any nonzero equation with a height coefficient would force $h$ to be linear on the actual cone, contradicted already by distinct generic exposed edges on $W$. Consider each possible kind of facet of an extra cone at $`(w,h(w))`$.

* A vertical facet tight there must have form $`a^\top y\ge0`$, up to a positive scale. Indeed it is valid on all actual rows and vanishes on a relative interior point of the tight patch, so it vanishes on $W$. This contradicts the chosen point of $Y$.
* An upper bound $`t\le l^\top y`$ tight there would make $`l^\top y-h(y)`$ a nonnegative concave function vanishing at a relative interior point of the tight patch. It vanishes throughout the tight mixture image by extending each segment a little past the point. This would make $h$ linear on that entire cone, again impossible. Linearity there would give a common maximizing vertex throughout, by using a relative interior point. In fact the entire generic maximizing face would be constant, since every linear reading tied at such a point must then tie everywhere.
* A lower bound $`t\ge q^\top y`$ tight there has $`q=z+\beta a`$ for some real $`\beta`$, since the two linear readings agree on the open patch in $W$ by genericity.

At least one of the tight lower facets must have $`\beta\lt0`$. Otherwise a sufficiently small displacement to the negative side of $W$ with height given by the old endpoint $z$ would still satisfy all extra cones. The other vertices off the edge still lose locally, so this would be a contact with negative word sign. A facet with $`\beta\lt0`$ lies strictly beyond the old boundary endpoint in the sense that its reading vector $q$ continues the edge past $z$.

The same facet cannot serve distinct counted edges. Project parallel to $a$ and the projected $q$ must equal the projection of the entire edge. The intersection of $H$ with that fiber is exactly the edge, since the exposing point belongs to $W$. Thus there are at least $N$ different lower facets across the extra cones. Each projected facet lifts to a distinct face, and an extension with $`b_i`$ inequalities has at most $`2^{b_i}`$ faces counted by tight sets of inequalities. This gives (2). It leaves arbitrary coupling in a single large polynomial lift open.

## 3. A finite cone depending only on supports

Assume now the geometric sign property from [the payment reduction](payment.md#2-one-orientation-per-word-on-each-normal-cone). Use its fixed points $`p_z=z+u_z/M`$ in $H$, taking $M$ strictly larger than the necessary bounds. Take a common nonnegative representation of the two loss tables

```math
      T_z(\lambda)=s_\lambda^\top v_z,\qquad
      T_{p_z}(\lambda)=s_\lambda^\top v_z'
```

of width $p$, for instance any supporting multipliers on any fixed $p$-inequality lift with chosen preimages. One may keep positive weight on the old preimage for $`p_z`$. Record just the positive supports $`I_\lambda,B_z,A_z`$ of $`s_\lambda,v_z,v_z'`$ respectively. The rows here can range over **all** actual mixtures. The list of distinct supports $I$ is finite, without any regularity condition on the chosen multipliers.

Let $k_0$ be the minimum size of a homogeneous lift of a cone $`K\subseteq\mathbb R_+^p`$ containing each indicator $`1_I`$ and obeying

```math
       x\in K,\quad x|_{B_z}=0\quad\Longrightarrow\quad x|_{A_z}=0
                    \qquad\text{for every vertex }z.                 \qquad (3)
```

This implication is consistent on the given points because $`0\le T_{p_z}\le T_z`$. It is the cost of a common extension enforcing the implications that matters. If the representation comes from a $p$-inequality lift of $H$, then

```math
                    |k_0-b_*|\le5p.                                 \qquad (4)
```

In particular, allowing a completely different cone and arbitrary new factors is built into the test. The numerical sizes of the gate slacks and of the displacements have disappeared.

### Proof

Write $`D_{Iz}=|I\cap B_z|`$, $`E_{Iz}=|I\cap A_z|`$ and set

```math
   r_0=\min_{\epsilon\gt0}\mathrm{rank}_+(D-\epsilon E),
   \qquad  r_0\le k_0\le r_0+p,                                     \qquad (5)
```

using only nonnegative remainders. For the first inequality impose the valid homogeneous inequalities $`\sum_{j\in B_z}x_j\ge\epsilon\sum_{j\in A_z}x_j`$ with a single sufficiently small positive $`\epsilon`$. Such a choice exists on a finite conic generating set by (3). Duality on the lift gives fixed multipliers for all these inequalities. Conversely factor the shifted matrix with column vectors $`f_z`$. Project

```math
 x\ge0,\qquad c\ge0,\qquad
 \sum_{j\in B_z}x_j-\epsilon\sum_{j\in A_z}x_j=c^\top f_z
                     \quad\text{for every }z .
```

This qualifies at the stated cost.

Let $`b_1`$ denote the minimum width of the single column per vertex from [equation (3) of the payment reduction](payment.md#3-a-single-column-at-each-vertex). Equivalently it minimizes the width of $`T_z-\delta T_{p_z}`$ for $`0\lt\delta\le M/(M+1)`$, by dividing by $`\tau+M`$. Then

```math
                         |r_0-b_1|\le4p.                              \qquad (6)
```

For this step take a finite list of actual rows containing one representative per support and every extreme point of every closed mixture cell. Duplicate supports in the counting matrices can be repeated at no cost. The numerical table interpolates from the cell extremes, so restricting it to this list leaves its width unchanged. **Taking this finite list before rescaling is essential** because positive entries can tend to zero.

Suppose two nonnegative products on this list have the same supports on corresponding factors. To compare one term, take a small $`t\gt0`$ such that $`u\ge t a`$ and $`v\ge t b`$ simultaneously in row and column factors. Then

```math
              uv-t^2ab=(u-ta)v+(ta)(v-tb).
```

Use this with one set of factors replaced by their indicators, in either order as needed. If $R,S$ denote a pair of matrices and $`R',S'`$ their corresponding replacements, then

```math
  R'-\epsilon t^4 S'=(R'-t^2R)+t^2(R-\epsilon S)
                                   +t^2\epsilon(S-t^2S').
```

The outside terms cost at most $2p$ each. Taking $t$ small enough also meets any positive upper bound on the new shift. This works both from the numerical pair to the intersection pair and back. Thus (6) holds, and (4) follows from (5) and $`b_1\le b_*\le b_1+\mathrm{xc}(H)`$. For a representation of width $p$ with no lift premise, the same reasoning gives $`k_0\le b_*+5p`$ and $`b_*\le k_0+4p+\mathrm{xc}(H)`$.

### Where the remaining difficulty lies

For any fixed slot $j$, restrict $D$ to rows with $`j\in I`$ and columns with $`j\in A_z`$. On this rectangle every entry is positive. Let $`s_j`$ be the least width after subtracting some strictly positive constant on this entire rectangle, taking cost zero for empty rectangles. Then

```math
        \max_j s_j\le r_0+p,\qquad
        r_0\le \sum_{j=1}^{p}(s_j+2p+1).                              \qquad (7)
```

For the first bound add $`\epsilon(E-1)`$ on that rectangle to the shifted table in (5). The remaining intersections omit slot $j$, so this costs at most $p$ products. For the reverse direction make the shifts equal by adding at most one constant per nonempty rectangle. For each slot extend its shifted table by the unshifted $D$ off that rectangle, costing at most two more copies of $D$ supported on the disjoint rectangles of excluded rows and remaining rows at excluded columns. Summing these extended tables and dividing by $p$ gives (5) with a positive shift. If all rectangles are empty the unshifted table already suffices.

Thus polynomial width is equivalent to a uniform polynomial bound on these positive-block shifts for this body. In contrast, the supporting lift proves a bound at shift zero immediately. In particular all the proper and empty optimizer regions matter in (3). No construction of such a polynomial cone or obstruction to all of them is known here.

## Checks and comparison

The [supervisor's residual test, section 2](../../reports/2027-01-01-residual.md#2-a-sufficient-condition-using-supports-alone) gives a sufficient rectangle test for chosen old points. The [facet comparison, equation (4)](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone) replaces one table by intersections in both directions. Here the canonical displacements of this fixed body make two-table replacement and the simultaneous implications necessary for any successful refit. For the geometry of monotone Boolean separation compare [Hrubeš, Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=21), and for the general separating-polytope question [Hrubeš and Talebanfard, v1, Theorem 1](https://arxiv.org/pdf/2105.11996v1#page=3). Their general examples do not settle these specific support families. I checked the primary statements, program and historical searches, and references and citations for DOI 10.1007/s00037-020-00196-6, arXiv 2105.11996 and DOI 10.1007/s00454-022-00419-3 with the [previous coverage limits](payment.md#6-verification). The historical index still warned of staleness. Priority and independent review remain open.

[Support.lean](Support.lean) checks the two-product decomposition, two-table shift identity, transfer from rays, contact cancellation, sign beyond the endpoint and tight averaging. Its six axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](supports.py) take the $r=2$ box of the first note. For four endpoint sums use $`z=-u+s'(e_1-e_2)`$ and compare with $`-u/4+(e_1-e_2)/2`$ for $u$ containing both first coordinates. The second point adds a hinge slot to the lift support. Its deficit stays below the first at every mixture since $`|w_1-w_2|\le w_1+w_2`$. The controls test just the replacement calculation, in both directions on 492 entries including 182 ties and 60 increases of the intersection count. The geometric hypotheses, rank statements and assembly are hand proofs.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/supports.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Support.lean")
node graph/github_math.cjs "$d/contact.md"
```
