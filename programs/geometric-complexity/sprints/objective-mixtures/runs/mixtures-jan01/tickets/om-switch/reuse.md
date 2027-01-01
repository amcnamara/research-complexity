# One smaller body supplies every further split in the selected faces

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author result · [direct model](../../../../MODEL.md). This tests the last question in [the chamber argument](chambers.md) at `497407ef2881e427b5d973049a160a838a964747`. All prices below are probability mixtures with the known zero target winner.

**Claim.** Each of $`mL!`$ disjoint faces can contain the **same arbitrary smaller negative polytope** $R$ as a direct factor. Inside every one of them the same physical inequalities of a lift of $R$ supply all its further maximizing faces on the smaller mixture simplex, including all their intersections. Here $`m=\Theta(n)`$, $`L=\Theta(D)`$ and the smaller instance has $`n'=\Theta(n)`$ bits. The total cost is $`\mathrm{xc}(R)+O(D\log D)`$. The same copy is available regardless of the number of further changes of optimizer.

* On the copied words of the smaller instance, all its mixtures and **every** original negative vertex, the joint width is between $`b_R`$ and $`b_R+O(D\log D)`$, where $`b_R=\mathrm{rank}_+(S_R)`$. The upper bound works throughout the convex hull of the test prices across **all** the faces, including the extra probes below. Neither the inequalities nor the dictionary for $R$ are repeated.
* On the **very same prices**, allowing the rest of the words gives width $`2^{\Omega(n)}`$ inside **each** region, independently of $R$. This pinpoints the failure of this example. An unrestricted design can couple the two sets of words. The example invalidates adding the costs of these residual copies, even when their local faces and losing negative columns are retained.

## 1. Two sets of words on the original fillers

