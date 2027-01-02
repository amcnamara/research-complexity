# A paid screen followed by a single family of smaller losses

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · author candidate · [checks](branch.py) · [fixed-library obstruction](library.md)

**Scope.** There is a polynomial branch on the fixed-mass tests and on a neighborhood with a bounded number of unresolved orientations. It works even with a single reveal, normalized weights and a strict loss surplus. There is a quasipolynomial version for polylogarithmically many unresolved orientations. Neither covers all required inputs.

Use the [signed grid](../../../../MODEL.md). Subtract **both entire fields** on every edge. Reject a negative difference, accept zero if all differences vanish. For the rest use mass $`M=\sum Y/\binom r2`$ and unnormalized loss

```math
 \ell_S(Y)=M-\frac{\sum_i\mathbf1[i\in S]\sum_{j\ne i}Y_{ij}}{r-1}+Y(E(S)).
```

Here and below a subtest that fails may abstain. Any acceptance proves safety for **one and the same array on every cut**. All testing uses integer comparisons after positive scaling. No step depends on a choice of representing law, or imposes either decision in the free region. As for every partial upper bound here, failure to accept a genuine row still needs a fallback if used in a full separator.

## A margin around a simultaneous face

Use any prescribed layout of the [coupling examples](../cc-marginal-coupling/faces.md) at `40d790857fd93590e367000b2fee15cab73212bc`. Assume $`r\ge4`$. There are at least two markers, at least $r+2$ fillers and $m$ variables with at least one label of each polarity. This gives $`m\le r-2`$. For $`x\in\{0,1\}^m`$ let $`S_x`$ contain every marker and all labels whose literal is true at $x$, with no fillers. Write $`g(j)=(j-1)(j-2)/2`$.

Take $C$ to be the sum of the pair indicators of **all** size $r$ masks hitting each $`S_x`$ once or twice. This is the cited center with its common multiplier removed. Construct $C$ by enumerating up to four nonfillers. There can be no more by the mean hit count at a fair choice. For such a pattern the minimum and maximum counts are the number of markers plus the sums, over variables, of the smaller and larger polarity counts respectively. Test both endpoints. For each pair, require its nonfillers in the pattern, then count filler completions containing its required fillers by one binomial coefficient. This takes $`O(k^6)`$ arithmetic operations after a binomial table, where $k=3r$.

Every cut outside this family has loss at least one on $C$. If it contains three fillers, include them and one marker in a completing mask. Otherwise the single-marker masks can avoid the selected fillers and force every marker. Two markers now exclude any selected filler. A pair of opposite labels by itself forces a hit, and the same pair with one marker forbids two hits. Completions can avoid selected fillers in each required test. This forces precisely a choice of one whole polarity per variable.

Compute $`L=\sum Y/\sum C`$ and require

```math
                 8D\lt L,\qquad D=\sum_e |Y_e-L C_e|.               \qquad (1)
```

Each pair coefficient of the loss has absolute value at most one. Thus all other cuts are strictly safe, and the remaining quadratic $`Q(x)=\ell_{S_x}(Y)`$ has absolute value at most $D$. There is no table of remaining signs. Read its multilinear coefficients at the origin and the single and double flips. Every step below is a test on these coefficients.

## A strict one-sided comparison

For a remaining variable $i$, the gain from switching $0$ to $1$ is $`a_i+\sum_{j\ne i}b_{ij}x_j`$. Compute its lower and upper bounds by summing the negative and positive terms separately. If the lower bound is nonnegative fix $i$ to zero and let $`2\alpha_i`$ be that bound. Otherwise if the upper bound is nonpositive fix it to one and take twice the charge to be minus that bound. Always take the first eligible variable, substitute it, and repeat at most $m$ times. With fixed choices $`v_i`$ and residual polynomial $P$ on $d$ remaining variables, telescoping gives

```math
 Q(x)\ \ge\ P(x_{\mathrm{rem}})+2\sum_{i\ \mathrm{fixed}}\alpha_i\mathbf1[x_i\ne v_i].
                                                               \qquad (2)
```

