# Combining small rank and short trace systems in different coordinates

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author result.** In the [actual fixed-winner model with the same centered addition](radial.md#domain-and-premises), the incidence rank in [equation (69)](span.md) need only be small on **part of the low-frequency labels**. A separate set of positions can have arbitrary behavior. We give the estimate for the union, without telling the factors which labels are rare or what the support is. The only external premise is the previously specified V4 input on the retained comparisons.

## Row conditions and width

Fix $`4\le J_0\le k`$. A rare label has $`p_i\lt1/J_0`$, including zero. For a set $D$ define its incidence rank at a law by
```math
        b_D=\dim\mathrm{span}\{X_A|_D:w_A\gt0\}.
```
Use a fixed nonempty list $\mathcal E$ of sets of at most $u$ positions. Keep every law for which **some** $`E_0\in\mathcal E`$ leaves incidence rank at most $b$ on the rare labels outside $E_0$. Additionally keep every law with at most $u$ positive rare labels. Include all their segments from uniform.

Let $`q=\min(4J_0,k)`$, $`q\le v\le k`$, $`m=u+v`$. At one positive dilation and for all vertices and words, the joint and freely shifted radial widths are at most
```math
            k^{O(1)} (1+|\mathcal E|)\,
            \frac{\binom kq}{\binom vq}\,
            2^{O(b)} (m+1)^{O(\sqrt m)} .                              \qquad (76)
```
In particular with $J_0$ constant, $v=q$, a polynomial list, $`b=O(\log k)`$ and $`u=O((\log k/\log\log k)^2)`$, the cost is polynomial. This allows full rank on the frequent labels, arbitrarily long traces on the low-rank part and widely varying positive probabilities. One can also take a covering list of $u$-sets for arbitrary $t$ exceptional labels, $`0\le t\le u`$, at extra cost $`O(k\binom kt/\binom ut)`$. The list must cover the entire exceptional set independently of which words occur.

The point is the additive exponent. The factor $`2^{O(b)}`$ pays for the possible low-rank traces **once per leaf**, outside the exponent for depth. The number of labels in the original alphabet also stays outside that exponent as in [DUAL's position argument](../om-dual-losers/positions.md) at `6b7769541`. The proof needs a further change to (63) since the last digits can matter for the rare subspace even at the first scalar bound.

## 1. Which positions to keep at a terminal input

Take the finite row conventions of [the prefix sum (68)](prefixsum.md) and [the first digit estimate (65)](restricted.md#a-reading-at-the-first-live-digit). The promised family before the segments is a finite union of closed polytopes. For fixed supports and fixed exceptions, put a lower bound $`1/J_0`$ on the declared frequent labels and impose the rank promise on the rest outside the exceptions. If more labels are frequent, the projected rank can only fall. For the positive-count variant allow support only on the declared frequent labels and at most $u$ others. This proves the assertion. Take finite vertices before the split by $\rho$ used in (65).

For each possible length $h$, consider a clean live prefix. In the system at scale $a_h$ every bit of the entire prefix is available. Let $H$ be the high flags (65) of the first digit. On required true rows all labels outside $H$ are rare, and all in $H$ have $`p_i\ge1/(2J_0)`$. At any terminal input take the following alternatives.

* For each $`E_0\in\mathcal E`$ put $`D=[k]\setminus(H\cup E_0)`$.
* Also take $E_0$ to be up to $u$ highest-frequency positions outside $H$, or all of them if fewer. For this choice use the same $D$. Frequencies are ordered by the first nonzero pairing of their differences with $Ev_i$ through $h$, with a fixed order on ties. At a clean live termination this gives the true weak order by the [integral sign bound](span.md#short-relations) on $`(r-1)(P_i-P_j)`$, whose coefficient sum is zero. At a general prefix use lexicographic order of these digit lists. The tests and ordered positions have polynomial size by bounded integer signs and counts on the given bits.

At a true live termination one alternative always gives $`b_D\le b`$. In the positive-count variant the second gives $b_D=0$. Use a **sum** of the cones for these alternatives in (68), so we only need the true row admitted by one. Every alternative has to be safe on all words.

### Visible lists of passive traces

For each alternative the digits at length $h$ specify, at cost $`2^{O(b)} k^{O(1)}`$, a list of subsets of $D$. On a true termination where $`b_D\le b`$ this list includes $`A\cap D`$ for every positive mask. If $`|D|\le4b`$ take the whole list. Otherwise apply [the proof of (69)](span.md) to the principal matrix $`M(w)_{D,D}`$, using $`B_{D,D}`$ for the uniform correction. The diagonal still uses the full incident readings. The short relations are supported on $D$ and use integers through $k$ as before. The count is $`(k+1)^{|D|}\gt(k^2+1)^b`$ and the coefficient estimates in (71) do not increase. The principal uniform matrix is positive definite and its inverse is fixed at each size in ordered coordinates since it is a scalar identity plus the all-ones matrix. The disjoint blocks, spare label and coordinate projections apply on those positions. Take all slot strings in section 4 there **without** the final mask-size check. We need only subsets of $D$. Include the empty trace in any case.

The ordered positions of $D$ can vary with the terminal bits. Use one case per possible size with its own fixed lists, and the binary assignment indicators of label to position. An entry of the principal matrix is a sum of original entries selected by two such indicators. Products of these bits with digit bits are ordinary conjunctions, with only polynomial overhead. Thus no enumeration of subsets $D$ occurs.

## 2. The tests for one alternative

Use the [covering list in (62)](restricted.md#a-list-of-small-sets-and-a-modified-charge) of $v$-sets $R$ covering every $q$-set. For each list member $R$ the active labels are
```math
                       E_0\cup(R\cap H).
```
They are disjoint from $D$ and fit in $m$ slots. All of $D$ stays optional. Using the digits through $h$, fix this active assignment and the passive trace list for the **entire** system, including its earlier scalar tests. The hypotheses at a true termination refer to the one underlying law.

At each earlier or final step $`i\le h`$, for each fixed word cardinality and each cap used in (54), use [the admissible arrays (51)](cap.md#2-a-capped-trace-condition). Use $`\lceil7m/u_0\rceil`$ levels with $`u_0=\lceil\sqrt m\rceil`$. Allow only active slots in the deletions and the mandatory sets. At a leaf, take variables in the [ordinary trace inequalities (5)](../om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) for unions of

* a subset of at most $u_0$ remaining active slots,
* one of the passive traces at length $h$.

Use the demands for all remaining labels including the passive labels. This admits the empty passive trace in each block. Repeated slots of the same trace can carry separate masses.

Exactly the argument of [equation (64)](restricted.md#a-list-of-small-sets-and-a-modified-charge) has the following consequences.

1. If the bit accepts, every word supported on the active or passive labels together has some admissible array on which its reading is nonnegative. The proof uses nonnegative integer-hit losses on the listed subsets. It never needs the lists to be complete for this direction.
2. If an admissible array is a positive multiple of the true law with all its passive traces listed, the bit accepts. Put the entire passive trace of a missed mask in its first block, using empty passive traces thereafter. A failure would give the same excessive active hit mass (64). A rejecting path is excluded on the $m$ active slots alone by [the third-hit count](../om-switch-outer/charges.md). The [independent depth review](../om-check-depth/review.md) at `38884242a` covers that count under its stated predicate hypotheses.

Each leaf has $`2^{O(b)} k^{O(1)}(m+1)^{O(u_0)}`$ cost. Membership of a label in any listed trace is a bit, and membership of two labels a conjunction. Use these flags as coefficients of the mass variables in the two [polyhedral alternatives](../om-switch-outer/trace.md#3-why-the-bit-has-a-small-polyhedral-description-at-contact). Empty active positions never become children. With at most $m$ passes of at most $m$ children per level the tree count is $`(m+1)^{O(\sqrt m)}`$ times the leaf cost. The ambient-coordinate and passive list costs are additive per node or leaf. There is no product of such costs along a path.

## 3. One cone at the terminal scale

Here are the actual defining constraints for one summand in (68). Write $y'$ for its output, $M(y')$ for homogeneous mass and $P_l(y')$ for each singleton. Require $`y'\ge0`$ and
```math
       P_l(y')\ge M(y')/(2J_0)\qquad(l\in H).
```
Given the prefix digits, require local variables
```math
 \begin{aligned}
             y'&=E R'_0+\theta e,\quad \theta\ge0,\quad R'_h=0,\\[0pt]
    R'_i&=q_i R'_{i-1}-\alpha_i v_i,\quad
    \|R'_{i-1}\|_\infty\le\alpha_i,\qquad
    C\alpha_{i+1}\le\alpha_i,\quad \alpha_{h+1}=0 .
 \end{aligned}                                                       \qquad (77)
```
The local scales $\alpha_i$ may vanish. They are variables in a single cone at fixed endpoint data. They need not be the scales of the ambient contact.

For each list member and each word cardinality, impose the [adjacent bound relations (54)](cap.md#3-adjacent-bounds-with-polynomially-many-bits) with the bits of section 2. Put $`B=b_x^\top e`$ for that cardinality and require
```math
 \begin{aligned}
           p_0&=B\theta,\qquad p_i=q_i p_{i-1}-\alpha_i\sigma_i,\\[0pt]
           p_i&\ge-H_{\rm coef}\alpha_{i+1}
               &&\text{if no }\sigma_j=-Q\text{ through }i .
 \end{aligned}                                                       \qquad (78)
```
Here $`H_{\rm coef}=n^4`$ is the coefficient bound, distinct from the set of flags $H$. All the digits and bounds in (77)–(78) are bits or fixed linear combinations of bits at the **same outer scale** $a_h$. All continuous variables are bounded by a common constant times that scale as in (68). Thus even products with $p_{i-1}$ use just the bounded product inequalities. At fixed binary data the conditions on $y'$ and its local representation are homogeneous. An inactive cone can use $y'=0$ with all its representation variables zero, retaining the bit witnesses at the outer scale.

**Inclusion.** On a true finite row at a clean live termination use one good alternative. Use the actual scales and residuals in (77), $`\theta=w_j`$. At every step the true representative in (53) is still a positive multiple of this law. Its passive traces are on the same list even at the earlier tests, by the **terminal** promise. Use a single small $\eta$ for the finite list of rows, indices and earlier integer choices exactly as in [the finite gap argument](cap.md#3-adjacent-bounds-with-polynomially-many-bits). Property 2 and the preceding-cap failure in (54) give (78) whenever required. This proves inclusion without any equality between witnesses of different caps.

**Signs.** On an arbitrary clean live prefix use any allowed $y'$ in this cone. For a mode $01$ word $V$ with at most $q$ members in $H$, choose $R$ containing those members. Property 1 and cancellation of tied earlier digits in (52) imply $`t_{xi}\le\sigma_i`$ until and including the first different digit, or to the end if all agree. The low extreme is impossible along this part. The identity in (57) holds with the local data of (77). At a strict digit the scaled true reading is at least
```math
                \alpha_i-2H_{\rm coef}\alpha_{i+1}\ge0 .
```
Weak inequality is enough even for a zero local scale. If all digits tie the terminal estimate in (78) and $`R'_h=0`$ suffice. All larger intersections with $H$ have singleton sum at least $`2M(y')`$ and [deletion (36)](thresholds.md#one-dictionary-and-one-scale) applies. Every other mode follows from nonnegative pairs.

This proves the two requirements of (68). The original graph uses all possible lengths, all charts and the same comparison epigraph. The local constraint count, including all list members and alternatives, gives (76) after [the prefix sum and common dilation](prefixsum.md#one-sum-for-each-possible-termination). No rows outside the direct mixture simplex have been added.

## 4. Example and checks

Take $2r$ frequent labels, $u$ exceptional labels and the remaining $r-u$ as a single block, with $`1\le u\lt r`$. Use any mixture of the following two laws, with positive weight below $1/4$ on the second.

* Use the uniform $r$-layer on the frequent labels.
* Use every subset of the exceptional labels with positive weight, adding the whole block and filling to $r$ on frequent labels.

Every label is positive. At $J_0=4$ the second and third sets are rare. The total incidence rank is $`2r+u+1`$. The frequent layer spans all its positions by exchanges. After projecting off these positions, subtract the projected empty-exception choice to get each exceptional unit vector besides the block indicator. The passive incidence rank is just one. With a prescribed exceptional set, (76) gives polynomial cost for $`u=O((\log k/\log\log k)^2)`$. A positive mask can have $r$ rare labels. This example tests the joint use of the two restrictions, with no claim of optimality even for these rows.

[Mixed.lean](Mixed.lean) proves the sign induction under (77)–(78) given the unrolled residual bound and digit implication, allowing vanishing local scales and dropping all lower tests after the low endpoint. Lean 4.19.0 at trust zero with warnings as errors reports only `propext`, `Classical.choice` and `Quot.sound`. [mixed.py](mixed.py) checks the example at $r=9,u=3$ on 48,628 masks with a weight ratio of $`10^{80}`$. It checks 5,103 missed trace cases using both types of slots. There were 216 cases with multiple blocks and a nonempty passive part. These tests concern the indicated pieces only. The combination of the [position test](../om-dual-losers/positions.md), [corrected matrix argument](span.md), [scalar bounds](cap.md) and [sum at separate scales](prefixsum.md) is by hand. Priority and independent review of the combination remain open.
