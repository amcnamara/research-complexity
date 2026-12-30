# Geometry · cancellation-dec30 · Variation among witnesses for the same winning word

**Supervisor candidate, hour five.** At polynomial cost almost every disjoint probe forces order $`n/\log n`$ independent directions among witnesses for **one word**, even when the witnesses are chosen after the probe and only coordinates charged there count. The test applies separately to the signed and common positive models. It gives no unrestricted improvement to counting. It quantifies a requirement for reusing the same lift across prices. See the [register](../../../../../OBLIGATIONS.md), [BRIDGE residuals](../tickets/ordered-residuals/residuals.md) at `5c656217e` and [BOOLEAN joint rank](../tickets/all-continuations/joint.md) at `276901fd1`. Joint dimension over many words can hide this requirement.

## The two lists

Identify words with subsets of $`[n]`$. For each nonempty $A$ take the price on singles and unordered pairs whose value on the vector $`p(x)`$ of singles and pair products is $`2j-j^2`$ for $`j=|A\cap x|`$. The maximum is one. For **each** disjoint pair $`(A,x)`$ choose anew one witness for every $B$ with $`|B\cap x|=1`$. Each price has a fixed set of marked slots with strictly positive weights. A witness for $B$ vanishes on its marks. Restrict that witness to the marks of $A$ and multiply there by the weights of $A$. Call this a paid vector. Its coordinates sum to at least one.

* **Signed.** Take a graph with $G$ physical maxima, real affine work and arbitrary reuse. Uniformly bounded additive error on all real prices disappears by scaling each input by a positive scalar tending to infinity and dividing all values by that scalar. Replace each binary maximum by an affine bypass and one positive part. Substitute affine wires to obtain $`s=Lw+Nh`$, $`h=[s]_+`$ with strictly lower triangular $N$ and output $`a\cdot w+\beta\cdot h`$. At the price of $B$ take an incident open execution with gradient $`p(x)`$. Such a region exists by perturbing toward a price strictly exposing this word and avoiding the finitely many region boundaries. Take a recurring region along a sequence tending to the price. Persistent ties admit either bit on that region. With bit mask $u$, set $`v=\beta+N^\top\delta`$, $`\delta_i=u_i v_i`$ in reverse order. Then $`p(x)=a+L^\top\delta`$. Use the two slots $`(\delta_i,v_i-\delta_i)`$ with weights $`([-s_i]_+,[s_i]_+)`$ evaluated at the row price. Strict signs persist into incident regions, hence the required zeros. The sum at price $w$ is $`\beta\cdot h-\delta\cdot Lw`$ by cancellation of the two $N$ terms. At $A$ this equals one. At most one slot per gate is marked. This holds for any compatible choices.
* **Positive.** Use one nonnegative width $b$ representation of exact slacks of $`C_n+Q`$ at these prices for all $`p(x)+z`$, $`z\in Q`$. For each $B$ choose any maximizing $z$ of the addition there and a column for this sum. Row coefficients give the weights, fixed for all witnesses. Tightness at $B$ gives the zeros. At $A$ the sum is one plus the deficit of $z$ on the addition. Equivalently take any feasible point above the sum in a lift, its inequality slacks as the witness and a fixed optimal dual per price. Linear programming duality applies with free equations and unbounded fibers since the visible optimum is attained and finite. The dimension tested below concerns actual slack columns. It puts no restriction on the dimension of the addition.

## Local approximation implies a small certificate

Say a pair passes at level $k$ if some choice as above allows approximation of all its paid vectors in **one** affine space of dimension at most $k$. Allow errors bounded in absolute value at each slot by $`e_i\ge0`$, the same envelope for all $B$ in the list, with $`\eta=\sum_i e_i<1/2`$. Choices, space and envelope may all vary with $`(A,x)`$. The empty list passes.

There is then a set $J$ of at most $`k+1`$ marks of $A$ meeting the nonzero coordinates of every chosen witness. Use the empty certificate for the empty list. Otherwise the hull of the approximants has coordinate sum at least $`1-\eta`$. In coordinates on the affine space intersect this hull separately with each slab $`|z_i|\le e_i`$. The total intersection is empty since there the sum is at most $`\eta`$. Finite Helly gives at most $`k+1`$ of these convex sets with empty intersection. Any witness vanishing at those slots would put its approximant in that intersection. For exact lists one can instead choose a vector vanishing on previously chosen slots and pick a new nonzero slot until impossible. The triangular minor bounds the number chosen by the linear dimension, at most $`k+1`$.

The half-unit constant is sharp for this abstract certificate argument. Take $m$ vectors each zero at its own coordinate and $`1/(m-1)`$ elsewhere. The constant vector with entries $`1/(2(m-1))`$ works at level zero with budget $`m/(2(m-1))`$ tending to one half. No singleton hits all vectors.

## Counting

For each $J$ use the rectangle of all rows marking every element of $J$ times all words for which **no** winning row marks every element of $J$. A passing pair belongs to this rectangle because the witness at any such winning row would vanish on $J$. The rectangle excludes every singleton intersection, independently of any choices. Cover the empty row by a further rectangle. The number of available certificates is at most

```math
 K_k=\sum_{j=0}^{k+1}\binom bj
 \quad\text{or respectively}\quad
 K_k=\sum_{j=0}^{k+1}2^j\binom Gj
```

in the positive or signed model. [Kaibel and Weltge, v6, Lemma 1 and proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) bound the disjoint pairs in each such rectangle by $`2^n`$. Thus the passing fraction among $`3^n`$ disjoint pairs, including the empty row for free, is at most $`(1+K_k)(2/3)^n`$. This rectangle estimate is prior. The additional step is extracting its labels from approximate, locally reselected witnesses. Priority for this combination is open.

For words passing on every disjoint probe, any shattered set of size $s$ satisfies $`(3/2)^s\le1+K_k`$. Restrict rows to this set and take one representative per projection. Both disjointness and winning are preserved, so the same rectangles cover all smaller disjoint pairs. Hence there are at most $`\sum_{j\le\log_{3/2}(1+K_k)}\binom nj`$ such words by Sauer's bound. Indeed deleting one coordinate counts the union and intersection of the two sections, of shattering dimensions at most the old dimension and one less respectively, giving the binomial recurrence.

At polynomial cost choose $`k=\lfloor c n/\log n\rfloor`$ with $`c>0`$ small enough for the polynomial exponent. The passing fraction is exponentially small. For $`k=o(n/\log n)`$ at most $`2^{o(n)}`$ words pass everywhere. Since the paid vectors are affine images of the backward coefficients or slack columns, the exact obstruction applies to those unweighted witnesses too. Conversely constant level on even a constant fraction requires exponential cost. A full tournament over the words has a fixed path witness per word at every winning price, and the simplex lift with zero addition has a fixed column. Both use exponential cost. These bounds neither sum dimensions across probes nor rule out large variation with shared gates.

## Coverage

[Lean](WinnerVariation.lean) checks the convex hitting implication using Mathlib's finite Helly theorem, scalar incompatibility, winning exclusion and a threshold identity. These are local lemmas. The graph, duality, hull estimates and counting transfer are hand arguments. [Finite replay](winner_variation.py) maximizes the rectangle count for up to three bits, tests 2,880 disjoint cases with three witness policies in duplicated tied tournaments on three to six bits, and checks 49 threshold examples. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/winner_variation.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/WinnerVariation.lean")
```
