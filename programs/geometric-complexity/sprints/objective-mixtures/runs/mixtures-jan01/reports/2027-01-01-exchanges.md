# How far must a winner fall after exchanging labels?

**Supervisor · mixtures-jan01 · 1 January 2027 · [faces and slack](../../../../../OBLIGATIONS.md).** At main `700ee43c77b819e7151c358449b89f45ed569bf9`. Structural geometry on the [fixed common-winner family](../../../MODEL.md). Select **any** winning negative vertex at each pure mask. At polynomial joint width, replacing half the mask by uniform outside labels makes the old winner lose $`\Omega(r)`$ on average. Even bounded mean error in choosing the original winners is allowed. On pure prices alone this is sharp with a linear lift and quadratic joint width. That example fails on midpoints.

The result also applies on surviving subset tests, at their own scale. It rules out covering all those tests with small loss amplitude. Arbitrarily large dilation is allowed in $B$, so this is a necessary condition on a representation. It does not raise the unrestricted bound on its price.

## Statement

Take rows indexed by the $R$-subsets of $[R+m]$ with $`R\le m\le 2R`$. After dividing by a common positive scale, suppose the same nonnegative factors of width $b$ pay
$`g(|A\cap Y|)+T_A(z)`$ for every row $A$, subset $Y$ and member of a fixed finite list, where $`g(j)=(j-1)(j-2)/2`$. The offsets are nonnegative and each difference between two offset columns is quadratic or lower in the membership bits of $A$. There is no degree premise on a single column.

For each $A$ take a fixed convex combination $q_A$ of the list. It may depend arbitrarily on $A$. Use that same combination at every row, writing $T_B(q_A)$ for its interpolated loss. Let

$`L_t=\mathbb E\,T_B(q_A)`$

where $A$ is uniform and $B$ exchanges $t$ uniformly chosen members of $A$ with $t$ independently chosen, distinct outside labels. Suppose $`L_0\le K`$ for a fixed finite $K$, and $`b\le R^c`$ for a fixed $`c\gt0`$. Then for some constant $`\eta(c,K)\gt0`$ and integer $h=h(c,K)$, all sufficiently large $R$ satisfy

$`L_t\ge\eta(c,K)\,t(R-t)/R\quad(h\le t\le R).`$                                      (1)

