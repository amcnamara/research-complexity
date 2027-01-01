# Three requirements on one facet near one point

**Supervisor result · convolution-dec31 · 1 January 2027.** The positive and negative requirements cannot be assigned to disjoint sets of exceptional facets. Even near one prescribed low-rank point, most of a product family of actual target facets force all three requirements on one table of witnesses. This includes the rank of negative rows on the differences of the chosen witnesses themselves. The same conclusion holds against exponentially many alternative tables with a sufficiently small exponent. The unrestricted order remains open.

This is a hand deduction for [faces, slack and transfer](../../../../../OBLIGATIONS.md) using published main `b06dbf1d402c0817d773292ae297a2c8bd2871e0`. The [hour-one decision](2027-01-01-013431-hour-01.md) identifies the missing simultaneous test. The [one-plane comparison](2027-01-01-common-rows.md) concerns a different family.

## Quantifiers

Let $`C_n`$ be the binary moment hull in $`D=n(n+1)/2`$ coordinates. Prescribe a point $`z`$ such that

```math
  (\mathrm{rank}\,M(z)-1)\log_2(n+1)\le n/2 ,
```

where $`M(z)`$ averages $`(1,x)(1,x)^\mathsf{T}`$ on its binary words. Its entries are the constant one, the singles and the pair coordinates fixed by $`z`$. This includes every vertex and every point on an edge for large $`n`$. Fix $`p>2`$. Before choosing lifts, take a family of distinct facets through $`z`$ indexed by three independent alphabets $`(\pi,A,c)`$ below. Its log size is $`\Omega(D\log D)`$. Use one exact $`R=C_n+Q`$ for **all** real objectives, signs and ties, free equations, real coefficients, compact images and possibly unbounded fibers. Both inequality counts $`b`$ for the positive lift and $`a`$ for the negative lift are at most $`n^p`$. Everything may be redesigned.

For each facet $`f`$ in the family fix an outward normal and choose **any** negative lift point $`y_f`$ mapping to a maximizer $`q_f`$ at that normal. Let $`Y`$ be the finite list of these witnesses, allowing arbitrary additional feasible points. Write $`V`$ for their images. For the fixed target columns $`X`$ specified below choose one positive preimage $`u(x,q)`$ above $`x+q`$ for every $`(x,q)\in X\times V`$. The choices are arbitrary and simultaneous. In particular no optimizer has to be a vertex.

* $`G`$ is the span of within-slice differences $`u(x,q)-u(x',q)`$ intersected with the kernel of the positive output's linear part.
* $`W\subseteq G`$ is spanned by four-corner differences of the same table using just the second block columns $`X_2`$ below and all of $`V`$.
* $`L`$ is the span of $`y-y'`$ for $`y,y'\in Y`$. This last space includes visible variation. A rank on any of these spaces means the dimension of the span of the indicated **original** linear slack parts after restriction.

At each facet take any nonnegative supporting certificate on the positive side, with support $`I`$. On the negative side take the support $`J`$ of **any** nonnegative supporting certificate. Alternatively take any list $`J`$ whose tight face meets $`Y`$ and maps wholly into the maximizing face at this normal. These alternatives allow arbitrary lengths, including redundant rows. Certificates give the support deficit modulo free equations and exist by polyhedral duality with finite attained support. Their strictly positive multipliers select a tight face with the required property.

There are separate exceptional fractions at most $`2^{-\Omega_p(D\log D)}`$ of $`\pi`$, $`2^{-\Omega_p(n)}`$ of $`A`$ and $`2^{-\Omega_p(D/\log\log n)}`$ of $`c`$. Throughout the **Cartesian product of the complements**, every choice above has

```math
 \mathrm{rank}_G I=\Omega_p(D),\qquad
 \mathrm{rank}_W I=\Omega_p(n/\log n),\qquad
 \mathrm{rank}_L J=\Omega_p\left(\frac{D}{\log n\,\log\log n}\right). \qquad (1)
```

At $`a+b\le C D\log D`$ with $`C`$ fixed the first and third bounds improve to $`\Omega_C(D\log D)`$ and $`\Omega_C(D/(\log\log n)^2)`$ respectively. The exceptional sets can depend on the table. Taking their unions over at most $`2^{\delta_p n}`$ arbitrary tables, even on different redesigns, preserves exponentially small fractions for sufficiently small $`\delta_p>0`$. Thus even a choice of which of the three ranks to keep small, made separately at each facet and after selecting among these tables, must fail on the retained product.

## Why these are facets

