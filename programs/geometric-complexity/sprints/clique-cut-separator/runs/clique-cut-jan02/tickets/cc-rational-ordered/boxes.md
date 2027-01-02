# Ordered supports near a prescribed tie

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate on the [signed grid](../../../../MODEL.md). The result concerns one witness made of whole masks. A shared marginal assignment for every explanation of an input is unnecessary.

## Price and scope

Consider the boxes in [MARGINAL's choice argument](../cc-marginal-coupling/choice.md#the-region-and-the-available-moments) at `46c51760fcdda8cb89da0e0135eb0dc4e315a793`. Allow every placement of the labels and the trades described below. Let $h$ be the number of binary variables left free in the center of the box. For all sufficiently large $r$ the following hold.

* There is one list of $`O(k^2+3^h)`$ **pure** supports covering every genuine point in the box, where $`k=3r`$. It depends only on the partition and which variables are free. The rule recovers these from the bits. It requires neither the layout nor the trade positions as advice. All masks in the list have size $r$. The charge is polynomial at $`h=O(\log r)`$ and quasipolynomial at polylogarithmic $h$.
* A list fixed on the box, even allowing the [continuous component test](../cc-rational/support.md#an-explicit-joint-lift) at cutoff $b$ from `e164d7cda9791564bddd32837af59085c47966dd`, needs at least
```math
 \frac{3^h-1}{\sum_{j=0}^{\min(h,2b+1)}\binom hj 2^j}
```
positions. For fixed $b$ this matches the exponential factor up to a polynomial. It already holds at the fixed mass and singleton profile of the center.
* Reading the perturbation makes the examples in this lower bound cheap. Even for unbounded $h$, $`O(k^2)`$ pure supports suffice for those examples, the common columns in [coupling (3)](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift), and a wider class below. The same polynomial branch covers the genuine ties in [coupling (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks), their positive neighbors and the fully fixed repairs. Every unit deficit is excluded. The coupling controls and face conventions here are pinned at `40d790857fd93590e367000b2fee15cab73212bc`.

The earlier choice argument uses the supplied placement to check signs on completions or test one quadratic form. It gives a lift with selected higher moments. Here the list uses just the ordinary support slots, admitting an exact decomposition into pure masks. The list is charged even in the lower bound. Coverage of the whole grid by a short adaptive list remains open.

## Geometry of the box

Use at least two markers, at least $`r+2`$ fillers and the remaining labels in opposite nonempty polarity classes for each of $m$ variables. Each label in a polarity class has the same literal. For an assignment $x$, let $`S_x`$ select all markers and all true literals. Each mask $A$ reads $`g(|A\cap S_x|)`$ there, with $`g(j)=(j-1)(j-2)/2`$. Denote the homogeneous loss of an edge vector by $`\ell_{S_x}`$. Write $`v_A`$ for a mask's edge indicator.

Let $`\mathcal T`$ consist of the masks hitting every $`S_x`$ once or twice. Let $`B=2^{r^3}`$ and $`H=B^{14}\sum_{A\in\mathcal T}v_A`$. Equally use $`B=2^{\lfloor w/32\rfloor}`$ at field width $w$. Both scales fit the signed grid since $`w=\Theta(r^7)`$ and there are at most $`2^{3r}`$ masks. Write $`d=\binom k2`$. We use [the universal span calculation (1)](../cc-marginal-coupling/faces.md#all-completions) at the coupling pin. Its exact premise here is that the common kernel of the $`\ell_{S_x}`$ is the span of the $`v_A`$ for $`A\in\mathcal T`$. Thus a vector in this kernel of maximum norm $W$ can be represented on **any** basis of those columns with coefficients bounded by $`d!W`$, by an invertible minor. No other reserve or lower bound from that proof is needed.

For distinct nonfillers $`u,v`$ and distinct fillers $`j,l`$, use the trade
```math
 E(u,v;j,l)=e_{uv}+e_{jl}-e_{ul}-e_{vj}.
```
It has zero row sums. Its loss on $`S_x`$ is the product of the two nonfiller readings. Fix an assignment $a$ on a subset $I$ of the variables. For each $`i\in I`$ take one such trade $`E_i`$ with a marker and a literal indicating disagreement $`y_i`$ with $`a_i`$. Allow repeated uses of the same markers and fillers. Put
```math
 C=H+B^{11}\sum_{i\in I} E_i,\qquad
 Y=C+Z,\qquad \|Z\|_\infty\le B^9,\qquad h=m-|I|.
```
All statements concern integer $Y$ at the binary corners. The **completion readings** $f$ are the function $`\ell_{S_x}(Y)`$ on assignments extending $a$. Only $Z$ contributes there.

## An exact description of the genuine arrays

For each of the $h$ free variables choose either no literal, its first polarity, or its other polarity. Call this ternary choice $`\tau`$, and let $`s_\tau`$ count its true literals. Then
```math
 Y\text{ is genuine}\quad\Longleftrightarrow\quad
 f\in\mathop{\mathrm{cone}}\nolimits\{g(s_\tau):\tau\text{ a ternary choice}\}. \qquad (1)
```
The cone means nonnegative real combinations. This is a statement of existence. The support circuit will list the masks without computing any such combination.

**Necessity.** On completions a mask counts a constant $`t\ge0`$ and a sum of literals, possibly with multiplicities. Pair off opposite copies into the constant. Write the remaining count as $`\sum_i c_i u_i`$ with one literal $`u_i`$ per represented variable and $`c_i\ge1`$ integral. Constant one, any single literal and any product of two literals of distinct variables already occur in the cone. Use respectively no choices, the complementary choice, or both complementary choices. If $`t\ge1`$, expand
```math
 g(t+j)=g(t)+(t-1)j+\binom j2 .
```
All these terms are nonnegative combinations of the three types, by counting pairs among copies. If $`t=0`$, then
```math
 g\left(\sum_i c_i u_i\right)=g\left(\sum_i u_i\right)
 +\sum_i g(c_i)u_i+\sum_{i\lt j}(c_ic_j-1)u_i u_j .
```
Expand on the subset of true literals. This proves necessity by addition.

**Sufficiency.** Every generator in (1) is realized by a mask using one designated copy of each named literal and a fixed prefix of fillers. This fits since $`m\le r-2`$. Each generator has mean at least $`1/4`$ on uniform completions. With $j$ chosen variables its mean is $`1-j/2+j(j-1)/8`$, minimized at two or three. As $`|f|\le O(d)B^9`$, the total weight in any such representation is $`O(d)B^9`$. Subtract these masks. Their readings on all assignments are independent of the pinned variables, so the remaining reading is
```math
 B^{11}\sum_{i\in I} y_i + R
```
where $R$ is quadratic, vanishes on $`y_I=0`$ and is bounded by $`\mathrm{poly}(r)B^9`$ on the cube. Orient the other variables arbitrarily. Multilinear expansion at zero gives the same polynomial bound on each coefficient by taking first and second differences. Every term involves a pinned variable.

A mixed term $`c y_i y_j`$ with $i$ pinned can be paid by a mask with one marker and the two indicated literals if $`c\gt0`$. If $`c\lt0`$ use weight $`-c`$ with one marker, $`y_i`$ and $`1-y_j`$. This pays the mixed coefficient and uses $`-c`$ of the linear budget on $i$. Pad by fillers throughout. Each remaining linear coefficient is nonnegative since $`B^{11}`$ exceeds the total polynomial bound. Use two markers and its literal, again with fillers. These added weights total at most $`\mathrm{poly}(r)B^{11}`$.

The remaining edge difference from $H$ now has zero reading on **all** assignments. Its norm is bounded by $`\mathrm{poly}(r)B^{11}`$. Consequently the universal span correction on any fixed basis costs less than $`B^{13}`$ in absolute weight per column. We next ensure this much reserve on a short list. This proves the converse, including $`h=0`$. When $`h\le2`$, all point indicators on completions occur among the generators. In these boxes nonnegativity on completions alone implies genuineness.

## A common pure list for the base

A universally tight mask uses at most four nonfillers. Each one contributes at least a half to the mean hit count. Enumerate these patterns, keeping those with minimum hits at least one and maximum at most two, by taking the smaller and larger copy counts in each variable. Within a pattern all filler completions have equal weight. Their pair totals are obtained by binomial counting.

To obtain a basis, take a weighted strength-four design of filler completions per pattern, by [successive moment compression](pools.md#producing-the-list) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790`. Scale by the number of completions. This preserves the sum of $`v_A v_A^\top`$ because an entry inspects at most four filler positions. The resulting list spans exactly the same space. Indeed a vector orthogonal to the retained masks has sum of squared readings zero on all the original masks. Choose a basis by exact elimination with a fixed order.

For each of the at most $d$ basis masks, form a copy of the designs, permuting fillers in its own pattern to send a heaviest design member to that mask. This does not alter any aggregate pair entry. Average the copies after scaling them to give $H$. Every basis mask now has at least $`B^{14}/(d\sum_{j=0}^4\binom kj)`$ weight. Reserve $`B^{13}`$ on each basis mask. Compress the remaining positive list on pairs with the constant included, down to $`d+1`$ positions by the same integral dependence procedure. The common list for $H$ therefore has at most $`2d+1`$ positions and still pays the correction. The other masks required in the proof of (1) use $`3^h`$ positions plus $`O(k^2)`$ choices for one or two literals with markers.

For example, at the fixed mass in coupling (2) a genuine tie has $`h=0`$ and $`f=0`$. A positive neighbor uses the constant generator. Subtracting the four-edge trade instead gives $`f=-1`$ at the designated cut while preserving mass and singletons. This fails even if the allocations on the other corners are all different.

## Recovering the layout and the pin

Round the decoded entries to multiples of $`B^{14}`$ and divide by that unit. This gives the integer counts $`H_0=H/B^{14}`$. Call two labels twins when their rows in $`H_0`$ agree away from the two labels themselves. This is an equivalence relation since each such transposition preserves the array. Every such transposition carries $`\mathcal T`$ into itself. The permuted positive sum still reads zero at each $`S_x`$, so each permuted mask must be tight.

The fillers form exactly one twin class. A marker cannot swap with a filler, since a mask with just that marker and other fillers could then miss all cuts. Swapping a literal with a filler in a mask containing two markers and that filler can give three hits. Similarly the markers form one class by the single-marker test. Distinct variables cannot supply twins. Start with a literal and an opposite copy of it and complete with fillers. Swapping one literal to the other variable allows zero hits. Across opposite polarities of the same variable, twins occur exactly when both are singletons. An extra copy on either side gives a tight opposite pair that swaps to a pair of equal literals, whereas exchanging two singleton sides just flips a variable.

Try a filler-class pivot and a marker pivot, at most $`k^2`$ choices, and verify a proposed partition by recomputing $`H_0`$. For the correct pivots let $n$ be the number of nonfillers, $p$ the number of fillers and $`c_j=\binom p{r-j}`$. Entries between two markers equal $`c_2`$. A marker and a literal $u$ give $`c_2+a_u c_3`$, where $`a_u`$ is its number of opposite copies. Thus the marker row identifies the markers and all $`a_u`$. To split the exceptional twin classes of size two with $`a_u=1`$, the within-class entry is $`c_3`$ for two equal copies and strictly larger for singletons of opposite polarity. The latter include both their pair and its extension with any one extra nonfiller.

It remains to pair the resulting polarity classes. Two literals $`u,v`$ from **different** variables give
```math
 (a_u+a_v)c_3+a_u a_v c_4 . \qquad (2)
```
A tight pattern with those endpoints must add an opposite of either, or one opposite of each. In contrast, for opposite sides of a variable of sizes $`s,t`$ the entry is
```math
 c_2+(n-2)c_3+\big((s-1)(t-1)+P\big)c_4 ,
```
where $P$ is the sum of the products of class sizes on the other variables. The patterns are the opposite pair, that pair with any third nonfiller, and two balanced pairs. Subtracting (2) gives
```math
 c_2+(n-2-s-t)c_3+(P-(s+t-1))c_4.
```
This can vanish only if $`P\lt s+t-1\le st`$, since at least two markers are outside that variable. At most one variable can have product greater than the sum of all the others. Match every pair differing from (2), then match the last two classes if any remain.

Verification of $`H_0`$ suffices to remove pivot ambiguity. The only zero cuts of its positive sum are exactly the $`S_x`$. To see this, three selected fillers could be used in a one-marker mask to get at least three hits. With at most two selected fillers, avoiding them in such a mask forces every marker to be selected. A two-marker mask then excludes each filler. An opposite pair padded by fillers must be hit and the same pair with a marker cannot hit three times. Thus every opposite pair is split. The zero cuts determine the markers, fillers and the two sides of each variable by their membership functions over these cuts. The rule never enumerates the zero cuts. It uses this argument only for uniqueness of the partition passing the binomial check.

Finally inspect marker-literal entries of $`Y-H`$. A value above $`B^{11}/2`$ reveals the disagreement literal of a pinned variable. Each such trade contributes positively there, and no other change of that size occurs there. This determines every pin up to renaming variables and reversing their names together with their values. For fixed center data the rule can keep the very same list on the entire box.

## Lower bound for a fixed list

For every nonempty ternary choice $`\tau`$ on the free variables, form a perturbation with reading $`g(s_\tau)`$. Use one trade between markers, subtract a marker-literal trade for every chosen literal, and add a trade per pair of chosen literals, always with two fillers. These are integral changes of norm $`O(k^2)`$, with all row sums zero, within the box. By (1) these are genuine. All have the same total mass and singleton profile, even as $`\tau`$ changes.

Take a cut on a completion with zero hits among the chosen literals. Its total homogeneous loss is one. Some positive component thus has positive loss there. This component must touch **every** chosen variable with at least one supported literal label. Otherwise flipping just that variable changes nothing in its loss, since nonnegative pair entries vanish off its support. At one hit the aggregate loss is zero, and every component individually has nonnegative loss, a contradiction.

Predict a ternary choice from this support. Predict absence for every untouched variable and the polarity of a supported label otherwise, breaking ties by label order. Make a one-hit cut by satisfying one of the chosen literals and falsifying the rest. For every unchosen free variable select the predicted polarity if present. Each prediction error except possibly the one satisfied variable contributes a distinct supported label on the cut. By the [strict large-set bound](../cc-rational/support.md#a-local-certificate-from-small-cuts), a zero cut contains at most $`2b`$ supported labels. Thus there are at most $`2b+1`$ errors.

The ternary Hamming ball count gives the claimed price. Even if the rule gets to choose among $A$ different lists by an arbitrary function of the entire input, their concatenation has to meet the bound. Real slot witnesses, unused positions and arbitrary tie breaking are all allowed.

## Reading a perturbation instead

If $f$ is a nonnegative multiple of a single generator, a polynomial list works independently of $h$. In fact suppose $f$ admits a nonnegative representation by ternary choices such that **each positive term involving at least three variables has a variable absent from every other positive term**. Include all terms of size at most two. Compute mixed coefficients of $f$ in arbitrary orientations by second differences on completions. For each free variable $i$, list it together with all variables whose mixed coefficient with it is nonzero. Give $i$ either polarity and read the relative polarities of the others by the signs, equal for positive and opposite for negative.

For a private variable of a long term, its mixed coefficient with any other variable is zero outside the term, and inside the term it is the positive weight times the product of the two literal slopes. One of the two choices therefore gives exactly the needed mask. This adds only $`2h`$ proposals. The remaining proof of (1) uses the same base and mixed corrections. In coupling (3) the two constant trades cancel on completions and the remaining reading is a nonnegative multiple of the one generator on the unspecified part of the column. The fixed part and the column are disjoint. The fully pinned repairs have no free terms. This explains why the example comparisons do not settle arbitrary perturbations with many overlapping long terms.

## Price and signed protocol

Set a budget $`h_0`$ and use $`3^{h_0}`$ positions for the first branch, padding with unused positions or duplicating masks. The second branch can always be included. For $`h\gt h_0`$ omit the first branch. Invalid partitions or malformed data can give dummy lists. Pay for every proposed support including the strength-four designs, basis, reserve, permutations and compression in the generator. The design sizes are polynomial because only subsets through size four are retained. All elimination and deletion routines use exact reduced fractions or integer minors as in [the cost derivation](pools.md#producing-the-list). The pattern totals contribute $`O(w+k)`$ bits. The number of copies is at most $d$, so even multiplying all their common denominators has polynomial bit length. Every deletion adds one polynomial-bit factor. These bounded loops and comparisons unroll to a polynomial-size Boolean circuit in $`k,w,3^{h_0}`$ with polynomial generation time in those parameters. Binomial counting and layout checks use polynomial bit work, and homogeneous readings for differences can be multiplied by $`r(r-1)`$ using $`O(w+\log k)`$ bits. Enumerating supports and using them both count.

With $`C_0`$ total circuit gates and $`P_0=O(k^2+3^{h_0})`$ positions the [slot price](rounds.md#one-separator-for-the-stated-family) at `d49d7e35a2d3fc947eae8ecf69289e83c9002a74` is
```math
 O\left(N+C_0+P_0\left(k^2+\sum_{j=0}^{\min(2b,k)}\binom kj\right)\right).
```
Use $`b=2`$ here. At a corner every wire is forced. The supports have size $r$, so every active normalized component has singleton one on its support and the pair upper bounds force exactly the corresponding mask. Each slot has the separate rational certificate of the earlier proof. Coefficients of the lift take $`O(w+\log k)`$ bits. Generation of its rows costs polynomial time in the stated parameters. The same supports can be placed next to the other sound branches, summing all their homogeneous pair arrays to the common input. For the full box statement alone, (1) proves exact coverage with the pure list.

Decode both unsigned fields and use the **original** differences in the summation. Negative entries are impossible, every encoding of zero has zero masses, and every strict loss is excluded by addition of the separate certificates. The common winner, all ties and strict losses are preserved by the exact pair equations on all original words. Any answer is permitted in the gap. No closeness promise or layout validation substitutes for those equations.

## Verification

Run `python3 -B boxes.py` and `python3 -B ternary.py` with the cited coupling files present. The [first replay](boxes.py) includes the two parity laws with identical pairs, the $`t=2`$ tie, the exact $`-2^{-j}/8`$ loss at $`j=0,1,37,257,2048`$ and the free $`t=5/2`$ minimum $`1/16`$ from [the controls](../../../../controls.py). The positive-singleton support at cutoff four covers the parity laws, tie and free point. All the negative readings occur on a five-label set. This is a separate constant-cost branch at those sizes.

The layout test uses 18 relabelings, six requiring the exceptional last match. At fixed mass and all singletons fixed it checks 48 signed readings including the four-bit unit losses, ties and opposite neighbors with repeated literals. With the exact callback in [coupling.py](../cc-marginal-coupling/coupling.py) the allocation uses 96 genuine readings and excludes all four deficits. It explicitly represents the edge correction on a common basis. The small test uses the full base and at most two free variables. Design compression and the asymptotic cost are hand arguments.

The [second replay](ternary.py) checks 32,768 multiplicity identities, 27 fixed-profile columns including the empty choice and 61,284 support patterns under one-hit tests. [Boxes.lean](Boxes.lean) checks the multiplicity identity on true literals and the two scalar steps in the exceptional-pair argument. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The universal span statement is an inherited mathematical premise. Layout recognition, full assembly, list lower bound and resource accounting have no independent verdict here. Priority remains open.
