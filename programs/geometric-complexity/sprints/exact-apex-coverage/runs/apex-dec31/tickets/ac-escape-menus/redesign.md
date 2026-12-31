# Which changes of the comparison evade the menu obstruction?

The [first obstruction](menus.md) at `1d2737df4eeb501afcb78c0a02b91c9883586931` concerns entries inside the given hull. Here are two restricted controls in which even the **ambient hulls can change arbitrarily**. They may have arbitrary real vertices and unlimited cost.

1. On one full open wall a cheap last comparison has a primitive jump at every generic contact. Any replacement pairs preserving where the two child supports tie, even just near that wall, still require large menus. This includes preserving their signed difference and any exact common subtraction.
2. For a different graph, require preservation only of the pattern of contacts on one open wall, including the open patches of silence. Even replacing all maxima by a different graph still requires large menus. Individual comparisons, their signs and all other wall labels may change.

In each case one graph of cost $`O(N^2\log N)`$ works simultaneously for all positive integers $`r\le N/17`$. As in the first proof $`N=\binom{k}{2}`$, $`k\ge4`$. With $H$ real nonempty entries and $J$ common spaces of dimension at most $`N-17r`$ covering their edge directions, the bound is

```math
                 J\lt2^{6r}\qquad\Longrightarrow\qquad H\ge 2^r.
```

The [endpoint premise](../ac-subtract/endpoints.md) for unrestricted coverage requires neither kind of preservation. In both examples replacing the comparison by the segment $`[c_x,e]`$ covers the entire selected wall. It forgets the original ties away from that wall in the first case and fills the gaps in the second. This is precisely where the two tests stop.

## The common geometry

