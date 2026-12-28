# A free square needs more than its entropy

PRIOR · [Realization](../../../../../../OBLIGATIONS.md) · [Literal count](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md) · [Required precision](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md) · [Integer checks](seams.py) · [Lean](Accuracy.lean)

**The exact bulk value, even multiplied by the exact terminal factor, underestimates the literal count by a factor of at least $`\sqrt 2`$ for every $`w\ge2`$.** This rules out that substitution on every unbounded padded subsequence. It leaves estimates with additional finite boundary information open. The following is a comparison with published entropy and approximation results, conditional on the cited compiler for the application to graph counts.

## What the limit theorem really gives

Take the literal 192 records per site. There is one digit in $`\{1,\ldots,6\}`$, one of $`D=(2,1),N=(1,3)`$ as pair $`(p,q)`$, and two carries in $`\{-1,0,1,2\}`$. Horizontal neighbours agree on the pair and share the intervening carry. For upper digit $u$, lower digit $v$ and upper carries $a,b$ in left-to-right order require

```math
pu-qv=b-a .
```

At the cut neither direction wraps. Both horizontal end carries are summed independently subject to the internal equations. There is no incoming row above the top or outgoing row below the bottom. Sum both boundary digit rows. The last row's pair and carry string give $`F_w=2\cdot4^{w+1}`$ independent choices after the digits. Write $`A_w=F_w Z_w`$ as in the [original mass factorization](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md).