Use just **half** this gain in the lower certificate. Choose one prescribed filler as reveal, missed on every remaining cut. Use only size $r-1$ genuine masks omitting this filler as children. Complete each listed pattern by other fillers. A single marker gives zero, no nonfillers gives one, two markers and a literal give its indicator, one marker and two literals on distinct variables give their product. These identities evaluate $g$ on integer hits. Thus all charges are smaller certified losses, needing no further histories.

For $`d\le b`$ ask for equality of the coefficients of $P$ with those of a nonnegative combination of the constant, indicators, products and

```math
     g\left(\sum_{i\in I} l_i(x_i)\right),
     \qquad I\subseteq [d],\qquad l_i(x_i)\in\{x_i,1-x_i\}.        \qquad (3)
```

Use one actual label per selected literal in (3). Require the sum of weights including the single charges in (2) to be at most $M$, and add the balance to the zero child. Dividing by $M$ gives a normalized one-sided bound on survivors. This certificate never requires the child means to match the reveal conditionals. In particular it can give a strict underestimate whenever one positive charge fires. A negative reading anywhere precludes acceptance by (1)–(3).

**Why every genuine row passing (1) with $`d\le b`$ works.** In an existence proof take any representing measure. Restrict its hit counts to the fixed choices. Cancel opposite literals pairwise to a constant. Each count becomes an integer $`c\ge0`$ plus a sum $J$ of literal indicators with repetitions allowed. If $`c\ge1`$, expand

```math
                g(c+J)=g(c)+(c-1)J+\binom J2 .
```

The last term sums products over occurrences, with a repeated indicator squaring to itself. For $c=0$ remove extra occurrences one at a time. When $J$ already includes $l$, the difference $g(J+l)-g(J)=l(J-1)$ is the sum of products of $l$ with the other occurrences. This leaves (3). No term uses more than $r-1$ slots.

Delete identically zero terms before balancing. On the fair residual cube any nonzero multilinear polynomial of degree at most two is nonzero with probability at least $1/4$. Condition on all variables outside a highest-degree monomial. Its coefficient survives, so at least one assignment of its variables works. Every nonzero child here is integer and nonnegative. Averaging the bound on the **whole** choice cube therefore shows that the charged weight is at most $`4D\lt L\le M`$. The last inequality holds since $C$ has mass at least one. This proves the common weight bound even if charges and residual terms coexist.
## One physical lift and its price

Let $w$ be the registered field width. Use a single prescribed layout, or pay per layout including its description and generation. One uniform choice for the two examples below is three markers and $r-3$ single-copy pairs, another is two markers and $r-2$ pairs. More generally a polynomial, uniformly listed catalog is harmless. Rejecting the layout just disables this branch. Run the fixed-order substitutions by a bounded fan-in Boolean circuit using the two endpoint sums, prefix selection and multiplexing, with no guessed bits. Compact the surviving variables in label order. For each layout make one copy of the fixed coefficient system for each $d=0,\ldots,\min(b,m)$. Only the right-hand sides, including the available weight $`M-\sum_i\alpha_i`$, depend on the array. Set those right-hand sides to zero by circuit gates when that copy is disabled. All child coefficients are fixed integers of size $`O(k^2)`$ by expansion. Require one nonnegativity inequality for each weight, and use coefficient and balance equations. No unknowns are multiplied.

For a union of tests choose by Boolean gates the first eligible layout, allowing a direct success test to take priority. In particular this preserves completeness whenever **any** eligible layout covers a genuine input since each such layout does. Require at least one enabled success mode. Include the zero case and the negative-entry veto globally. There are $2N$ cube inequalities and four inequalities per AND including the nonnegative output bound, with NOT and final output by equations. At a corner these force every wire. The residual systems add at most $`O((b+1)(3^b+k^2))`$ inequalities per layout. Fractional inputs require no sign interpretation. The projection gives one polytope. If combined with other unrelated existential tests without deterministic priority, a bounded disjunction would have to be charged separately.

