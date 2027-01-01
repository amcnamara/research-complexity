# Arbitrarily many conditioned obstructions in an inexpensive lift

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · adverse to [conditional](conditional.md).** On the same direct family one can force all positive step lengths in its equation (5) to fail at a designated word, even with linearly many simultaneous coordinate observations in the number of added inequalities. The actual indicator body stays cheap. The effect can be added to **any** admissible body at a single true word contact, including one through the prescribed pure facet. It can also be deleted by changing the lift of the same polytope.

Precisely, let the starting charges be $`p_0,h_0`$ on the outer body and any valid indicator lift for all its open winners. The indicator charge can instead be local as in [anchor](anchor.md), with the conclusion likewise local. For any integer $`l\ge3`$ add $`O(l)`$ to each charge. There are $`2^l`$ new open winners on the pure facet and choices of preimages for which

* at each of them a positive step along the specified pinned word is feasible,
* using the feature list of [conditional, section 3](conditional.md#3-proof-by-allowing-the-step-length-to-vary) on these winners with **any** $q$ satisfying $`2q+2\lt l`$, even one positive length and all others zero is impossible. In fact **every** feasible length list is identically zero.

Here one may observe all indicator bits and positivity of all the coupled lift slacks. This concerns coordinate observations with those preimages. Arbitrary extra features may destroy the obstruction. The winners here come from a polygon at one word contact. They need not be the particular representatives chosen in the disjoint-pair count.

## 1. Actual contact and simultaneous exposure

Fix $`w_A`$ and a pinned matching word as in [anchor](anchor.md), with slope $b$. It is mode $01$ on $`r+1`$ labels. Let $`W`$ denote the cone of actual prices. Suppose $`r\ge4`$. By [the tight-mask argument](edges.md#1-tight-faces-and-compulsory-edges), take a generic mass-one $u$ in the relative interior of $`W\cap b^\perp`$, sufficiently close to $`w_A`$ that its maximizing face on the old $`P_0`$ lies in the pure facet. It exposes an edge parallel to $b$ with open winner $`z_0`$ at its upper endpoint. On a relative neighborhood of $u$ in this tight facet of the price cone the edge stays exposed by the strict gaps off it. Choose an actual price $v$ exposing $`z_0`$ strictly with $`v^\top b\gt0`$.

Choose a linear map $L$ from pair prices to the plane, vanishing at $`u,v,w_A`$, and of rank two on the variation space $`b^\perp\cap\ker m`$ of the tight facet at mass one. Here $m$ is the price mass. This is possible by dimension, since the variation space has dimension $`d-2`$ and at most three dimensions are lost. Thus the local variations of actual tight mixtures at $u$ give a neighborhood of zero in the plane. Only membership of the normal cones is used here.

Take the plane polygon of section 2, denoted $T$, and let $`P=P_0+L^\top T`$. Every vertex $c$ of $T$ has a strict exposure by a planar vector in that neighborhood, hence by a tight price $`u_c`$ exposing the old edge as well. At prices slightly toward $v$, the old winner is uniquely $`z_0`$ and the polygon winner is still $c$ since $`Lv=0`$. Thus

```math
                         z_c=z_0+L^\top c
```

wins on an open set of mixtures, and also belongs to $`P^{w_A}`$. Admissibility is preserved under this sum. For **any** $`\tau\ge0`$ with $`z_c-\tau b\in P`$, this point is exposed at $`u_c`$ too, since $`u_c^\top b=0`$. Every decomposition therefore still has polygon component $c$. The affine slack

```math
                  a(y)=(h_P(v)-v^\top y)/M                              \qquad (1)
```

with one sufficiently large $`M\gt0`$ is in $`[0,1]`$ on $P$. It is zero at all $`z_c`$ and equals $`\tau v^\top b/M`$ at their translated points. Small positive steps are available by the old edge.

**An unconditional small input.** The same argument applies at $r=2$ starting with $`P_0=[-1,0]^{15}`$. Every pair is then a pure price. The only open winner is zero. The matching word has three selected labels and loss one on the pairs wholly outside them, zero on the others. The anchor is a zero coordinate of this loss. Take $u$ positive on all twelve zero coordinates and zero on the other three, and $v$ positive on every coordinate. Use $`z_0=0`$ and the same old exposed face throughout the tight neighborhood instead of an edge. This neighborhood has dimension eleven and contains the needed variations about $u$. The same map $L$ and argument work. All direct word slopes have entries between zero and three. The negative point zero and the box dilated by three pay every word on every row. Adding the common polygon, with the same dilation, retains all vertices and losing sums. This example lets $l$ grow at a fixed small layer. It makes no assertion of a cheap full input at increasing $r$.

## 2. The reflected polygon

Take $`N_j=2^j-1`$ and the interval lift

```math
     T_0=0,\qquad T_{j-1}\le T_j\le N_j-T_{j-1}
                      \quad (1\le j\le l).
```

Use the plane image

```math
        \left(T_l,\ \sum_{j=1}^l N_j(T_j-T_{j-1})\right).
```

Each interval has length at least one. The lifted vertices are precisely the endpoint choices by independence of the triangular equalities and the count of active bounds. At each such choice $`N_j(T_j-T_{j-1})=T_j^2-T_{j-1}^2`$. The two possible endpoints run through the low and high halves of the integers from zero to $`N_j`$ without repetition as the previous value runs through its integers. Thus $T$ is the convex hull of $`(t,t^2)`$ for integers $`0\le t\le N_l`$, each exposed and with unique interval preimage. This is the reflection construction for the discrete parabola, compare [Bogomolov, Fiorini, Maksimenko and Pashkovich, Lemma 1](https://arxiv.org/pdf/1401.8138#page=4).

Index an integer by digits $`x_1,\ldots,x_l`$ from least to most significant and set $`x_{l+1}=0`$. At its preimage the digits of $`T_j`$ are $`x_i\oplus x_{j+1}`$, $`1\le i\le j`$. Indeed taking the earlier integer complements all lower digits exactly when the higher half was used. In particular the upper choice bit is $`e_j=x_j\oplus x_{j+1}`$. All $`T_j,e_j`$ therefore have polynomial degree at most two in the final digits, using $`x\oplus y=x+y-2xy`$.

Retain real coordinates $`x_j,e_j\in[0,1]`$ in the lift by imposing

```math
 \begin{aligned}
     e_j &\le 2(T_j-T_{j-1}),\qquad
     1-e_j\le 2(N_j-T_j-T_{j-1}),\\[0pt]
     |x_j-x_{j+1}|&\le e_j,\qquad
     e_j\le x_j+x_{j+1},\qquad
     e_j\le 2-x_j-x_{j+1}.
 \end{aligned}                                                         \qquad (2)
```

The choices above are feasible at every vertex. They are forced there by the tight interval bound and descending from $`x_{l+1}=0`$. Hence projection is unchanged by convexity. The factor two keeps the unused bit bound strictly slack even for interval length one.

## 3. A lift with forced dependence on all digits

Add coordinates $`Y_0=0`$, $`0\le Y_j\le a`$ and

```math
      |Y_j-Y_{j-1}|\le x_j,\qquad
      |Y_j+Y_{j-1}-a|\le1-x_j .                                       \qquad (3)
```

Here $a$ is (1) on the sum. For a polygon vertex, either $`Y_j=Y_{j-1}`$ or $`Y_j=a-Y_{j-1}`$ is forced according to its digit. The other pair of bounds is feasible since $`0\le a\le1`$. Thus (3) is feasible at every old point paired with every polygon vertex. Convexity keeps the entire product after projection. This lift of $P$ costs $`p_0+O(l)`$, and for any feasible displacement at the designated vertices it forces

```math
               a-2Y_l=(-1)^{\sum_j x_j}\,a .                          \qquad (4)
```

**Indicator price.** Use the old certificates on the old summand for the following reason. A marked facet normal of the sum is negative on a word, so decompose it in the normal cone of the old exposed face as a nonnegative sum of old incident normals. At least one with positive coefficient is marked by the same word. The corresponding combination of old certificates, together with a polygon support certificate and zeros on the new auxiliary inequalities, certifies the new support. It includes all coordinates of that old marked certificate. The argument in a pure facet is identical inside its affine hull, since the word slopes being tested are parallel to the facet. The whole polygon is exposed at the anchor.

Take the old indicator polytope times a box on the additional coordinates. At every new open winner choose an old preimage with its required indicator, possible since any fixed decomposition is optimal throughout the winning region. Use its polygon vertex and (2)–(3). At all designated winners use the **same** old preimage and the same preimage of its indicator. This gives cost $`h_0+O(l)`$ for the product indicator lift. Any whole-face restriction removing identically zero slacks is harmless. This cost estimate uses the displayed certificates. The usual [one-shift comparison](incidence.md#1-which-supports-are-charged) gives the corresponding order with an additive charge for changing outer presentations.

**Degrees in the observations.** In the coupled lift of [conditional](conditional.md#1-fixed-choices-and-the-quantitative-statement), take $`\delta`$ strictly below the least positive selected slack and the upper constant strictly above the greatest. On the designated preimages every slack and its positivity bit has degree at most two in $x$.

* Old data are fixed. Interval slacks are affine in the $`T_j`$, with positive side determined by $`e_j`$. The first two slacks of (2) have the same positivity bits as their corresponding interval slacks. The remaining bounds there involve only two adjacent digits.
* In (3) at the winners $`a=Y_j=0`$, and slacks there are zero, a bit or its complement.
* New indicator coordinates are the corresponding positivity bits. The new box slacks are these bits or their complements, and the two coupling bounds are strict exactly when the outer slack is positive.

Every feature for a cell of $q$ such observations consequently has degree at most $`2q+2`$, including the optional strict-sign checks on inner slacks. Here degree means that of a representing real polynomial on the Boolean cube. Complementary cell indicators have the same bound.

A feasible representation (5) of [conditional](conditional.md#3-proof-by-allowing-the-step-length-to-vary) would then give all the output slacks with degree at most $`2q+2`$. The physical projection and $`Y_l`$ at these outputs are affine in the slacks, since directions leaving the slacks unchanged are lineality directions and both outputs are bounded. The quantity $`a-2Y_l`$ has the same degree bound. If $`2q+2\lt l`$, multiplying it by $`(-1)^{\sum_j x_j}`$ and summing over the cube gives zero. Every monomial misses a bit and cancels by flipping that bit. By (4) this sum is also the sum of the nonnegative $a$ values. Thus all vanish and every length is zero by (1).

The separation proof of [conditional, section 3](conditional.md#3-proof-by-allowing-the-step-length-to-vary) now applies with every designated winner strict for this one word, directly from impossibility of positive lengths. It gives actual conditional points and chains of dependencies through all the tested cells. An observation explicitly recording parity is outside the list just checked.

## 4. The first missing inference

Delete (3) and its variables. For the same word and the same designated winners one common lifted change works. Fix a feasible small step at the old endpoint, choose its preimage once, and use exactly the same change of the old slack vector over every polygon vertex. All polygon data stay fixed. In fact the new output slacks use only a constant on the old part and the original slacks on the polygon part. This is (5) already at the whole-set cell.

Thus a high conditioning requirement on the **given** coordinate views can be introduced at linear cost, without changing the projection or the underlying test words. This strengthens the [common midpoint warning](../om-switch-outer/fibers.md#a-common-midpoint-defeats-the-affine-inference) from an affine test on four points to linearly many coordinate conditions on genuine open winners. It does not give hard witnesses after *all* redesigns, or the simultaneous disjoint-pair density at growing $r$. For a lower bound one would need a cost for sustaining the obstruction under arbitrary extra views and after changing lifts. The [run comparison and scope](incidence.md#scope-and-comparison) apply. No independent review or priority is asserted.