With natural logarithms, [Hochman and Meyerovitch, Theorem 3.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p12-p.pdf#page=9) applies directly. Impose the same two nearest-neighbour tests on the plane, checking all internal edges of each two-by-two window. Local admissibility on a square is exactly the test above, including the vacuous test at side one. Plane patterns exist by the slope construction below. Thus the topological entropy $h$ of this particular shift satisfies

```math
h=\lim_{s\to\infty}\frac{\log A_s}{s^2}
 =\lim_{s\to\infty}\frac{\log Z_s}{s^2}.
\qquad (1)
```

The second equality uses $`\log F_s=O(s)`$. No extension of every finite square to the plane is being assumed. The theorem gives convergence from above and upper semicomputability. It does not specify the finite remainder at a given precision.

## A strict loss on the actual boundary

Fix $`w\ge2`$. Reflect a $`Z_w`$ filling in the column order, reversing each carry sequence and replacing each carry $a$ by $`1-a`$. The alphabet is closed under this operation. Each difference becomes $`(1-a)-(1-b)=b-a`$. This is an involution because both horizontal ends are free.

On the first nonterminal row let $x,y$ count fillings whose left carry is nonpositive or positive respectively. Reflection makes the corresponding right counts $y,x$. In two independently chosen blocks joined horizontally, the shared carry on this one row has to agree. The number $M$ of ordered pairs passing that test satisfies

```math
M\le yx+xy\le (x+y)^2/2=Z_w^2/2 .
\qquad (2)
```

For even $k$, split a square of side $kw$ into $`k^2`$ such blocks, retaining all digits and deleting pair and carry fields on each block's final row. The resulting $`Z_w`$ fillings must pass (2) on $`k^2/2`$ disjoint horizontal pairs. The loss of information in this restriction has a separate bound. On each of the $`k-1`$ deleted nonterminal rows of the large square choose one pair and one left carry for the entire width. The digits on both sides of that row interface are already present. The equation then forces every successive carry, with at most eight completions in all for that row. The large square counted by $`Z_{kw}`$ already omits its own terminal fields. Hence

```math
Z_{kw}\le 8^{k-1}(Z_w^2/2)^{k^2/2}.
\qquad (3)
```

Take logs, divide by $`(kw)^2`$ and use (1) along even $k$. In particular

```math
\log Z_w-hw^2\ge \tfrac12\log 2,\qquad
\frac{A_w-F_w e^{hw^2}}{A_w}\ge 1-2^{-1/2}.
\qquad (4)
```

Removing the terminal choices already changes the count at side one from $192$ to $6$. Even after putting them back, (4) gives a constant relative error for the bulk substitution. It does not exclude more detailed strip or surface expansions.

## Why stronger published hypotheses matter

For any slope $`x\in[1,6)`$, take the next slope $`x'=2x`$ below three and $`x'=x/3`$ otherwise. This bijection allows a doubly infinite sequence. At integral column $i$ use the increment of $`\lfloor ix\rfloor`$ from $i$ to $`i+1`$, and left carry $`p\lfloor ix\rfloor-q\lfloor ix'\rfloor`$. The latter lies strictly between $`-p`$ and $q$. The differences give precisely the required equation. Thus either multiplier can occur at a specified site even on the plane.

* [Marcus and Pavlov, Definitions 3.6 and 5.1](https://personal.math.ubc.ca/~marcus/pubs_electronic/Marcus_Pavlov_pub.pdf#page=10) require special attention. Two individually admissible sites with opposite multipliers on the same row cannot coexist at any separation. Strong irreducibility fails. Two globally admissible neighbour boundaries with those different horizontal modes force disjoint supports at the centre. The single-site variation parameter is $`q(\Lambda)=1`$, violating $`q(\Lambda)\lt p_c`$. [Theorems 7.1–7.2 and 8.1](https://personal.math.ubc.ca/~marcus/pubs_electronic/Marcus_Pavlov_pub.pdf#page=27) estimate limiting pressure using differences of strip eigenvalue logarithms with prescribed constant or periodic rows. For precision $`2^{-r}`$ the computability bound includes $`J^r`$. Neither the target nor that bound supplies the requested guarantee.
* For the uniform measure on the finite square, pin **one** site to each of two feasible records with opposite multipliers. Every coupling disagrees on the entire row, hence costs at least $`w-1`$ even counting only unpinned sites. Also, pinning the two ends to different modes across a free interior is infeasible. These fail constant coupling independence and permissivity in [Chen, Feng, Guo, Zhang and Zou, v2, Definitions 2 and 9, Theorem 4](https://arxiv.org/pdf/2410.23225v2#page=3). Their homogeneous interaction model would itself require a representation of the two directed edge tests.
* The opposite end has conditional total variation distance one even at distance $`w-1`$. This violates [Li and Yang, v3, Definition 1.1](https://arxiv.org/pdf/2609.12352v3#page=3) even with a polynomial prefactor in $`w^2`$. [Theorem 1.4](https://arxiv.org/pdf/2609.12352v3#page=4) requires positive interactions with a contraction bound. Forbidden local pairs here have weight zero. Both finite approximation theorems charge polynomial dependence on inverse error. These countertests concern the literal variables. A different representation would need its own proof.

## Units, certification and the padded subsequence

Use $`w=2j+4+(j+2)^d`$ for the fixed positive integer $d$ of the [timer](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md). Charge all binary output, including exponents or the integer bit length. A deterministic rational report must have a proved error guarantee. Any needed rounding or verification counts against polynomial time on $`1^w`$.

| Supplied quantity | What follows |
|---|---|
| Exact $`A_w`$ or $`Z_w`$ | $`A_w\le192^{w^2}`$ fits polynomially many bits. The [column calculation](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/schedules.md) gives $`2^{2w+O(w/\log w)}`$ bit time. That price is for a specific method. |
| Absolute error bounded by a known constant in $`A_w`$ | Once the error is below $`F_w/2`$, round to the nearest multiple of $`F_w`$ for exact recovery. Finitely many exceptions can be computed directly. |
| Absolute error bounded by a positive constant in $`A_w/192^{w^2}`$ | Horizontal checks alone leave at most $`(6^w F_w)^w`$ arrays. The density is at most $`8^{-w(w-1)}`$, so zero eventually suffices for this guarantee. |
| Absolute error in the **finite** value $`w^{-2}\log A_w`$ | A sufficient tolerance is $`2^{-j-3}/w^2`$. On exponentiating, the relative error is at most $`2^{-j-2}`$ by $`e^u-1\le 2u`$ for $`0\le u\le1/2`$. Reserve additional error for the numerical evaluation. A fixed tolerance or (1) cannot certify this. |
| Multiplicative approximation scheme polynomial in $`1/\epsilon`$ | Substituting $`\epsilon=2^{-j-1}`$ incurs an inverse tolerance $`2^{j+1}`$ while $w$ is polynomial in $j$. The stated bound cannot certify polynomial unary time. |

For the finite logarithm row, even direct rational Taylor summation suffices. Its argument $u$ has $`|u|=O(w^2)`$. For $`r\ge 6\max(1,|u|)`$ the absolute tail from degree $r$ is at most $`2(e|u|/r)^r\le2^{1-r}`$. Choose $`r\ge j+6`$ as well. A common denominator dividing $`r!`$ times the input denominator to power $r$ has polynomial bit length. The exact target is at least one.

**A lower estimate and a two-sided estimate differ.** Assume [equations (14)–(16)](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md) at $`n=2cw^2`$. One exact coefficient divided by $`n!`$ gives $`P=A_w H`$ with $`H=H_{w-1}`$. Put $`t=2^j`$. Given $`0\lt D\le A_w\lt(1+1/t)D`$ and $`H\le t`$, use $`\lfloor P/D\rfloor`$. The bit length and first $`j+1`$ bits suffice this way. A two-sided report $z$ with $`|z/A_w-1|\lt1/t`$ can be ambiguous on the abstract cap alone. For $`t\ge2`$, take $`P=t(t-1)`$ and $`z=2P/(2t-1)`$. Both $`H=t`$ and $`H=t-1`$ give integral factors and relative error $`1/(2t-1)\lt1/t`$. This example tests a scalar inference, without positing two possible counts for one fixed square.

For the **actual** clock, $`\mathrm{bin}(j)=1y`$, with $`|y|=2|e|+2|x|+2+a`$ on a valid parse. Here $e$ is the table, $x$ the input and $a$ the time exponent. For a positive count, the earlier bound and $`|e|\le 2^{2|e|}`$ give

```math
\log_2 H\le 2^a |e|\le 2^{|y|-2}\le j/4,
\qquad H\le 2^{\lfloor j/4\rfloor}.
\qquad (5)
```

The last bound uses integrality of $`2^a |e|`$. For $`j\ge2`$ this gives $`2H+1\le t`$. Thus $`2H|z-A_w|\lt A_w-|z-A_w|\le z`$, and rounding $`P/z`$ to the nearest integer works. Invalid parses have no histories, including $`j=1`$. This is a sufficient recovery statement assuming the specified unique tally, legal index choices, deterministic hold and single stop.

On [the padded inputs of (17)](https://github.com/amcnamara/research-complexity/blob/10130cc4edba34b4128c5d863232284737bf2c72/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits/normalization.md), let $`\ell=|\mathrm{bin}(m+1)|`$ for a unary source length $m$. With the stated binary branching and $`2^{K\ell}`$ step budget, $`H\le 2^{2^{K\ell}}`$. Hence a two-sided relative tolerance strictly below $`2^{-(2^{K\ell}+2)}`$ already suffices by the same inequality. For a fixed rational $`\eta\gt0`$, $`\lceil w^\eta\rceil`$ precision bits suffice on the prescribed codes by choosing the ignored suffix length $`L\ell`$ with $`2Ld\eta\gt K+2`$. Indeed $`w\ge j^d\ge2^{2Ld\ell}`$. The resulting $j,w,n$ are polynomial in $`m+2`$ because $`|y|=O_{e,K,L}(\ell)`$. This is a weaker accuracy target for extracting the count, separate from obtaining $`2^{-j}`$ accuracy itself. The inverse tolerance still exceeds every polynomial in $`m+2`$. An unspecified infinite set of good widths would need a polynomial-time map to such codes preserving the path count for each input.

## Checks and limits

Run from the repository root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-digits
python3 -B "$here/seams.py"
(cd lean
 export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
 "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/Accuracy.lean")
```

[seams.py](seams.py) sums adjacent digit rows and checks reflection by exact endpoint counts. For sides two and three it found $`Z_w=576,222474`$, respectively, with $`82664`$ and $`12316771344`$ ordered pairs agreeing on the first carry across the join. It checked the two-sided ambiguity with a common extra factor $`2t+3`$ for $`2\le j\le100`$ and ran 2,376 rational rounding trials. [Accuracy.lean](Accuracy.lean) verifies local carry reflection, the arithmetic in (2), the spare factor from the integer cap in (5) and the nearest-integer inequality after clearing denominators. The axiom union is `propext`, `Classical.choice` and `Quot.sound`. Counting by restriction, all limits, source applicability, bit costs and clock premises remain hand arguments. No polynomial unary estimate or general obstruction to one follows.
