# Simultaneous full tables through one forbidden word

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. **A full table on each of many disjoint groups need not cost one independent payment per group.** The tables can pass through a common column, vary independently after fixing the exterior, and have exactly the original price up to additive linear cost even when **all cross pairs** are charged. At the same time, if the source price is large, arbitrary common observations must fail on all groups at once through many of the same forbidden words. The simultaneity implication below is conditional. The construction and the price comparison are unconditional.

This addresses a regime outside [the overlapping local test](interlock.md) at `509e7aee3bbf22dba56b9ef95c10f324fdba0a88`. Here one moving group can itself carry the full range of cut patterns.

## Quantitative price

Use the entire [registered source](../../../../MODEL.md#the-registered-test), with $d$ edges, unsigned field width $w$, raw length $N=2dw$, genuine list $X$, forbidden list $Y$ and distance $H$. Take $b\ge2$ groups. Write $\nu$ for binary population count and set
```math
 \begin{aligned}
    m&=4+7\nu(r)+\nu(r^2),\qquad Q=2N,\qquad
    \ell=\lceil\log_2(8bQ)\rceil,\qquad c=128m\ell,\\[0pt]
    T&=dm,\qquad R=2^{\lceil\log_2(128Tb\ell+16b)\rceil},\qquad S=8R+1.
 \end{aligned}
```
For sufficiently large $r$ there is an image in the registered grid at mask size $S$, including **many names for each source word**. Here and below the image of a forbidden word is forbidden. All physical words are positive canonical, all singleton frequencies are fixed, and distinct physical words have distinct polynomials on one designated section with **one fixed quadratic part**. Changing a single group changes only its prescribed disjoint edge fields, arranged in vertex-disjoint four-cycles. There are $`O(bcN)`$ nonconstant raw positions. Every encoding of every source class is represented and the three classes agree in both directions.

Let $`\widehat H`$ count the physical mismatches between the entire image lists. In particular **do not drop pairs with different exteriors**. If $`\sigma_a(Z)=\mathrm{rank}_+(H_{X,Z}-a\mathbf1)`$ for $`Z\subseteq Y`$, then for $`0\lt a\le1`$,
```math
     \sigma_a(Y)\ \le\ \mathrm{rank}_+(\widehat H-ca\mathbf1)
        \ \le\ \sigma_a(Y)+O(bcN).                                     \qquad (6)
```
The minimum image distance is $c$. Thus (6) also holds on minimizing over the entire allowed range of decreases. Every fixed exterior in the family specified below, for **any** moving group, already gives the lower term by itself. The upper bound uses just one source list. The growth of the grid is polynomial for polynomial $b$. The inequality count of the corresponding separator on these image lists is at most the displayed upper bound plus twice the ambient length, by the nonnegative lift with affine Hamming equations. This is an image comparison, not an upper estimate on every other word at size $S$.

## The common word test

For optimized price write $`\sigma(Z)=\min_{0\lt a\le1}\sigma_a(Z)`$. In particular this definition for subsets always uses the full-table range. Fix either this price or a specified $`\sigma_a`$, denoted by $\tau$. Give each genuine image word a common vector of $s$ arbitrary nonnegative real numbers, written $f$. It can be the physical slacks at fixed preimages in **any** larger lift. Extra genuine words and comparisons are allowed.

For each forbidden source word $y$ sample a representation of it by the rule below. It specifies one forbidden image word $z$ and **simultaneously** for each group $j$ an exterior. With that exterior fixed, there are three literal embeddings $`F_0,F_+,F_-`$ of the **whole** original bit cube into the physical cube. The maps here depend on the exterior and the moving index. No other information about $y$ is used in them. They agree with $z$ outside group $j$ and $`F_0(y)=z`$. Each has distance scaling $c$. The other two at $y$ average to the decoding of $z$ but move some bits.

On the source rows use the concatenated vector
```math
                 g(x)=(f(F_0(x)),f(F_+(x)),f(F_-(x))).
```
Choose one set of at most $`3(N+3s+1)`$ rows for this exterior by [(33) of the criterion](../cc-adversary-canonical/criterion.md#exact-criterion) with $k=1$ at `698b34f3469531f467ef6c76fd45b7273eb7938b`. Make these choices for every exterior before testing the source columns. Call a group successful for the adversary if, on that set, there are real coefficients with
```math
       \sum_x\lambda_x=1,\qquad \|\lambda\|_2\le1,\qquad
       \sum_x\lambda_x g(x)\ge0,\qquad
          v=\sum_x\lambda_x x\in[0,1]^N ,                               \qquad (7)
```
with $v=y$ for optimized price, or $`H(v,y)\lt a`$ at the specified decrease. Coefficients may differ **between** groups. Within a group the **same** coefficients work for all three embeddings.

For $`0\lt\delta\le1`$, let $E$ consist of those source columns where with probability at least $\delta$ **some** group is unsuccessful. Then
```math
       \tau(E)\le
       \left\lceil\frac{2b(N+1)}{\delta}\right\rceil
                      (120s+41N+42).                                   \qquad (8)
```
Use zero for the empty list. In particular, if $\tau(Y)$ exceeds the right side, there is a common forbidden column where **all** groups succeed with probability greater than $`1-\delta`$. Moreover the remaining columns still cost at least $\tau(Y)$ minus (8) and one constant product. This follows by bringing both decreases to the smaller one and concatenating, charging one product on the block requiring adjustment.

Conversely if $`\tau(Y)\le s`$, assign the left factors of an attaining source payment to every genuine image of its source row. The recovery of the source from any image is unambiguous. The first component list of $g$ alone then precludes (7) on every exterior, using $`H(v,y)-a\ge0`$ at the actual decrease. For optimized price one uses its actual positive decrease only to exclude equality. Thus deciding whether **every** polynomial-size list admits these simultaneous tests, up to the polynomial losses in (8), retains the full smaller decision. The assertion includes arbitrary replacements of the list, with no coefficient bound.

## Moving copies and signed corrections

At optimized price a simultaneous success also gives an explicit combination of the type in question. Use hats for the affine sums in (7) of the prescribed genuine preimages for one group, denoted by $`\widehat V_0,\widehat V_+,\widehat V_-`$. All are feasible, since all equations persist and all physical slacks are nonnegative. Equivalently, for abstract observations keep the raw bits and the new readings as coordinates in these sums.

Use the moving copy
```math
    \widehat Z_j=\tfrac12\widehat V_0+
                       \tfrac14(\widehat V_++\widehat V_-).
```
It has exactly the decoding of $z$, with nonzero movement confined to group $j$. In fact it is at maximum bit distance $1/2$ from $z$. The following operation uses each moving copy and signed genuine neighbors on its two altered embeddings.
```math
 \frac1b\sum_{j=1}^b\left(
   2\widehat Z_j-
      \frac12\sum_x\lambda_{jx}
              (\widehat{F_+(x)}+\widehat{F_-(x)})
                  \right)
           =\frac1b\sum_{j=1}^b\widehat V_{0,j}.                       \qquad (9)
```
Each group's explicit neighbors all change its low marker digits. The left side reaches the raw word $z$ and is feasible, with the same one choice of preimage per genuine word throughout. The explicit corrections alone cannot reach $z$ by an affine combination, since a designated low digit per group sums to one across them and to zero at $z$. Different groups use different digits and no compensation among groups is assumed.

The proof of (9) constructs the moving copies **using** the individual exact witnesses of (7). It does not extract the exact witnesses from independently supplied feasible copies. It therefore does not turn [the earlier unconditional decoding result](../cc-adversary-canonical/fields.md) at `040aa28b0dd568ca367edad2baab4edc6623bdeb` into a lower bound. At a specified shift (7) gives a point within raw distance strictly less than $ca$ in each embedding, not an exact decoded copy.

## Why one column works across all groups

Write the digits of a source word $u$ as $`u_i`$. Represent each by $b$ signed integers $`s_{ji}`$ in $\ell$-bit two's complement with
```math
                           \sum_j s_{ji}=u_i .
```
Allow the entire range of tuples satisfying these equations in the price comparison. Additionally allow independent markers $`t_j\in\{1,2,3\}`$ in each group, with the default two. The marker choices do not affect this sum.

To sample for $y$, set all markers to two. Take the first $b-1$ vectors independently with uniform digits in $`\{0,\ldots,Q-1\}`$. Use the residual in the last vector. Fixing the exterior of any $j$ determines its vector for each source word by subtraction of all the other vectors. The two options per position are consecutive and in range. Set the moving marker to two, three or one for the three embeddings.

For a given $j$ the law of the exterior is dominated by twice a **fixed** law independent of $y$.

* For $j=b$ the distribution already has that property.
* For $j\lt b$ generate the first $b-1$ vectors as before, except that the hidden vector $j$ now uses integers from $-1$ to $Q-1$ inclusive. Set the last vector to the negative of their sum and omit $j$. The original exterior is obtained on replacing the hidden vector in the original experiment by its difference from $y$ and using this zero-total rule. This is an injection into the enlarged box. The measure ratio is at most $`((Q+1)/Q)^N\le2`$, since $`(1-1/(Q+1))^N\ge1-N/(Q+1)\ge1/2`$. All these exteriors permit both source digits in the moving vector since $`2^{\ell-1}\ge4bQ`$.

Now choose $j$ uniformly and use its fixed law. For each $`y\in E`$ this catches an unsuccessful group with probability at least $`\delta/(2b)`$, by the union bound and the density comparison. Take as many independent draws as the ceiling in (8). The probability that some such $y$ is missed is at most $`2^N\exp(-(N+1))\lt1`$. Fix covering choices. Each draw specifies the full row vector $g$ and its selected rows without knowing the tested $y$. The converse of the criterion at length $3s$ bounds the price of all the columns it catches by $`120s+41N+42`$. For the optimized case each of the resulting **lifts** has a positive minimum distance on its caught columns. Use the smallest common positive decrease, capped at one, and apply the same Farkas count to every lift before concatenating. This proves (8) with no extra products for adjusting those individual decreases. The draws are an existence argument. No randomness is given to a separator at use time.

## Physical realization

Here are the changes to [the canonical square construction](../../reports/2027-01-02-canonical.md#the-physical-words) at `d0926c5c4ef42eeb1013500c97093287f53984a5`. Its polynomial on data bits $a_i$ and controls $u,v$ for source array $Y'$ is
```math
 P=\sum_{i\lt k}Y'_{ik}
       \big(2(1-u-v+uv)+r(u+v-1)(a_i+a_k)+r(r-1)a_i a_k\big).
```
It expands into $T$ signed power-of-two terms before splitting each signed entry into its two fields. A field term with weight $`\epsilon 2^h`$ and unsigned value $q$ is realized there by two alternating squares on distinct new labels. Each sees the intended monomial times $`\epsilon 2^h q`$. Negative variable edge changes use the digitwise complement instead, canceling the added caps on fixed edges between the two squares. Thus the variable block occurs on eight edges, possibly complemented. The change has zero vertex sums.

For every original unsigned field collect the $w$ digits of group $j$ at plane $a$ into a new unsigned field $`V_{ja}`$. These are the ordinary bits of each two's-complement integer, arranged in the original order of source digit significance. Form also $`W_{ja}`$ by XOR of this plane with plane zero. For each term apply the same two-square rule to **four** new unsigned terms per $j,a$. Use the factor $`2^a`$ with negative sign at the top plane and positive sign elsewhere in addition to the original weight. Two terms use $`V_{ja}`$ and two use $`W_{ja}`$, the latter two with opposite signs to one another. The second pair cancels in the reading. The first pair gives twice the original term upon summation by the integer representation. The total designated reading is $4P$.

Add one disjoint square on four filler labels per group with edge changes
```math
                 t_j\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
```
Its row sums and all designated readings vanish. Use the same tight center with weight $`2^{2w+R^3}`$ at size $R$. On each of these four edges the low two digits have value two at the default marker and change to one and three in either order at the other two markers. Higher digits stay fixed. Consequently the average of the two altered arrays decodes to the default and its raw low digit is one instead of zero. This is the movement in (9).

The number of changing inner edges is $`64Tb\ell+4b\le R`$, also the number of labels used by those squares. There is room for both signs of each variable, markers and the neutral fillers as in the cited construction. All additional shifts of blocks are $`O(\log R)`$ and the perturbation sizes stay at most $`2^w`$ times a polynomial in $R$. Thus they fit below the center, which fits the registered width at $R$. The positive center, strict positivity on all other cuts, and absorption by the tight kernel follow from the [same determinant bound](../../reports/2027-01-02-matching.md#the-tight-cuts-and-the-kernel) at `04b9610cfb05ceb03bec7b2130abf69ba5695325`. Explicitly, for a genuine source use the padded masks with coefficients multiplied by $4r(r-1)$. After subtraction the perturbation has zero section readings, and a replaced basis minor bounds the correction coefficients by $`\binom{3R}2!\,2^w`$ times a polynomial in $R$, below the chosen center. The reverse implication is the [hit-count rigidity proof](../../reports/2027-01-02-matching.md#independent-physical-edges) applied after dividing by four. A negative entry is seen with one control, and the no-control readings are the homogeneous cut losses times $4r(r-1)$. Zero, all cancellations, true mixtures and the free region therefore retain their exact classes.

To make the loss polynomials distinct use the outer [fixed interaction construction](../cc-adversary-canonical/carrier.md#from-a-fixed-marginal-to-one-variable-slope-per-changing-edge) at `71c0c84046bcb3d3c9fac66ca824af5485d147f9`. In (18) use the resulting inner array $B$ and take $`\mathcal E`$ to be the changing edges just counted, with the **entire** inner first field as $`z_e=B_e`$. These fields have constant sum and constant vertex sums. The outer four-cycle calculation (19) only needs that sum, the size bound and $`|\mathcal E|\le R`$. In its two square blocks per edge use cap $`2^{W_R}-1`$ at inner width $`W_R`$. The earlier restriction on the width of the *source* of the inner construction is not required of the output of that construction. The outer center at $S$ dominates $`2^{W_R}`$ times every required polynomial as in (20). The outer realization repeats or complements each varying raw digit eight times, has constant vertex sums and is affine in **decoded** inner entries as well. Thus it preserves the averaging identity of the marker squares. The section slopes determine all changing entries of $B$, which determine every plane and marker, hence every source digit. Its consistent settings with both new controls zero give the inner comparisons with one common positive factor. The reverse pair argument of (18) still applies. Original comparisons therefore keep a common winner, ties and strict losses even at signed names and boundary values. The normalizing masses are fixed on the images.

All counts for the centers can be generated from patterns of at most three labels and binomial coefficients as in the cited constructions. The signs, shifts, complements and two possible output strings per moving input bit can be generated in polynomial bit work in $r,b$ with polynomial bit length, charging the whole larger grid. A moving share is a function of just **one** source bit per position. Even when it carries across several planes each output digit on a fixed exterior is a constant, a literal or its complement. No source mixture is needed for the generation. The price and sampling implications allow arbitrary real factors.

## Every comparison between different exteriors

For each source position $i$ and plane $a$ consider the $2b$ bits consisting of that plane and the XOR plane for each group. The parity of these $2b$ bits equals the source bit, since the two in a group have parity the low bit of $`s_{ji}`$. On a pair of images the mismatch count $L$ of those $2b$ bits therefore has parity exactly the original mismatch. For an embedding with fixed exterior changing the source digit changes one share by one. Its low bit toggles, so in **every** plane exactly one of the two bits in that group changes.

Each of the two bits per group and plane occurs $16m$ times inside and $128m$ times after the outer step, counting complements. This proves the exact scaling by $c$ on each embedded table and the lower bound for (6). For all cross pairs pay
```math
          L-(L\bmod 2)
```
with $O(b)$ nonnegative products as in [the parity identity](../cc-adversary-canonical/parity.md#a-single-random-partition). Charge two at a mismatch when the earlier parity bits of the two words differ. There are two orientations for each of the two tests and each joint event is a rectangle. Summing and scaling pays $`\widehat H-cH`$ after adding $O(b)$ ordinary bit products for the marker digits with their repetitions. Pull back **one** payment of $H-a$ along the source recovery map and multiply by $c$. This proves (6). All new products have small integer coefficients. No replication of the old factors by the number of exteriors or groups occurs.

## Checks and evidence

[Shared.lean](Shared.lean) checks the two parity facts, residual substitution and offset update, box ratio estimate, averaging step, two-digit behavior and the simultaneous lifted-coordinate identity and sign. Strict Lean uses only `propext`, `Classical.choice` and `Quot.sound`. [shared.py](shared.py) checks 12,288 substitutions, 21,316 plane-pair comparisons including 792 consecutive cases, 1,024 signed term evaluations and 343 slack recombinations. These are small exact calculations. The physical proof, general coverage argument and application of the earlier criterion are by hand. Use [the pinned commands](../cc-adversary-canonical/parity.md#provenance-and-checks) in this ticket directory with the new file names.

The prior [spanner theorem](https://arxiv.org/pdf/2310.00175#page=7) and [cone approximation](https://www2.isye.gatech.edu/~nemirovs/Mor-LorentzAppr_2001.pdf#page=3) enter through (32)–(34) of the earlier criterion only. I checked the spanner lead, program and cumulative searches for translated and simultaneous affine slices, and citation and reference leads for `2310.00175`, `1312.6214` and the cone approximation DOI. The [snapshot limitations](../cc-adversary-canonical/parity.md#provenance-and-checks) and incomplete reference lists apply. The contribution proposed here is the common-column comparison (6)–(9) and the physical layouts giving it. Priority and independent verification remain open.
