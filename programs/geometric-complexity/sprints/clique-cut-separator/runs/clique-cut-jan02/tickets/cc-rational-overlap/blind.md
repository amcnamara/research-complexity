# Dense comparisons can agree across an entire hidden box

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. This limits **what is observed before proposing supports**. A rule may process its observations in any way, at any depth. Its output bits need have no low-degree representation or approximation. The rule can look at both unsigned fields separately as numbers. Arbitrary access to their individual bits lies outside the result.

## Statement

Take mask size $R$, $`n=3R`$, $`d=\binom n2`$ and unsigned width $`w=w_R`$ on the [registered grid](../../../../MODEL.md). Choose $`m,l`$ with $`2ml\le R`$, both tending to infinity. One useful choice is $`m=l=\lfloor\sqrt{R/2}\rfloor`$. Give the selector the trichotomies $`-,0,+`$ of a fixed library of at most $`2^{l/32}`$ **arbitrary real polynomials** in the $`2d`$ entire unsigned field values. Their total degrees are at most $`D=\lfloor l/16\rfloor`$. They may mix all entries, have arbitrarily large coefficients and be chosen separately at each size. The rule may consult any of them adaptively using previous answers. Equivalently supply the whole sign vector. Membership in the library matters, so unfolding a decision tree must count the probes at all its nodes.

For every such library, for all sufficiently large sizes, there are a layout and a fixed pair of positive integer fields at each edge such that the entire sign vector is constant on the box of all integer changes up to $`B^9`$ **per field** in absolute value, where $`B=2^{\lfloor w/32\rfloor}`$. Inside this box the following both hold.

