# A whole grid inside two crossed layouts

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. The [merged boxes](merge.md#statement) at `acdf992fc15ef8e7292ef86ee54790400d1dc09b` still contain an affine copy of the entire promise even with **two adjacent balanced layers**, exact visibility of their common assignments and very little unused bit width. This tests what remains after recovering the common cube.

## Statement

Take source mask size $`s\ge3`$ and $`3s`$ labels. Let $`\nu`$ denote binary population count and put
```math
 D=4+6\nu(s)+\nu(s(s-1)),\qquad d=\lceil\sqrt D\rceil.
```
Use target mask size $`R=Csd`$ for a sufficiently large absolute integer $C$, $`n=3R`$ and target field width $W$ in the [model](../../../../MODEL.md#the-registered-test). Thus $`R=O(s\sqrt{\log s})`$, with $`R=O(s)`$ at powers of two. Use any source width
```math
                1\le b\le W-64\lceil\log_2 n\rceil .
```
This includes the registered source width at all large sizes. The target pair entries are positive. Every image has the same mass and singleton vector. It belongs to a box with a fixed core and fixed markers, all blocks balanced, and weights in ratio two. Each signed input bit is copied to precisely $`4D`$ output bits, and all other bits are constants. Equal decoded input arrays have equal decoded images. Genuineness, strict loss and the free gap are each preserved in both directions.

This is a different size tradeoff from the [matching](../../reports/2027-01-02-matching.md#independent-physical-edges) at `04b9610cfb05ceb03bec7b2130abf69ba5695325` and [canonical disjoint cycles](../../reports/2027-01-02-canonical.md) at `d0926c5c4ef42eeb1013500c97093287f53984a5`. The price of reducing the number of labels is sharing endpoints. Here the affected four-cycles are edge-disjoint. Both unsigned fields are used. The smaller loss in usable width comes from normalizing the completion counts and using the quantitative reserve.

## Routing

For a source edge $`i\lt j`$ use the [two saturated controls](../cc-rational-overlap/slice.md#forward-map-and-signs) at `9e3983e47149ebcb1f23c48878231af3604f2ef2`. Its prescribed contribution per unit of decoded weight is
```math
 P_{ij}=2(1-u-v+uv)+s(u+v-1)(x_i+x_j)+s(s-1)x_i x_j .
```
Use eleven product types. Constant factors are markers. Orient them so that $`x_i`$, if present, is always on the left and $`x_j`$, if present, is always on the right. Each remaining factor is fixed within a type. Expand each absolute multiplier in powers of two, retaining the sign. There are $D$ occurrences. Within each type assign distinct address pairs in $`[d]^2`$ to its powers.

For address $`(a,b')`$ the two physical labels are indexed respectively by
```math
    (\mathrm{left},\mathrm{type},i,a),\qquad
    (\mathrm{right},\mathrm{type},j,b').
```
Each label carries its prescribed marker or literal. Give every such label its own distinct companion filler. At left and right labels $`l,r`$ with companions $`f,g`$ use the four-cycle trade
```math
                  e_{lr}+e_{fg}-e_{lg}-e_{fr}.
```
A physical edge in one of these trades uniquely gives the left and right addresses, including the two source endpoints and the type, hence the power. The two companion flags distinguish all four edges. This proves disjointness even though a label can occur in many trades. The trade has zero row sums and its loss on an assignment equals the product of the two nonfiller choices. Multiply by the signed power of two and source value $`Y_{ij}`$ and sum to obtain $`\Delta`$.

There are at most $`66sd`$ nonfiller addresses and as many companions. For each of the $`3s+2`$ axes, enlarge its positive copies to an even number at least four, then create as many negative copies. Split each side into two halves. Pair the halves in order in one layout and crosswise in the second. These blocks are the layer variables. The opposite links of their union have precisely one component per axis with the prescribed signs. Keep all markers fixed, add markers if necessary to reach two, and take all remaining labels as core fillers. For example $`C=512`$ leaves at least $`R+2`$ such fillers and room for every companion. The common assignments are exactly the desired cube, and the balanced rule of [the visible matrix](visible.md#a-diagonal-that-can-be-read) applies.

## Integer bases and field width

Write $p$ for the core size, $`(p)_a`$ for a falling factorial and $`z^{\overline i}`$ for a rising one. Set
```math
 L=(p)_2(p-R+1)^{\overline4},\quad B=2^{b+40\lceil\log_2 n\rceil},
 \qquad \theta=B L/\binom pR .
```
Give every tight mask weights $`\theta,2\theta`$ in the respective layouts, adding where they coincide. Each pattern with $`0\le i\le4`$ exterior labels and a specified set of $`0\le a\le2`$ filler endpoints has completion factor
```math
      L\,\frac{\binom{p-a}{R-i-a}}{\binom pR}
                   = L\,\frac{(R)_{i+a}}{(p)_a (p-R+1)^{\overline i}} .
```
This is a positive integer at most $`n^6`$, since after cancellation precisely six factors remain. There are at most $`n^4`$ patterns per layout. Thus the base entries are multiples of $B$ bounded by $`3n^{10}B`$ and the reserve parameter $Q$ is at least $B$. The error norm is at most $`s^2 2^b`$ by edge disjointness, below $`Q/n^{30}`$.

Put the base in the first field, and zero initially in the second. On an edge with signed multiplier $`\pm 2^j`$ copy the two source fields at offset $j$, swapping them on a minus. Their ranges lie strictly below the base bits. All constants and copied bits fit $W$. No rounding, carries, or arithmetic circuits are required by this substitution. The construction uses polynomial bit work to generate the fixed endpoints, constants and rows. In particular the base entries follow from enumerating patterns of at most four and the displayed six factors.

## Implications

On the common cube the physical loss is exactly $`P=\sum Y_{ij}P_{ij}`$. On all other cuts the reserve bound gives strictly positive loss. In the original mode convention $u$ is the first control and $v$ the complement of the second. Empty data with one selected control is a common zero. A negative source pair has a strict reading by taking its endpoints and one control. If all pairs are nonnegative, the one- and two-control readings are nonnegative. With zero controls the value is $`s(s-1)`$ times the homogeneous source cut loss. This includes every tie. Source zero maps to the base and has zero throughout the common cube.

For a genuine source mask the polynomial is $`s(s-1)`$ times its ternary generator with both controls adjoined. Add with the actual mixture weights. The merged correction gives a genuine physical image. Conversely the repeated-copy identity converts every physical mixture into a nonnegative ternary expansion. Use [the exposed functional](../cc-rational-overlap/slice.md#forward-map-and-signs) at the same pin. Its precise implication for $P$ is that all positive terms must be all-positive, have length $`s+2`$ and contain both controls. Deleting the controls and dividing masses by $`s(s-1)`$ recovers a single source law. This proves the three promised classes.

In particular any pure list covering these images gives a pure list on **every** genuine source input. Generate the image, run the list generator and expand each proposed mask on the known common cube by the repeated-copy identity. Only one term longer than two can occur in that expansion. Keep any terms of the required form and delete the controls. This uses polynomial additional work per position. It is immaterial whether the generator found the true layouts. Other terms have zero weight in the projected representation, by exposure and nonnegativity. This inverse list implication uses pure masks. For arbitrary continuous lifts there is the following direct comparison instead.

Substitute the copied bits into any separating lift for this slice. All input cube bounds are inherited and the substitution needs only equations. This gives a separator on the source with the same inequality count, without any assumption on coefficient precision or a particular real redesign. Conversely the bit map has an affine left inverse by picking a copy per coordinate. For the restriction **to this image** one can therefore use a smaller separator with the image equations at no further inequality cost, provided all off-image corners are free. Also on these required and forbidden words,
```math
     H_{\rm image}-\epsilon\mathbf1
       =4D\bigl(H_{\rm source}-(\epsilon/(4D))\mathbf1\bigr).
```
This accounts for every admissible positive shift on the image. It makes no assumption about the optimizing shift or real factorization for the unrestricted larger grid. The common control reading, signs and witnesses are unchanged by a common positive normalization.

Run `python3 -B routing.py`. [Exact checks](routing.py) cover 252 normalized factors and all routed edges at seven mask sizes from 3 to 16. They verify address disjointness, low-field copies, decoded signs, Hamming dilation on a pair of duplicate names and coefficient equality against the earlier implementation through size 5, with all Boolean readings at sizes 3 and 4. General routing, the count bound and the assembled implication are manual. This implication alone gives no upper or lower resolution of the unrestricted price.
