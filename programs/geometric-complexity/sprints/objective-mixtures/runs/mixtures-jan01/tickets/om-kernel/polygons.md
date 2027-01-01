# Many winning regions and small corrections can coexist

**Adverse control for [KERNEL](cross.md).** Here is one body and one dictionary of total cost $`O(D)`$ on a union of simplices of the [fixed-winner mixtures](../../../../MODEL.md), including every pure mask. There are $`2^{\Theta(D/\log D)}`$ choices of simultaneous patterns with disjoint negative winning faces, even with fixed single frequencies and a fixed strict order of pair frequencies. All words, actual negative vertices and losses remain in the table. The joint corrections on the union can use just $`O(n)`$ directions.

On the **convex hull** of those choices, the negative losses alone admit actual correction rank $`\Theta(D/(\log D\log\log D))`$, matching the scale of [the crossed payment test](cross.md) at this cell count and linear width. For the **same body** the joint width on that hull is $`2^{\Omega(n)}`$ even with a new dictionary. A smaller test averaging just $`d=\Theta(\log n)`$ choices already gives $`(3/2)^{d-1}`$. This limits deductions from the cell count and the negative correction rank. The unrestricted minimum still permits other bodies.

## A modification of the packed masks

Take $`k=3r`$, $`r=\lfloor n/12\rfloor`$, $`D=n(n+1)/2`$. Use [OUTER's blocks, words and main masks](../om-outer/grid.md) at `f158d26149798ca79c0526ac674b76ca22e4c86a`. We **change** the balancing masks and the loss scale, and add one block. Recall the ingredients for fixed $`d=\lceil c\log_2 n\rceil`$ and any fixed $`c\gt0`$ at large sizes.

* There are $`N^2`$ blocks $e$ with $`N=\Theta(r/d)`$. A main mask $`A(e,z)`$ chooses a real or dummy label at each of $d$ addresses according to $`z\in\{0,1\}^d`$. Its other labels are fixed by $e$. Distinct blocks have distinct selectors. The word $`x(e,X)`$ includes the pin, its selectors and the real labels for $`p\in X\subseteq[d]`$. On its own block the loss is $`g(\sum_{p\in X}z_p)`$, with $`g(j)=(j-1)(j-2)/2`$. On any other block's main mask it is zero. The [crossing proof](cross.md#supplying-many-profiles-in-the-same-chamber) uses at most one address coincidence and the first differing intercept digit.
* Also take one extra block with $`d_*=\lfloor r/8\rfloor`$ positions and its own real and dummy label per position. Its mask selects one label per position, and its word takes the pin and the real labels on $X$. Use two markers. All main masks of the original blocks include the first, and the extra main mask includes the second. All original test words include the second, and the extra test word includes the first. Unmentioned labels are zero. Opposite kinds therefore hit exactly once, and own hits are unchanged. Use correspondingly fewer fillers. There is room since OUTER uses at most $`r/2`$ nonfillers before this addition. The added $`2d_*+2`$ labels leave the total below $`r-2`$ for large $r$, also allowing a companion for each and $`r+2`$ fillers. Write $`d_e`$ for the number of bits in block $e$ and $`L=dN^2+d_*`$ for the total.
* For each main choice and each position take a separate mask containing the pin and the **opposite** label at just that address. Pad it to size $r$ with fixed zero fillers. Its loss vanishes on every test word. There are at most $`2dN+2d_*`$ distinct such masks, reused with multiplicity. Every address occurrence contributes one real and one dummy label across its main and balancing occurrences.
* Include as anchors a prescribed pin-and-fillers mask and $`O(D)`$ more masks tight on the same words to permit a common strict ordering of pair frequencies. As in [OUTER, Section 4](../om-outer/grid.md#4-outer-lifts-and-simultaneous-changes-of-optimizer), use complementary labels, the pin and fillers. The available masks separate every two different label pairs. To contain a chosen pair and avoid a third label, use the pin and at most one other nonfiller if that fits. For two nonfillers other than the pin, complete one of their complementary pairs while avoiding the third label, and include the other nonfiller if still needed. For a filler and a nonfiller when the pin is forbidden, complete the nonfiller’s complementary pair. For two fillers when the pin is forbidden, include any complementary pair. The padding has room for these inclusions and exclusions. To see the size claim, retain a basis of their vectors of pair incidences, at most $`\binom k2`$ masks, and the prescribed mask. Separation persists by linearity. A generic positive average close to the prescribed mask avoids all pair ties. All masks are padded to size $r$ with zero fillers.

Let $`\mathcal U`$ consist of every distribution on the anchors, balancing masks and main masks with **at most one pattern per block** in its support. The choice of patterns, weights and absent blocks is arbitrary. Also include every pure mask as a separate test.

For each array of patterns take the average of the $`N^2+1`$ main and $L$ balancing occurrences and mix it with the same anchor average, giving weight $`\eta\gt0`$ to the array. Take $`\eta`$ small enough that all strict pair comparisons persist. These are points of $`\mathcal U`$. All individual frequencies agree, including padding. On each test word the loss is

```math
       \mu\,g\left(\sum_{p\in X}z_{e,p}\right),\qquad
       \mu=\frac{\eta}{N^2+1+L}.                                      \qquad (1)
```

Let $W$ be the convex hull of these points **as distributions**, so all averages remain legitimate mixtures. One may work arbitrarily close to the prescribed pure mask. The body below is fixed independently of $`\eta`$.

## One body

Define directions $`w_{e,X}=-p(x(e,X))`$, using the original moment vector $p(x)$. At every pure price write $`t_e=u_A(w_{e,\varnothing})`$ and $`b_{ep}=u_A(w_{e,\varnothing}-w_{e,\{p\}})`$, and use the same linear readings at mixtures. On a main mask of this block, $`t_e=1`$ and $`b_{ep}=z_p`$. On every other block's main masks, the anchors and the balancing masks these readings vanish. This property is needed only on the specified masks.

Let $`\ell=\lceil\log_2\log_2 n\rceil`$. Split the $`d_e`$ bits of each block into groups of length at most $`\ell`$, using full groups followed by at most one remainder. Write $`g_* = \sum_e\lceil d_e/\ell\rceil`$ for their total number. A group $G$ of size $m$ uses a fixed bijection $`j:G\to\{0,\ldots,m-1\}`$. Define

```math
 \begin{aligned}
 L_G&=\sum_{p\in G} 2^{j(p)}(w_{e,\varnothing}-w_{e,\{p\}}),\\[0pt]
 Q_G&=\mathrm{conv}\{2k\ell (2vL_G-v^2w_{e,\varnothing}):0\le v\lt 2^m,\ v\in\mathbb Z\},\\[0pt]
 Q_{\rm bit}&=2k\sum_{i=1}^k [0,2e_{t v_i}+e_t],\qquad
 Q=Q_{\rm bit}+\sum_G Q_G .
 \end{aligned}                                                       \qquad (2)
```

Here $`e_t,e_{t v_i}`$ are the original moment coordinate units. On a main mask of its block $G$ reads the integer $`u=\sum_{p\in G}2^{j(p)}z_p`$. The group vertex indexed by $v$ has deficit $`2k\ell(u-v)^2`$ by the parabola identity. At zero readings all vertices tie. For the bit segments the pure readings before scaling are $`2\,1_{i\in A}-1`$. At endpoints indexed by the binary vector $y$ the pure bit deficit is $`2k`$ times its Hamming distance from the mask.

A simplex per group and the intervals cost at most $`g_*2^\ell+2k=O(D)`$ inequalities. For every actual vertex of $Q$ choose one decomposition into the listed component vertices. Such a decomposition exists since the sum is the convex hull of these finite sums. All identities below hold at every such tuple, including tuples giving repeated points or losing on every tested row.

For offsets alone use the column indicators of the chosen vertex of each group and of each bit endpoint, and as row coefficients the corresponding individual support deficits. These nonnegative factors work on **every mixture** since supports add. This costs at most the same width as the displayed lift.

## The joint dictionary on the restricted union

For a main mask temporarily put $`d=d_e`$, and use the binary expansion of each chosen vertex index in its block to get a column vector $`y\in\{0,1\}^d`$. No coordinate from another block is required. For an arbitrary target word $x$ the pure target loss is a polynomial

```math
 P_x(z)=a(x)+\sum_i l_i(x)z_i+\sum_{i\lt j}c_{ij}(x)z_i z_j,\qquad
 |l_i(x)|\le k,\quad |c_{ij}(x)|\le1.
```

Indeed the hit count is the fixed hits plus a sum of binary choices of dummy or real word values. In $`t(1-s)+(s-t)j+\binom j2`$, a pair coefficient is the product of two changes of size at most one. A single coefficient is the change at that position multiplied by the sum of $`s-t`$ and the hits on the remaining labels when every other choice is dummy. In particular $`P_x(y)\ge0`$ on every column.

With $`h_i=1_{z_i\ne y_i}`$, use the sum

```math
 P_x(y)+
 \sum_i\left(l_i(x)(z_i-y_i)+(2k-d+1)h_i\right)+
 \sum_{i\lt j}\left(c_{ij}(x)(z_i z_j-y_i y_j)+h_i+h_j\right).
 \qquad (3)
```

Each parenthesis is nonnegative. Each depends on just one or two row bits, so indicators of their two or four patterns give nonnegative factors with fixed column entries. The sum is $`P_x(z)+2k\sum_i h_i`$. Pay the rest of each group loss by its existing vertex indicators with row coefficients

```math
            2k\left(\ell(u-v)^2-\sum_{i\in G} h_i\right)\ge0 .
```

For this formula the bits in $G$ on the column side are exactly the bits of $v$. Either the integers coincide or their squared difference is at least one, paying at most $`\ell`$ changes. The original bit-segment indicators pay the entire separate bit deficit. Other groups have zero readings. Thus main masks need $`\sum_e(1+2d_e+4\binom{d_e}2)=O(D)`$ further factors.

For the balancing masks and anchors reserve one target row each, plus the same offset indicators. For all other pure masks apply (3) once with $k$ variables, taking the row bits to be the mask and the column bits from the bit segments. The polynomial remains nonnegative even on bit vectors of the wrong weight, by the consecutive-integer formula. Its coefficients satisfy the displayed bounds. This time (3) uses the full bit deficit, so switch off its endpoint indicators and keep the full polygon deficits. This adds $`1+2k+4\binom k2`$ factors. Inactive blocks of the dictionary always have zero row coefficients. All pure coefficients are now fixed, and total width is $`O(D)`$.

**Arbitrary weights and genuine corrections.** On a mixture in $`\mathcal U`$ with anchors, balancing masks and at most one main pattern per block, each group has a common winning index for all masks in the support. Its subtraction is zero. Only the bit body can require a subtraction. For label frequency $`p_i`$ subtract $`2k\min(p_i,1-p_i)`$ from both averaged bit endpoint coefficients for label $i$. They were $`2kp_i`$ and $`2k(1-p_i)`$. Both resulting coefficients are nonnegative. Each column sees exactly one subtraction per label. This realizes (3) of [the model](../../../../MODEL.md#the-exact-subtraction-problem) using at most $k$ independent directions, including ties. The extra pure masks have zero subtraction.

## What the same body does on the hull

In the array mixtures, the group readings satisfy $`t_e=\mu`$ and $`u_\lambda(L_G)=\mu u`$. Each group selects exactly the indicated integer. Every array therefore has a distinct winning tuple of group indices. Since each table of integer choices is attained, two sums associated to different such maximizing tuples cannot coincide at a common optimum. Indeed every decomposition of a winning sum has to win component by component. The bit segment readings are constant across $W$. The $`2^L`$ arrays have disjoint winning faces, each profile persists on a relatively open region of $W$, and these exhaust the open profiles there. Ties at group boundaries can admit several tuples.

On $W$ the **offset dictionary alone** has normalized corrections in the span of the $`g_*`$ indicator-block constants and the $k$ bit constants, since the subtraction in each component is independent of its column. The bit contribution is fixed before normalizing. Moreover the unnormalized corrections span every group constant. Take two arrays differing by one unit in one group and compare the midpoint correction with the average of the endpoint corrections. All other components cancel, and this group contributes $`2k\ell\mu/2`$ times its constant by the adjacent-integer gap. Zero unnormalized corrections may simply be omitted. Thus the selected affine dimension on $W$ is between $`g_*-1`$ and $`g_*+k-1`$ and

```math
 g_*=\Theta\left(\frac{D}{\log D\,\log\log D}\right).
```

For two arrays differing in all groups, each crossed offset payment uses exactly one coordinate per group, in addition to any bit payments. The projection of correction differences there has rank at least $`g_*-1`$ by the preceding span calculation. No one-coordinate-per-group set supports a nonzero motion of the group constants. This matches the combinatorial scale of [the open-profile argument](cross.md#a-charge-from-any-collection-of-open-regions) with linear offset width. The joint dictionary need only work on $`\mathcal U`$.

**Why this fails for the joint hull.** Freeze every block except one, again writing $`d=d_e`$. Reserve position one there. For each subset $B$ of the remaining $`d-1`$ positions use the equal average of $d$ array mixtures whose varying block has the following subsets, counting repetitions.

* Use $B$ once.
* For each position $i$ outside the reserved one, use $`\{1,i\}`$ if $`i\notin B`$ and $`\{1\}`$ otherwise.

In the varying block each variable position has frequency $`1/d`$ and the reserved one has frequency $`(d-1)/d`$. The group readings, also in the frozen blocks, are identical throughout this list of averages. All bit-segment readings agree as well. Choose one negative winning vertex common to them all.

On the word for the varying block with $`X=\{1\}\cup Y`$, for $Y$ among the remaining positions, all but the first subset have one or two hits. By (1) the loss on the common vertex is

```math
                      \frac{\mu}{d}\,g(|B\cap Y|).
```

The [rectangle count](corrections.md#an-unconditional-cost-for-the-selected-corrections-alone) now gives joint width at least $`(3/2)^{d-1}`$ on $W$ for **every** replacement of the factors with this same $Q$. On an original block, taking $`c\gt(P+1)/\log_2(3/2)`$ beats $`n^P`$ eventually. On the extra block the bound is exponential for the same body regardless of $c$. The failure uses mixtures that the one-pattern rule excludes. The body can still be redesigned in the unrestricted problem.

## Comparison and verification

* The [profile control](../om-descent/profiles.md) at `82679b11ed95c501163d89990f42e3d558935f40` bounds the number of distinct membership patterns across labels per mixture. Our restriction instead permits independent main choices in a prescribed collection of blocks and can give positive weight to every block at once. [The earlier pure-factor comparison](https://github.com/amcnamara/research-complexity/blob/4da9a12d2695bc44a1b1b56aa968f02750b50a3a/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) already exploits cheap compensation of local errors. Here (3) is an elementary mismatch payment on the direct masks. The [earlier price averages](https://github.com/amcnamara/research-complexity/blob/5cb26f97436ee5a16be9c8e44627db583e8f5ff2/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) motivate the fixed-frequency test. The added pin in one block keeps each compensating subset tight.
* [Polygons.lean](Polygons.lean) verifies the parabola identity, adjacent midpoint and tie, domination by the integer gap, sign-safe local payments, pair disagreement, the aggregate algebra and the one-pin identity given the bit bound. Eight checks passed with Lean 4.19.0 at trust zero, warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. These do not formalize the layout, the factorization or the asymptotic claims.
* [polygons.py](polygons.py) checks 1,364 group-index pairs, 52,224 compressed word and vertex cases for the nonnegative payments, and the one-digit versions with 9 or 25 original blocks, including 201,296 original own and cross readings. Additional block checks use 3, 7 and 9 bits. The failing average was tested on 84 original and 69,648 extra-block entries. These fixtures omit the optional strict chamber perturbation. The general proof is by hand. Priority and independent review are open.
* Run `python3 -B programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-kernel/polygons.py` and substitute `Polygons.lean` in the [Lean replay](corrections.md#evidence-and-comparisons).