1. Every nonempty ternary choice on $m$ variables gives a genuine column of the same mass and singleton totals. Its designated losses are exactly the signed generator of that choice. Hence a selector for the [continuous support slots](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd` with cutoff $b$ and $P$ positions, even given an additional arbitrary $a$ bits of advice depending on the particular input, must satisfy
```math
                2^a P\sum_{j=0}^{\min(2b+1,m)}\binom mj 2^j\ \ge\ 3^m-1.     \qquad (1)
```
Only the **choice of candidate supports** is restricted. The allocations have all input bits and unbounded precision. The same bound covers lists of pure masks. At polylogarithmic $b$ and $`a=o(m)`$ with the displayed square-root choice this is exponential in $`\sqrt R`$, beyond quasipolynomial in the registered bit length.
2. There is an injection of the entire smaller signed grid at $`s=\lfloor(m-2)/3\rfloor`$, preserving every name, status and designated sign as in [the two-control calculation](slice.md) at `9e3983e47149ebcb1f23c48878231af3604f2ef2`. In particular the comparisons alone cannot detect the strict losses.

The result covers [the score rule](scores.md) at `39f12b9327153cfe3268ad1422c40bb86b2bac81` on physical pair data, including arbitrary processing of all entry orders, signs and ties. It concerns a library on **physical fields**. Supplying a hidden partition or coefficient table on the designated variables is additional information.

## Two levels of literal labels

Keep two markers and $`ml`$ opposite pairs, with the other $`n-2-2ml\ge R+2`$ labels fillers. The independent microscopic sign variables are $`y_{ia}`$, $`1\le i\le m`$, $`1\le a\le l`$. Select both markers and the true member of each pair in a cut. Read homogeneous loss on every such cut. This maps the edge space onto multilinear quadratics in the $y$ variables. A four-edge trade between distinct nonfillers with two fillers reads the product of the nonfiller indicators, so constants, single bits and their products are available. Changing to sign coordinates gives an integral preimage for every sign monomial with coefficients of absolute value at most nine.

By [the common span calculation (1)](../cc-marginal-coupling/faces.md#all-completions) at `dcfbbe83a916dd0e71924ed84f5ec98a252b0b6c` the kernel has a basis of pair columns tight on all these cuts. Use this basis and the monomial preimages as a fixed basis for decoded pair space. Lift it to the first unsigned fields and append one cancellation direction per edge, adding one to both fields. This gives a fixed integral basis $U$ of dimension $`2d`$ and entries bounded by nine. It does not use the signs chosen next.

Independently choose fair signs $`\sigma_{ia}`$ and restrict to
```math
                            y_{ia}=\sigma_{ia}x_i,\qquad x_i\in\{-1,1\}.
```
Each variable now has $l$ literal labels of each polarity. Let $`V_\sigma`$ be the subspace of field pairs with decoded loss zero on all these restricted cuts. By the **same** span result with the repeated polarity classes, it has an integral basis $`A_\sigma`$ of tight mask columns in the first fields and the cancellation directions. All entries of this basis are zero or one. Write $p$ for its dimension. Let $`h_\sigma`$ be the sum of **all** tight mask columns in the first fields plus one copy of each cancellation direction. Its maximum entry is at most $`2^n+1`$.

## Why each dense probe has a sizable restriction

Set $`H=B^{14}`$. For a nonzero probe $f$ write
```math
                       F(z)=f(HUz)/M ,
```
using the positive maximum absolute coefficient $M$ of the numerator in the $z$ variables. This number is positive by invertibility, even for arbitrary real coefficients. Decompose into homogeneous parts and take one part $`F_j`$ containing a coefficient of magnitude one. Let $T$ be the associated symmetric $j$-linear form. There is an ordered tuple of coordinate vectors with $`|T|`$ on it at least $`1/j!`$, since a monomial coefficient is the sum over its distinct orders. For $`j=0`$ the constant already works.

Replace those slots, one by one, by vectors $v$ with $`Uv\in V_\sigma`$. Every already tight coordinate or cancellation coordinate stays unchanged. Expose initially the signs of the at most $`2j`$ microscopic variables in the chosen tuple, plus the first copy of variable one. For each monomial coordinate $e$ remaining, a trial can use a fresh sign to make a vector $`e-\eta e'`$ in the kernel, where $`e'`$ is chosen before exposing that sign.

* For a singleton replace its copy by an unused copy of the same variable. For a product do this on one factor, keeping the other fixed. This includes products of two different copies of the same variable. Take $`\eta`$ equal to the product of the old and new signs.
* For the constant use a product of the first copy of variable one and a fresh copy of it. Its restriction is the product of their signs, which again gives $`\eta`$.

Conditional on all prior exposures, $`\eta`$ is fair. In the scalar contraction its two choices give $`u-v'`$ and $`u+v'`$, where $u$ is the value before replacement. At least one has magnitude at least $`|u|`$. Keep such a replacement on success, otherwise try a fresh sign in the same slot. There are always enough unused copies for $`\lfloor l/2\rfloor`$ trials **total**, even if all are in one group. Indeed at most $`2D+1`$ signs were initially exposed.

Count further trials after completion as automatic successes. If $S$ is the number of successes then $`\mathbb E 2^{-S}\le(3/4)^{\lfloor l/2\rfloor}`$ by successive conditioning. Failure to finish implies $`S\lt D`$, so its probability is at most
```math
                       2^D(3/4)^{\lfloor l/2\rfloor}\lt2^{-l/10}
```
for large $l$. The searches are only a proof of existence for each probe. A union bound fixes **one** layout successful for every nonzero probe, independently of their number of monomials. Identically zero probes are already constant.

For each success the alternating sum of $`F_j`$ on the $`2^j`$ subset sums of the retained vectors equals $`j!`$ times their contraction, by multilinearity. Some such sum $v$ has $`|F_j(v)|\ge 2^{-j}`$ and $`\|v\|_1\le2D`$. This is a coefficient of $`F(tv)`$ in $t$. Interpolation on $`t=0,\ldots,D`$ gives a value with
```math
          |F(tv)|\ge 2^{-D}(D+1)^{-(D+1)}.                            \qquad (2)
```
Indeed each Lagrange denominator has magnitude at least one and the sum of absolute numerator coefficients is at most $`(D+1)^D`$. The resulting point $`Utv`$ lies in $`V_\sigma`$ and has maximum entry at most $`18D^2`$.

## One integer base with room on both sides

Fix that layout, suppress $`\sigma`$ and put
```math
     G(u)=F\big(U^{-1}(h_\sigma+A_\sigma u)\big),\qquad
     u\in\{0,1/H,\ldots,(H-1)/H\}^p .
```
The corresponding physical fields are $`H(h_\sigma+A_\sigma u)`$. They are integral and positive, and leave at least $`B^9`$ room on both sides within the registered width. Their decoded part is the standard tight base plus nonnegative extra tight masks. For (2), solve $`h_\sigma+A_\sigma u_*=Utv`$. A nonsingular row minor and Cramer's rule give
```math
             \|u_*\|_\infty\le T_*=p!(2^n+1+18D^2).
```
This extrapolation point need not be in the grid. It can differ between probes.

Here is the precise finite interpolation bound. Suppose $`|G|\le\epsilon`$ on a fraction at least $`\delta=2^{-l/16}`$ of the grid. Remove the last coordinate by retaining prefixes with a fraction at least $`\delta/(2p)`$ of such points in the fiber. The density decreases by at most $`\delta/(2p)`$ since all discarded fibers together contribute at most this much. In a retained fiber pick $`D+1`$ points spaced at least $`\delta/(8p(D+1))`$ apart. This is possible by sorting the points and taking evenly spaced ranks, since $`H\delta/(2p)\ge4(D+1)`$. Interpolate at the last coordinate of $`u_*`$. The new bound on each retained prefix is the old one times at most
```math
              L=(D+1)\left(\frac{8p(D+1)(T_*+1)}{\delta}\right)^D .
```
Repeat with the same density cutoff in each dimension. The density remains at least $`\delta/2`$. Thus $`|G(u_*)|\le\epsilon L^p`$. This uses only univariate interpolation and applies to arbitrary real coefficients.

Use $`\epsilon=1/B`$. Since $`p\le2d=O(R^2)`$, $`D,l=O(R)`$ and $`\log T_*=O(R^2\log R)`$, we have
```math
       \log_2(L^p)=O(R^5\log R),\qquad
       \log_2 B=\Theta(R^7).
```
Hence $`\epsilon L^p`$ is smaller than (2), a contradiction. Each nonzero probe is small on less than a $`\delta`$ fraction. Another union bound gives one grid point at which all these normalized values have magnitude greater than $`1/B`$.

Finally changing any or all physical fields by at most $`B^9`$ changes $z$ by at most $`\|U^{-1}\|_{\infty\to\infty} B^{-5}`$ in maximum norm. The inverse has absolute row sums at most $`(2d)!\,9^{2d}`$ by the minor bound. Both normalized arguments have norm at most $`2^{O(R^2\log R)}`$ by the bound on $`h_\sigma`$. There are at most $`(2d+D)^D`$ monomials, each with coefficient magnitude at most one. Telescoping at most $D$ factors per monomial bounds the total change by
```math
                        2^{O(R^3\log R)}B^{-5}\lt 1/B .
```
Thus no trichotomy changes anywhere in the box. No rounding or lower bound on a supplied coefficient was used.

## Why the sign vector cannot pay for the supports

For the ternary columns take the trades in [the fixed-list lower bound](../cc-rational-ordered/boxes.md#lower-bound-for-a-fixed-list) at `802ba9eeb8677bb4ef37a0ca9f6816acdd7336cf`. Use one actual label of the desired polarity for each chosen variable. Each column changes the fields by $`O(m^2)`$, has zero change in row sums and gives the same designated losses as there. The added tight basis masks have zero readings on all designated cuts. They preserve genuineness. On a zero-hit cut some nonnegative component must have positive loss. It must touch every chosen variable, since a single flip makes the total vanish. Use one supported polarity per touched variable to predict the choice, absence otherwise. In a one-hit test choose every free unchosen bit to agree with its prediction when present. Every error except possibly the one hit gives a separate supported label there. A zero cut has at most $`2b`$ supported labels for such a component. This proves the radius $`2b+1`$ covering condition, also with repeated copies. Across the whole family there are at most $`2^a P`$ available positions. Counting gives (1).

For the grid injection take the [physical signed trades](slice.md#if-physical-boxes-are-used) at the stated smaller size. Use $`3s+2`$ of the grouped variables, leaving the rest unused. The two fields of every original data pair survive separately after subtracting their fixed offsets and dividing by $`s(s-1)`$. All changes are below $`B^9`$ since $`s\le m/3`$ and $`R\ge2ml`$. Every smaller required input remains genuine by the earlier construction. The extra masks keep all nondesignated losses positive and leave every designated reading unchanged. Conversely a genuine explanation still gives a ternary representation of the smaller polynomial after fixing unused variables. Indeed a fixed true literal becomes a constant in the hit count, handled by [the repeated-copy argument](../cc-rational-ordered/boxes.md#an-exact-description-of-the-genuine-arrays) at the same pin. The two saturated labels then force the original law. This covers the free inputs as well as strict losses of either source type.

The offsets may depend on the library. The obstruction is nonuniform and needs no efficient procedure to find them. For $`m=l=\lfloor\sqrt{R/2}\rfloor`$ their bit count and the fixed-offset circuit are polynomial in the source length. No uniform discovery of the adverse center is claimed. The proof only requires completeness at the indicated genuine names. A selector that sees products of **individual bits**, unrestricted numerical coefficients as working memory, or a larger adaptive family need not respect the common sign vector. An equality test on all cuts is also outside the library budget. These restrictions concern the readout alone, with no restriction on how the eventual slot witnesses use the input.

## Checks and limits

The exponential dependence on copies has a simple boundary for this particular construction. For one fixed group, take all $`2^{l-1}`$ signed sums of its microscopic singleton coefficients up to overall reversal. These are linear probes after the fixed change of coordinates. For each layout one of them is the grouped singleton coefficient and vanishes on the tight space. It changes under a single literal trade. Thus common signs on an entire box cannot be inferred at arbitrary library size. This observation does not give an upper bound for list generation.

Compare [Yomdin, Theorem 1.3](https://arxiv.org/pdf/0911.1937#page=5) for discrete Remez inequalities. The fiber argument here uses a deliberately weaker bound tailored to the available field width. Restriction to the grouped cut kernel and preservation across the entire signed box are separate steps. The prior [support approximation results](../cc-rational-ordered/result.md) bound representations of the output coordinates. This argument instead allows arbitrary postprocessing of the numerical sign observations. Priority is unresolved.

Run `python3 -B blind.py`. The [checks](blind.py) include 16,368 sign restrictions for a squared singleton sum, with 170 failures to find two fresh replacements, within the proved potential estimate. They verify 196,608 individual microscopic replacements, 840 exact extrapolations on unequal fibers, and five large width budgets using the lower bound $`w\ge3Rd^2(d-1)`$. A smaller physical replay uses three variables with three copies each and reduced scale $`2^{256}`$. It checks 216 designated readings and three fixed dense integer tests of degrees one through three with unchanged signs. This replay illustrates the phenomenon independently of the asymptotic bounds. [Blind.lean](Blind.lean) verifies the fresh-sign alternative, potential decrease, density loss, one interpolation factor and strict sign stability. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The tensor argument, counting, field estimates and full result are author derivations pending independent review.

## Extra access to almost all bit levels

There is a version with a stronger observation model. Take $`m=l=\lfloor\sqrt{R/2}\rfloor`$. In addition to the **same fixed numerical library**, a selector may adaptively read whole bit levels. A level gives that bit of **every** unsigned input field. The choice of which level to read can be arbitrary given the observations so far. With no additional advice, (1) still holds with $`a=0`$ if the selector reads fewer than
```math
                          t=w-4R^6
```
distinct levels on each input. The same proof with $a$ advice bits works if the union of levels read across those advice choices on the base input has size less than $t$. This union condition is important. The conclusion is a necessary observation count for a short list. Reading all levels is still polynomial cost.

Here are the scale changes. Use $`H=2^{w-2n}`$ for the integer grid, $`\epsilon=2^{-R^6}`$ and box radius $`J=H\,2^{-2R^6}`$. All previous interpolation and inverse estimates still work. In particular $`\log_2 L^p=O(R^5\log R)=o(R^6)`$, the normalized change is at most $`2^{O(R^3\log R)-2R^6}`$, and $`H(2^n+1+p)+J\lt2^w`$. Round each added coefficient of $`A_\sigma`$ **down** to a multiple of $`2^t`$ in physical units. This keeps the tight base, positive cancellation offsets and the sign vector, since $`(p+1)2^t\lt J`$ for large $R$. Every field now has its lowest $t$ bits zero.

Run the selector there. Choose any level $c$ below $t$ that was never read, counting the units bit as zero. For every ternary column multiply all its trades by $`2^c`$, adding a positive unit at that level to the first or second field according to the edge sign. Give the constant, each singleton and each variable pair their **own two distinct fillers**, all disjoint. This needs at most $`2(1+m+\binom m2)`$ fillers, within the available number. The nonfiller edges are also distinct within any column. Hence each field receives at most one such bit, with no carry. The modified array stays within $J$ of the unrounded base. Every query on the old path gets the old answer, which inductively forces the same path for every column.

For clarity, genuineness at this larger scale follows directly by retaining the original literal mask with mass $`2^c`$ and padding it by fillers. It has exactly the required designated readings. Subtracting it from the scaled perturbation leaves a vector in the tight kernel of norm at most $`2^{c+1}`$. The correction uses coefficients of absolute value at most $`d!\,2^{c+1}`$ on any independent tight basis, smaller than $H$ by the exponent gap. The common reserve pays it. This is the minor argument of the cited box proof. The positive and zero losses driving (1) are merely scaled, so the same Hamming count holds. In particular inspecting a fixed high fraction of the levels, even adaptively, does not suffice with just the stated sign library. A generator that can introduce new probes computed from the raw answers outside that library is not covered.