Use the matching body $C$ of [the negative control](control.md) at `df6e7ee6b5e9cfcda98254dabf6634ff8b07ec04`. Keep $`m\ge2`$ the largest power of two at most $r/8$, the original pin $p$, and $`3r-6m-1`$ fillers $F$. Put $`r'=m/2`$, $`k'=3r'`$, $`d=k'+2`$, $`n'=12r'`$. Enlarge the display in [Section 1 of the chamber argument](chambers.md#1-the-price-regions) as follows.

Inside $F$ take complementary pairs for $d$ variables, then pairs for **another** $m$ variables, one new pin $h$ and the remaining positions as zeros. There are $`3r-11m-6\ge r+1`$ zeros. Write $`\iota(x,Y)`$ for the word whose first $d$ variables are the smaller label bits of $x$, then $s'$ and $`1-t'`$, with the second group the membership bits of $`Y\subseteq[m]`$. Set $h$ to one, the original pin and all original matching banks to zero, and use the original mode $`(0,1)`$. Copy the unused smaller bits of $x$ into unused original bits. There is room since $`n'\le 6r/8`$. The **copied words** have $`Y=\varnothing`$. Each $`\iota(x,Y)`$ activates exactly $`d+m+1`$ members of $F$.

As before use $p$ plus $r-1$ members of $F$ for the tight masks, now requiring tightness for this larger display. They still all belong to every matching list $`\mathcal T_j`$. Use the uniform average and the four-mask trades of the chamber argument on the first $k'$ pairs. Their two alternatives giving one hit still do so independently of $Y$. This gives $`\mu_\pi`$ for any strict order $`\pi`$ of the $`L=\lfloor k'/2\rfloor\lceil k'/2\rceil`$ monitored pair frequencies, with identical single frequencies and positive weight at every tight mask of this form.

For match $j$ also take the uniform mean $`\zeta_j`$ on these $2m$ masks. Choose any $X$ literal from the original matching banks and its opposite $Z$ literal under the match, add $h$, then pad by the same $r-3$ zeros. Omit $p$. Each mask hits every displayed word once, at $h$. It also hits every old matched word once, at the opposite pair. Every literal of $X,Z$ occurs once in the list, so the first moments are independent of $j$. The monitored pairs never occur. Set

```math
                   \nu_{j\pi}=(\mu_\pi+\zeta_j)/2 .
```

In $C$ the maximizing face at this anchor is exactly the matching piece $A_j$ over the pure simplex weight at $j$. Indeed each opposite pair forces that match. In any different match the two independent bits can give no hit, so that center has strictly positive loss. The finite scaling of [Section 5 of the control](control.md#5-why-a-fractional-point-cannot-break-a-tight-mask) keeps that strict gap at every extended vertex with any weight on a different match. Passing to convex combinations proves the assertion. All points over the pure weight tie. Every mask of the $p$ plus fillers form reads zero on **all** of $C$, even for the formal deviations. Thus these $A_j$ are disjoint and have the full matching directions $`E_j`$ in the price readings.

## 2. Two kinds of perturbation at the same anchors

In [the correction (1)](chambers.md#2-the-whole-smaller-model-on-one-face), use the enlarged display and two lists of masks. In each list include $p$ and pad by zeros to size $r$.

1. For a smaller mask $A$ of size $r'$ use the positive literals of its labels and both extra positive literals for $`s',1-t'`$. Denote the corrected signed change by $`D_A`$.
2. For $`J\subseteq[m]`$ use just the positive literals of $J$ in the second group. Denote the change by $`D^*_J`$.

The correction uses only tight masks of the $p$ plus fillers form, with exactly the same swap proof for either group. Each change has mass and individual frequencies zero. Its negative terms are supported in $`\mu_\pi`$. Its loss evaluated on $`\iota(x,Y)`$ is respectively

```math
             G'_A(x)=g(s'+1-t'+|A\cap V'|),\qquad g(|J\cap Y|).
```

Take every anchor $`\nu_{j\pi}`$ and every row $`\nu_{j\pi}+\tau D`$ for a change in either list, with one common positive step small enough for feasibility and strict order. Also allow replacing any such row $`\lambda`$ by $`(1-\eta)\lambda+\eta\theta_j`$ for $`0\le\eta\lt1`$, where $`\theta_j`$ is uniform on the full matching list $`\mathcal T_j`$. The monitored pair frequencies are equal at $`\theta_j`$ by filler symmetry. The strict order survives. **Each fixed step** $`\eta`$ keeps the same individual label frequencies across all choices, by [the symmetry of the list](chambers.md#3-how-often-must-a-chamber-split).

The loss at $`\theta_j`$ is a constant $`\gamma_j\ge0`$ across the entire new display. Permutations of $F$ preserve the list and the activated subsets of $F$ have equal size. All other priced bits agree. This is why the extra pairs have been kept even on the copied words.

Use the whole convex hull of all these rows. At any point $`\lambda`$ in it the displayed target loss therefore has the form

```math
          a\,G'_\sigma(x)+b\,\mathbb E_{J\sim\xi} g(|J\cap Y|)+c,       \qquad (1)
```

for nonnegative $a,b,c$, a smaller probability mixture $`\sigma`$ and a probability distribution $`\xi`$ on subsets of the second group. In this note $a,b,c$ are weights. The first two collect the step times the total surviving weight on each kind of change. The constant $c$ collects the uniform-list terms. Choose any representation per row and ignore a distribution with coefficient zero.

For **any** negative body the smaller-model restriction in [the chamber bound (2)](chambers.md#2-the-whole-smaller-model-on-one-face) still works at each $`\nu_{j\pi}`$ with $`\eta=0`$, using the first list alone and shrinking $`\tau`$ after seeing that body. The selector masks are tight on the full new display, and the same corrections are quadratic in the smaller mask. The following particular body shows how completely the surviving resources may overlap.

## 3. The physical copy and the product faces

Write $`\Phi`$ for binary moment vectors, to distinguish them from the pin. Define one linear map $H$ on smaller moment coordinates by

```math
         H\Phi(x)=\Phi(\iota(x,\varnothing))-\Phi(\iota(0,\varnothing)).
```

Every coordinate on the right is a multilinear quadratic or lower in $x$ with constant zero. Thus the linear map exists. Each smaller bit appears literally on a separate original position, using the opposite member for $t'$ and including the copied unused bits. Restricting the output to these positions and their pair products is a left inverse. All these coordinates vanish on $C$, since $C$ has zero fillers and we set its unused bits to zero. In particular the image of $H$ is disjoint from the linear span of $C$ except at zero.

The smaller zero word has zero loss at every smaller price. Subtract (1) at $`Y=\varnothing`$ and $x=0$ from (1) there at any $x$. The moment vectors of singleton and doubleton words span the smaller ambient space, so

```math
                 u_\lambda(Hv)=a\,u'_\sigma(v)
                  \qquad\text{for every smaller point }v.              \qquad (2)
```

No scale or face choice depends on $v$. This uses only the given simplex and its displayed words. In particular $R$ can have arbitrary coordinates, ties, losing points and genuine changes of optimizer.

Let $P$ be the permutahedron on the monitored pair slots, and write $`p_\pi`$ for its unique winner in the given strict order of the frequencies. Take the **single** negative body

```math
                        Q=C+P+H(R).
```

Use a product lift with projection by addition. With $`s=\mathrm{xc}(C)+\mathrm{xc}(P)=O(D\log D)`$ by [the two cost bounds](chambers.md#4-one-physical-lift-with-many-switches-and-large-shared-ranks), this costs at most $`s+\mathrm{xc}(R)`$. For fixed $j,\pi$ use the convex hull of its own test rows. Throughout this hull $C$ exposes $A_j$ and $P$ exposes $`p_\pi`$. Indeed the selector keeps positive weight, the $p$ plus fillers terms vanish on $C$, and $`\theta_j`$ ties the entire matching piece at the maximum. The monitored order remains strict. Hence the exposed face of $Q$ is exactly

```math
       A_j+p_\pi+H(R_\lambda),\qquad
       R_\lambda=
       \begin{cases}
       R^{u'_\sigma}&a\gt0,\\[0pt]
       R&a=0 .
       \end{cases}                                                   \qquad (3)
```

All sums of maximizing points win, and every decomposition of a winner uses maximizing points in every summand. This proves disjointness across distinct pairs $`(j,\pi)`$ even if the sums have other decompositions in general. For fixed $`(j,\pi)`$ the map from $`A_j\times R`$ given by (3) is injective by the left inverse and the zero coordinates of $C$. At the anchor it is an affine isomorphism onto the full exposed face. Thus the subfaces in (3) genuinely intersect as products. They keep all directions of $A_j$. Additional ties in the smaller body can enlarge them, including at the full-support prices specially chosen here.

There is also a resource interpretation of [the anchor deletion bound](chambers.md#2-the-whole-smaller-model-on-one-face). By (2) the whole block for $R$ has zero objective at every anchor. In the product lift choose anchor certificates using only the other two blocks. The same inequalities of $R$ survive every such deletion. For the first perturbations the price on that block is exactly the scaled smaller price. On the anchor face the $C$ component contributes zero to the changes and $`p_\pi`$ contributes a common translation of the price readings. Thus all residual projections retain the same smaller readings up to translation. The extra splits allowed by (3) use a single paid block even when $R$ has a lift with unbounded fibers.

## 4. One dictionary across the convex hull

For each vertex $q$ of $Q$ fix a decomposition $`q=y+z+H(v)`$ using vertices of $C,P,R$ respectively. Such a decomposition exists since the sum is the hull of these sums of vertices. Take any optimal factors of the smaller table. With $T$ denoting negative deficit as in the model, (1) and (2) give the actual value on every copied column at every row in the full hull,

```math
 S_Q(\lambda,\iota(x,\varnothing),q)
   =T^C_\lambda(y)+T^P_\lambda(z)
       +a\,S_R(\sigma,x,v)+b+c .                                    \qquad (4)
```

The two outer deficits use $s$ factors by fixed preimages and duality. Concatenate them with the smaller dictionary, multiplying its **row** by $a$, and one constant column function. This costs $`s+b_R+1`$ throughout. At $a=0$ use zero multipliers for the whole smaller block. Crossing between matches or orders can change both outer deficits. Equation (4) still holds on all losing columns, even if a different decomposition would have worked. One may include the original zero word at no extra cost, using the smaller zero word and turning off the constant term. All original modes other than $`(0,1)`$ can also be included for an additional $`k+\binom k2`$ factors by [the model identity](../../../../MODEL.md#a-direct-realization-on-the-original-bits).

For the reverse width inequality fix any anchor, a vertex $y$ of $A_j$, and $`z=p_\pi`$. The product isomorphism makes $`y+z+H(v)`$ a vertex of $Q$ for every vertex $v$ of $R$. Use only first-list perturbations and their convex hull at $`\eta=0`$. At these fixed columns (4) is exactly $`\tau S_R`$ for **all** smaller mixtures. This proves the lower bound on copied words, with all smaller ties and deficits intact.

The operation can be repeated on the selected restrictions. Set $R$ to another body of this form for the next smaller size. At each step use the next specified set of test prices for $`\sigma`$ and the next copied set of words for $x$. Convex combinations stay in the required set of rows since the smaller mixture in (1) is a weighted average of the chosen smaller mixtures whenever $a\gt0$. Thus both the negative cost and the width on the **recursively restricted** word and price sets obey additive bounds, charging each level once irrespective of the number of faces. Since $`n'\le n/16`$, the sum down to constant size is $`O(D\log D)`$, taking a point and the finite column dictionary at the last size. This does not bound the cost of retaining all the intermediate words or unrestricted mixtures.

## 5. Where the same body fails

Fix any $j,\pi$. On the second-list rows at $`\eta=0`$, (3) gives the same winning face for all $J$. Choose a single vertex of it. Set $x=0$ and now vary $Y$. At that vertex the entries are exactly $`\tau g(|J\cap Y|)`$, so the [rectangle bound](orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube) forces width at least $`(3/2)^m`$. The very same vertex still wins after the full-support perturbation, for every $`\eta\lt1`$. The finite matrix now has a common added term $`\eta\gamma_j`$ and scale $`(1-\eta)\tau`$. The [closedness argument](chambers.md#4-one-physical-lift-with-many-switches-and-large-shared-ranks) gives the same bound for all sufficiently small positive $`\eta`$, simultaneously across the finitely many matches and orders. In particular this example fails independently of how many further splits the smaller body supplies.

This is a barrier for the proposed intersection accounting. Even the whole smaller negative geometry, with all its losses on copied words, can be used in parallel at all these anchors. To go further by this route one must charge **simultaneous** changes involving additional words while allowing arbitrary coupling across their coordinates. A point or a common block for those words cannot be assumed for a redesigned body. The unrestricted benchmark and the shared-maximum question remain open. There is no new consequence for complexity classes.

## 6. Verification and dependencies

[Reuse.lean](Reuse.lean) checks the splitting of a maximum with positive coefficient and the concatenation of nonnegative dictionaries from fixed column maps. Both declarations use only standard axioms. [Exact replay](reuse.py) checks the two lists jointly on 127,872 entries at $m=2,4$, including all four smaller modes. It also checks 1,221 basis readings on the priced smaller coordinates, 40 selector pairs and the symmetric filler sums. These finite tests omit unused bits. The general embedding, support calculations, iteration and widths are hand deductions. From this directory run `python3 -B reuse.py`. Use [the pinned Lean command](orders.md#4-verification) with `Reuse.lean`.

The [historical price review](../om-check-prices/review.md) at `b008214f316e6f2c563769a588993e7739f8c112` confirms the two earlier examples in their specified ambient layout. The [dimension review](../om-check-rank/review.md) at `5484d957c6d4140c94ab82b02f382b3b2cc972ec` checks the finite-table estimate used in the optional small-defect version of [the intersection charge](intersections.md#the-rank-estimate). Neither review covers the present deductions. The product test here uses neither estimate. See [earlier comparisons](control.md#7-verification-and-comparisons) for sources on the lifts and [the source scope](orders.md#4-verification) for coverage. Priority remains open.
