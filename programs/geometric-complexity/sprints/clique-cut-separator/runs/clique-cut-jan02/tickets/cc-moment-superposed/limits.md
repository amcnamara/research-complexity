# Limits of two ways to propose intervals

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate obstruction for two methods.** There is a polynomial enlargement of the [whole signed grid](../../../../MODEL.md#the-registered-test) preserving all three promise regions in both directions. On **every genuine image**, even the image of zero, the following two kinds of [slots](cover.md#a-lift-with-exceptions-and-intervals) cannot cover the input. Allow any number of them together, real coefficients and weights, and complete knowledge of the input.

1. Use intervals of scores from sparse linear combinations of observed rows. The slot singletons and pairs may both be redesigned continuously.
2. Keep the weighted singletons of a fixed function on masks whose singleton readings are determined by these particular input pairs. Choose **any** realizing law for nonnegativity, even separately per slot. Use arbitrary bins and redesign the slot pairs.

This includes the [paired](paired.md), [dense](dense.md) and [many-layer](layers.md) lists with their stated parameters. It gives a limit on extending these methods to arbitrary inputs. The exposed extra component itself is easy to supply separately. A general list may choose unrelated bins and different singleton values.

The [product-law report](../../reports/2027-01-02-support-laws.md) at `cba1bcd93b31707e9fe1a45b36184c8025604d6c` uses a marker and one old label to preserve every old loss. I adapt that embedding. Its degree obstruction concerns supports proposed from a **specified** law for single-floor slots. [The additional comparison](boxes.md) explains the difference for intervals. The [direct split obstruction](../cc-rational-overlap/rigid.md) at `340d4ecd25f5606a1a6afeee88a940a0aee84d1d` concerns complementary spans. No separation of spans is assumed here.

## The added law

Take an old mask size $`r=s+2`$, with $s$ sufficiently large. Put $`R=s^3`$. In addition to the $`3r`$ old labels introduce $`R-r`$ common padding labels, one marker and an ordered pool of $`n=2R-2r-1`$ labels indexed from one. This makes $`3R`$ labels. In the added law always use the common padding, the marker, **one uniform old label**, and independently an $s$-subset of the pool. Start the latter measure with weight one per $s$-set. Write

```math
 D=\lfloor\sqrt{s}\rfloor,\quad
 B_{ij}=\sum_{p=1}^D i^p j^p,\quad
 \delta=(4 n^2 D n^{2D})^{-1}.
```

For each pool pair add $`\delta B_{ij}`$ times the following signed measure. Given a specified inclusion status of its two endpoints, use the uniform law on all $s$-sets with that status. Take coefficients

```math
   1,\qquad -(s-2)/(s-1),\qquad -(s-2)/(s-1),\qquad (s-2)/s
```

in order both, first only, second only, neither. Its pair array is the single unit coordinate $`ij`$. Indeed the numerator for one endpoint and an outsider is $`(s-2)-(s-2)=0`$, and for two outsiders it is

```math
       (s-2)(s-3)-2(s-2)^2+(s-2)(s-1)=0 .
```

Every atom changes by at most $`1/4`$ in total. The probability law after normalization has density between $`1/2`$ and two relative to uniform. There is also a positive description using only $`4\binom n2`$ uniform conditional laws. Divide the initial counting measure equally among the pairs. Each of the four strata for a given pair gets mass at least $`1/\binom n2`$, exceeding the absolute correction to it.

Before normalizing, put $`C=\binom{n-2}{s-2}`$. The pool pair and singleton entries are

```math
 z^*_{ij}=C+\delta B_{ij},\qquad
 h^*_x=\frac{(n-1)C+\delta\sum_{p=1}^D(x^p\sum_{j=1}^n j^p-x^{2p})}{s-1}. \qquad (1)
```

The mass is $`\sum_{i\lt j}z^*_{ij}/\binom s2`$. Multiplication by $`3r\delta^{-1}s(s-1)`$ clears the mass, singletons, pairs and products with the independent old draw.

## A map on all signed fields

Use old mass $m$ and unnormalized old singletons $h$, computed from pair sums, even for formal signed inputs. Let $`w_r`$ be the old unsigned width, $`K=r(r-1)`$ and $`M=K\binom{3r}2 2^{w_r}`$. Add the following arrays.

* Keep $K$ times the old pairs, give each common padding label mixed entries $`K h_i`$ with old labels and use $`Km`$ on padding pairs. Give this part no marker or pool entries.
* Use the added law above in counting units with multiplier $`3r\delta^{-1}s(s-1)(1+M)`$. Call its mass $B$. In particular $`B\gt M\ge K|m|`$.

Both parts are integral. The old fields themselves are both multiplied by $K$, retaining each cancelling representation. Use positive and negative parts on all other pairs. The widths needed are $`O(w_r+n+D\log n)`$, below $`w_R`$ for all large $s$ by the [registered formulas](../../../../MODEL.md#the-registered-test), where $`w_j=\Theta(j^7)`$. Form the constants by integer powers, binomials and cleared row sums. With $`V=w_R+1`$, the input-dependent map costs at most $`O(R^4 V^2)`$ gates by schoolbook arithmetic, including field padding. All constants and gates are generated in polynomial time. The exact width ceilings can use [the integer rule](../../../../controls.py). Pullback of a target lift on this image costs its inequalities, the source cube and bounded wires with three inequalities per AND and equations for NOT. The target bits are forced at each old corner. Thus a polynomial or quasipolynomial price on this image would give the same regime on the full smaller grid.

A genuine input, including decoded zero, gives a genuine sum. Conversely in any realizing law all common padding is certain. Write $J$ for the old count and $u$ for the marker. The pair-determined mean square of $`J-r+(r-1)u`$ vanishes. The first part has old count moments in mass units $`Km`$ times $`1,r,r(r-1)`$ at factorial orders zero through two and no marker. The second has $`J=u=1`$. Thus off the marker there are exactly $r$ old labels and no pool labels. Projection off the marker recovers the old pairs after dividing by $K$. On the marker there are one old label and $s$ pool labels. The conditional old singleton, pool singleton, pool pair and old by pool readings are exactly those of the added law, in **every** representation. They follow from the marker pairs and the pairs involving the pool.

A negative old entry stays negative. At any old word together with just the marker on the added labels the target homogeneous loss is exactly $K$ times the old loss. The added law hits once or twice. For a nonnegative old input passing every cut, the first part on a word using $j$ padding labels has loss divided by $K$ equal to

```math
                  m-H+Z+jH+j(j-3)m/2
```

with old selected singleton and pair totals $`H,Z`$. At $`j=1,2`$ this is $`Z,H+Z`$, and otherwise nonnegativity follows from the old test. The second part is genuine. This proves the claimed equivalences, preserving the free gap, ties and strict signs. One array serves all words and the common winner. Entry signs cover the other modes.

## What every slot must pay

Work in total probability units on a genuine image. Use the [coverage tests](cover.md) with at most $q$ bins, payment $`Z(X)\ge H(X)`$ at size $t$ within each bin, and at least the cuts through size two on a slot. Allow polylogarithmic $`q,t`$ and at most $e$ polylogarithmically many exceptional pool labels per slot. Other labels may all be exceptional for these lower arguments. Empty and smaller bins are legal. These hypotheses allow the neighborhoods there. Indeed the pool singletons are at least $`s/(4n)`$ and at most $`2s/n`$ and the distinct pool pairs are at most $`2s(s-1)/(n(n-1))`$. For a nonpool label the pair with a pool label is at most $`2s/n`$ times its own singleton by the added law. Hence for polylogarithmic $A$ each $`D_v`$ meets the pool in at most one label.

Single-floor slots of cutoff $b$ are included as one bin with $`t=4b`$. On $`4b`$ active labels in mass-one units, $`H\ge4`$. Averaging their cuts of size $`2b`$ gives $`Z\ge(4b-1)(H-2)/(2b-1)\ge H`$. Smaller supports need no such payment.

For any slot of mass $a$, each common padding singleton equals $a$ by summing upper bounds. A two-label cut with one padding label forces its pair with $x$ to be at least the slot singleton at $x$. Consequently the row sum from any pool label to other pool labels is at most $`(r-1)`$ times its singleton. Within any bin on $`v\ge t`$ pool labels with positive total singleton $H$, average the payments. Then

```math
            (v-1)H\le(t-1)Z\le(t-1)(r-1)H/2.
```

The same size bound holds for $`v\lt t`$. A bin with zero pool singleton contributes nothing. Thus the positive pool support in any slot has size at most

```math
               j_0=e+q(1+(t-1)(r-1)/2)=o(\sqrt n).                    \qquad (2)
```

## Intervals even with free continuous entries

Suppose each bin meets the pool in at most $`L=D(\log n)^{O(1)}`$ intervals in pool order. Within each interval group consecutive labels into disjoint $t$-sets, leaving fewer than $t$ over. Each grouped singleton sum is bounded by the corresponding internal pair sum. All these pairs have index difference less than $t$. Ungrouped singleton mass is at most $`(e+qL(t-1))a`$ in the slot. Sum across all slots using this rule. Even if there are arbitrarily many, the **total** pool singleton they can cover is at most

```math
         e+qL(t-1)+2t s(s-1)/(n-1)=o(s).                              \qquad (3)
```

Here we used nonnegative entries and exact pair sums on the fewer than $`nt`$ close pairs. The required pool singleton total is at least $`s/2`$. One can even supply a common menu of polylogarithmically many arbitrary pool orders, depending on the input. If each bin has the interval bound in **one** such order, use the union of their close pairs in (3), multiplying its last term by the menu size. This still gives $`o(s)`$.

This applies to intervals in the sorted values of

```math
                     \sum_{v\in I}a_v z_{vx}-c h_x,
                     \qquad |I|\le(\log n)^{O(1)},                     \qquad (4)
```

even with arbitrary real coefficients depending on the entire input. It allows Boolean combinations of polylogarithmically many such threshold sets in each bin. Away from the named pool labels the score is a polynomial in $x$ of degree at most $`2D`$ by (1). Nonpool rows are proportional to $`h_x`$. A nonzero net singleton coefficient gives a nonzero term of degree $`2D`$. Otherwise constancy forces all named pool coefficients to vanish by the Vandermonde determinant on their distinct positive indices, using powers starting at one and $`|I|\le D`$. Then the constant is zero. Nonconstant scores have at most $`2D`$ roots at each threshold and only $`O(D)`$ sign intervals. Arbitrary tie choices at those thresholds and removing named labels or exceptions still give the claimed interval bound. Union of all boundary positions suffices for Boolean combinations. Identically zero scores must leave the tie intact or use the pool order. This excludes using a vacuous comparison to specify an unrelated set. For the single and paired dense prefixes no score is identically zero, since the nonpool row factors are one or $`1/(3r)`$. The many-layer list takes only positive scores. Thus actual tie breaking in these rules is covered.

## Invariant weighted singletons even with arbitrary bins

Allow a real function $f$ on masks fixed for the given input. Require every singleton $`\mathbb E(f X_i)`$ to be the same for every realizing law of this input, where $`X_i`$ is the label indicator. Let these be the slot singletons up to a positive scale. Require $f$ nonnegative only on **one** realizing law of choice. All affine reports have the invariance, including dense linear combinations using any number of rows. We show such a slot must have zero pool singleton.

First restrict to marker masks, parameterized by one old label $i$ and an $s$-set $S$ in the pool. A realizing law gives strictly positive mass to **every** such mask, using the constructed component. In a rectangle formed by two disjoint swaps, either both swaps in the pool or one changing $i$, use a further swap of a fixed selected pool label $x$ with a fresh unselected one. There are enough labels since $`s\ge3`$ and $`n\ge s+3`$. The alternating signed measure on these eight masks annihilates all pairs, singletons and mass, since no monomial uses all three swap bits. Both signs of a sufficiently small perturbation are feasible. Invariance at $x$ forces the alternating difference of $f$ on the original rectangle to vanish.

Thus a single pool exchange has the same increment at every old label and every admissible background of $`s-1`$ pool labels. These backgrounds are connected by single replacements avoiding the two endpoints. The increments add along any three endpoints by taking a common background avoiding all three. Choosing a reference endpoint gives increments $`\beta_y-\beta_x`$ for exchanges $x$ to $y$. Subtracting their sum of selected coefficients leaves a function only of the old label. In particular on the marker

```math
                  f(i,S)=c+\gamma_i+\sum_{x\in S}\beta_x,
                 \qquad \sum_i\gamma_i=\sum_x\beta_x=0
```

after shifting constants.

If there is positive pool singleton, normalize $f$ to have mean one conditional on the marker in the chosen law. Use expectations in this conditional law. Let $V$ be its variance and $`W=\sum\gamma_i^2+\sum\beta_x^2`$. Every first and second moment used in the variance agrees with the independent old and tilted pool draw. Hence

```math
 V\ge\frac{\sum\gamma_i^2}{3r}
    +\frac{s(n-s)}{2n(n-1)}\sum\beta_x^2
    \ge\frac{sW}{4n}.
```

The pool bound follows by minimizing squared deviation over constants, using density at least $`1/2`$ and the uniform pair probabilities. For the reverse bound write $`V=\mathbb E((f-1)f)`$ as the dot product of the combined coefficient vector with the difference between the weighted and original singleton vectors on old and pool labels. Both vectors are nonnegative, bounded by one and sum to $`s+1`$. Cauchy gives $`V^2\le 2(s+1)W\le4sW`$, hence $`V\le16n`$.

Let $J$ be the positive pool support of this slot. By nonnegativity $f$ can be positive only when $`S\subseteq J`$, almost surely under this chosen conditional law. Cauchy and the fixed pair readings give

```math
    1\le (1+V)\Pr[S\subseteq J]
      \le (1+16n)\frac{2|J|^2}{n(n-1)} .
```

For the last step count pairs inside $J$ and divide by $`\binom s2`$. This implies $`n-1\le34|J|^2`$, contradicting (2). In particular combining such slots with (3) still fails. The argument does not demand agreement of any reweighted **pair** across laws. It does require the same function on masks and the actual singleton readings. For single-floor slots there is a stronger conclusion. Even proposing **only the support** of such a reweighting fails. A positive slot would have to use every label proposed, so the same support bound (2) applies before using any proposed singleton value. With arbitrary bins the reweighted support can be placed in a bin that later receives zero mass. A different function for each law, or just an observable support with freely redesigned values and unrelated bins, escapes this last interval argument.

## What remains possible

On the displayed image the entire added component can be supplied as one known column. Equivalently use the polynomially many uniform strata following (1). Each has an explicit pair column by sampling the remaining labels uniformly without replacement. For each status with $c$ included endpoints, use probability $`(s-c)/(n-2)`$ and joint probability $`(s-c)(s-c-1)/((n-2)(n-3))`$ on the others. Independent old and fixed entries follow by multiplication. This example does not make those columns hard to generate.

For instance a supplied old support lift can be used on the old fields recovered by exact division, with zero output on failed divisibility and a separate validity bit. Require the whole forward image by circuit and the validity bit for this branch. The old constraints and common pair equalities then suffice by the proved cut identities, with the known additive part fixed. Charge the old lift, cube, wire bounds, gates and equality checks. Division, reconstruction and comparison cost $`O(R^4(w_R+1)^2)`$ gates with polynomial-bit constants. No hidden law or list advice is used beyond the specified old lift. On inputs with integral old mass and singletons the old part can alternatively use scale one with the same added law. This version copies even a four-bit old defect exactly. To combine the conventions in one injective map, indicate the chosen scale by putting a common unit in both fields of a fixed positive marker to padding edge only for scale one. Read the negative field of that edge, divide old fields by the indicated scale and verify the entire map. The scale is fixed by the old row sums, hence unchanged across the defect. The obstruction concerns the unmodified rules on the measured array. Selecting separate additive pieces on a general input remains open.

## Checks and relationship to previous work

[Boundary.lean](Boundary.lean) checks the outside pair identity, aggregation, bin size, variance and support arithmetic and the product-box inequality in [the comparison](boxes.md). Use [the earlier command](paired.md#checks-and-comparison) with `Boundary.lean`. All six axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. Run `python3 -B limits.py` here. [The finite checks](limits.py) form positive mixtures for four small slices, test 1,575 eight-point trades and give rectangle ranks 28 and 62 on 35 and 70 columns by exact elimination. They also test both final inequalities at $`s=10^{14}`$ for specified constant parameters. Run `python3 -B image.py` for [a reduced-width replay](image.py) of the map with $`r=5`$, $`R=27`$ and a 2,200-bit sample field cap. It checks 606 designated and 606 mixed evaluations across tie, strict block neighbors through depth 2048, free, zero, negative entry and all three fixed-mass readings. It checks that scale one preserves four changed bits. It imports the earlier [layout helpers](../cc-moment-joint/face.py) at `9407590b65c4b365badf7c2a3930cc9309087c51`. The embedding, rank argument in general, observable-function proof and complexity statements are hand deductions.

The [earlier support obstruction](../cc-rational/support.md#a-limitation-of-even-the-best-equivariant-list) at `fad60265b5a497a5d36efbf3e7bdbb9b8c4219bd` assumes symmetry of the output. The present score obstruction allows ordered outputs and arbitrary continuous witnesses. For the classical description of functions on a slice compare [Filmus and Mossel, Theorem 3.6 and Lemma 3.18](https://yuvalfilmus.cs.technion.ac.il/Papers/2slice.pdf) and [the journal record](https://doi.org/10.1007/s00440-019-00900-w). I checked the representation and degree statements in the primary text. The three-swap argument above is self-contained. I searched the local history for slice, support and affine rules and checked partial reference and citation results under `arxiv:1507.02713` and the publication DOI with [these snapshot limits](paired.md#checks-and-comparison). The literature search is incomplete. Priority and independent review remain open.
