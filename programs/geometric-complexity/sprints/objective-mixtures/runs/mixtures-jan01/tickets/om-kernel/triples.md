# The price of ignoring pair frequencies on two-mask mixtures

**KERNEL · author argument for [slack](../../../../../../OBLIGATIONS.md).** In the [direct table](../../../../MODEL.md) require every mixture of at most two masks. Suppose that for each pair of points in the added body their price difference depends only on the individual label frequencies. The minimum total cost in this class is

```math
                         \Theta(r^3),\qquad k=3r,\quad r=\lfloor n/12\rfloor .
```

The upper bound has a linear-size negative lift. It includes every real weight, every word, every vertex, losing columns and ties. The lower bound needs just one common negative optimum on a list of midpoints. For unrestricted redesign on two-mask mixtures, [DENSE](../om-dense/segments.md) and [DESCENT](../om-descent/profiles.md) already give quadratic upper bounds using pair readings. Thus the premise changes the order.

On [the packed family](polygons.md), permitting **two patterns per block** costs exactly order $`D\log D`$ if the body there uses only the local means, masses and global single frequencies. This family contains mixtures with many masks. For arbitrary redesign at width $`b\le K D\log D`$, even restricting to a hull with every local mean fixed still forces large [actual signed correction rank](cross.md) if the block constant is sufficiently large depending on $K$. No additional lower bound on unrestricted $`B(n)`$ follows.

## Four columns per triple

Use $r$ pairs of labels, indexing a mask $`A_z`$ by the choice of label $`z_i\in\{0,1\}`$ at each pair. Take the equal mixture with $`A_{1-z}`$. All individual frequencies are fixed. Suppose one $`q\in Q`$ wins on these midpoints. Interpolate its column once if necessary. For each triple of indices take a word with $`(s,t)=(0,1)`$ choosing one literal per index there and no other labels. Use one representative of each of the four literal patterns up to simultaneous complementation.

Each hit count is $j$ or $`3-j`$. The common loss $`g(j)=g(3-j)`$ is one for zero or three hits and zero otherwise. Thus each row has exactly one positive column per triple. Equivalently these entries are half the perimeter slack $`2-\sum_{i\lt j}1_{z_i\ne z_j}`$ on the three positions after flipping the indicated signs.

More generally concatenate independent blocks, with $`d_e`$ positions in block $e$ and $`L=\sum_e d_e`$. Take triples within one block only, allowing any fixed positive scale per block. The same common-optimum premise gives

```math
                         b\ge \frac85\sum_e\binom{d_e}{3}.                \qquad (1)
```

Indeed every factor's positive entries form a rectangle. In a nonempty such rectangle, any triple column forces the relative signs throughout that triple. Merge intersecting triples into connected components of sizes $`v_j\ge3`$. Signs within each component are determined up to one common flip, and at most one pattern per triple can occur. The rectangle has at most $`2^L/\prod_j 2^{v_j-1}`$ rows and at most $`\sum_j\binom{v_j}3`$ columns. For $`v\ge3`$,

```math
                  8\binom v3\le 5\cdot 2^{v-1}.
```

Check through five, then the binomial coefficient grows by a factor at most two. Equality holds at five and six. The sum of the component budgets $`2^{v_j-1}`$ is at most their product for any nonempty list since each is at least two. So one rectangle covers at most $`5\cdot 2^L/8`$ of the $`2^L\sum_e\binom{d_e}3`$ positive entries. This proves (1), including the single block $`d_1=r`$. Repeated rows do no harm.

## A local payment for two patterns

We give a single body and factor dictionary for the two-mask upper bound and use the same calculation independently inside each packed block. Only the fixed-winner prices are used. In a block take $`1\le d\le k`$ bits $z$. Each word has loss

```math
    G_z=g(j_z),\qquad j_z=f+\sum_{i=1}^d x_i(z_i),\qquad
    g(j)=(j-1)(j-2)/2
```

with $`x_i(0),x_i(1)\in\{0,1\}`$ fixed by the column. The integer $f$ counts the fixed hits including $`s+1-t`$. In both applications $`0\le f\le k-d+2`$. We have linear price readings $h$ for mass in the block and $`m_i`$ for the unnormalized mass choosing bit one. For the direct test use $`d=k`$, $z$ the mask, $`x_i(0)=0`$, $`x_i(1)=v_i`$, $`f=s+1-t`$. Here $`h=u_\lambda(-e_t)=1`$ and $`m_i=u_\lambda(e_{t v_i})`$, with coordinate units in the original moment space.

Write

