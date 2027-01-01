# A small lift realizes all the signed matching faces at once

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · adverse example for the [intersection bound](intersections.md) at `8a3ab0c9cbda7b7aab9a5485105c301ad301b9f8`. All tests below are [the stated mixtures](../../../../MODEL.md) with the known zero target winner.

**Result.** One negative polytope of lift cost $`O(D\log D)`$ realizes the full required spaces of changes at **every** signed match in the bound, with no rank defect. It does so on the whole corresponding cone of tight masks, including its boundary. Its description **without hidden variables in the reading space** needs $`\Omega(n^3)`$ inequalities. Thus the common-row ranks in that proof really can be supplied by one inexpensive lift. The joint positive width of this example is exponential. These two conclusions refer to different resources.

## 1. What will be realized

Keep the notation of [Section 1](intersections.md#1-signed-matches-define-disjoint-spaces-of-changes), with $`m=2^q`$ the largest power of two at most $r/8$, $m\ge2$. Use indices modulo $m$ for the three banks and $`0\le j\lt m`$ for the matches. The signed shift $P$ sends each unit vector to the next with one minus sign at wrap. Use signs $x,z,y$ for the three banks, so the positive literal is $`(1+x_i)/2`$ and its opposite $`(1-x_i)/2`$, and likewise for the others. In match $j$ require $`z=P^j x`$, leaving $x,y$ free. Use the given pin, zero fillers and mode $`(s,t)=(0,1)`$ throughout.

Let $`\mathcal T_j`$ consist of **all** masks of size $`r`$ with one or two hits at every word of match $j$. Write $`E_j`$ for the space of quadratic readings on masks vanishing on this list. We give a bounded lift with output $Q$ such that

1. $`-u_A(v)\ge0`$ for every $`v\in Q`$ and every mask $A$.
2. For each $j$, one piece in $Q$ is tight simultaneously on $`\mathcal T_j`$. Its differences realize **all** of $`E_j`$ in the readings $`(-u_A)_A`$.

In particular at any average giving every member of $`\mathcal T_j`$ positive weight, the maximizing face has difference space **exactly** $`E_j`$ in the readings. Indeed each summand of zero average loss is zero individually. On the boundary the face can only get larger. This does not identify an optimizer on the rest of the simplex.

## 2. When can two matches be tight on the same mask?

Ignore fillers and retain the pin if present. Call a mask universal if it has one or two hits even with all $3m$ signs independent. Under any one match the remaining literals have mean hit count one half per literal on uniform signs. A tight mask therefore has at most four literals. Opposite literals here mean opposite readings on the independent signs after the match.

* With the pin, zero or one literal is universal. Two literals must be opposite. Larger lists fail the mean bound.
* Without the pin one needs at least two literals. Two or three are tight exactly when they contain an opposite pair. Otherwise choose signs giving zero hits. Four must consist of two opposite pairs, since their sum has to be identically two. Equating the coefficient of every sign proves this last assertion.

An opposite pair already present without matching contributes a fixed one. After removing it only the pin case with one guaranteed hit remains. Every other opposite pair must link an $X$ position to a $Z$ position, fixing the match index by their displacement. In particular for **four** literals with no original opposite pair, two different matches would give two different perfect pairings. The same two $X$ positions and the same two $Z$ positions would then be paired in both ways, with the necessary signs. Put a vector on those two $X$ positions with their literal signs and zeros elsewhere. Both signed shifts would send it to the same vector, the negatives of the two $Z$ literal signs on the two $Z$ positions. This contradicts the [zero intersection of the graphs](intersections.md#1-signed-matches-define-disjoint-spaces-of-changes).

Consequently every nonuniversal mask is tight for at most two matches. **The only ambiguity** is three literals with two $X$ and one $Z$ or two $Z$ and one $X$. If tight at distinct $s,t$, both cross displacements (the $Z$ index minus the $X$ index) are $s,t$ in some order. The two same-bank indices differ by $`\pm(s-t)`$ modulo $m$.

## 3. Uniform centers and formal moments

Use a linear map $L$ from formal coordinates consisting of a mass, the $3m$ sign means and all distinct sign products to the ambient moment display. Just expand every designated word bit and pair product in signs, with a repeated sign square equal to the mass. On actual words with mass one this gives their ordinary moment vectors. Formal coordinates can be arbitrary real numbers. Actual moment vectors span this entire formal input space since the square-free sign monomials of degree at most two are independent, for instance by averaging their pairwise products on the cube.

For match $j$ let $`M_j`$ send the analogous formal coordinates on $x,y$ into those on $x,z,y$ by substitution $`z=P^j x`$. Let $`c_j`$ be the ambient mean of the actual match words under independent fair signs. It is the image by $`LM_j`$ of unit mass with other moments zero. Then $`-u_A(c_j)`$ is nonnegative and zero exactly for $`A\in\mathcal T_j`$. The readings of $`LM_j`$ span $`E_j`$ by [the cube identification](intersections.md#why-the-ambient-identification-is-exact). This also follows by restricting to padded subsets on $X,Y$, where empty, singleton and doubleton words span the quadratic functions.

The lift below has simplex coordinates $`\alpha_j`$ and a formal output deviation $w$ on $x,z,y$. The physical output will be

```math
                v=\sum_j\alpha_j c_j+\delta Lw                       \qquad (1)
```

for one fixed $`\delta\gt0`$. We require the following two properties.

* With all weight at $j$, the possible $w$ include the image under $`M_j`$ of the whole unit box about zero, meaning the box of radius one in each formal coordinate.
* If $A$ is tight for every match of positive weight, then $`u_A(Lw)=0`$ for every permissible deviation.

Giving a full separate box to each match costs cubic size. We now share constraints among the matches.

## 4. The bounded linear system

All bounds on vectors are componentwise. A part of weight $p$ means that its entries have absolute value at most $p$. The weights below are fixed linear functions of the simplex variables. The output is the sum of contributions on disjoint **input** coordinate classes. Contributions to one physical coordinate are added.

### Basic operation

On an array of dimension $d$ a choice between the identity and a fixed signed permutation $R$ has variables

```math
          v=v_0+v_1,\qquad |v_b|\le p_b,\qquad v'=v_0+R v_1 .
```

Here $`p_b`$ sums the weights with the designated bit equal to $b$, within the current group. The cost is $4d$ inequalities. The input and output are bounded by group mass. With only one bit value present the map is exact. At every step with no mass, the input and output vanish. A last choice of $h$ possible shifts can instead split into $h$ arrays with the corresponding residue masses, contributing the sum of their shifted images at cost $2hd$. All these are linear equations and inequalities. There is no integrality condition.

### Constant, singles, and products involving the independent bank

* For the mass and all $2m$ singles take one vector of weight $`\alpha_j`$ for each $j$ and add its image under $`M_j`$. This also fills the $XZ$ entries where a repeated sign square contributes mass. It costs $`O(m^2)`$.
* The distinct $YY$ entries pass through in a unit box. The $XY$ matrix $B$ contributes $B$ itself and $`P^j B`$ on $ZY$ at a pure match. Use $q$ successive basic operations on the row index, one for each bit $h$ with permutation $`P^{2^h}`$. Keep the input for $XY$ and the final output for $ZY$. The cost is $`O(m^2 q)`$. Only these two blocks change. In the two-match ambiguity there is no $Y$ literal.

### Products within the copied bank

The $XX$ input is symmetric with diagonal zero. A matrix $B$ of these entries at match $j$ should contribute

```math
                 B,\quad B(P^j)^\top,\quad P^j B(P^j)^\top
                    \quad\text{on }XX,XZ,ZZ.                        \qquad (2)
```

Split the input into bands $`0\le v\lt q`$. Band $v$ consists of ordered positions $`(i,l)`$ for which $`l-i`$ is divisible by $`2^v`$ but not $`2^{v+1}`$. Write $`h_v=2^{v+1}`$. The class is symmetric and has exactly $`d_v=m^2/h_v`$ ordered entries.

Process each band separately in two groups according to bit $v$ of $j$, using one symmetric input of that band bounded by the group's mass per group. Keep that input on $XX$. Initialize the $XZ,ZZ$ arrays with the same input. For high bits $`a=v+1,\ldots,q-1`$ use successive basic operations, rotating just the columns on $XZ$ and both indices on $ZZ$ by the signed shift $`P^{2^a}`$. These permutations preserve each band since they either change a displacement by a multiple of $`h_v`$ or leave it fixed. Use symmetric entries or impose symmetry for $ZZ$ also in each split. No symmetry is imposed on the intermediate $XZ$ matrices.

Finally split each array **once** by the complete residue $`j\bmod h_v`$, within its group. Apply that signed shift on the same indices as above. Use as weights the sums of $`\alpha_j`$ in each such class. The final $XZ$ contributions can now leave the band. Their entries are read by equations, with no new inequalities on a dense output. In a group with one match of positive weight, all shifts are forced and (2) is exact. At a pure match arbitrary inputs from the unit box are feasible by following the forced choices, since signed shifts preserve the bounds.

Each band costs $`O(d_v(1+q+h_v))`$, including both groups and both arrays. The geometric sum of $`d_v`$ is less than $`m^2`$, and each $`d_v h_v=m^2`$. The total is $`O(m^2 q)=O(D\log D)`$, including the simplex. Equations are free. All auxiliary variables are bounded.

## 5. Why a fractional point cannot break a tight mask

Universal masks annihilate the whole formal output space by linearity and the independent word span. With one match of positive weight, every output belongs to its formal image, which is annihilated by all its tight masks. With more than two matches only universal masks can be common. It remains to consider a nonuniversal common mask at two positive matches $s,t$.

Write $w_0$ for the position of the least significant bit in which $s,t$ differ, equivalently the exponent of two dividing their nonzero difference. The mask uses no pin or $Y$ literal. The mass and single contributions are sums of actual formal images for those two matches, so they vanish in the mask reading. In band $`w_0`$ the two groups separate the matches. Thus (2) is exact within each group and this band's total contribution vanishes as well.

For $`v\ne w_0`$ the same-bank pair of the mask is absent from the band, including after any simultaneous rotation on $ZZ$. To see why neither cross position can be supplied, a possible $XZ$ output position has displacement

```math
                  l-i+a \pmod m,\qquad
           l-i\equiv 2^v\pmod{h_v},\qquad a\in\{s,t\}\pmod{h_v}.
```

This follows from the support of the arrays just before the last split, even if earlier choices mixed coordinates arbitrarily within their bands. If the displacement were $s$ or $t$, the difference of two elements of $`\{s,t\}`$ would be $`2^v`$ modulo $`h_v`$. Only a nonzero difference of valuation $v$ works, impossible. This explains the need for a single choice of the **whole low residue**. Independent low bit splits could supply residues of neither match. With no relevant entries, the other bands contribute zero. This proves the second property of the lift.

At each vertex of this bounded system and each mask, center loss in (1) is nonnegative. When zero, the deviation has zero reading by the previous paragraph. Finitely many strict inequalities remain strict after choosing one sufficiently small positive $`\delta`$. The conclusion holds on all points by convexity and hence on all mixtures by linearity of evaluations. No precision bound is assumed. At a pure match the centered box directions give the full span of $`LM_j`$ as differences, proving both assertions in Section 1.

## 6. What this prevents one from inferring

Take the image of this body in the space of price readings. Every matching face carries all of $`G_j`$. Thus the negative part of [the intersection proof, Section 3](intersections.md#3-intersecting-the-actual-row-sets) applies with $e=0$ from the geometry alone, **without assuming small positive width**. With no hidden directions it gives $`a\ge m^3`$ by (5). With the lift above it forces $`\bar h_-\ge\Omega(m^2/\log m)`$ on the coincident selected rows. The same inexpensive lift therefore really can supply this much overlap on the selected family. The proof charges genuine face directions at every tight price. It does not give individual low-cost factorizations on a menu of different bodies.

The example also states exactly where the mixture problem survives. On masks using only fillers every output has zero filler coordinates. The loss is just its formal mass, since the fixed mode contributes one per unit of mass. This number can vary between points but is identical across these masks at each point, so one point of minimum mass wins throughout. There are at least $2r$ fillers. Use $r$ of them as free target positions and another $r$ to pad the masks. With mode $`(s,t)=(0,1)`$ the same negative point on every such row gives $`b\ge(3/2)^r`$ by [the rectangle count](orders.md#3-a-single-chamber-containing-every-subset-test-on-one-cube). The test does not pay for all further restrictions to shorter lists of masks. In particular it permits excess ties on the boundaries of the matching cones. A stronger argument would have to enforce compatibility there or at other faces, or use the actual losing columns in the joint factorization. The unrestricted benchmark remains open.

## 7. Verification and comparisons

[Residues.lean](Residues.lean) checks uniqueness of the band, the exclusion of wrong-band entries at the last split and the finite uniform scale argument. All three declarations used only standard axioms. [matches.py](matches.py) checked all literal lists of size at most four with or without the pin at $`m=2,4,8`$, finding 1,000 ambiguous cases. It tested that no off-band contribution can reach a required slot in those cases, even with arbitrary intermediate values on the allowed coordinates. It also checked signed graph transversality, 18,042 pure band shifts and 37,448 matching equations through $m=32$. These tests do not certify the general construction. Mask classification, identification of the images, lift accounting and the inference to physical rows are by hand.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch
python3 -B "$d/matches.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Residues.lean"
)
```

The [earlier signed permutahedron](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-red/pairs.md) at `5896fd2ba19fe985688fe20abaedb658b0a14176` can also explain the cross comparison alone. Put one signed permutation hull on the $2m$ cross coefficients in each column of $W$. At a price annihilating $`G_j`$ the matched coefficients tie in absolute value. Swapping two assigned levels with maximizing signs gives the desired signed direction, and at zero weights both signs are free. That observation covers cross directions only. Here all the signs, singles and pair products of a matched word have to coexist in **one** formal image, with the same lift at every match. The individual linear splits use the elementary scaled convex-hull principle also used for [the historical sections](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-common-payment.md). Exactness of a composition of such splits on fractional inputs is never assumed. See [the source checks](orders.md#4-verification) for coverage. Neither priority nor independent review is claimed.