For explicit slack in the estimate take $`B_*=10(w+k^2+1)`$ bits for intermediates. Binomial counts and the center need $`O(k+\log k)`$ bits. Clear (1) by multiplying by $`\sum C`$, and scale losses, charges and balance by $2r(r-1)$. Substitution sums original coefficients with zero or one multipliers and each gain is at most a polynomial sum of original losses. These operations, bit selection, right-hand sides by binary place values and all comparisons fit this width. The lift uses $`O(B_*+k^2)`$-bit integer constants. A loose $`O(k^8 B_*^2)`$ Boolean gate budget per layout covers binomials, all edge readings at up to $`O(k^2)`$ assignments, all rounds of simultaneous slope testing and every routing operation with schoolbook arithmetic. Generation and writing all equations, coefficients and wire addresses take $`(1+3^b)\,\mathrm{poly}(k,w)`$ bit time per explicit layout, plus its listing cost. This is a lift existence bound. No algorithm for choosing real weights is assumed. The case $d=0$ just tests the remaining constant and the balance. The only paths are the bounded substitution loop and these terminal children.

## Exact controls

For a separate direct mode, put $i,j$ together when their pair values to every third label agree. This is an equivalence relation by symmetry, including the comparison at the middle vertex of a triple. Each class has equal singletons and constant internal pair value, and each pair of classes has a common cross value. If at most six classes occur, test all vectors of selected counts, using a representative prefix per class. Precompute the classes and cumulative ranks, then use $`(k+1)^6`$ count choices and at most $`O(k^2)`$ terms per choice. Disable invalid counts. The same polynomial gate budget above suffices. This tests entire orbits, with no dependence on a hidden ordering of a mask.

* The two parity laws in [controls.py](../../../../controls.py) give the same pairs. The three pairs and the unused labels form at most four classes. The mode accepts the common tie, accepts zero even through cancellations, and rejects a negative entry.
* For the two-block family the cost is just the class test and at most 66 valid count pairs. At $t=2$ it gives minimum zero. Mixing weight $`2^{-b}`$ of $t=3/2$ gives first-block loss $`-2^{-b}/8`$ and fails. At $t=5/2$ the minimum is $1/16$ and the mode accepts this free point. An integer hit count cannot have mean $5/2$ and variance zero. These statements follow by substitution in the count table, or by affine interpolation of the two endpoint minima and their shared first-block minimizer in the negative family.
* In [coupling, equation (2)](../cc-marginal-coupling/coupling.md#one-deficit-for-all-blocks) at the revision above put $`B=2^{r^3}`$. The common mass fixes $`L=B^{14}`$, and $`D\le 4m B^{11}+4`$. On the surviving family every orientation mismatch costs $`B^{11}`$. The unit trade adds a constant $-1$, $0$ or $1$ to that polynomial. Thus the full test reaches $d=0$ and distinguishes the three cases without reading any conditional law. In particular the tie is genuine by the cited construction and a four-bit move gives the forbidden constant $-1$. This also works for arbitrary partial orientations, including no pinned bits, since a zero slope can be fixed for free. At a full tie the alternative child combination is strictly cheaper on every other choice and can concentrate every reveal on **one filler**. This is a concrete departure from equality despite normalization. All other cuts were paid for in (1).

Run `python3 -B branch.py` here. The fixture construction alone uses the small mask tables of the cited source. Exact replay gave 14 signed block encodings at two cancellation shifts including $b=0,1,37,257,2048$, plus parity, zero and entry checks. It also gave 27 fixed-mass checks at $r=5$ on two variables with three markers, including all partial orientations and all three signs. The replay compares the counted center to the original mask sum, the decoded mass and all singleton sums to the tie, and the defect distance to four bits. See [library.md](library.md) for the other two output counts. This is finite verification of the formulas, without a generated full circuit or independent proof review.
