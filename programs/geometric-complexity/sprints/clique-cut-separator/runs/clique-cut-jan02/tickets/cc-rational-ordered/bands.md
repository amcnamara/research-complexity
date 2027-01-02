# A short ordered list needs high approximate degree on genuine encodings

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method obstruction. We allow **arbitrary tie breaking, different support bits on duplicate encodings, and different continuous witnesses on every input**. No hidden allocation is prescribed. The lower bound measures the dependence of the support proposals on the actual binary input. Even the approximating polynomials only need to work at genuine points.

## Result

Use the [registered grid](../../../../MODEL.md#the-registered-test) and the [homogeneous support slots](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd`. Let $`b\ge2`$ be the integral singleton cutoff parameter, constant or polylogarithmic in $r$. Set

```math
 g=2b,\qquad t=\left\lfloor\frac{r-1}{g+1}\right\rfloor,\qquad
 w=dJ,\qquad B=\left\lceil\log_2(2g^2+1)\right\rceil .
```

Here $w$ is the field width in the model. For every sufficiently large $r$ there is a family of required encodings, **each with a full-support law**, with the following property. Use a list with $P$ positions, padding or ignoring unused proposals as necessary. If the lift is feasible on this family then either

* $`P\ge(7/5)^t`$, or
* some support membership bit has real polynomial approximate degree at error $`1/3`$ of at least
```math
 \Omega\left(\frac{\sqrt{w}}{b(\log(b+1))^{3/2}}\right)
```
on this family alone.

An approximant for a bit can use the entire input. There is no assumption that it stays bounded outside the displayed encodings, any condition on the degree of continuous witnesses, or a restriction on how the list is stored. The conclusion also holds for implicit lists admitting such membership readouts. A lift using a different representation with no list of support positions lies outside the claim.

For fixed $b$ the $`\Omega(\sqrt w)`$ degree scale for short lists is tight on this example. There is a polynomial-size, uniformly generated support lift covering the example. High approximate degree by itself is compatible with small circuits. In particular the theorem does not lower bound unrestricted separator size.

## A simultaneous requirement from one rare event

Give each of $t$ groups $`3g+1`$ distinct labels called $`x_j,y_j,c_j`$ for $`j\in\{0,\ldots,g-1\}`$ and a blank $f$, suppressing the group index. A group has two possible orientations $`\sigma_i\in\{+1,-1\}`$, specifying the identity or the cyclic shift by one on the $g$ indices. Write $`\pi_i`$ for that permutation.

* Inactive, the group contributes every $`c_j`$ and the blank.
* Active at index $j$, it contributes $`x_j`$, $`y_{\pi_i(j)}`$ and every $`c_k`$ except $`c_j`$.

Both use $`g+1`$ slots. Append one of two labels $`a,\bar a`$ and $`r-1-t(g+1)`$ fixed fillers. There are at most $`3r`$ labels. The remaining labels are unused for the moment. Consider three types of laws, also denoting their pair arrays by the same letters.

1. $Z$ takes all groups inactive and $`\bar a`$.
2. $`G_i`$ takes just group $i$ active at a uniform index and uses $`\bar a`$.
3. $Q$ takes all groups active at independent uniform indices and uses $a$.

Choose integers $`u_i\ge1`$ and $W$ with $`\sum_i u_i\lt W`$. Use the following clean law of total weight $W$,

```math
 Q+\sum_i(u_i-1)G_i+\left(W+t-1-\sum_i u_i\right)Z
 = WZ+H+\sum_i u_i(G_i-Z),\qquad
 H=Q-\sum_i G_i+(t-1)Z . \qquad (1)
```

All pair entries have denominator dividing $`g^2`$. The **signed** array $H$ is independent of the orientations. Within a group the only readings depending on its orientation cancel between $Q$ and $`G_i`$. All other readings use only individual group singleton means or products of those means. Also $`(G_i-Z)_e=0`$ unless one endpoint of $e$ lies in group $i$. The label $a$ occurs with clean probability $`1/W`$.

Scale (1) by $`M g^2`$, $`M=2^{16r}`$, and add the integer sum of pair indicators of every $r$-mask on the whole ground set. The latter has entry $`U=\binom{3r-2}{r-2}`$ and total mask mass $`\binom{3r}r`$. Its normalized mass $`\epsilon`$ satisfies $`\epsilon\le2^{-13r}(1-\epsilon)/W`$. This small positive addition ensures every mask has positive probability.

**Why one slot has to get every orientation right.** In a positive component use normalized singleton values $h$, pair readings $z$ and cut loss $F$. These obey all cut signs by [the small-cut implication](../cc-rational/support.md#a-local-certificate-from-small-cuts), even for a set larger than $`2b`$. Let $`S_i,T_i`$ be its supported indices on the $`x,y`$ labels of group $i$. For each group form the sum of the following nonnegative errors.

* Use $`|h_x+h_c-1|`$ on each complementary pair $`x_j,c_j`$ and $`y_{\pi_i(j)},c_j`$.
* Use $`|h_f+\sum_j h_{x_j}-1|`$.
* Include $`z_{af}`$.

Let $`\Delta`$ be the total over all groups. Each absolute deviation on a set $D$ is at most $`F(D)+z(E(D))`$. For the sets used here the clean law has exactly one hit, so both terms vanish. The clean pair $`af`$ also vanishes. Under the uniform addition each of these bounds is at most $`2r^2`$. Hence the component-mass mean of $`\Delta`$ is at most $`2r^2 t(2g+2)\epsilon`$. Component masses sum to one after normalization by the input mass. The total mass with $`\Delta\ge 1/(4b)`$ is less than $`(1-\epsilon)/W`$ eventually. Since $`h_a\le1`$, some positive component has $`h_a\ge1/b`$ and $`\Delta\lt1/(4b)`$.

In this one component the two entries of each matched pair have singleton values differing by at most $`\Delta`$. Thus $`T_i=\pi_i(S_i)`$ since every positive value is at least $`1/b`$. Also $`h_f\le1-h_a+z_{af}`$ by the two-label test. Consequently $`h_a-2\Delta\le\sum_j h_{x_j}\le1+\Delta`$, so $`1\le|S_i|\le b`$. No nonempty proper subset is invariant under the cyclic shift by one. The Boolean prediction “identity if $`S_i=T_i`$, shift otherwise” gives **all** $t$ answers on this slot. The choice of slot may depend arbitrarily on the input and the continuous allocation.

## Put independent choices into the signed fields

Set $`W=2^{\lfloor w/2\rfloor}`$, $`d_0=20r`$ and $`q=\lfloor(\lfloor w/3\rfloor-d_0)/B\rfloor`$. In group $i$ allow an arbitrary **nonempty** subset $`A_i`$ of the $q$ positions $`0,\ldots,q-1`$. Set

```math
 M u_i=\sum_{j\in A_i}2^{d_0+Bj}.
```

These are integral parameters satisfying (1) since $w$ grows more than linearly in $r$. For an edge $e$, the signed low portion is $`M g^2 H_e+U`$. Its absolute value is less than $`2^{d_0}`$ eventually. Put its positive and negative parts in the two low fields. The high contribution $`M g^2 WZ_e`$ fits in the positive field above the middle positions with no interference.

At most two groups touch $e$. Assign them in label order to the two fields, once per group, even if both endpoints lie in the same group. For a group $i$ put $`V_{ie}=g^2(G_i-Z)_e`$, an integer in $`[-g^2,g^2]`$. In the $B$ bits starting at $`d_0+Bj`$, put

```math
 g^2+\mathbf1_{j\in A_i}V_{ie}\quad\text{in the positive field},\qquad
 g^2-\mathbf1_{j\in A_k}V_{ke}\quad\text{in the negative field}
```

for the respective owners $`i,k`$, using just $`g^2`$ for an empty owner. Every digit fits and subtraction gives exactly the specified array. In particular there are no carries within a stored field, even when two groups vary at the same position.

**Crucial consequence.** Each individual input bit is constant or depends on just one group. In the latter case it is a constant plus $`\mathbf1_{j\in A_i}`$ times a function of $`\sigma_i`$. At the formal empty choice the orientation disappears. An empty choice is never required to give a valid point.

## A product bound using only genuine inputs

Let $`D=\lfloor\sqrt{q/1024}\rfloor`$. Use nodes $`1`$ and $`1024j^2`$ for $`1\le j\le D`$. Let $`\lambda_z`$ be their Lagrange coefficients for evaluation at zero. Thus $`\sum_z\lambda_z=1`$. The coefficient at one is positive. At a square node $`z=1024j^2`$,

```math
 |\lambda_z|=\frac1{1024j^2-1}\frac{2(D!)^2}{(D-j)!(D+j)!}
 \le\frac4{1024j^2}.
```

In particular the sum of absolute values away from one is at most $`1/128`$.

Independently for each group choose a fair sign $`\sigma_i`$, a size $z$ proportional to $`|\lambda_z|`$, and a uniform $z$-subset $`A_i`$ of the positions. Set $`\chi_i=\sigma_i\,\mathrm{sign}(\lambda_z)`$. Thus $`\mathbb E|\sigma_i-\chi_i|\le1/64`$. For any fixed other groups and polynomial of input-bit degree at most $D$, its expectation against $`\chi_i`$ is zero. Indeed for fixed sign, averaging a monomial in the selected positions gives $`\binom zu/\binom qu`$ on $u$ distinct positions. The average polynomial has degree at most $D$ in $z$. The signed weights evaluate this polynomial at zero up to a constant factor. There its value is independent of the sign, so the last average cancels. No estimate at a nongenuine input is needed.

Suppose $`p_i`$ are real polynomials in all input bits of degree at most $`D/2`$, bounded by one in absolute value on this family. For a subset $I$ of $k$ groups,

```math
 \left|\mathbb E\prod_{i\in I}\sigma_i p_i\right|\le (1/4)^k . \qquad (2)
```

Expand each $`\sigma_i`$ as $`\chi_i+(\sigma_i-\chi_i)`$. If fewer than $`k/2`$ error factors occur, every monomial of $`\prod_{i\in I}p_i`$ uses at most $D$ bits from some group carrying $`\chi_i`$, by the total degree bound. Its conditional expectation vanishes. For $`j\ge k/2`$ error factors, the expectation has magnitude at most $`(1/64)^j`$ by independence and boundedness, without expanding the polynomials. Summing at most $`2^k`$ terms gives (2).

Consequently $`\mathbb E\prod_{i=1}^t(1+\sigma_i p_i)\le(5/4)^t`$. The product is nonnegative and at least $`(7/4)^t`$ whenever every $`\sigma_i p_i\ge3/4`$. Thus the probability of this event is at most $`(5/7)^t`$. The predictors may each use every group.

## From membership bits to predictions

Suppose all membership bits of a given slot have real polynomial approximants of degree at most $`d_*`$ and error at most $`1/3`$ on the family. Map an approximate zero-or-one reading $v$ to $`(3v+1)/5`$. This lies in $`[0,1]`$ and assigning a bit with this probability of one agrees with the correct bit with probability at least $`3/5`$. Use an odd number $`u=O(\log(g+1))`$ of independent copies and take majority. The chance of error is at most $`(2\sqrt{6}/5)^u`$, by centering the binomial tail at half and bounding every losing term by its binomial coefficient times $`(6/25)^{u/2}`$. Choose $u$ to make this at most $`1/(16g)`$.

Take the expected sign of the equality test $`S_i=T_i`$ for the $`2g`$ independent amplified bits. This is a polynomial $`p_i`$ of degree at most $`2gu d_*`$, bounded by one. It is just the sum over possible readings of their product probabilities times the prescribed sign. This use of probabilities defines a deterministic polynomial. On every input where the slot needs to be right in all groups, each $`p_i`$ has $`\sigma_i p_i\ge 3/4`$, by a union bound over its $`2g`$ bits. If $`2gu d_*\le D/2`$, the slot can serve at most $`(5/7)^t`$ of the input distribution. A union bound over slots proves the result since $`q=\Theta(w/\log(g+1))`$. With exact polynomial readouts one may take $`u=1`$ and use the bits directly.

The same proof covers a selector among multiple lists just by counting all their slots. It does not constrain the precision used by the witnesses or the functions selecting among eligible slots.

## Tightness for this family

Read the orientation by comparing the decoded $`x_0y_0`$ and $`x_0y_1`$ entries of each group. One has only the uniform contribution, the other also gets the positive matched signal. Generate the support of $Z$, the $`tg`$ individual masks of the $`G_i`$, and a polynomial list for $Q$ by the [pairwise tuple construction](rounds.md#keeping-the-original-cutoff-through-multiple-rounds) at `d49d7e35a2d3fc947eae8ecf69289e83c9002a74` with $t$ uniform alphabets of size $g$. The tuple distribution is fixed before reading the orientations. The uniform addition uses a strength-two list of pure masks. These are $`O(k^2)`$ supports for $`k=3r`$. All are pure and (1) supplies the required weights. The standard [lift price](rounds.md#one-separator-for-the-stated-family) applies with polynomial gate generation and bit cost for the readout and polynomial total inequalities for constant $b$. This branch covers all encodings of the constructed arrays by decoding the fields first. It never needs to identify the chosen subsets of positions.

On the particular **displayed** encodings, a single support bit is constant or depends on one orientation. In the positive field for $`x_0y_0`$, the middle digits are $`g^2`$ except that at identity and a selected position the digit is $`g^2+g`$. A bit where these two digits differ, complemented if needed, gives a literal at each position. Their disjunction is the identity indicator. For completeness, if $x$ is the sum of these literals, a polynomial approximating the disjunction is

```math
 1-\frac{T_j(1+2(1-x)/(q-1))}{T_j(1+2/(q-1))},\qquad
 j=\lceil 4\sqrt q\rceil ,
```

where $`T_j`$ is the Chebyshev polynomial. The value is zero at zero and the absolute error for $`1\le x\le q`$ is at most $`1/3`$. Indeed $`T_j`$ is bounded by one on $`[-1,1]`$. At $`1+2/(q-1)`$ it is the hyperbolic cosine of $`j\log((\sqrt q+1)/(\sqrt q-1))`$, which exceeds three. This concerns the degree of approximants only. The actual test uses exact comparisons. No low-degree upper bound on every duplicate encoding is asserted.

## Prior methods and verification

The [earlier bit test](../cc-rational/digits.md) at `e164d7cda9791564bddd32837af59085c47966dd` forces a dependency on almost all columns for *loss values invariant under duplicate encodings*. Here it is the **membership bits** that require high approximate degree. The location of the difficult input and the strong single-slot consequence come from the rare common event, the one-hit constraints and the independent uses of the two fields.

For the polynomial ingredients compare [Špalek, Lemmas 4–5 and the square nodes](https://arxiv.org/pdf/0803.4516#page=3) and [Sherstov, Section 5.2, Theorem 5.6](https://www.cs.ucla.edu/~sherstov/pdf/qsdpt.pdf#page=36) on direct products for polynomial approximation of partial functions. Our signed measure and tensor estimate are elementary instances of the dual polynomial method. The proof derives all constants locally and uses neither theorem as a premise.

Run `python3 -B bands.py`. The [finite checks](bands.py) exercise 103,488 signed pair cells including positions occupied by both groups, 120 vanishing binomial moments, and 3,359 proper support sets separated by the shift. The small test uses a shorter illustrative field with explicit headroom. [Bands.lean](Bands.lean) proves the tensor remainder bound after vanishing of low error terms, and the simultaneous prediction bound from the product correlations and pointwise success implication. Both declarations at Lean 4.19.0 report only `propext`, `Classical.choice` and `Quot.sound`. The grid, concentration on one good slot, interpolation, conditional vanishing and costs are hand proofs. Priority and independent verification remain open.