```math
        a_i=2m_i-h,\quad R_i=|a_i|,\quad w=\min_i R_i,\quad
        \tau=(h-w)/2.
```

For two distinct patterns $`z,z'`$ put the heavier first. On a shared bit $`R_i=h`$ and at each difference it equals the absolute difference of the two masses. Hence $`\tau`$ is the smaller mass. With one pattern repeat it, taking $`\tau=0`$. At zero mass both contributions vanish. The target payment is

```math
                        wG_z+\tau(G_z+G_{z'}).                            \qquad (2)
```

### The heavier part

Use one segment per position with endpoint readings zero and $`2ka_i`$. At an endpoint $`y_i\in\{0,1\}`$ its deficit is $`2k(\max(0,a_i)-y_i a_i)`$. For $`w\gt0`$ the winning bit is $`z_i`$, and a wrong bit costs at least $`2kw`$. Reserve $`2kw`$ for each wrong bit. Together with $`wG_z`$ these reserves have nonnegative width $`1+2d+4\binom d2`$ by [the quadratic identity](polygons.md#the-joint-dictionary-on-the-restricted-union), multiplied by $w$. The single coefficient has magnitude at most $`\max(1,f+d-2)\le k`$ from $`g(j+1)-g(j)=j-1`$. Pair coefficients have size at most one. At $`w=0`$ reserve nothing. Two endpoint indicators per position pay the remaining nonnegative deficits.

### The two counts at each position

Here is a bounded lift with $`6d`$ inequalities. Use nonnegative variables $`\rho_{ic}`$ for $`c=0,1,2`$, and $`b_j,v_j^+,v_j^-`$, subject to

```math
 \sum_{c=0}^2\rho_{ic}=1,\qquad
 \sum_j b_j=B_0=\frac12\sum_i(\rho_{i0}+\rho_{i2}),\qquad
 v_j^++v_j^-=d-b_j .
```

The image point is specified by the following reading, multiplied by a fixed positive scale $`K_0`$ given below. This defines an actual linear image in the original moment space by using the vectors defining the readings $`h,a_i`$.

```math
       \sum_i[\rho_{i0}(-a_i-h/2)+\rho_{i2}(a_i-h/2)]
                  +\sum_j(v_j^+-v_j^-)a_j .
```

Write $`(S_{i0},S_{i1},S_{i2})=(-a_i-(h+w)/2,0,a_i-(h+w)/2)`$ and $`V_i=\max_c S_{ic}`$. Before scaling, the exact deficit from $`d\sum_i R_i+\sum_i V_i`$ is

```math
 \sum_{ic}\rho_{ic}(V_i-S_{ic})
 +\sum_j b_j(R_j-w)
 +\sum_j [v_j^+(R_j-a_j)+v_j^-(R_j+a_j)].                                 \qquad (3)
```

The extra $`B_0 w`$ from the outer counts cancels the minimum term. All terms are nonnegative. Zero is attained by choosing maximizing counts, concentrating $`B_0`$ on a minimum index and choosing the sign of each $`a_j`$. Thus the displayed value is the support. This part holds even on other rows with arbitrary linear readings.

We can take deterministic choices at every image vertex. In fact each feasible point is a convex combination of tuples with one count $`\widehat c_i`$ per position, one index receiving all of $`B_0`$, and one sign per position. Use the product of the given count proportions. Independently select the index with probabilities $`b_j/B_0`$ when $`B_0\gt0`$, recalculating the amount from the selected counts. Use arbitrary probabilities when it vanishes. Then split each new $`d-b_j`$ with the original sign proportions, whose denominators were at least $`d/2`$. Expectations recover the given point. Choose one decomposition into deterministic tuples also for each vertex of the sum of components. A sum of finite convex hulls is the convex hull of such sums.

At $`\tau\gt0`$ the true count $`c_i=z_i+z'_i`$ wins. If it is two or zero then $`a_i=h`$ or $`-h`$ respectively, and the winning score is $`\tau`$ with both alternatives nonpositive. For count one we have $`|a_i|=w`$ and the two outer scores are at most $`-\tau`$. Reserve $`K_0\tau`$ per mistaken count. The remaining terms of (3) still use just the $`6d`$ individual variable columns with nonnegative row coefficients, subtracting the reserve on the wrong count indicators only. At zero minority mass this remains valid with no reserve.

### Why three positions suffice even at a wrong count

Set $`a=j_z`$, $`b'=j_{z'}`$, $`H=a+b'`$, $`P=g(a)+g(b')`$, $`B=\binom a2+\binom{b'}2`$, $`T=\binom a3+\binom{b'}3`$ and $`C(m)=(m-3)(m-4)/6`$. Write $`h_i(c)=(2-c)x_i(0)+cx_i(1)`$. The predicted total $`m=2f+\sum_i h_i(\widehat c_i)`$ is column data. The true total is $`H=2f+\sum_i h_i(c_i)`$.

The useful cancellation is $`2T=(H-2)(P-C(H))`$. Together with $`P=2-H+B`$ this gives $`P=M+(H-m)J`$, where

```math
 \begin{aligned}
 m\ge3:\qquad &M=C(m)+\frac{2T}{m-2},\qquad
     J=\frac{H+m-7}{6}+\frac{(H^2-H)/6-B}{m-2},\\[0pt]
 m\le2:\qquad &M=2-m+B,\qquad J=-1 .
 \end{aligned}                                                          \qquad (4)
```

Both cases give a nonnegative base $M$ with nonnegative terms on at most three paired positions. Indeed $`C(m)\ge0`$ for integers. Expand $`\binom{j_z}t`$ by summing over subsets of at most $t$ positions, multiplying their chosen bits by $`\binom f{t-|S|}`$ for subset $S$. Do the same for $`z'`$.

Expand $J$ as a sum of $R$ signed terms, each on at most two paired positions. Take one constant, $`d+1`$ linear terms from $H$ including its fixed part, $`(d+1)^2`$ ordered products for $`H^2`$, and both expansions of $B$. Use zeros for unused terms. Put

```math
       R=1+(d+1)+(d+1)^2+2(1+d+\binom d2),\qquad
       U=4(k+3),\qquad K_0=4U^2R .
```

Each summand $`J_l`$ has absolute value at most $`2U^2`$ since $`0\le m,H\le2(k+2)`$ and the nonconstant denominator in (4) is at least one when used. For each $`i,l`$ take the nonnegative quantity

```math
    (h_i(c_i)-h_i(\widehat c_i))J_l+4U^2\,1_{c_i\ne\widehat c_i}.
```

Indeed the difference is zero on agreement and has magnitude at most two. These terms together with $M$, all multiplied by $`\tau`$, pay the second part of (2) and exactly the reserved count losses. Each term on at most three paired positions uses at most $`4^3`$ pattern indicators on the row side with fixed nonnegative column values. The column already specifies which case of (4) to use. Thus the entire local dictionary has width $`O(d^3)`$. No tied or losing tuple was dropped.

The pure coefficients and the coefficients at all mixtures now use identical columns. At positive subtraction their difference from pure averaging divided by $`\Delta_\lambda`$ gives [the signed correction](../../../../MODEL.md#the-exact-subtraction-problem) with sign as in (3) there. At zero subtraction one may use the pure average. This finishes the direct upper bound.

## Local means held fixed in every block

Use [the packed construction](polygons.md#a-modification-of-the-packed-masks) with $`d=\lceil c\log_2 n\rceil`$, $`N=\Theta(r/d)`$ and $`N^2`$ blocks. Reduce its extra block to $`d_*=\lfloor(D\log_2 D)^{1/3}\rfloor`$ bits, which fits for large sizes. All label counts, markers, anchors and opposite-label balancing masks still apply. In the union of simplices allow up to **two** main patterns in each block independently, with arbitrary weights, anchors and balancing masks. Include every pure mask separately.

* Use the [same linear readings](polygons.md#one-body) $`h=t_e`$ and $`m_i=b_{ei}`$ per block for the local body above. Retain the separate global bit segments of that note. Lift cost is $`O(k+\sum_e d_e)=O(D/\log D)`$. On this union the target losses add across blocks and the auxiliary masks. Give each of the $`O(D)`$ auxiliary masks one target row. The global bit segments use endpoint deficit indicators. No local block has to pay another block's loss.
* For every other pure mask, the global bit body and the quadratic payment of the earlier note suffice for the target. Use the full local endpoint and variable deficits, with no reserve on those rows. Equation (3) applies there regardless of the values of the local readings. Gate the other dictionary parts off by zero row coefficients. Joint width is $`O(D+\sum_e d_e^3)=O_c(D\log D)`$.
* Take the array mixtures from that note with common anchor average. Average each array with its bitwise complement, keeping the same total main weight per block. Now every local bit mass equals half its block mass. All global single frequencies are fixed. The pair frequencies stay in the same strict order. The test words may choose one literal of either kind at each of three addresses. A different main block can still hit at most one such address, with the same selector rule. A balancing mask hits the pin and at most one extra label. Give companions the complementary values as in the anchor test. Thus the indicated four-column losses are retained at the same positive scale. The body just given has a common negative winner on all these midpoints. Every body with a common winner there obeys (1), giving $`\Omega_c(D\log D)`$ even without the extra block.

On the whole hull of the **original arrays**, before imposing the midpoint restriction, the same body fails at width $`2^{\Omega((D\log D)^{1/3})}`$. The [one-pin average](polygons.md#what-the-same-body-does-on-the-hull) in the extra block fixes all local means and masses and all global singles. It needs at most $`d_*`$ patterns there. The rectangle test at its common vertex gives $`(3/2)^{d_*-1}`$. This failure permits arbitrary replacement factors for this body.

### What survives arbitrary redesign

Take just the **hull of complementary midpoints** in mixture weights. At $`b\le K D\log D`$ choose $c$ sufficiently large depending on $K$. For this argument freeze the extra block. Every variable position in each remaining block has the same local mean throughout this hull. Let $`L_0=dN^2`$. For any fixed negative vertex, take the strings of length $`L_0`$ on whose midpoints it wins. If they shatter a set with $`s_e`$ positions per block, then retaining those positions, one extending row per string and only triples inside them gives

```math
                b\ge\frac85\sum_e\binom{s_e}3 .
```

A set of size at least $`L_0/8`$ gives $`\Omega(N^2d^3)`$ on the right by convexity of the integer binomial sequence. The constant in $`N\ge r/(128d)`$ is absolute from [OUTER's packing](../om-outer/grid.md#2-space-and-scale). Thus $c$ can exclude such a shattered set.

Consequently one vertex covers at most $`\sum_{i\le L_0/8}\binom{L_0}i\le(8\mathrm e)^{L_0/8}`$ strings. For the first inequality split a family by its last bit. The union of the projected halves has at most the original shattering dimension and the intersection has at most one less, giving the binomial sum by induction from the empty family and dimension zero. A family of dimension zero has at most one string. Hence every list of vertices meeting all these faces has size $`2^{\Omega_K(D/\log D)}`$, counting repeated midpoint rows on the original string set.

The closed regions of the open winning profiles cover the hull. One vertex per such profile therefore gives a list of this kind. Applying [the crossed payment theorem](cross.md#a-charge-from-any-collection-of-open-regions) on this **smaller hull** gives two opposite zero-word payments on disjoint sets of size $`\Omega_K(D/(\log D\log\log D))`$, each seeing full projected rank of the selected correction differences. The same holds in the offset dictionary at comparable width. The argument can be placed arbitrarily near a prescribed pure mask by relabeling the anchor and shrinking the other weights. The charge uses interior mixtures of the hull. It does not force such rank on the two-pattern union alone. The constant in the matching control grows with $c$, as it must.

## Comparisons and replay

* [DENSE](../om-dense/segments.md) at `ba570853c34418fbcf763174913c108e2cc76a42` and [DESCENT](../om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40` permit pair readings. Here they are absent in the direct upper bound. The packed version does use pair readings through its local masses and means. It extends [the earlier one-pattern control](polygons.md) at `3391df6e052b18af605ce7f92c23023a1f396ec1`. It retains [OUTER's selectors](../om-outer/grid.md) at `f158d26149798ca79c0526ac674b76ca22e4c86a`.
* [Fiorini, Kaibel, Pashkovich and Theis, Section 2.4, equation (2)](https://arxiv.org/pdf/1111.0444#page=9) gives the general rectangle lower bound. The component count and payments here are direct arguments. I checked the program semantic index and academic titles for monochromatic triples and covering, sampled local references and citations under `arxiv:1111.0444` and `10.1016/j.disc.2012.09.015`, and checked the primary preprint and public results on triangle slacks. Coverage has [the earlier snapshot limits](corrections.md#evidence-and-comparisons), including missing reference edges. I did not reconcile journal versions. No priority or independent verification claim.
* [Triples.lean](Triples.lean) checks the component inequality and merging, paired identity, both residual formulas, base sign, error payment, two score gaps, the individual budget identity and the mass split. All eleven declarations passed Lean 4.19.0 at trust zero with warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. The layout, dimension, factorization and asymptotic arguments remain hand proofs.
* [triples.py](triples.py) checks all intersections of the four-pattern column supports up to seven bits in seven layouts, including sharp rectangle sizes at five and six. It checks 454,176 paired payments over compressed words and count forecasts and 1,682,160 lifted tuples, including 1,340,576 losing cases. This is exact integer evidence at small sizes. Run `python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/triples.py` and substitute `Triples.lean` in the [Lean replay](corrections.md#evidence-and-comparisons).