For the whole direct display take $R=r$, $m=2r$, scale one and mode $01$. The loss formula $`t_{\rm bit}(1-s)+(s-t_{\rm bit})j+\binom j2`$ gives the required target. The negative support cancels in differences. For a [surviving subset cube](../tickets/om-descent/descent.md#what-constitutes-a-restriction) of dimension $u$, take its layer $`R=\lfloor u/2\rfloor`$ with $m=u-R$. The same result applies when $b$ is polynomial in $u$. Multiply the conclusion back by the incoming scale. This needs only the designated rows, with their actual joint columns, and allows all changes of optimizers, ties, lifts, and signed corrections. No transfer from the historical full-price floor is used.

## A quadratic average despite changes of optimizer

Fix a reference $z_0$ in the list. Since $B$ is marginally uniform, the expectation of $T_B(z_0)$ is constant in $t$. Conditional on $A$, the function $`T_B(q_A)-T_B(z_0)`$ is quadratic in $B$. A single inside or outside label has mean $`(R-t)/R`$ or $t/m$. The three pair probabilities are

$`\frac{(R-t)(R-t-1)}{R(R-1)},\quad \frac{(R-t)t}{Rm},\quad \frac{t(t-1)}{m(m-1)}.`$

So $L_t$ is quadratic on the integers. This argument does not require the selected columns to vary regularly with $A$. For $`0\lt h\le t\le R`$ and $`h\lt R`$, interpolation at $0,h,R$ gives

$`L_t=\frac{t(R-t)}{h(R-h)}L_h+\frac{t(t-h)}{R(R-h)}L_R-\frac{(t-h)(R-t)}{hR}L_0
\ \ge\ \frac{t(R-t)}{h(R-h)}(L_h-L_0).`$                                      (2)

The second coefficient is nonnegative and the magnitude of the last is at most the first. In particular for exact winners the inequality uses only $L_h$.

## The small exchange test

Choose $A$ and a fixed $h$-subset to remove so that the average loss of $q_A$ over additions $J$ of size $h$ from the $m$ outside positions is at most $L_h$. This follows by averaging. Restrict words to the outside positions. For this **one** fixed column choice, put $`u_J=T_B(q_A)`$. The resulting table, after positive row scaling, has entries

$`P(J,Y)=\frac{g(|J\cap Y|)+u_J}{1+u_J}.`$

Its nonnegative width is at most $b$. Convex interpolation of the original columns at $q_A$ was done once for every $Y$, uniformly over the new rows. Misses cost one, and unique hits cost $`u_J/(1+u_J)`$.

Fix $K$, set $`U=2(K+1)`$ and $`\rho=1/(1+U)`$. If $`L_h\le K+1`$, at least half of the rows have $`u_J\le U`$. On those rows every single hit is at most $`1-\rho`$. A family of at most $`1+\lceil\log_2\binom mh\rceil`$ permutations of the outside positions takes each possible row into this good set under at least one permutation. Indeed the expected number missed by that many independent uniform permutations is less than one. Assign each row to one such permutation and permute its column labels by the same permutation. A separate copy of the factors per permutation, zeroing row weights outside its assigned set, gives one full table of width at most $`(1+\lceil\log_2\binom mh\rceil)b`$. All disjoint and single-hit conditions hold without any requirement at larger intersections.

Apply [Sinha, v1, (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145v1#page=4). At fixed positive gap $`\rho`$ the size condition holds for all sufficiently large $m$ at any fixed $h$. The binomial lower bound has lower index proportional to $`\rho^8 h`$ with absolute positive constant. Choose $h$ large enough that even rounding down gives an index greater than $c+1$. The width just obtained is only $`O_h(R^c\log R)`$, a contradiction. Thus $`L_h\gt K+1`$, and (2) gives (1) with $`\eta=1/h`$. This argument uses the published sparse estimate independently of GROUP.

**Sharper coefficient conditional on [GROUP (9)](../tickets/om-group/sparse.md).** Now take $`h=\lceil\ln R\rceil`$. The normalized table before discarding any rows has mean gap at least $`1/(1+L_h)`$ by convexity. For any $`0\lt\delta\lt1`$, if $`1+L_h\le(1-\delta)h/c`$, use gap $`c/((1-\delta)h)`$ in (9). It gives

$`\ln b\ge\frac{c}{1-\delta}(\ln R-O_{c,\delta}(\ln\ln R)),`$

which exceeds $`c\ln R`$ eventually. Therefore $`L_h\ge(1-o(1))h/c`$. Equation (2) gives $`L_{\lfloor R/2\rfloor}\ge(1-o(1))R/(4c)`$ even for $`L_0=o(\ln R)`$. This coefficient relies on the author estimate at `d7d009f18`.

## Meaning for the physical body

For exact winners the ordered pair of rows is exchangeable. The mean of

$`T_B(q_A)-T_B(q_B)+T_A(q_B)-T_A(q_A)`$

is $2L_t$. It measures the change in the difference of the two selected readings, independent of every common translation. Thus even retaining only the selected points forces linear oscillation at the middle distance. More generally the mean is $`2(L_t-L_0)`$. In particular even if all offsets are small only on **old winners** at this one distance, a bound $o(R)$ on their average is incompatible with polynomial width. For an undilated candidate whose selected mean is $s_R$, a common dilation $`\gamma`$ achieving polynomial width needs $`\gamma s_R=\Omega(R)`$. A bound uniform in $`\gamma`$ would require a separate argument.

## Sharp pure control and its failure

Unlike the [single and pair cube](../tickets/om-overlap/cube.md), use only $k$ singleton coordinates. For each $i$ use the segment from zero to $`e_t+2e_{tv_i}`$ in the prescribed moment space and sum them. Its lift costs $2k$. On the pure mask with bits $a_i$ its segment readings are $2a_i-1$, so at code $y$ the deficit is Hamming distance from $a$ to $y$. The unique winner is $a$, and $L_t=2t$.

Use the fixed row functions one, each bit and its complement, and for each pair the indicators of both bits on and both off. For all modes except $01$ the loss and every mismatch already have nonnegative coefficients in this list. In mode $01$ write $V$ for the word subset, $U$ for its intersection with the code ones, $`p=|U|`$ and $j$ for the number of hits in $U$. Mismatches outside $V$ and pair hits outside the internal pairs of $U$ are already paid. On $V$ outside $U$, the singleton mismatch cancels the negative target term. What remains is

$`1+p-2j+\binom j2.`$

For $`p\ge3`$ keep the constant one and use
$`\big(2\binom{p-j}2+(p-3)\binom j2\big)/(p-1)`$ for the rest. At $p=2$ use $`\binom{2-j}2+(2-j)`$, at $p=1$ use $2(1-j)$ and at $p=0$ use one. All the coefficients depend only on the column. This covers every pure price, code and word at width $O(k^2)$.

The same body fails at every dilation on the segment union. Fix a mask $A$ and a pin in it. Split its complement into $r$ free and $r$ filler labels. At the midpoint with any padded free subset the code $A$ still wins, since each disagreeing singleton ties. Use the pin and any subset of free labels in mode $01$. The old word loss at $A$ vanishes and the new table at that same code is half the full subset test. The [rectangle count](../tickets/om-glue/blocks.md#one-fixed-vertex-suffices) gives width at least $`(3/2)^r`$. This is the midpoint test from OVERLAP applied to the smaller cube.

## Verification and scope

[Exact arithmetic](mixture_exchanges.py) checks the quadratic identity over 75,860 ordered pairs, including 220 anchors with tied choices, and the mode $01$ payment on 635,072 entries. [Lean](MixtureExchanges.lean) checks six local identities and inequalities at trust zero with only standard axioms. The averaging, permutation cover, external lower bound application and body argument are by hand. This differs from the [earlier diameter test](../tickets/om-descent/descent.md) by working with the mean true loss of freely chosen optimizers at a specified exchange distance. No priority claim or independent review. The result leaves the size question open when the designer can pay large losses.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/mixture_exchanges.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MixtureExchanges.lean")
node graph/github_math.cjs "$d/2027-01-01-exchanges.md"
```
