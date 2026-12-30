# A list of signed lift readouts cannot follow all fixing faces cheaply

**Finite statement.** All count parameters are integers. Use $`n\ge k+2`$ and $`r=4\lfloor k/4\rfloor\ge4`$. Fix **one** set of $k$ bit positions to discard and keep $`n-k`$ bits with their products. Consider $`H\ge1`$ answers. Each takes the maximum or the minimum, fixed per answer, of

```math
\langle w,y\rangle+\beta
```

over its own fixed feasible polyhedron, where $`(y,\beta)`$ is an arbitrary signed affine readout of the variables. Allow any real coefficients, equations, auxiliary dimension, unbounded lifts and sharing. A single common feasible system with many readouts is allowed. Use $`b\ge1`$ as an upper bound on inequalities per answer. Joint constraints count in the system defining an answer. Different optimizations on the same lift count as different answers. Only the chosen answer needs a finite optimum. A common additive scalar affine in the price can be absorbed into the readout.

Let $`C_n`$ be the hull of all singles and pair products of binary inputs. Suppose **at every test price below at least one answer has absolute error at most one for $`h_{C_n}(w)`$**. The correct index may depend arbitrarily on the whole price. Other answers can err on either side. Then

```math
\frac{1}{r+1}
\le H\,2^{-r}+8Hb\exp\!\left(-\frac{r}{8\cdot58^2}\right).
```

Thus $`Hb=2^{\Omega(k)}`$. The tests are explicit integer directions of magnitude polynomial in $`k,H,b`$. Each one exposes an actual face fixing the $k$ discarded bits and leaving the complete projected $`C_{n-k}`$. There is no assumption that an answer's image lies in $`C_n`$, or that one index serves an entire normal cone.

For exact real inputs the same conclusion follows. The result prices completion models in which a lift readout has to give the right objective value on these exposures. It allows signs on arbitrary shared auxiliary variables and on the whole optimized value. A signed combination of multiple separately optimized values generally falls outside this model.

## Test family

Order the discarded bits first. Use the first $r$ of them, $`d=r(r+1)/2`$ singles and pair coordinates in total, and set $`t=r/4`$. Give each remaining discarded bit singleton price $`-1`$ and all unmentioned entries zero. This fixed padding only changes the readout intercept. In the rest of the proof $`w,y`$ denote the $d$ active entries. Write $`c(x)`$ for the binary correlation generator on a subset $x$ of the $r$ positions.

For every subset $A$ take the row $`v_A`$ with single coefficients $`2t-1`$ on $A$, pair coefficients $`-2`$ inside $A$ and zero elsewhere. For each $x$ with $`|A\cap x|=t`$ test the following entire grid. Put

```math
\begin{aligned}
L&=2^{14}b^2 r^4,\qquad R=2LdH+1,\\[0pt]
T&=L\bigl(1+d(dR+R+1)\bigr),\\[0pt]
w&=T v_A+s_x+u,\qquad u\in\{0,\ldots,R-1\}^d .
\end{aligned}
```

The singleton entries of $`s_x`$ are $`dR+1`$ on $x$ and $`-(dR+1)`$ off $x$, with pairs zero. All scores are within radius $`3r^2T`$, since $`\|v_A\|_1\le2r^2`$ and $`\|w/T-v_A\|_1\le1/L`$. The identity

```math
t^2-v_A\cdot c(z)=(t-|A\cap z|)^2
```

shows that $x$ maximizes the first term. The singleton preference beats any advantage from $u$ for every other $z$. Thus the true value is $`w\cdot c(x)`$ on this entire grid, with the prescribed discarded word unique and all retained words tied. Every grid price uses the same selector. The number of tests can be exponential. The conclusion uses correctness on each individually.

## Obtaining one nearly correct slope without fixing the index

Color each grid point by a correct answer. Some point has same-color witnesses at distance at least $L$ in both directions on **every** coordinate line through it. Indeed on each line at most the first and last $L$ occurrences of each color can fail this condition. The union of the exceptions has at most $`2LdHR^{d-1}\lt R^d`$ points. [Contacts.lean](Contacts.lean) proves this by recording axis, side, color, residue modulo $L$ and the other coordinates.

At this center $w$ take any optimizing readout $`(y,\beta)`$ of its color $i$. A finite optimum of a feasible LP is attained. On changing price by $`a e_j`$, the same point predicts a change $`a y_j`$. For a maximum, the true answer at the changed price is at least that prediction including the base value. The two unit errors thus give $`a(y_j-c(x)_j)\le2`$. For a minimum the inequality reverses with error $`-2`$. Using both signs with $`|a|\ge L`$ gives

```math
\|y-c(x)\|_\infty\le2/L,\qquad
|\beta|/T\le(1+6r^2)/L .
```

The second estimate follows from the center error and $`\|w/T\|_1\le3r^2`$. Also $`|f_i(w)/T-t^2|\le2/L`$ for the returned optimum $`f_i(w)`$.

For each index $i$, let $`U_i`$ be all rows and $`V_i`$ all columns of pairs giving this index at a selected center. These rectangles cover every pair with intersection $t$. For each $`A\in U_i`$ keep just one center $`w_A`$ from that row. For each $`x\in V_i`$ keep just one feasible lifted point from that column, with output $`(y_x,\beta_x)`$. The row and column may originate in **different** grids. The bounds just proved hold for their entire cross product because the feasible lift and readout stay fixed.

