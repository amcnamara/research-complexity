# How much of a tied cube must the added body contain in its directions?

DENSE · author proof for the [mixture model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. All perturbations below are convex combinations of the original masks. Only the fixed zero winner and the words of type $`(s,t)=(0,1)`$ are needed. Write $b$ for a common nonnegative width for all mixtures, all words and all vertices of one polytope $Q$. The following loss allowance uses binary logarithms except at the indicated base.

```math
 l=1+\lfloor\log_{3/2} b\rfloor,\quad d=l+1,\quad
 L=32d\lceil\log_2(2d)\rceil,\qquad e(u)=5uL .
```

## Full subset cube lemma

Use all subsets $J$ of $`u\ge1`$ positions as rows, including their whole mixture simplex. The target losses on words $Y$ are a common positive multiple of $`g(|J\cap Y|)`$, with $`g(j)=1-j+\binom j2`$. Give a finite list of points quadratic price readings on these subsets. At a mixture take the maximum reading minus each point's reading as its deficit. If the sum of losses and deficits has width $b$, the span of differences of these quadratic readings has **codimension at most** $e(u)$ in the space of multilinear quadratics, including constant and linear terms.

We give a direct one-space proof to avoid any simultaneous selection premise. It uses the pivot idea from [GEOMETRY](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/selection.md) at `fbddb384f005e8feefaa83611ad14cb7a2d0e64c` and the tight-mask idea from [mixed faces](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-mixed-faces.md) at `a15027aa27475cf4b7aa00504922400ba2805579`. The extra logarithm in $L$ lets us dispense with sparse incidence systems.

Suppose the codimension exceeds $e(u)$. Since the ambient dimension is $`1+u+\binom u2`$, there is room for a pin equal to one and $l$ pairs of complementary bits. Keep all $`2^l`$ words on these bits. Assign each remaining position independently as zero with probability $1/2$, or with probability $`1/(2d)`$ each as one or a copy of one of the $l$ positive bits. Represent these functions by vectors $`X_i\in\{0,e_0,\ldots,e_l\}`$, where $`e_0`$ means one.

Call a mask tight if it has one or two hits on every selected word. For a quadratic vanishing on the tight masks, write

```math
 f(J)=c-\sum_{i\in J}a_i+\sum_{\{i,j\}\subseteq J} B_{ij},\qquad
 B_{ii}=a_i .
```

The pin $p$ and its pairs give $`a_p=c`$ and $`B_{ip}=a_i`$. For any complementary pair, its mask and insertion of the pin show that its singles sum to $c$ and its internal pair entry is zero. Inserting a third position $i$ shows that the two rows of $B$ add to the vector of singles, also at the pair itself by the diagonal convention. A copy has the same row as its original because they share an opposite. Ones have the pin row. For a zero position $z$, tight triples with the pin show $`B_{zi}=0`$ off the pin and diagonal. Summing at a complementary pair then gives $`a_z=0`$. Thus on all random positions

```math
 B_{ij}=S(X_i,X_j)
```

for the symmetric bilinear form $S$ read on the pin and positive positions. If $S=0$ then $f=0$.

### One choice works for the entire difference space

Keep equations in the annihilator of the difference space supported only on pairs of random positions. Removing constants, singles and pairs involving reserved positions costs at most $`1+u+(2l+1)u\le uL`$ dimensions. Put the remaining equations in echelon form with distinct **last** nonzero pairs in lexicographic order $`(i,j),\ i\gt j`$. More than $2uL$ pivots ensure at least $L$ first indices with at least $L$ pivots each, by counting inside and outside the rich indices. Retain $L$ such rows of $L$ pivots. At first index $i$ these equations on $S$ have form

```math
 S(X_i,Y_j)+A_j(S)=0,\qquad
 Y_j=X_j+\sum_{h\lt j} c_{jh} X_h ,
```

where all $A_j$ use draws before $i$. For each row, the $Y_j$ span the $d$-space except with probability at most $`d\exp(-L/(2d))`$. Indeed, given the draws before $j$, if their current span has codimension $h$, a translate of it misses at least $h$ of our $d+1$ affinely independent choices. The expected remaining codimension contracts by a factor at most $`1-1/(2d)`$ per pivot.

Process the chosen rows in order. Track the kernel $K$ of equations so far on symmetric forms. If any row lacks the preceding span, set the tracked space to zero for the rest of this estimate and count the failure separately. Otherwise, conditional on all draws before $i$, write $T_x$ for the map on $K$ of the displayed left sides with $`X_i=x`$. Put $`r_x=\mathrm{rank}(T_x)`$. Since the $Y_j$ span, the maps $`T_{e_h}-T_0`$ jointly determine $S$, so

```math
 \sum_{h=0}^l(r_{e_h}+r_0)\ge\dim K,\qquad
 \mathbb E[r_{X_i}\mid\text{earlier draws}]\ge\dim K/(2d).
```

Rank-nullity gives the same contraction for the expected tracked dimension. The probability of any failed span or a surviving nonzero form is at most $`(Ld+d^2)\exp(-L/(2d))\lt1`$. Here $`L\le64d^2`$ and $`\exp(-L/(2d))\le(2d)^{-16}`$. This argument never conditions on success in a future row. Fix a successful draw.

Take a generic positive average of all tight masks. Any difference tied there vanishes on all of them, by avoiding the finitely many proper hyperplanes of weights. It therefore vanishes everywhere by the preceding argument. One winning point stays optimal when moving a sufficiently short positive distance toward every subset of the $l$ original positive positions. All selected words have zero loss at the average. At the new prices their losses are a common positive multiple of the $l$-bit table. Using that one point in all columns gives $`b\ge(3/2)^l`$, impossible by choice of $l$.

For clarity, positive factor supports at this restriction are rectangles covering all disjoint entries and avoiding every single hit. The [Kaibel–Weltge count](https://arxiv.org/pdf/1307.3543v6#page=3), v6, 25 February 2016, proof of Theorem 1, bounds each by $`2^l`$ disjoint entries among $`3^l`$. To see the induction, project the disjoint entries according to last bits $00,10,01$. The latter two images are disjoint by the single-hit prohibition. Joining each separately to the first image gives two valid sets on one fewer bit with total cardinality at least the original. Start at one entry on zero bits. See also the [internal rectangle check](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md) at `495474b1`. Only that count is used.

## Putting the cube inside one negative face

Use $`k=3r`$ and a set of words on the original labels with one fixed pin, at least one complementary pair and any number of free bits. Every other label is a zero filler. The positive members of the pairs together with the free bits are $u$ independent variables. Assume $`r\ge3`$, $`u\le r`$ and at least $`r+2`$ fillers. Use **all** size-$`r`$ masks tight on this set of words.

Let $E$ be the space of quadratic functions on the size-$`r`$ layer and let $W$ be the subspace vanishing on the tight masks. It is exactly the span of

```math
 A\longmapsto g(|A\cap V|),
```

where $V$ runs over the selected words. Moreover evaluation at masks consisting of any subset of the independent positions padded to size $r$ by fillers identifies $W$ with the full quadratic space on $u$ positions.

**Proof.** For any $f\in W$, exchanging two fillers $i,j$ gives an affine difference on the remaining $r-1$ positions of a mask. This difference vanishes when those positions are the pin with fillers, or the pin with one other nonfiller and fillers. Exchanges among fillers and substitutions of one nonpin nonfiller force all coefficients except the pin's to agree. The choices exist even avoiding $i,j$. Taking a whole complementary pair with fillers gives a vanishing example without the pin, so the difference is zero on the entire layer. Thus $f$ is invariant under filler permutations. Averaging any quadratic representation over these permutations leaves a quadratic on the nonfillers, since the number of selected fillers is $r$ minus the number of selected nonfillers. The pin and complementary-pair identities above now determine it by the constant, singles and pairs on the independent positions. These are read by the padded evaluations. Conversely the displayed functions belong to $W$ and have padded evaluations $`g(|J\cap Y|)`$ for every subset $Y$ of the $u$ positions. Empty, singleton and doubleton choices of $Y$ span the full quadratic space by differences. This proves the identification.

Take a generic positive average of the tight masks, with the option of including a previously fixed mixture supported on these masks with weight arbitrarily close to one. Again any two negative vertices tied at this average have reading difference in $W$. For each padded price move the same small distance toward it from the average. Preserve exclusion of every previously losing vertex, also on the entire convex hull of those new prices, by finite strict gaps. On the winning vertices at the average the new deficits are exactly the distance factor times their deficits for the padded readings restricted to those vertices. The selected words have the same scaling of their target losses. Applying the full subset cube lemma proves that the span of reading differences of the winning vertices has codimension at most $e(u)$ in $W$.

In particular any subspace of $W$ loses at most $e(u)$ dimensions on intersection with that span. The conclusion controls directions in the entire space $E$. This is why the filler exchanges and the use of every tight padding matter.

## Checks and limit

Run `python3 -B slices.py` in this directory. On 19 layer fixtures the check used 36,171 masks including 11,204 tight and 11,689 padded evaluations. On 216 literal draws it checked 11,172 tight equations. Nonzero minors modulo 1009 certify real rank lower bounds. The vanishing loss functions supply the opposite inequalities. These checks concern small instances. The selection and face arguments are by hand. Priority and independent review are open.

The codimension estimate leaves room for errors in every such slice, and a large face alone need not cost many inequalities. Its use here is to test the same dense section under incompatible choices of the word cube.
