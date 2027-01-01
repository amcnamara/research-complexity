# A subexponential payment on the entire centered body

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author theorem, 1 January 2027.** Use the [actual mixtures, fixed known zero winner and centered addition](radial.md#domain-and-premises), with the stated V4 input only on its supplied zero-function comparisons. At $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$, for $`1\le s\le k-2`$ put

```math
   h_*=\left\lceil\frac{k\log(d+2)}{s+1}\right\rceil .
```

For the normalized and joint prices of [equation (2)](radial.md#equality-of-orders) on this very $L$,

```math
      D\le J\le k^{O(s+h_*)},\qquad
      J\le \exp\!\left(O\big(\sqrt r\,\log^{3/2}(r+2)\big)\right).     \qquad (49)
```

The latter uses $`s=\min(k-2,\lceil\sqrt{k\log(d+2)}\rceil)`$. There is **one** dilation, with all words, ties and losing vertices in one factorization. No initial joint table or noncentral section is assumed. Polynomial width remains open.

The [section transfer](section.md) at `0d1ca1bc6` recovers an absolute reading from differences by an extra equation. A list of these equations can have exponential cost. Here **integer bounds on the missing scalar** take their place. They concern the existence of short trace witnesses on a restricted family of words. They need not be sharp for the word inequalities. There is no choice of a minimizing word in the proof.

## 1. The contact test and the digits

Use the homogeneous [contact criterion](../om-dual-losers/contact.md#1-an-exact-contact-condition) as in [the section argument](section.md#returning-from-differences). It suffices to lift a cone in the epigraph $`t\ge h_L(y)`$, containing the graph of the actual rows and having only nonnegative direct losses at its graph contacts. Indeed finite generators give one sufficiently large common dilation and the lifted slacks pay all columns by cone duality. Auxiliary cone variables are not additional price rows.

Split by a least coordinate $j$, imposing $`0\le y_j\le y_l`$ for every pair position $l$. Put $`z_0=I_0 A_j y`$ using the comparison already present in [the centered addition (3)](../om-kernel-boundary/center.md#a-fixed-comparison-on-differences). Write $E$ for the map dropping padding and inserting zero at $j$. Thus

```math
                y=Ez_0+y_j e .
```

At epigraph equality the [retained signal values are forced](../om-dual-losers/refit.md#4-one-polynomial-refit-with-all-words-and-actual-losses). At $`z_0\ne0`$ the supplied comparison premise gives a copy with positive scales through its last step and terminal zero residual. With $`P_i=\prod_{\ell\le i}q_\ell`$, $`P_0=1`$,

```math
    R_0=z_0,\quad a_i=\|R_{i-1}\|_\infty,\quad R_i=q_i R_{i-1}-a_i v_i,\quad
    q_i\ge1,\qquad C a_{i+1}\le a_i .                               \qquad (50)
```

The integer data have polynomially many represented bits at their own scales. We need the same [endpoint identity](../om-dual-losers/dimension.md#4-one-polyhedral-lift-including-inexact-copies) whenever those bits take endpoints, even if the copy fails later. We use only the [external premise of the centered proof](../om-kernel-boundary/center.md#a-basis-on-this-chamber), with $`H=n^4`$ and $`C=16H_0+2\gt2H`$.

Nonnegative pair entries suffice for the other modes. For mode $01$ fix the **cardinality** of the selected labels. Its integral word coefficients $`b_x`$ represent $`r(r-1)G_x`$, with $`\|b_x\|_1\le H`$. Here $`B=b_x^\top e\gt0`$ is common to this cardinality by symmetry and the uniform row. Include separate systems for all $k+1$ cardinalities. For analysis of one such word put

```math
                       t_{xi}=-b_x^\top E v_i\in\mathbb Z.
```

Choose a power of two $Q$ with $`Q-1\gt |t_{xi}|`$ for every represented digit and word. Its bit length is polynomial from the a priori digit bounds. Neither these word pairings nor their list is required in the lift.

## 2. A capped trace condition

At a fixed binary prefix through $i$ let $`\sigma_\ell\in[-Q,Q-1]\cap\mathbb Z`$ be the earlier bounds for $`\ell\lt i`$. For an integer cap $m$ and fixed $`0\lt\eta\lt1`$, the admissible array for a trace witness is now $`Y\ge0`$ of the following form.

```math
 \begin{aligned}
 z&=v_i+\sum_{\ell\lt i}\lambda_\ell v_\ell+\epsilon,
     &\lambda_\ell&\ge0,\quad \|\epsilon\|_\infty\le u\le1/C,\\[0pt]
 Y&=Ez+\frac{\theta+\sum_{\ell\lt i}\lambda_\ell\sigma_\ell}{B}\,e,
     &\theta+H u&\le m+1-\eta .
 \end{aligned}                                                       \qquad (51)
```

Use the [nested trace bit at depth](../om-switch-outer/trace.md#4-nested-word-families) $`h_*`$ of SWITCH `d1ce277fa2acc517dd8cf9d358d5faa4d649c3df`, replacing **only** its admissible arrays by (51). Call the root bit $`I_i(m)`$. Use all mode $01$ words in that root even when the fixed $B$ is from just one size. The following are its two needed properties.

1. If $`I_i(m)=1`$, every mode $01$ word has some array (51) on which its loss is nonnegative. The arrays may differ.
2. If (51) admits one positive multiple of an actual mixture, then $`I_i(m)=1`$.

To see this, at a leaf with mandatory $U$ and optional $D'$ use (51) and [the short trace constraints (5)](../om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words). These test for nonnegative masses on traces in $D'$ of size at most $s$ with total at most the loss on $U$, singletons covering the incident frequencies less their pairs to $U$, and pairs bounded by the corresponding entries of $Y$. Expanding the direct integer loss on the traces gives property 1 for that interval. At a positive multiple of a mixture use the scaled masses of the masks missing $U$ whenever their optional traces are short. At positive depth the same $k$ rounds delete labels whose mandatory child accepts, followed by a leaf on the stable set. A word following its first deleted label, or none, proves property 1 by induction. For property 2 keep a single decomposition on at most $d+1$ masks. At stability, among the masks missing $U$ with more than $s$ optional hits some label hits fraction at least $`(s+1)/k`$ if any such masks remain. Its mandatory child reduces that count by this fraction. The [depth induction](../om-switch-outer/trace.md#4-nested-word-families) applies since $`(d+1)(1-(s+1)/k)^{h_*}\lt1`$. See also the [trace checks](../om-switch-outer/cover.md).

For binary data this is a forced bit, including equality cases. At every leaf the two [polyhedral witnesses (6)](../om-switch-outer/trace.md#3-why-the-bit-has-a-small-polyhedral-description-at-contact) certify feasibility or its alternative. Coefficients in (51) are affine in bits, including those of the cap and earlier bounds. In particular $`\lambda_\ell\sigma_\ell`$ uses a bounded witness times bits after the finite witness bounds in that proof. Use the same bounds on all inputs at fixed size, taking them **after** the alternative. This gives a polyhedron of cost $`k^{O(s+h_*)}`$ with the same nested count, without a word list.

**The two numerical implications.** Suppose a word of the specified size satisfies $`t_{x\ell}=\sigma_\ell`$ at earlier steps. Property 1 gives

```math
  I_i(m)=1\quad\Longrightarrow\quad
  0\le b_x^\top Y=\theta-t_{xi}+b_x^\top E\epsilon
                         \le m+1-\eta-t_{xi}
  \quad\Longrightarrow\quad t_{xi}\le m .                            \qquad (52)
```

For the converse kind of estimate use a true row $y$ and an endpoint prefix satisfying (50) with $`a_i\gt0`$. For fixed earlier integers let $`p_0=B y_j`$, $`p_\ell=q_\ell p_{\ell-1}-a_\ell\sigma_\ell`$ for $`\ell\lt i`$. In (51) take

```math
   z=P_i z_0/a_i,\quad
   \lambda_\ell=(P_i/P_\ell)a_\ell/a_i,\quad
   \epsilon=R_i/a_i,\quad u=a_{i+1}/a_i,\quad
   \theta=q_i p_{i-1}/a_i .
```

Unrolling gives $`Y=(P_i/a_i)y`$. Thus property 2 gives

```math
        q_i p_{i-1}/a_i+H a_{i+1}/a_i\le m+1-\eta
                    \quad\Longrightarrow\quad I_i(m)=1 .              \qquad (53)
```

The charge $`H u`$ in (51) handles rounding in (52) while allowing a small negative intermediate remainder in (53).

## 3. Adjacent bounds with polynomially many bits

Use the finite vertices of all intersections of the actual price polytope with closed winning cells and the specified chart. Fix $`\eta\in(0,1)`$ smaller than every **positive** difference

```math
         m+1-q_i p_{i-1}/a_i-H a_{i+1}/a_i
```

in (53) on this list, over all relevant copies, cardinalities, live endpoint prefixes, caps and **all** earlier integer choices in the displayed range. These constitute a finite list independent of $`\eta`$, irrespective of its length. The empty list permits any such $`\eta`$. We charge real inequalities, with no bit bound on this constant.

Require the following two implications for the integer bound $`\sigma_i`$.

```math
  \sigma_i\lt Q-1\ \Longrightarrow\ I_i(\sigma_i)=1,\qquad
  \sigma_i\gt-Q\ \Longrightarrow\ I_i(\sigma_i-1)=0 .                  \qquad (54)
```

For clarity on the size of this requirement, let $`2^b=2Q`$ and write $`\sigma_i=-Q+\sum_{j=0}^{b-1}2^j d_j`$. Impose just $b$ copies of the preceding polyhedra with the equations

```math
            1-d_j= I_i\left(-Q+\sum_{\nu\gt j}2^\nu d_\nu+2^j-1\right),
                     \qquad 0\le j\lt b .
```

These equations admit and force binary digits at binary prefix data, by descending induction since only higher positions enter each input. If there is a zero bit, at the **least significant zero** the cap equals $`\sigma_i`$. If there is a one bit, at the **least significant one** the cap equals $`\sigma_i-1`$. This proves (54) without any further assumption on the bits as the cap varies. Earlier bounds are fixed by the same equations at their own prefixes. They are shared inputs, so the polynomial numbers of prefixes and bit positions multiply the size only polynomially. These relations concern trace feasibility on (51), not the location of any word.

There are two consequences.

* For a word still equal on all earlier digits, $`\sigma_i\ge t_{xi}`$ by (52), with the high extreme automatic. In particular $`\sigma_i=-Q`$ is impossible while such a word remains.
* On a true vertex with $`\sigma_i\gt-Q`$ and earlier remainders defined as in (53), we have

```math
            p_i=q_i p_{i-1}-a_i\sigma_i\ \ge\ -H a_{i+1}.             \qquad (55)
```

Indeed a strict failure would make (53) hold at $`m=\sigma_i-1`$ by our choice of $`\eta`$, contradicting (54). At termination the lower bound in (55) is exactly zero.

## 4. One homogeneous lift across scales

The use of actual remainders at unequal scales needs care. A later bit cannot directly multiply a variable of arbitrarily larger scale in a homogeneous linear lift. We give the bounds and the one-sided inequalities explicitly.

For each chart and cardinality include the retained comparison epigraph. In each copy use **all** prefixes. As in [the endpoint rescaling](section.md#forcing-the-requirements), write $u$ for an original represented bit at scale $`a_\ell`$. Use its nonnegative error variable $`e_u\le\min(u,a_\ell-u)`$. For a prefix through $i$ use variables $`c_{iu}`$ with

```math
 \begin{aligned}
 D_i^0 &=\sum_{\ell\le i}(Ca_{\ell+1}-a_\ell)_+,\\[0pt]
 0\le c_{iu}&\le a_i,\qquad c_{iu}\le u,\qquad
             a_i-c_{iu}\le a_\ell-u+D_i^0 .
 \end{aligned}
```

The positive parts here are the values already retained in $L$. At each native step $`\ell`$ include the unrelaxed [scaled validity flags](../om-dual-losers/conditional.md#4-imposing-the-test-in-one-cone), with $`F_\ell`$ the scaled flag of invalid data, in particular $`q_\ell\lt1`$. These use ordinary complement and conjunction bounds on endpoint bits. Set

```math
            D_i^*= D_i^0+\sum_{\ell\le i}\big(F_\ell+
                                 \sum_{u\text{ at }\ell} e_u\big).
```

This allowance is nondecreasing through the copy. At clean endpoints on a successful live sequence it vanishes in every preimage, and the rescaled bits equal their corresponding endpoints at scale $`a_i`$.

At prefix $i$ include fresh copies of the systems of sections 2–3 for all steps through $i$, **all homogenized at the same scale** $`a_i`$, with input bits $`c_{iu}`$. Thus when clean and live they force the identical earlier integer choices, irrespective of the scale. Let $`L_i`$ be the scaled disjunction flag of any $`\sigma_\ell=-Q`$ through $i$. Use one signed variable $`p_i`$ shared between successive prefixes, starting at $`p_0=B y_j`$. For a constant $M$ large enough as specified below, use a local copy $`r_i`$ and impose

```math
 \begin{aligned}
     -M a_i\le r_i\le M a_i,\qquad &r_i\le p_{i-1},\\[0pt]
        -H a_{i+1}\le p_i\le{}& q_i r_i-a_i\sigma_i+M' L_i .
 \end{aligned}                                                       \qquad (56)
```

Here $`M'\ge Q+H q_{\max}`$ for an upper bound on all valid represented $q$ values. The product $`a_i\sigma_i`$ is just a linear combination of scaled bits and $`a_i`$. For $`q_i r_i`$ use local bit products with the displayed interval, as in [the bounded products of the trace proof](../om-switch-outer/trace.md#3-why-the-bit-has-a-small-polyhedral-description-at-contact). For instance for a scaled bit $b$ and $`0\le z\le M a_i`$ the bounds $`0\le u'\le z,\ u'\le M b,\ u'\ge z-M(a_i-b)`$ force the product with the unscaled bit at either endpoint. Translate signed intervals first. **No product with the unbounded previous remainder is used.**

Allow error $`K D_i^*`$ on each inequality of these additional systems at $i$, including (56) and their product constraints, both ways on equations. The epigraph, original validity flags and rescalings defining the allowance remain unrelaxed. All constants are shared across the finitely many systems.

### Completeness at actual rows

At the finite vertices used in section 3 take true signals, maximal $`e_u`$, $`c_{iu}=\min(u,a_i)`$ and the smaller input on validity conjunctions. These choices satisfy the rescaling inequalities by telescoping. At $`D_i^*=0`$ and $`a_i\gt0`$ all earlier scales are positive and the represented bits are endpoints. Recurrence (50) holds through this step even for a copy with later failures. Thus (53)–(55) apply.

* Before the first low extreme, set $`r_i=p_{i-1}`$ and use equality in (55). Choose $`M\ge H`$ also large enough for all these finitely many $`|p_{i-1}|/a_i`$. There is no restriction on its precision.
* From the first low extreme onward at a live clean step, set $`r_i=\min(0,p_{i-1})`$ and $`p_i=0`$. We have $`r_i\ge-Ha_i`$ from the preceding lower inequality or the initial nonnegative value. Thus $`L_i=a_i`$ and the choice of $`M'`$ suffices.
* At a clean step with $`a_i=0`$ all local variables and $`p_i`$ can be zero. Indeed $`p_{i-1}\ge-Ha_i=0`$ and contraction gives $`a_{i+1}=0`$. No digit interpretation at zero scale is needed.
* At positive allowance take all additional local variables and $`p_i`$ zero, allowing the preceding value $`p_{i-1}`$ in (56). Every later prefix in that copy has positive allowance. Choose $K$ at least the largest positive violation divided by $`D_i^*`$ over these finitely many instances.

This proves simultaneous feasibility on the finite vertices. Interpolate **whole lifted preimages** on each closed cell to include all actual mixtures, even when positive scales or losing deficits tend to zero.

### Soundness at every graph contact

If $`z_0=0`$, then $`y=y_j e`$ is nonnegative on the words. Otherwise take any successful copy through its last live step. Its allowances vanish throughout. Fix a word of the specified size. Until and including the first unequal digit, or through termination if all agree, (52) and (54) give $`\sigma_i\ge t_{xi}\gt-Q`$. Hence $`L_i=0`$ throughout this part.

Put $`X_0=B y_j`$, $`X_i=q_i X_{i-1}-a_i t_{xi}`$. At all these steps

```math
        P_i b_x^\top y=X_i+b_x^\top E R_i,\qquad
        X_i\ge p_i+a_i(\sigma_i-t_{xi}) .                            \qquad (57)
```

The identity follows from (50), and the inequality follows inductively from $`r_i\le p_{i-1}\le X_{i-1}`$ and (56). At a strict digit the right side of the identity is at least $`a_i-2H a_{i+1}\gt0`$ by integrality and contraction. At termination with all digits equal, $`a_{i+1}=0`$ gives $`X_i\ge p_i\ge0`$ and the residual is zero. Thus every word has nonnegative reading at the contact.

The system costs $`k^{O(s+h_*)}`$ inequalities since only polynomially many indices and bit positions multiply the trace cost. Apply the contact test for each chart and combine by row restriction, using the original deficit functions to equalize the finitely many dilations. This proves (49).

## 5. Checks and scope

[Cap.lean](Cap.lean) proves (52) given the scalar witness signs, the finite-gap implication (55), cancellation of earlier bounds in the true representative, the one-sided step, the strict and terminal estimates and the low-extreme reset. All seven declarations passed Lean 4.19.0 at trust zero with warnings as errors. Axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. [The trace formal checks](../om-switch-outer/cover.md) concern the leaf and depth inputs before this substitution. [The independent trace review](../om-check-trace/review.md) is of the earlier SWITCH statement. Neither is a review of (49).

[cap.py](cap.py) uses the complete set of triples meeting four specified labels once or twice. The first layer gives weight one to every such mask. The second doubles the two-hit masks. Mix their unnormalized counts in ratio $`10^{80}:1`$ and normalize. Every pair occurs. For the displayed two-step residual data the two prescribed integers are $`4B,-12B`$. The first remainder is **negative**, $`p_1=-B a_2`$, and the last is zero. At $r=3$ the complementary word gives the same tight loss. Of the 512 mode $01$ words, 510 already give a strict first digit. Adding triples within the four labels at the small scale in the second fixture gives strict second-digit tests on both previously tight words. These verify scalar identities with prescribed data, without evaluating the external graph or the trace feasibility bits.

This is a hand proof of the full centered upper bound, conditional on the same retained comparison premise as before. It also gives polynomial width on any family for which the trace depth and cap on trace sizes in section 2 are both constant and the two properties there hold on the required representatives. The [interval obstruction](../om-switch-outer/families.md) at `0194cabe6` concerns the original leaf charges on a different system. It gives no lower bound for a fully redesigned dictionary here. The first unproved step toward polynomial width is a polynomial simultaneous payment for the remaining trace tests or another way of controlling the radial coordinate. Independent review and priority are open.
