# Every normalized form can be retained somewhere at polynomial width

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · a column result and a limitation.** Use the [fixed direct mixtures, known zero winner and centered addition](radial.md#domain-and-premises). The external hypothesis here is just the established orientation of short centered comparisons on each vertex cone, and polynomial $`a=\mathrm{xc}(L)`$. No new comparison copy or joint table is supplied.

Retain **every vertex winning at any one of the contact centers of the first two kinds** in [the contact calculation](contacts.md#the-centers-and-the-claim). This retains **every distinct normalized form** $c_l$ somewhere. On **all actual rows** the retained radial columns and the full joint columns at these vertices have polynomial nonnegative width with a common positive shift and a common dilation respectively. This differs from [the neighborhood result](contacts.md) that restricted rows. Here there is no restriction on rows, and ties and strict positive losses of all the retained vertices are paid together.

At zero shift the retained radial price equals the whole word price by [equation (4)](radial.md#zero-and-bounded-shifts), hence is exponential. Thus even requiring one occurrence of **every** possible normalized loss on the very same physical body does not suffice for a superpolynomial lower bound. Where the form is attached to the vertex matters in this test.

## 1. More general separated groups

Keep all vertices of pair type. For a mode $01$ vertex let $V$ index its prescribed normalized form. Fix a constant $s$. Also keep vertices for which at **one nonuniform winning mixture** $u$, the singleton order, highest first, has the following property.

* The membership bits of $V$ are constant in at most $s$ successive intervals covering the order.
* At each change the singleton drop is greater than $`\sigma(u)/k^3`$, where $`\sigma(w)=\max_e w_e-\min_e w_e`$.

The width for all these vertices, on all rows and with all words, is
```math
                         (1+a)k^{O(s+1)} .                            \qquad (85)
```
When $s=2$ this covers the contact centers of **all** sizes, up to and including $2r$. Indeed on the first kind of center $w^V$ the prescribed form is uniquely the normalized loss on $V$ up to identical profiles by [the contact classification](contacts.md#which-forms-occur). The singleton groups have gap $`|9/2-|V||r/(|V|(k-|V|))\ge1/(5r)`$. The second kind gives pair types. For the first two kinds all winning vertices are thus retained. The same reasoning applies to any other center with those two strict singleton groups and that unique tight normalized form.

### One cutoff

Group columns by the endpoints and bit values of the successive intervals, at most $`k^{O(s+1)}`$ choices. For each proper cutoff of size $m$, fix the indicator $B_i(l)$ of the initial $m$ labels at the witnessing mixture. At any nonuniform actual row use $b_i(w)$ for the first $m$ in decreasing singleton order on the row, breaking ties by index. First use just the finite closed-cell vertices of [the interpolation argument](radial.md#equality-of-orders), with uniform treated separately.

For $`B_i=1,B_j=0`$ the readings
```math
                k^3(P_i-P_j)-(w_e-w_f)                              \qquad (86)
```
are nonnegative throughout $N_l$ for **every** pair of pair positions $e,f$. Indeed all are strictly positive at the anchor. Multiplication by $r-1$ makes their centered coefficients integral of one-norm at most $`2k^3(k-1)+2(r-1)\le H_0`$. Thus [the sign property](incidence.md#finite-rows-and-shared-subtractions) applies.

Split the rows by a maximum position $e$ and a minimum position $f$. Whenever $`b_i=0,b_j=1`$ as well, (86) is strictly negative at the row, even if the singleton cutoff splits a tie. Hence the rectangle where these four bit conditions hold can be subtracted from a multiple of $T$ at cost $`O(1+a)`$ by [the strict reversal rule](incidence.md#finite-rows-and-shared-subtractions).

On the rectangle $`B_i=1,b_i=0`$, the common count gives
```math
             1=\sum_{j\ne i}\big(b_j(1-B_j)-(1-b_j)B_j\big).         \qquad (87)
```
For subtraction the positive terms use the just established strict reversal, and the other terms are added as nonnegative products. On $`B_i=0,b_i=1`$ reverse the two bit lists in (87) and use (86) with the labels reversed. Thus every single disagreement can be subtracted at polynomial cost. All signs refer to the prescribed pairs of row and column classes, with unrestricted off-class deficits filled by the original $T$ factors. This is the [count argument (7)](incidence.md#the-cost-of-changing-label-representatives) with a gap measured on the **column** side.

### Paying the loss

Use the indicated bit intervals on the actual row order to get a set $W(w)$. Its indicator differs from the column indicator of $V$ by a signed sum of the cutoff bit differences just treated. The actual row term $`G_{01,W(w)}(w)`$ is nonnegative and costs one product in this group. Subtracting it from the true $`G_{01,V}(w)`$ leaves a sum of differences of singleton indicators and products of two indicators, times actual singleton and pair frequencies. Expand each pair difference as
```math
            v_i v_j-w'_i w'_j=(v_i-w'_i)v_j+w'_i(v_j-w'_j)
```
where $v$ and $w'$ are the two membership vectors. Each resulting signed product is supported on a priced disagreement. Their total count is polynomial in $s,k$. Use [the supported-product identity](incidence.md#finite-rows-and-shared-subtractions), divide by the positive column normalizer and fill to a common shift. Treat pair types by the public pair readings. Uniform adds one factor. Stack groups and interpolate as usual.

For all words at every retained vertex apply [equation (1) and the reverse transfer](radial.md#equality-of-orders). In this step all deficit functions, even those of vertices outside the retained list, are available through the same $a$ factors. The increase in width is at most $a$. This proves (85).

## 2. Exponentially many labels at one strict singleton vector

Here is a limitation that survives fixing **all** the singleton values. Take $r$ sufficiently large. Use $2r$ positions $X$ and the remaining $r$ positions $H$. In the order of the indices within each part prescribe
```math
 \begin{aligned}
   p_i&=3/(2r)+(2i-2r-1)/(64r^2),&& 1\le i\le 2r \quad (X),\\[0pt]
   p_j&=1-3/r+(2j-r-1)/(64r^2),&& 1\le j\le r \quad (H).
 \end{aligned}                                                       \qquad (88)
```
All singles are distinct. They sum to $r$. The two parts are strictly separated. For **every** $r$-subset $V$ of $X$ there is an actual mixture $u_V$ with these singles. Its law is positive on every mask meeting $V$ once or twice and zero on the other masks.

Indeed $`\mu=\sum_{i\in V}p_i`$ lies between $`3/2-1/32`$ and $`3/2+1/32`$. Give hit count $j=2$ probability $`\mu-1`$ and hit count one the rest. Conditional on $j$, use independent layers of sizes $j$ inside $V$ and $r-j$ outside it with prescribed respective singleton values
```math
                p_i+(j-\mu)/r,\qquad p_i+(\mu-j)/(2r).               \qquad (89)
```
They sum to the required counts and are strictly between zero and one by (88). Every such vector is the mean of a full-support law on that layer. Indeed the cube cut by the integral sum equation has just the layer vertices, since two fractional entries would permit a perturbation, and a single fractional entry is impossible. At an interior point first subtract a sufficiently small fraction of the uniform mean and renormalize within the same cube. The resulting convex representation plus the uniform part gives full support. Averaging (89) restores (88).

For every vertex winning at $u_V$ the prescribed form is that of $V$, by the same full two-layer support as in [the uniqueness argument](contacts.md#which-forms-occur). All these forms also occur among the cheaply retained columns of section 1. Yet at the new vertices no strict comparison at **any other anchor** can reverse even one pair of singleton values in (88). This follows from the common weak sign on the vertex cone. At a tied group in another order a change of membership would violate the required gap. Thus the number of intervals needed in section 1 is at least the number of membership runs in the fixed order (88).

Put $`p=\lfloor r/2\rfloor`$. On the first $`2(r-p)`$ positions of $X$ include the odd positions and omit the even ones in every $V$. Split the remaining positions into two named $p$-sets. On the first of these take any subset $J$ and pad with the first $`p-|J|`$ positions of the other. Denote the result, including the fixed odd positions, by $V_J$. Any winning vertices $l_J$ at $`u_{V_J}`$ are distinct. At least $`2(r-p)`$ runs are required at each. None satisfies [the projected anchor condition (79)](columns.md) for fixed $J_0$ and $`u=o(r)`$, since (84) would imply $`r\le u+2J_0`$. This gives $2^p$ labels outside both polynomial column tests. In particular a polynomial list of candidate payloads determined by exact singleton readings alone cannot include all the prescribed forms at those exposures.

## 3. A crossed test at high rare incidence rank

On the row side, use any subset $I$ of the first variable $p$-set and pad to an $r$-mask $A_I$ in $H$. Fix an odd position $z$ in the alternating part. Let $B_0$ be the equal mixture of the following $2r$ masks, with each padded in $H$.

* Use $z$ alone on $X$.
* Use $z$ and one other member of $X$, once for each such member.

Let $B$ be half $B_0$ and half a mask using $z$ and **all** the even positions of the alternating part on $X$, again padded in $H$. Use the actual rows
```math
                         w_I=\tfrac{15}{16}w_{A_I}+\tfrac1{16}w_B .
```
The masks of $B$ meet every $V_J$ once or twice. Consequently
```math
                      G_{01,V_J}(w_I)=\tfrac{15}{16}g(|I\cap J|).     \qquad (90)
```
The radial subtable at zero shift has width at least $`(3/2)^p`$ by column scaling and [the disjoint-pair lower bound](radial.md#zero-and-bounded-shifts).

At the cutoff $1/4$, every label of $`X\setminus I`$ is rare, and the incidence rank on these positions is their number. The empty-extra and one-extra choices in $B_0$ give every unit direction by subtraction, along with the pin itself. The rank is intrinsic by the principal second moment, so changing the law does not help. Removing any $u$ labels leaves rank at least $`2r-p-u`$. The total rare frequency is at least $`(r-p)/32`$ by the long added mask. Thus neither short rare traces nor the [polynomial mixed criterion (76)](mixed.md) at this cutoff accounts for these rows. No positive uniform contribution is possible since the pair of any two variable labels in the second $p$-set has zero frequency.

**This example still has a polynomial shifted price.** On $w_I$ the first $r$ singles are exactly $A_I$, with a strict gap. At any vertex use the first $r$ in its own fixed weak order. Both disagreement rectangles of each bit are subtractable by [the earlier strict row cutoff proof](incidence.md#the-cost-of-changing-label-representatives), using singleton differences in place of the sorted equal-type differences. For the component of weight $15/16$ use the direct integer loss on that column mask. The difference from the true loss on $A_I$ is a sum of singleton and pair differences supported on these disagreements by the product expansion in section 1. The remaining component uses just one product since $B$ is fixed. This pays every word on every vertex for these rows with the actual deficits. Equation (90) therefore limits the listed reductions and the unshifted charge. It gives no superpolynomial bound on $D$.

## 4. Verification and comparison

[Bands.lean](Bands.lean) verifies strict reversal, the count identity, the conditional totals and restoration and the zero contributions in (90). All five declarations passed Lean 4.19.0 at trust zero with warnings as errors and only `propext`, `Classical.choice` and `Quot.sound`. [bands.py](bands.py) checks the prescribed means for 1,504 payloads through $r=18$ and 436,736 crossed entries. These are finite checks of the arithmetic and incidence claims. Existence of full-support laws, cone signs, shared subtraction and the rank bounds use the hand arguments.

The [original contact proof](contacts.md) keeps arbitrary columns on neighborhoods of selected rows. Here the cutoff agreement goes the other way. In particular the gap in (86) is needed at a single row per retained vertex. Compare [the projected frequency condition](columns.md) and [the count and subtraction rules](incidence.md). The [disjoint-layer rank comparison](parity.md) concerns the underlying subset entries. This result does not test the cost of the restricted vertices as a new physical body. Throughout (85) their deficits are the true ones against **all** of $L$. Independent review and priority are open.