## The slack test

Write $`\sigma=1`$ for a maximum, $`-1`$ for a minimum. On this rectangle the nonnegative matrix

```math
S_{A,x}=\sigma\bigl(f_i(w_A)-w_A\cdot y_x-\beta_x\bigr)/T
```

obeys

```math
\left|S_{A,x}-\sigma(t-|A\cap x|)^2\right|\le
\eta=\frac{16r^2}{L}.
```

In fact the separate errors in units of $`1/L`$ are at most $2$ for the optimum, $1$ for changing the row at $`c(x)`$, $`6r^2`$ for the slope and $`1+6r^2`$ for the intercept. A minimum therefore allows only intersection $t$ throughout its rectangle. For a maximum, entries at intersection $t$ are at most $`\eta`$, all others are at least $`1/2`$, and every entry is at most $`M=2r^2`$.

The matrix is a sum of at most $b$ nonnegative rank-one terms. Use any optimal dual multipliers for the signed maximization on each row, multiplied by the slacks of the kept feasible lifts in the columns, scaled by $`1/T`$. Free equations give zero slack. This is the usual LP argument underlying [Yannakakis's factorization theorem](https://www.tcs.tifr.res.in/~prahladh/teaching/2011-12/comm/papers/Yannakakis1991.pdf#page=17). It uses no rationality or height bound.

For each term take the product of the rows and columns where it has an entry at least $`\tau=1/(2b)`$. They cover every off-intersection entry of a maximum. Everywhere in one product the term exceeds $`\eta`$, since two entries at least $`\tau`$ have product at least $`\tau^2`$, equal to the product on the opposite corners, each bounded by $M$, and $`\eta M\lt\tau^2`$. Hence every such rectangle avoids intersection $t$ entirely.

## Counting

Use [Karamanlis and Dodos, Theorem 1.1, equation (1.3)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/forbidden-sparse-intersections/A26EB22B5CD8BD135BFCBABE4BC3AFD1), published 26 June 2025, on two families of subsets of $r$ elements with no cross intersection of size $t$. Their product of uniform measures is at most

```math
2\exp(-r/(8\cdot58^2)).
```

This is the specialization $`p=p'=1/2`$, forbidden size $`r/4`$. This external published bound is the quantitative dependency. The qualitative exponential conclusion also follows from the cross version of Frankl–Rödl cited there. Thus at most $`2b4^r\exp(-r/(8\cdot58^2))`$ off-intersection pairs lie in $`U_i\times V_i`$.

To see why a large rectangle must also have many such pairs, let $s$ be its size and $a$ its number of off-intersection pairs. The sum of $`(-1)^{t+|A\cap x|}`$ on the rectangle is at least $`s-2a`$. Its absolute value is at most $`\sqrt{2^r s}`$ by Cauchy–Schwarz. The full sign matrix has orthogonal rows of squared norm $`2^r`$, by toggling a bit where two rows differ. Since $`\sqrt{2^r s}\le(2^r+s)/2`$, we have $`s\le4a+2^r`$. This handles minimum answers too.

The number of pairs with intersection $t$ is $`\binom rt 3^{r-t}\ge4^r/(r+1)`$, the largest bin in the binomial distribution of parameters $`r,1/4`$. Sum the rectangle bounds over the $H$ possible indices and divide by $`4^r`$. This proves the statement.

## Implications for cancellation

* If $`C_n+Q=R_+`$ and $`R_+`$ has a lift with $b$ inequalities, suppose a menu of $H$ arbitrary affine functions includes a unit-accurate value for $`h_Q`$ at each test. Subtract each affine function from the positive support. These are $H$ readouts of **the same lift** and one must be correct. Thus the lower bound applies, even if the guesses are unrelated to points of $Q$. Similarly a menu correcting the other side with affine functions yields minima. Linear preprocessing and fixed shifts of the price can be absorbed into the readout when affine in the queried variables.
* Adding a common term to both sides preserves the implication whenever the new positive budget and affine menu meet these premises. The [universal external addition](windows.md) needs no such price agreement with the target. Its polygon can survive as a factor of an exposed sum without the sum having the target's supporting value.
* An invertible coordinate change pulls back the same test through the inverse transpose. For integer tests after a rational change, clear the denominators of the price map and charge the enlarged radius. For support differences with no intercept this scales the correct value by the same factor. For the general intercept model the statement concerns the transported prices, or an explicitly rescaled intercept. An uncontrolled real change of units need not preserve a finite integer box.

The result is an obstruction to a list of affine output optimizations. It does not lower-bound arbitrary pairs of optimized supports, nor the cost of obtaining a new pair in which an entire common term has been removed. The estimates charge readout count times maximum lift size. A shared lift need not be copied for each evaluation.

## Checks

Run `python3 -B contacts.py` here. It checks the line bound including a shorter failing grid, multidimensional colorings, 20520 exact row contacts with all four-bit and sampled eight-bit forcing prices, 65536 small parity rectangles and 200 rank-one tests. [Contacts.lean](Contacts.lean) checks the arbitrary-color grid lemma, the supporting-slope estimate and the rank-one cross test. The assembly through LP duality, the external forbidden-intersection theorem and the final count are outside the formalization.