Keep the notation of [the simultaneous face](menus.md#one-parallelotope-avoiding-a-whole-list). Fix $`x=\{3,4\}`$, $`H_x=e-c_x`$ and $`D=c_x-c_{\{4\}}`$. Write $`w=(a,y)`$ with $`y=(u,b)`$ in singleton and pair coordinates. The open wall for $x$ is given by $`s=\langle H_x,w\rangle=0`$ with all base comparisons strict for $x$. On it the margin against bit four alone is $`h=\langle D,w\rangle=u_3+b_{34}\gt0`$. The subscript $34$ refers to pair $`\{3,4\}`$ within the numbering of the $N$ pair axes. Form the signed differences of the pyramid inputs

```math
 \ell_j(b)= b_j-\sum_{i\gt j}i^{j-1} b_i^+,\qquad t^+=\max(t,0).
```

Each formal difference is represented by a pair of physical supports. Sums add componentwise, swapping negates, and $`(U-V)^+`$ uses the pair $`(\max(U,V),V)`$. Apply this convention to both controls. It introduces only the recorded binary additions and maxima. Include the comparisons of the two inputs in each $`\ell_j`$. At any generic wall price they are strict, because the apex and its base differ in coordinate $j$ and all these slopes have zero height. The powers and all these comparisons are paid as in [the first wire](menus.md#one-wire-with-many-simultaneous-choices).

Allow finitely many ambient polytopes $M$ and entries $`S\subseteq M`$ as in the endpoint test. Each entry belongs to one of the ambient polytopes. It serves a price if $`M^w`$ is nonpoint and meets $S$. Take all spaces and all ambient polytopes before the following choice of prices. In slope coordinates use the linear map

```math
                   \pi(\alpha,v,b)=b-v_3 f_{34}.
```

It is the identity on the pair space and kills both $`H_x`$ and $D$. Apply simultaneous avoidance to the images of the listed spaces. Write $L$ for the resulting $r$-dimensional space of segment directions. The price in pair coordinates has $`\ell_1=\cdots=\ell_r=0`$, all later slacks nonzero and no zero pair prices. Near that price the first $r$ slacks are linear with independent gradients spanning $L$, by the triangular formula. All $`2^r`$ strict sign patterns, called sectors below, occur arbitrarily nearby.

**Choosing a common limiting price.** In the first case set $`W=L+\mathbb R H_x`$. In the second set $`W=L+\mathbb R H_x+\mathbb R D`$. There is a nonempty relatively open set in $`W^\perp`$ with the prescribed pair signs and strict later slacks. Impose the apex tie. In case 1 choose the singletons with $x$ strictly exposed. In case 2 set $`u_3=-b_{34}`$ and tie $x$ with $`\{4\}`$ alone among base words. A sufficiently positive price on bit four and sufficiently negative prices off $x$ give the other strict comparisons. These are exactly the linear equalities already imposed, with open conditions on their solution space.

Choose $`w_*`$ in that relative open set avoiding every within-ambient vertex equality whose difference is outside $W$. This excludes only finitely many proper hyperplanes there. All directions of $`M^{w_*}`$ lie in $W$ for every ambient polytope. In a common neighborhood of $`w_*`$, each $`M^w`$ is contained in $`M^{w_*}`$ by finiteness. Each nonempty $`S\cap M^{w_*}`$ has constant projection. Indeed it is a face of $S$, whose edges project both into $L$ and into a listed image space. Every such projection vanishes, and the edge graph is connected.

**One entry at two prices.** Work on the open wall for $x$ within that neighborhood, excluding the proper vertex hyperplanes of all ambient polytopes. If the same entry serves $`w_1,w_2`$, choose points $`p_i\in S\cap M^{w_i}`$. Their difference lies in $`W\cap\ker\pi`$, so

```math
 p_1-p_2=\lambda H_x+\mu D
```

with $`\mu=0`$ already in case 1. In case 2, attainment gives $`\mu h(w_1)\ge0`$ and $`\mu h(w_2)\le0`$. Both gaps are positive, hence $`\mu=0`$ there too. At both prices the face must be a segment parallel to $`H_x`$ by genericity. Both faces therefore equal the intersection of $M$ with the same line $`p_1+\mathbb R H_x`$.

For every strict convex combination of the two prices this **same segment** is exposed. Both endpoints maximize at both prices, and any vertex outside the segment is strictly below at both. In fact the segment remains exposed on a relatively open wall neighborhood of each intermediate price, since all differences within the segment are parallel to $`H_x`$. This common-segment argument uses no constraint on the vertices of $S$ beyond containment and the direction list.

## Case 1. Keeping the tie set of the comparison

Start at the formal difference $`U_0=s`$. Use the fold from [the dominance control](../ac-escape/chambers.md#why-earlier-maxima-stay-silent) at `d0f517154fe37b6bfc9234ad774eb2a1b815800c`,

```math
 U_j=(U_{j-1}+\ell_j)^+-(U_{j-1}-\ell_j)^+-\ell_j .
```

Compare the two physical components of $`U_N`$ in the last gate. The absolute value of each fold is the minimum of the two input magnitudes, by the four signs. Thus the tie set of that comparison is **exactly**

```math
             s=0 \quad\text{or}\quad \ell_j=0\text{ for some }j.               \qquad (2)
```

At a generic price of the specified wall every $`\ell_j`$ is nonzero. All folds then use strict comparisons, and locally each retains the preceding input up to sign, since that input vanishes at the price. The only witness is the last gate with primitive jump. For other generic walls, note that the quantity $`v+\alpha x`$ on a slope $`(\alpha,v,b)`$ is constant across both components of each formal pair, with $x$ viewed as its singleton vector. This holds initially for $a$ and $`p(x)^\top y`$, and for all pair-only inputs. Componentwise sums, swaps and positive parts preserve the property. Consequently a nonzero vertex difference parallel to a required apex direction forces that label to be $x$. Intermediate point wires cause no exception.

For each replacement take arbitrary real children $A,B$ with $`M=\mathrm{conv}(A\cup B)`$. Require equality of their supports exactly on (2) in an open neighborhood of the open wall, which may vary with the replacement. Allow different replacements at different entries. On a dense subset of the open wall some entry must serve.

Use case 1 of the common geometry. Select one served generic price per sector, sufficiently close to $`w_*`$ that the later slacks stay nonzero. Density suffices after all finite hyperplane exclusions. If an entry served two sectors, the common segment would remain exposed at every intermediate price. Both children attain on the entire wall, so their exposed faces along this price segment are their fixed intersections with the common segment. The right derivative in direction $e$ of $`h_A-h_B`$ must therefore be constant there. Indeed it is the difference of the largest height coordinates on those two fixed faces.

At the first price this derivative is nonzero. Increasing the height by any sufficiently small positive amount breaks the tie by (2), and the difference is piecewise linear with finitely many pieces. At an intermediate price some $`\ell_j`$ vanishes by the change of sector. Increasing the height there preserves the tie by (2), so the derivative is zero. This contradiction proves the bound. The proof also applies to a global common subtraction from the comparison children whenever they remain polytopes. It does not assume a bound on the cost of subtraction.

## Case 2. Keeping just the contacts and open gaps on one wall

Form the nonnegative $y$-only difference $G$ and use a final comparison of the two components of

```math
 G=\sum_{j=1}^N (h-|\ell_j|)^+,\qquad U=s+2G .
```

All auxiliary maxima use only $y$. The last child slopes differ by one in height. On the generic part of the wall the graph has contact exactly when $`|\ell_j|\ge h`$ for all $j$. In particular it covers the open set of strict inequalities and misses the open set where any $`|\ell_j|\lt h`$. On any other generic wall the singleton differences of the last comparison would have to equal the negatives of that label's bits. They equal $`-x`$ plus even integers by the doubled difference, forcing the label to be $x$. Neither this graph nor the first one uses an output or any tolerance.

Here the replacement polytopes $M$ can be **arbitrary**, with neither child nor comparison constraints. Require that some entry serve on a dense subset of the strict covered set, and that all ambient polytopes expose points on a dense subset of the open missed set. This is necessary if a replacement graph preserves the same generic contact set on the wall and has such a menu for its maxima. Extra exceptional hyperplanes of either graph do not affect these density requirements.

Use case 2 of the common geometry. In every sector sufficiently near $`w_*`$, first perturb the pair prices so all slacks are nonzero. Then take $`h\gt0`$ smaller than every slack magnitude by setting $`u_3=-b_{34}+h`$. Reset the height to tie the apex. All other base inequalities remain strict. This gives nonempty open covered patches arbitrarily close to the limiting price in all sectors. The positive margin can be taken arbitrarily small, including after normalization. Choose a served generic price in each patch.

If an entry served two sectors, an intermediate price would have $`\ell_j=0`$ for some $j$ and still have $`h\gt0`$. It lies in the open missed set, whereas the common segment forces contact throughout a relatively open neighborhood there. This contradicts the required density of point exposures. Thus every entry can serve at most one sector. Arbitrary changes of gate and multiple simultaneous witnesses do not help.

## Limits

The [supervisor's supplied-hull construction](../../reports/caps.md) at `11fa69ab0458436259158c623309e465b5cb05c0` uses the same simultaneous face to alter a given presentation. These examples allow alternative hulls but impose one of two behavioral restrictions. In case 2 even preserving just the generic covered set on this one wall suffices. In case 1 the entire wall is covered, but relaxing the ties away from it loses the contradiction.

Neither restriction is guaranteed by the unrestricted endpoint argument. Additional contacts are permitted there. This is the first missing premise for applying the redesign obstruction. As in [the original controls](menus.md#boundary-of-the-obstruction), at any generic miss all maxima sum to a point face, inconsistent with the exact summand identity. Support accuracy gives no exact tie or silence promise. The shifted height padding cannot contribute on the tested wall. No conclusion about unrestricted coverage cost follows.
