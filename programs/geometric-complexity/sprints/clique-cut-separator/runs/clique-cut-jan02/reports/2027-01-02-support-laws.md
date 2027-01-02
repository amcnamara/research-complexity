# A short list can require changing the law

**Supervisor result · [slack](../../../../../OBLIGATIONS.md) · candidate.** A list of supports can be chosen from the measured pairs while the mask distribution explaining those supports must be chosen with care. On the same measured input a product distribution needs at least $`t^{t+1}\cdot 99/100`$ supports for the prime parameter $t$ below, yet a different distribution fits a polynomial list. This difference persists on an embedding of the whole [signed test](../../../MODEL.md). A display of every mask, unbounded precision and arbitrary breaking of ties do not save the product distribution.

I use [the homogeneous support slots](../tickets/cc-rational/support.md#an-explicit-joint-lift) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd`. The lower statements concern either retaining a specified law or obtaining supports by reweighting that law. They allow redesign of the list on each input. The upper statement carries any successful **source** list at polynomial additional cost. It still requires such a list. The newer [interval tests](../tickets/cc-moment-superposed/cover.md) have different premises.

## Precise comparison

Fix an integer $`b\ge4`$, a prime $`t\ge r\ge3`$, $`g=t+1`$, $`q=bt`$ and $`R=r+qg`$. Use $b$ as the singleton cutoff. One may take $t$ between $r$ and $2r$ by Bertrand's postulate. We give the construction for any such prime parameter. At fixed $b$ this gives $`R=O(r^2)`$.

A nonzero slot has mass $a$, nonnegative pair array, and singleton masses between $`a/b`$ and $a$ on its declared support and zero off it. Impose the pair upper bounds, total, row sums and cut tests through size $2b$ in the cited construction. Slot pairs add to the observed array. The usual argument by averaging the small tests proves safety on every cut. Even fractional slot choices are allowed. To **split a specified law**, require additionally a partition of its measure into nonnegative submeasures giving the slots, allowing each atom to split fractionally.

For every nonzero genuine source array and every law realizing it, the construction below gives a law on the larger array with the following properties.

* Any split of this law needs at least $`(99/100)t^g`$ slots. Even if a support is only **proposed** from the law and slot contents can then be freely redesigned, no list suffices when each proposed support is the positive singleton support of a nonzero reweighting by a polynomial of degree below $g$ on the mask bits. The polynomial need only be nonnegative on the given law. This includes histories multiplying affine weights to total degree below $g$.
* If the source slots are feasible with $P$ supports, the same measured target has a list of at most $`Pt^2+3r`$ supports. If the original slots were genuine, these new slots split a selected genuine law. For a pure input just one source slot is needed. On that example degree **two** reweightings of the selected law give every required support. Thus the lower bound for the specified law cannot apply to arbitrary choices of a realizing law.

These quantifiers differ from the [checked affine-statistics obstruction](../tickets/cc-check-selection/review.md) at `c01d4f5769b873f53e15ae2603b3fa43791c0d86`. There arbitrary affine statistics of one selected measure enter a fixed private system. Here we compare the actual atoms used to justify proposals and the coverage of homogeneous slots.

## Padding with exact old losses

Keep the $3r$ old labels. Of the new labels use one marker and put $`n=3(R-r)-1`$ others in a pool. Choose $g$ disjoint cells of $q$ labels each in that pool and a disjoint fixed set of $`R-r-g`$ fillers. Let
```math
 C=\binom r2,\quad B=3r n(n-1),\quad
 K=100 B b R^2 C(r-1)q^2.
```

For an old edge array $Y$ with total $`Cm`$ write $`h_i=\sum_{j\ne i}Y_{ij}/(r-1)`$ in mass units. Apply the following linear map and addition.

1. Keep $KY$ on the old pairs. Adjoin all fillers and one independent uniform choice in each cell, no marker. If $p_j,p_{jl}$ denote the resulting extra singleton and pair probabilities, the cross pairs are $`K h_i p_j`$ and the extra pairs are $`K m p_{jl}`$. This defines the map even without an old law.
2. Add mass $B$ uniformly on masks consisting of the marker, one old label and $R-2$ distinct members of the pool. This contributes nothing on old pairs. Only the cardinalities matter. All its pairs are integral since choosing the old label costs denominator $3r$ and choosing pool entries costs at most $`n(n-1)`$ as a common denominator.

For an old law, use the independent extension in step 1 and the background in step 2 as the specified law. Every new pair involving the pool is positive for nonnegative old inputs, including pairs **within** a cell. Thus no zero pair reveals a cell.

A cut selecting exactly the marker on the new labels has loss $K$ times its old homogeneous loss. The background hits it once or twice. For any other cut, average over the extra count $j$ in step 1. Writing $H,Z$ for the old selected singleton and internal pair totals, the reading before scaling is
```math
                   m-H+Z+jH+j(j-3)m/2 .
```
For $j=1,2$ this gives $Z,H+Z$, and for larger $j$ the correction is nonnegative. Thus old nonnegative arrays passing all cuts still pass. Negative old entries persist. Every old tie and strict deficit remains at a designated cut. Zero yields just the genuine background.

Conversely let $D$ count old labels on a target mask and $u$ be its marker bit. The mean in mass units of $`(D-r+(r-1)u)^2`$ is determined by pairs. It is zero by construction, also for formal pair data. Indeed the first summand has count moments $`Km,rKm,r(r-1)Km`$ of orders zero, one and two factorial and no marker. The background has $D=u=1$. Every genuine target law therefore has exactly $r$ old labels off the marker and one on it. The old pairs come entirely from the former masks, so dividing their projection by $K$ gives an old law. This preserves all three promise classes in both directions.

On the two old unsigned fields multiply **each** by $K$ to retain even cancellation names injectively. Encode the other integral readings by positive and negative parts. All products fit at large sizes. The new field magnitudes are bounded by $`2^{w_r}R^{O(1)}`$ whereas the registered width $`w_R=\Theta(R^7)`$ dominates $`w_r+O(\log R)`$. Compute row sums, products by integer constants and exact cleared expressions with $`O(w_r+\log R)`$ significant bits, then pad. A loose $`O(R^4(w_R+1)^2)`$ Boolean gate bound covers the map, with polynomial construction time by ordinary integer arithmetic. The width ceilings use the integer comparison in [controls.py](../../../controls.py). Count the old cube, at most four inequalities per AND and free NOT equations when pulling back any target separator. The same witness is used for all cuts. The actual old separator then admits the [checked transfer](../../../../tensor-prices/runs/tensor-prices-jan01/tickets/tp-check-grid/review.md) with the common winner, all mixtures, ties and strict losers.

## Why keeping the law costs so much

Call a support large if it contains more than $b$ options in **any** cell. In a positive slot of mass $a$ choose $b+1$ of these options. Their singleton sum is at least $`a+a/b`$, so the small cut test forces at least $`a/b`$ internal pair mass. Only the background contributes within cells. All large slots together have mass at most
```math
             bB\binom R2 \le Km/100
```
since $`m\ge1/C`$ on a nonzero genuine integer input. This estimate uses only the slot inequalities, even after arbitrary redesign. A support that is not large can contain at most a $`(b/q)^g=t^{-g}`$ fraction of the independent extension. A split of that law must serve at least $`99Km/100`$ of this extension on those supports. Summing proves the claim.

For the stronger proposal obstruction, consider any nonnegative polynomial weight on the specified atoms giving a nonzero submeasure with support small in every cell. Pick an atom of positive weight. In a product atom, change each of its $g$ choices to an omitted option independently. The resulting cube stays in the law. In a background atom, choose $g$ distinct selected pool elements and replace them independently by $g$ distinct omitted cell options. There are enough since $`R-2\ge g`$ and each cell omits an option. The marker and old label stay fixed. Here too all masks have positive original mass. In either case the polynomial must vanish away from the initial vertex of this cube. Each label bit is affine in the swaps. The alternating sum of a degree below $g$ is zero by cancellation in a missing variable of each monomial. A function positive just at one vertex contradicts this. Consequently **every** nonzero proposal of that degree is large, which the aggregate bound rules out. This covers any individually chosen weights even with knowledge of the whole distribution. Thresholding a marginal, subtracting a separate component or using some other support generator need not obey this hypothesis.

## Why changing the law suffices

Split each cell into $t$ consecutive bins of size $b$. Over residues modulo $t$ use the $t^2$ patterns
```math
        ((ai+c)_{i=0}^{t-1},a),\qquad 0\le a,c\lt t.
```
This is the strength-two instance of the [orthogonal array construction attributed to Bush, Theorem 26](https://webspace.maths.qmul.ac.uk/j.n.bray/MTH6115/ocn11.pdf#page=4). Any two entries determine the parameters uniquely by subtraction or by reading the last entry first. Thus uniform patterns followed by independent uniform choices within the indicated bins reproduce every original singleton and pair. No higher-order agreement is needed.

For each old slot make one extension per pattern with equal shares of its scaled mass and the same product formulas. Include the old support, fixed fillers and indicated bins. The new probabilities meet the floor. Nonnegativity, row sums and pair bounds follow by multiplication and the fixed total number of new labels. The displayed count formula proves all cuts even when the old slot had no realizing law. Split the background by its old label into $3r$ slots. The marker and that label are certain, and each pool singleton is $`(R-2)/n\ge1/4`$. All pair totals are exact. At a pure source, on the resulting selected law each pattern can even be isolated by
```math
         (1-u)\,(\text{number of matches with its bins}-1)/t .
```
Two different patterns agree exactly once. A background slot uses $u$ times its old label bit. Both weights have degree at most two and are nonnegative on this law.

A supplied old list generator can be used on the old fields recovered by exact division on the image. At other inputs allow rejection on a failed check. Impose the actual target slot inequalities on all proposed supports with exact pair summation, so a successful fractional witness is always safe. Beyond the inherited generation cost, division, copying and bin membership have cost polynomial in $`P,R,w_R`$ with integer constants of polynomial bit length. Include the box and circuit gates as above and
```math
       O\left((Pt^2+3r)\left(R^2+\sum_{j=0}^{\min(2b,3R)}\binom{3R}j\right)\right)
```
slot inequalities with $`O(w_R+\log R)`$-bit coefficients, by the homogeneous construction. Subsets and coefficients are generated by nested loops in polynomial time in the displayed sizes. This construction is polynomial at fixed $b$ given polynomial old lists, and quasipolynomial at polylogarithmic cutoff given corresponding lists. It supplies no list for a general old array by itself.

## Comparison and verification

[The paired-row proof](../tickets/cc-moment-superposed/paired.md) at `0a084f708113aa8f371eb5cfcfaa7ab7f0241dab` uses affine reports preserving each mask weight in the displayed representation. [The support orbit obstruction](../tickets/cc-rational/support.md#a-limitation-of-even-the-best-equivariant-list) assumes symmetry of the output list. Here even unrestricted lists fail for the specified split, and a different law supplies a short list on the very same pure-source images. This argues for using the freedom to change law before grouping. It gives no unrestricted price lower bound. I searched the program evidence on affine reports, pairwise independence and supports. The design identity is classical. Priority and independent review of the application are open.

[SupportLaws.lean](SupportLaws.lean) checks six scalar steps at trust zero with only standard axioms. [support_laws.py](support_laws.py) checks 17,748 pattern comparisons, 2,035 lower-degree monomials, 864 pair coordinates and 3,696 shifts of block readings including a strict neighbor at $`-2^{-2048}/8`$ and the free control. The general embedding, slot bounds and transfer are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/reports
python3 -B "$d/support_laws.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/SupportLaws.lean")
```