Use [TRANSLATE's reduction at a point](../tickets/cv-translate/local.md#returning-the-tests-to-the-original-ambient-space), `632ba75c`. After complementing bits it supplies a face projecting onto $`C_s`$ with $`s\ge n/2`$, an affine section by padding, and the chosen point mapping to zero. Briefly, the supporting words span $`m=\mathrm{rank}\,M(z)-1`$ dimensions after one word becomes zero. A maximal collection of bit columns on a basis with distinct subset sums has size $`j\le m\log_2(n+1)`$. Every remaining bit agrees on the span with a signed sum of these columns. For residuals $`l_i`$ subtracting those sums, the zero face of $`\sum_i l_i(l_i-1)`$ makes the integral residuals binary. Their singles and products are affine readings, and setting the selected bits to zero supplies the section.

In the residual hull make three blocks, spending at most $`\lfloor s/3\rfloor`$ bits apiece. **Identify just one bit** across all blocks. Call it $`w`$. Private bits in different blocks may never be on together. In each block both the empty word and the singleton $`e_w`$ are legal. Each slack below vanishes at zero and equals one at $`e_w`$.

1. Use [MICRO's sparse permutation face](../tickets/cv-target-rows/facets.md#where-the-extra-equalities-come-from), `ae2c9246`, with linearly many payload and selector bits. Freeze the first ordinary order, take $`w`$ to be its second payload bit, and complement its first ordinary selector so the empty word is in this mode. Keep all orders $`\pi`$ in the other ordinary modes, so there are $`N=(m_1!)^{t_1-1}`$ choices for payload size $`m_1`$ and selector count $`t_1`$, both $`\Theta(n)`$. Divide the prefix slack (2) there by two. It is one on the indicated singleton. Facetness uses the six legal auxiliary orders of every first triple, which force one common coefficient on payload pairs.
2. Keep a free cube of bits $`w,v_1,\ldots,v_k`$ in moment coordinates with $`k=\Theta(n)`$ divisible by three. For $`A\subseteq[k]`$ of size $`k/3`$ put $`l=\sum_{i\in A}v_i-w`$ and take $`l(l-1)/2`$. Complementing $`w`$ shows the two tight levels have weights one and two on the counted bits. A quadratic vanishing on them is proportional to this slack. Evaluating singletons fixes each linear coefficient as minus the constant, then doubletons fix each pair coefficient as the constant. For a free outside bit its linear coefficient as a function of the counted bits vanishes on both levels and hence vanishes identically. The outside pair coefficients vanish too. Thus this is a facet. Use the columns with $`w=1`$ as $`X_2`$, indexed by the support $`B`$ of $`v`$.
3. Use [TRANSLATE's anchored face](../tickets/cv-translate/anchors.md#making-the-local-rows-visible-at-facets), `616598ac`, with the first selector as $`w`$. The slack (14) there has the required normalization. The three nonempty anchor states at each selector fix its scale. Vary its full array $`c`$ of independent stable-set facet choices. Use the size substitution there with the block budget, raising the fixed polynomial exponent if needed since this budget is $`\Theta(n)`$.

The forbidden private cross products and the three exposing penalties are nonnegative and sum to an affine reading on the moment hull. Set unused bits to zero. Their common zero face consists of the three padded sets of words, since each other block sees just zero or $`e_w`$. Call this face $`F`$ and its columns $`X`$, identified also with their images in the affine section of $`C_n`$. Sum the three normalized slacks and subtract $`2w`$. On each component the other two slacks equal $`w`$, so the sum after subtraction restricts to that component's slack. An affine reading vanishing on all ties must restrict to a scalar multiple on each component. Its value at $`e_w`$ makes all three scalars equal. The columns span $`F`$, so the zero set has codimension one. The component facets recover all three labels.

Extend each such facet to one of $`C_s`$ cutting $`F`$ in that facet. Pull it back to the residual face in $`C_n`$ and take an ambient facet containing the pullback but missing part of the section. Both choices exist by intersecting all containing facets. On the section the latter intersection with the chosen ambient facet is the specified facet of $`C_s`$ by maximality. Thus the final slack on $`X`$ is a positive multiple of the glued slack. These are distinct genuine facets through $`z`$. The pullback itself need not be a facet. Only the existence of these tests is used.

## Charging the same tests

Write $`B(h,j)=\sum_{i=0}^{\min(h,j)}\binom hi`$. Keep the table fixed.

**Positive rows.** Apply the argument of [MICRO (5)–(7)](../tickets/cv-target-rows/rows.md), `ff430f95`, to this different face. For clarity, the cone of nonnegative multipliers annihilating the rows' restrictions to $`G`$ means $`\{v\ge0:\sum_i v_i M_i|_G=0\}`$ for positive slack parts $`M_i`$. A supporting multiplier belongs to it. Decompose into normalized extreme rays by slicing at coordinate sum one. Every ray used is supported inside $`I`$. A ray is unique on its support and the support size is one more than the restricted rank, since a second independent dependence would permit a two-sided perturbation.

Each ray gives a nonnegative array on the table with zero four-corner differences. It splits as $`g(x)+h(q)`$ with both functions nonnegative and $`\min g=0`$ by subtracting each slice minimum. On $`G`$ the annihilation of affine dependencies makes $`g`$ affine on $`X`$. At the chosen $`q_f`$ all these arrays vanish on all target ties, so $`h(q_f)=0`$. Some ray has $`g`$ nonzero. Every such ray has $`g`$ proportional to the glued slack by facetness. It determines **all** labels, so at most $`B(b,K)`$ values of $`\pi`$ admit even one such ray of rank below $`K`$ in any certificate.

Decompose any such contributing ray again on $`W`$ and split its terms on $`X_2\times V`$. The nonnegative column profiles now need not be affine. They vanish on intersections $`|A\cap B|=1,2`$, and together pay for every disjoint entry. A profile determines a rectangle of columns where it is positive and rows $`A`$ where it vanishes at all one-hit and two-hit columns. By the [Kaibel–Weltge v6 valid-set estimate](https://arxiv.org/pdf/1307.3543v6#page=3), each covers at most $`2^k`$ disjoint pairs. At most $`B(b,l)`$ rays have rank below $`l`$. Each row needs $`2^{2k/3}`$ disjoint entries, so at most $`2^{k/3}B(b,l)`$ values of $`A`$ can pay entirely this way, even allowing any $`\pi,c`$. Outside the exclusions every contributing first ray has a second ray of rank at least $`l`$ inside it. This argument uses only a common list meeting the tested faces, so arbitrary feasible witnesses above work.

**Negative rows.** For each fixed $`q\in Q`$ the fraction of $`c`$ for which $`q`$ wins at **some** triple using $`c`$ is at most $`2^{-H}`$, with $`H=\Omega_p(D/\log\log n)`$. Indeed the proof of [the anchor estimate (12)–(15)](../tickets/cv-translate/anchors.md) applies unchanged on the third block. At one slot choose a witnessing triple per slot value. At that same $`q`$, the slot's columns plus $`q`$ have positive preimages common to all those rows. The slack table is the slot matrix up to positive row scalings, so its nonnegative rank is at most $`b`$. The sparse alphabet bound (13) there applies to each slot. Multiply the fractions, using containment in the product of projections. The size input is [Göös–Jain–Watson v1, Theorem 1](https://arxiv.org/pdf/1604.07062v1#page=3) with the [all-size accounting](../tickets/cv-translate/anchors.md#sizes-and-external-inputs). No factor-one preprint premise is used.

If $`\mathrm{rank}_L J\lt r`$, take a basis of the restricted rows in $`J`$, naming at most $`r-1`$ indices. Since the full list is tight at some point of $`Y`$, the basis recovers its zero set on $`Y`$ by subtraction there. Pick one point of $`Y`$ tight on that basis, once for the basis, independent of the triple. Its image wins on **every** facet assigned the same basis, even if the original lists differ. Thus the fraction of exceptional $`c`$ is at most $`B(a,r-1)2^{-H}`$. This compression needs no bound on the dimension or recession space of the whole lift.

The substitutions follow from $`B(h,j)\le(1+h)^j`$ and $`B(h,j)\le(\mathrm e h/j)^j`$ for $`1\le j\le h`$ (increase the budget first if needed). Choose small fixed multiples of the three desired bounds for $`K,l,r`$. Then $`\log_2 B(b,K)\le(\log_2 N)/2`$, $`\log_2 B(a,r-1)\le H/2`$, and $`2^{k/3}B(b,l)/\binom{k}{k/3}`$ is exponentially small by $`\binom{k}{k/3}\ge 2^{k(\log_2 3-2/3)}/(k+1)`$. At counting cost the log ratio of the negative budget to $`D/(\log\log n)^2`$ is $`O(\log\log n)`$, giving the stated third bound.

## What still fails

Any local membership rule near $`z`$ must lose some feasible label at each sufficiently close facet exit by [the facet criterion](../tickets/cv-translate/exits.md). Choose one such label and one witness in it per facet before forming the table. For a facet containing the point, approach the point within the relative interior of the facet before taking a sufficiently small outward step. Thus the third rank bound applies to those labels on this very list. Even after discarding the exceptional triples, covering the retained $`c`$ needs at least $`2^{H-1}`$ different labels by the single-point bound. No single certificate or list is being prescribed. Multiplying counts from unrelated price tests would not imply (1).

The [cheap join](../tickets/cv-target-rows/control.md) allows zero mixed rank, and on the [odd-component control](../tickets/cv-active-control/active.md) large mixed rank can be compulsory despite polynomial cost under the cited premises. They test different parts of (1). The [common-index argument](../tickets/cv-target-rows/sharing.md) separately forces reuse across many edges. None of these statements bounds how many tests the same physical rows can serve in a general redesign. The ranks in (1) cannot be summed across facets.

[CommonFacet.lean](CommonFacet.lean) checks agreement of the component scales, the witness implication and the count after projection to the third alphabet given their hypotheses. [The exact control](common_facet.py) checks 36 different ties on 90 displayed words with augmented rank 51. Each loses one rank. With the distinguished bits separated the 92 words have rank 53 and each tie loses three ranks. The component checks cover only these finite configurations or the stated conditional implications. The geometry, external inputs and asymptotic argument have no independent review here. Priority is open.

Replay from the repository root with Lean 4.19.0 and the adjacent mathlib used by the tickets.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/common_facet.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/CommonFacet.lean")
```
