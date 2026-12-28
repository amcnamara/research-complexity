# Packing many small observations into one accepting square

Use the [square fields and sign rules](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md), [one-isolate translation](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and the [physical universal machine](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). Fix an accepting schedule
```math
 s=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad k=\lceil C\log_2 n\rceil
```
for any fixed positive $C$. The construction also works for the [two-state waiting control](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md) at odd sides, with its own fixed compiler constants.

**Claim.** There is a legal infinite cell array with neither axis, with the following property at all sufficiently large such sizes. Take up to $k$ rectangles of this array, allowing repetitions, each of height and width at most $w$ for any fixed $`w=O(k+1)`$ with $`w\ge2`$. One genuine accepting square contains copies of them all, with disjoint row ranges. We may separate those ranges by $w$ and keep the copies at least $w$ from the edges. The square's auxiliary fields may depend on the whole list. There are no comparisons of the rows between rectangles.

## Where to place a rectangle

In the universal [joint ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#joint-transition-ledger), use the interior of Return. Each interior step moves left along the marks, at all active heads, with fixed reads and state, and with the test still idle. Use the repeating instruction there, taking the same indexed copy on repeated reads. This gives a run of length $`j-O(1)`$. The same proof permits any fixed bounded period in this interval. During Return the columns starting at $`\lfloor s/2\rfloor`$ for the next $w$ cells are blank and unvisited and have positive sign. Indeed the row index and every head position so far are $`O(j)`$. For the waiting control use an interval in the first third of the rows, with period two, before the accepting stop. The heads stay at zero.

Use constant positive sign on the infinite plane, no $X$ or $Y$, blank symbols, no heads and the periodic instruction sequence just described. Away from the axes a headless cell copies its symbols and receives no head. The tag tests impose matching instructions across a row and the correct state changes. Reads and movement bounds are tested at heads. This gives all nonarithmetic fields, including the actual instruction indices. The placement only needs to match the vertical offset modulo the fixed period. There is a row interval of length at least $`s^\gamma`$ available for some fixed $`\gamma\gt0`$ in either case.

## Freedom in the carries

Write $`\theta=\log_6 2`$. At row $y$ take
```math
 z_y=\{z_0+y\theta\},\qquad \alpha_y=6^{z_y}.
```
Double for $`\alpha_y\lt3`$, divide by three otherwise, using $`(p_y,q_y)=(2,1),(1,3)`$ respectively. Thus $`q_y\alpha_{y+1}=p_y\alpha_y`$. Choose $`\alpha_0`$ irrational in $`(1,6)`$ so every row slope is irrational. On the whole plane take intercepts $`0\le\beta_y\lt1`$ and integers $`a_y`$ with
```math
 e_y=p_y\beta_y-q_y\beta_{y+1}+a_y
 =\begin{cases}1/2&\text{on doubling},\\[0pt]0&\text{on division}.\end{cases}
```
Forward one may use the fractional part of $`2\beta_y-1/2`$ or $`\beta_y/3`$, respectively. Backward both congruences admit a predecessor by reduction modulo one. Set
```math
 F_{y,i}=\lfloor i\alpha_y+\beta_y\rfloor,\qquad
 C_{y,i}=p_y F_{y,i}-q_y F_{y+1,i}+a_y.
```
Use digit $`F_{y,i+1}-F_{y,i}`$ and carries $`C_{y,i},C_{y,i+1}`$. The digit is in $`[1,6]`$, the vertical relation follows by subtraction and horizontal matches are exact. Since
```math
 -p_y+e_y\lt C_{y,i}\lt q_y+e_y,
```
the same finite tables work for **any** $`e_y\in[0,1]`$ on doubling and $`e_y=0`$ on division. Translating the origin of columns by $u$ replaces $`\beta_y`$ by $`\{u\alpha_y+\beta_y\}`$ and $`a_y`$ by $`C_{y,u}`$. This keeps $`e_y`$ unchanged.

## Preserving the same finite array on a nearby orbit

Increase each rectangle to columns $`0,\ldots,w-1`$ in its own translated coordinates, and include the next row of floors for the last carries. Group the rows into pairs joined by a division and remaining singletons, including the necessary partner rows at the ends. There are no adjacent divisions. In a pair with upper index in time $`y+1`$ the intercept is $`(\beta_y+a_y)/3`$, where $`a_y\in\{0,1,2\}`$. All other joins are doublings.

For a singleton or first row of a pair let $`b=\beta_y`$ and $`\alpha=\alpha_y`$. Its required floors at all $`0\le i\le w`$ impose lower inclusive and upper exclusive bounds on $b$ with endpoints $`u-i\alpha`$ for integers $u$. The second row of a pair has floors of $`(i\alpha+b+a_y)/3`$, giving endpoints of exactly the same form. Include the bounds zero and one. All integers $u$ needed have absolute value at most $`10(w+1)`$. An order change between endpoints requires a rational slope with numerator and denominator bounded in absolute value by $`20(w+1)`$. Coincident identical functions remain identical.

Keep these rational thresholds uncrossed in every block, preserve the multiplier choices, and move each slope by less than $`1/(100w)`$. Every feasible interval for $b$ still has positive length, even when the old value equalled its lower bound. Each endpoint moves by less than $`1/100`$. Choose $b$ within $`1/50`$ of its original value independently in each block. In a pair take the prescribed second intercept. Keep the same translated integers $`a_y`$ inside the window. On division the error is zero and on doubling it changes from $`1/2`$ by less than $`3/50`$. Thus the original digits and both carries hold throughout the rectangle, including at its right edge. This freedom on **each** doubling avoids having to reproduce an exponentially long horizontal phase by a short translation.

## Quantitative room

For a starting angle in $`[0,1)`$ impose all the preceding thresholds on offsets $h$ from $`-2`$ to $`w+2`$. Include slopes one, three and six, and subdivide slopes in $`[1,6]`$ also at multiples of $`1/(200w)`$. It suffices to take all rationals there with numerator and denominator at most $`2000(w+1)`$. The circular breakpoints are
```math
 \log_6 r-h\theta\pmod1.
```
No starting angle from our infinite array hits a breakpoint. The gap between any two distinct points is at least
```math
 \delta=\exp(-C_1\log^2(w+2)).
```
Indeed after multiplying by $`\log 6`$, a nearest difference has form $`\log(r/r')-(h-h')\log 2-b\log 6`$ with $`|b|=O(w)`$. Apply [Baker and Wüstholz](https://doi.org/10.1515/crll.1993.442.19) in the [form of Chim, Pink and Ziegler, Theorem 2, p. 3](https://arxiv.org/pdf/1604.04719#page=3). The field is rational, the two fixed logarithms have bounded heights and the varying rational has logarithmic height $`O(\log(w+2))`$. The coefficient contribution is $`O(\log(w+2))`$. Omit a logarithm of one and any zero terms. The form is nonzero by distinctness. Two fixed logarithms alone likewise give $`\lVert hP\theta\rVert_{\mathbb R/\mathbb Z}\ge c_0(h+1)^{-C_2}`$ for integers $`h\ge1`$ and the fixed positive instruction period $P$, by irrationality. All constants here can be made effective.

Consequently from **any** initial angle the step $`P\theta`$ hits the required open interval within $`\exp(O(\log^2(w+2)))`$ steps. Among multiples up to $`\lceil4/\delta\rceil`$ take a nonzero step with distance at most $`\delta/4`$ from an integer by pigeonholing. The lower bound just proved bounds the reciprocal of its distance by a polynomial in $`1/\delta`$. Repeating that step through a turn suffices in either direction.

Choose the target square's slope orbit once. Use these hits successively, allowing the required instruction residue, partner rows and gaps. Since $`w=O(\log s)`$, even $k$ searches and gaps use $`s^{o(1)}`$ rows. In common coordinates with column origin at $`\lfloor s/2\rfloor`$, fill all chosen blocks as above. Complete every unused division pair with any first intercept and the second equal to one third of it. Fill unused singletons arbitrarily. At unprescribed doublings choose an integer shift putting the error in $`[0,1)`$. One extra row may be used for the last carries. The formulas now work on **all** columns of the square, including negative offsets. Cuts entering column or row zero need no carry match in that direction. Keep the genuine computation on the square. This proves the claim.

The multiplier background is [Siefken, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572#page=4). The [earlier periodic construction](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/sizes.md#legal-fields-periodic-in-height-on-a-finite-width) arranges repeated rows across the width. Here only prescribed finite rectangles have to be reproduced, with independent origins in time.
